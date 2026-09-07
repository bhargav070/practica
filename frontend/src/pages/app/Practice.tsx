import { useEffect, useMemo, useRef, useState } from "react";

import { useNavigate, useParams } from "react-router-dom";

import { useQuery, useQueryClient } from "@tanstack/react-query";

import { Flag, ChevronLeft, ChevronRight, Clock } from "lucide-react";

import { api } from "@/lib/api";

import type { SubmitResult, TestPayload } from "@/types/api";

import { cn } from "@/lib/utils";

import { formatCountdown } from "@/lib/exam-timing";

import { Dialog, DialogContent, DialogHeader, DialogTitle, DialogFooter } from "@/components/ui/dialog";

import ContentProtection from "@/components/practica/ContentProtection";
import LeaveTestDialog from "@/components/practica/LeaveTestDialog";
import { QuestionStem, OptionText } from "@/components/practica/QuestionStem";
import { useUiSounds } from "@/hooks/useUiSounds";
import { useLeaveTestGuard } from "@/hooks/useLeaveTestGuard";
import { playUiSound } from "@/lib/ui-sounds";



const OPTS = ["A", "B", "C", "D"] as const;



function optionsOf(q: TestPayload["questions"][number]) {
  return [q.option_a, q.option_b, q.option_c, q.option_d];
}

function optionsHiOf(q: TestPayload["questions"][number]) {
  return [q.option_a_hi || "", q.option_b_hi || "", q.option_c_hi || "", q.option_d_hi || ""];
}



type Status = "unseen" | "answered" | "marked" | "answered-marked";



export default function Practice() {

  const { testId } = useParams<{ testId: string }>();

  const nav = useNavigate();

  const qc = useQueryClient();

  const sounds = useUiSounds();

  const [idx, setIdx] = useState(0);
  const [answers, setAnswers] = useState<Record<string, (typeof OPTS)[number] | null>>({});
  const [marked, setMarked] = useState<Record<string, boolean>>({});
  const [remainingSec, setRemainingSec] = useState<number | null>(null);
  const [confirmSubmit, setConfirmSubmit] = useState(false);
  const [submitting, setSubmitting] = useState(false);
  const autoSubmittedRef = useRef(false);
  const startedAtRef = useRef<number>(Date.now());

  const { data, isLoading, error } = useQuery({
    queryKey: ["test", testId],
    queryFn: async () => {
      const { data: d } = await api.get<TestPayload>(`/tests/id/${testId}`);
      return d;
    },
    enabled: Boolean(testId),
    staleTime: 0,
    gcTime: 0,
  });

  const questions = data?.questions ?? [];
  const sessionActive = Boolean(data?.questions?.length) && !submitting;
  const leaveGuard = useLeaveTestGuard({
    active: sessionActive,
    abandonTo:
      data?.test_kind === "mock"
        ? "/app/mock-tests"
        : data?.test_kind === "target_set"
          ? "/app/target-practice"
          : "/app/subjects",
  });



  useEffect(() => {

    if (!data?.time_limit_sec) return;

    setRemainingSec(data.time_limit_sec);

    startedAtRef.current = Date.now();

    autoSubmittedRef.current = false;

  }, [data?.time_limit_sec, data?.test_id]);



  useEffect(() => {

    if (!data?.time_limit_sec) return;

    const t = setInterval(() => {

      setRemainingSec((prev) => {

        if (prev === null) return prev;

        return Math.max(0, prev - 1);

      });

    }, 1000);

    return () => clearInterval(t);

  }, [data?.test_id, data?.time_limit_sec]);



  useEffect(() => {

    if (remainingSec !== 0 || submitting || autoSubmittedRef.current || !data) return;

    autoSubmittedRef.current = true;

    setConfirmSubmit(true);

  }, [remainingSec, submitting, data]);



  useEffect(() => {

    const q = questions[idx]?.id;

    if (!data || !questions.length || !q) return;

    const onKey = (e: KeyboardEvent) => {
      if (e.key === "ArrowRight") {

        if (idx >= questions.length - 1) {

          sounds.click();

          setConfirmSubmit(true);

        } else {

          sounds.navigate();

          setIdx((i) => Math.min(questions.length - 1, i + 1));

        }

      } else if (e.key === "ArrowLeft") {

        sounds.navigate();

        setIdx((i) => Math.max(0, i - 1));

      } else if (["1", "2", "3", "4"].includes(e.key)) {

        const n = parseInt(e.key, 10) - 1;

        const cid = questions[idx]?.id;

        if (!cid) return;

        const letter = OPTS[n];

        if (letter) {

          playUiSound("select");

          setAnswers((a) => ({ ...a, [cid]: letter }));

        }

      } else if (e.key.toLowerCase() === "m") {

        const cid = questions[idx]?.id;

        if (cid) {

          sounds.toggle();

          setMarked((m) => ({ ...m, [cid]: !m[cid] }));

        }

      }

    };

    window.addEventListener("keydown", onKey);

    return () => window.removeEventListener("keydown", onKey);

  }, [questions, idx, data]);



  useEffect(() => {

    setIdx(0);

    setAnswers({});

    setMarked({});

  }, [testId, data?.test_id]);



  const qid = questions[idx]?.id;

  const cur = questions[idx];

  const timeDisplay = useMemo(() => formatCountdown(remainingSec ?? 0), [remainingSec]);

  const isLowTime = remainingSec !== null && remainingSec <= 300;

  const isMock = data?.test_kind === "mock";

  const isLastQuestion = idx === questions.length - 1;



  const statusAt = (i: number): Status => {

    const id = questions[i]?.id;

    if (!id) return "unseen";

    const a = answers[id] != null && answers[id] !== undefined;

    const m = marked[id];

    if (a && m) return "answered-marked";

    if (a) return "answered";

    if (m) return "marked";

    return "unseen";

  };



  const stats = questions.reduce(

    (acc, qu, i) => {

      const s = statusAt(i);

      if (s === "answered") acc.answered++;

      else if (s === "marked") acc.marked++;

      else if (s === "answered-marked") {

        acc.answered++;

        acc.marked++;

      } else acc.unseen++;

      return acc;

    },

    { answered: 0, marked: 0, unseen: 0 }

  );



  async function submit() {

    if (!data || !questions.length || submitting) return;

    setSubmitting(true);

    const elapsed = Math.max(1, Math.floor((Date.now() - startedAtRef.current) / 1000));

    const perQuestion = Math.max(1, Math.floor(elapsed / questions.length));

    const payload = questions.map((q) => ({

      question_id: q.id,

      selected_option: answers[q.id] ?? null,

      time_spent_sec: perQuestion,

    }));

    try {

      const { data: result } = await api.post<SubmitResult>(`/tests/${data.test_id}/submit`, { answers: payload });

      // Seed cache so Results shows full stems immediately
      leaveGuard.allowNextNavigation();
      qc.setQueryData(["attempt", result.attempt_id], result);
      nav(`/app/results/${result.attempt_id}`, { replace: true, state: { submitResult: result } });

    } finally {

      setSubmitting(false);

    }

  }



  if (isLoading || !data || error) {

    return (

      <div className="py-16 text-center text-[13px] text-muted-foreground">

        {!testId ? "Missing test." : error ? "Could not load test (check login & entitlement)." : "Loading…"}

      </div>

    );

  }

  if (!cur) return <div className="py-16 text-muted-foreground">No questions.</div>;



  const opts = optionsOf(cur);



  return (

    <ContentProtection>

      <div className="-mx-4 -my-6 md:-mx-6 md:-my-8">

        <div className="sticky top-14 z-30 border-b border-border bg-background/85 backdrop-blur">

          <div className="mx-auto flex h-12 max-w-[1400px] items-center justify-between px-4 md:px-6">

            <div className="flex items-center gap-3">

              <span className="text-[13px] font-semibold">{isMock ? "Full mock test" : "Topic practice"}</span>

              <span className="hidden text-[11px] text-muted-foreground sm:inline">{questions.length} questions</span>

            </div>

            <div className="flex items-center gap-3">

              <div

                className={cn(

                  "flex items-center gap-1.5 rounded-md border px-2.5 py-1",

                  isLowTime ? "border-destructive/50 bg-destructive/10" : "border-border bg-secondary"

                )}

              >

                <Clock className={cn("h-3.5 w-3.5", isLowTime ? "text-destructive" : "text-warning")} />

                <span className={cn("font-mono text-[12px] font-semibold", isLowTime && "text-destructive")}>{timeDisplay}</span>

              </div>

              <button

                type="button"

                onClick={() => {

                  sounds.click();

                  setConfirmSubmit(true);

                }}

                className="rounded-md bg-primary px-3 py-1.5 text-[12px] font-semibold text-primary-foreground hover:bg-primary/90"

              >

                Submit test

              </button>

            </div>

          </div>

        </div>



        <div className="mx-auto grid max-w-[1400px] gap-4 px-4 py-6 md:grid-cols-[1fr_320px] md:px-6">

          <div className="rounded-lg border border-border bg-card">

            <div className="flex items-center justify-between border-b border-border px-5 py-3">

              <div className="font-mono text-[12px] text-muted-foreground">

                Q. {idx + 1} / {questions.length}

              </div>

              <button

                type="button"

                onClick={() => {

                  if (!qid) return;

                  sounds.toggle();

                  setMarked((m) => ({ ...m, [qid]: !m[qid] }));

                }}

                className={cn(

                  "inline-flex items-center gap-1.5 rounded-md border px-2.5 py-1 text-[12px] font-medium transition-colors",

                  qid && marked[qid]

                    ? "border-warning/40 bg-warning/10 text-warning"

                    : "border-border text-muted-foreground hover:bg-secondary"

                )}

              >

                <Flag className="h-3 w-3" /> {qid && marked[qid] ? "Marked" : "Mark for review"}

              </button>

            </div>



            <div className="p-5 md:p-6">

              {isLastQuestion ? (
                <div className="mb-4 rounded-md border border-primary/30 bg-primary/5 px-4 py-3 text-[13px]">
                  <span className="font-semibold text-primary">Final question.</span>{" "}
                  <span className="text-muted-foreground">Review marked questions in the navigator, then finish your test.</span>
                </div>
              ) : null}

              <QuestionStem
                text={cur.question_text}
                textHi={cur.question_text_hi || ""}
                appearedIn={cur.appeared_in || ""}
                isPyq={Boolean(cur.is_pyq)}
              />

              <div className="mt-6 space-y-2">
                {opts.map((opt, i) => {
                  const letter = OPTS[i];
                  const sel = qid ? answers[qid] === letter : false;
                  const optsHi = optionsHiOf(cur);
                  return (
                    <button
                      type="button"
                      key={letter}
                      onClick={() => {
                        if (!qid) return;
                        sounds.select();
                        setAnswers((a) => ({ ...a, [qid]: letter }));
                      }}
                      className={cn(
                        "flex w-full items-start gap-3 rounded-md border px-3.5 py-3 text-left text-[14px] transition-all",
                        sel
                          ? "border-primary bg-primary/10 text-foreground"
                          : "border-border hover:border-muted-foreground/40 hover:bg-secondary/50"
                      )}
                    >
                      <span className={cn("kbd mt-0.5 shrink-0", sel && "border-primary/60 bg-primary/20 text-primary")}>{letter}</span>
                      <OptionText text={opt} textHi={optsHi[i]} />
                    </button>
                  );
                })}
              </div>



              <div className="mt-6 flex items-center justify-between border-t border-border pt-4">

                <button

                  type="button"

                  onClick={() => {

                    sounds.navigate();

                    setIdx((i) => Math.max(0, i - 1));

                  }}

                  disabled={idx === 0}

                  className="inline-flex items-center gap-1 rounded-md border border-border px-3 py-1.5 text-[12px] font-medium hover:bg-secondary disabled:opacity-40"

                >

                  <ChevronLeft className="h-3.5 w-3.5" /> Previous

                </button>

                <button

                  type="button"

                  onClick={() => {

                    if (isLastQuestion) {

                      sounds.click();

                      setConfirmSubmit(true);

                      return;

                    }

                    sounds.navigate();

                    setIdx((i) => Math.min(questions.length - 1, i + 1));

                  }}

                  className={cn(

                    "inline-flex items-center gap-1 rounded-md px-3 py-1.5 text-[12px] font-semibold",

                    isLastQuestion

                      ? "bg-primary text-primary-foreground hover:bg-primary/90"

                      : "bg-primary text-primary-foreground hover:bg-primary/90 disabled:opacity-40"

                  )}

                >

                  {isLastQuestion ? "Review & submit" : "Next"} {!isLastQuestion ? <ChevronRight className="h-3.5 w-3.5" /> : null}

                </button>

              </div>

            </div>

          </div>



          <aside className="h-fit rounded-lg border border-border bg-card p-4 md:sticky md:top-[7rem]">

            <div className="mb-3 flex items-center justify-between">

              <h3 className="text-[13px] font-semibold">Navigator</h3>

              <span className="font-mono text-[11px] text-muted-foreground">{stats.answered}/{questions.length}</span>

            </div>

            <div className="grid grid-cols-5 gap-1.5">

              {questions.map((qu, i) => {

                const s = statusAt(i);

                const isCur = i === idx;

                return (

                  <button

                    key={qu.id}

                    type="button"

                    onClick={() => {

                      sounds.navigate();

                      setIdx(i);

                    }}

                    className={cn(

                      "grid aspect-square place-items-center rounded text-[11px] font-mono transition-all",

                      isCur && "ring-2 ring-primary ring-offset-2 ring-offset-card",

                      s === "answered" && "border border-success/30 bg-success/20 text-success",

                      s === "marked" && "border border-warning/30 bg-warning/20 text-warning",

                      s === "answered-marked" && "border border-info/30 bg-info/20 text-info",

                      s === "unseen" && "border border-border bg-secondary text-muted-foreground"

                    )}

                  >

                    {i + 1}

                  </button>

                );

              })}

            </div>



            <button

              type="button"

              onClick={() => {

                sounds.click();

                setConfirmSubmit(true);

              }}

              className="mt-4 w-full rounded-md border border-border bg-secondary px-3 py-2 text-[12px] font-semibold hover:bg-secondary/70"

            >

              Submit test

            </button>

          </aside>

        </div>



        <Dialog open={confirmSubmit} onOpenChange={setConfirmSubmit}>

          <DialogContent>

            <DialogHeader>

              <DialogTitle>{remainingSec === 0 ? "Time is up — submit test?" : "Submit test?"}</DialogTitle>

            </DialogHeader>

            <div className="text-[13px] text-muted-foreground">

              Answered{" "}

              <span className="font-mono text-foreground">{stats.answered}</span> of{" "}

              <span className="font-mono text-foreground">{questions.length}</span>.

              {stats.unseen > 0 && (

                <>

                  {" "}

                  <span className="text-warning">{stats.unseen} unseen</span> count as unanswered.

                </>

              )}

            </div>

            <DialogFooter>

              {remainingSec !== 0 ? (

                <button type="button" onClick={() => { sounds.click(); setConfirmSubmit(false); }} className="rounded-md border border-border px-3 py-1.5 text-[13px] hover:bg-secondary">

                  Keep practising

                </button>

              ) : null}

              <button

                type="button"

                onClick={() => {

                  sounds.click();

                  void submit();

                }}

                disabled={submitting}

                className="rounded-md bg-primary px-3 py-1.5 text-[13px] font-semibold text-primary-foreground hover:bg-primary/90 disabled:opacity-60"

              >

                {submitting ? "Submitting…" : "Submit & see results"}

              </button>

            </DialogFooter>

          </DialogContent>

        </Dialog>

        <LeaveTestDialog
          open={leaveGuard.leaveDialogOpen}
          onStay={leaveGuard.stay}
          onAbandon={leaveGuard.abandon}
          title="Leave this test?"
          description="Abandoning will not calculate or save any score. Your answers for this attempt will be discarded."
        />

      </div>

    </ContentProtection>

  );

}


