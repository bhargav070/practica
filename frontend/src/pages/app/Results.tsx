import type { ElementType } from "react";
import { Link, useLocation, useNavigate, useParams } from "react-router-dom";
import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { useEffect, useMemo } from "react";
import { toast } from "sonner";
import {
  Trophy,
  ArrowRight,
  Check,
  X,
  Target,
  Sparkles,
  BookOpen,
  Swords,
  RotateCcw,
  PartyPopper,
  Flame,
} from "lucide-react";
import { api } from "@/lib/api";
import type { SubmitResult } from "@/types/api";
import { CircularProgress } from "@/components/practica/Progress";
import { QuestionStem, OptionText } from "@/components/practica/QuestionStem";
import { cn } from "@/lib/utils";
import { useUiSounds } from "@/hooks/useUiSounds";

const OPTS = ["A", "B", "C", "D"] as const;

function vibe(accuracy: number) {
  if (accuracy > 90) return { title: "Boss-level clear!", sub: "You smashed it — keep the combo going.", Icon: PartyPopper };
  if (accuracy >= 75) return { title: "Solid round!", sub: "Almost there — a little polish and you're unstoppable.", Icon: Flame };
  if (accuracy >= 50) return { title: "Warming up…", sub: "Mistakes are XP. Read the explainers and rematch.", Icon: Target };
  return { title: "Tough run — still counts", sub: "Every miss maps a weak spot. Review, then retaliate.", Icon: Sparkles };
}

export default function Results() {
  const { attemptId } = useParams<{ attemptId: string }>();
  const location = useLocation();
  const nav = useNavigate();
  const qc = useQueryClient();
  const sounds = useUiSounds();
  const seeded = (location.state as { submitResult?: SubmitResult } | null)?.submitResult;

  const { data, isLoading, error } = useQuery({
    queryKey: ["attempt", attemptId],
    queryFn: async () => {
      const { data: d } = await api.get<SubmitResult>(`/tests/attempts/${attemptId}`);
      return d;
    },
    enabled: Boolean(attemptId),
    initialData: seeded && seeded.attempt_id === attemptId ? seeded : undefined,
  });

  // Refresh mission HQ / subject progress after submit
  useEffect(() => {
    if (!data) return;
    void qc.invalidateQueries({ queryKey: ["target-practice"] });
    if (data.test_kind !== "target_set") {
      void qc.invalidateQueries({ queryKey: ["analytics"] });
      void qc.invalidateQueries({ queryKey: ["tests", "history"] });
      void qc.invalidateQueries({ queryKey: ["subjects"] });
      void qc.invalidateQueries({ queryKey: ["topics"] });
    }
  }, [data, qc]);

  const startNextSet = useMutation({
    mutationFn: async () => {
      if (!data?.target?.plan_id || data.target.next_set_index == null) throw new Error("no next");
      const { data: res } = await api.post<{ test_id: string }>(
        `/target-practice/plans/${data.target.plan_id}/sets/${data.target.next_set_index}/start`,
      );
      return res;
    },
    onSuccess: (res) => {
      sounds.click();
      void qc.invalidateQueries({ queryKey: ["target-practice"] });
      nav(`/app/practice/${res.test_id}`, { replace: true });
    },
    onError: (e: unknown) => {
      const detail = (e as { response?: { data?: { detail?: string } } }).response?.data?.detail;
      toast.error(typeof detail === "string" ? detail : "Could not start next set");
    },
  });

  const kind = data?.test_kind ?? "practice";
  const isTarget = kind === "target_set";
  const isMock = kind === "mock";
  const threshold = data?.target?.unlock_threshold_pct ?? 90;
  const cleared = isTarget && data != null && data.accuracy_pct > threshold;
  const canNext = Boolean(data?.target?.unlocked_next && data.target.next_set_index != null);

  const homeLink = useMemo(() => {
    if (isTarget) return { to: "/app/target-practice", label: "Back to Mission HQ", Icon: Target };
    if (isMock) return { to: "/app/mock-tests", label: "Back to Mock Arena", Icon: Swords };
    if (data?.subject_id) {
      return {
        to: `/app/subjects/${data.subject_id}`,
        label: data.subject_name ? `Back to ${data.subject_name}` : "Back to subject",
        Icon: BookOpen,
      };
    }
    return { to: "/app/subjects", label: "Back to Subjects", Icon: BookOpen };
  }, [isTarget, isMock, data?.subject_id, data?.subject_name]);

  if (isLoading || !data) {
    return (
      <div className="py-16 text-muted-foreground">{error ? "Could not load results." : "Crunching your score…"}</div>
    );
  }

  const total = Math.max(data.correct_count + data.incorrect_count, 1);
  const mood = vibe(data.accuracy_pct);
  const MoodIcon = mood.Icon;

  return (
    <div className="space-y-6">
      <div className="flex flex-col items-start justify-between gap-4 md:flex-row md:items-center">
        <div>
          <div className="inline-flex items-center gap-1.5 text-[11px] uppercase tracking-wider text-primary">
            <MoodIcon className="h-3.5 w-3.5" />
            {isTarget ? "Mission set complete" : isMock ? "Mock complete" : "Practice round complete"}
          </div>
          <h1 className="mt-1 text-2xl font-semibold tracking-tight">{mood.title}</h1>
          <p className="mt-1 max-w-xl text-[13px] text-muted-foreground">{mood.sub}</p>
          {isTarget && data.target ? (
            <p className="mt-2 text-[12px] text-muted-foreground">
              <span className="font-medium text-foreground">{data.target.plan_name}</span>
              {" · "}
              {data.target.set_label}
              {cleared ? (
                <span className="ml-2 rounded border border-success/40 bg-success/10 px-1.5 py-0.5 text-[10px] font-semibold uppercase text-success">
                  Cleared &gt;{threshold}%
                </span>
              ) : (
                <span className="ml-2 rounded border border-warning/40 bg-warning/10 px-1.5 py-0.5 text-[10px] font-semibold uppercase text-warning">
                  Need &gt;{threshold}% to unlock next
                </span>
              )}
            </p>
          ) : null}
        </div>

        <div className="flex flex-wrap items-center gap-2">
          {canNext ? (
            <button
              type="button"
              disabled={startNextSet.isPending}
              onClick={() => startNextSet.mutate()}
              className="inline-flex items-center gap-1.5 rounded-md bg-primary px-3 py-2 text-[13px] font-semibold text-primary-foreground hover:bg-primary/90 disabled:opacity-60"
            >
              <Sparkles className="h-3.5 w-3.5" />
              {startNextSet.isPending ? "Loading…" : `Play Set ${(data.target?.next_set_index ?? 0) + 1}`}
            </button>
          ) : null}
          {isTarget && !cleared ? (
            <Link
              to="/app/target-practice"
              className="inline-flex items-center gap-1.5 rounded-md border border-warning/40 bg-warning/10 px-3 py-2 text-[13px] font-semibold text-warning hover:bg-warning/15"
            >
              <RotateCcw className="h-3.5 w-3.5" /> Retry this set
            </Link>
          ) : null}
          <Link
            to={homeLink.to}
            className="inline-flex items-center gap-1.5 rounded-md border border-border px-3 py-2 text-[13px] hover:bg-secondary"
          >
            <homeLink.Icon className="h-3.5 w-3.5" /> {homeLink.label}
          </Link>
          {!isTarget ? (
            <Link
              to="/app"
              className="inline-flex items-center gap-1.5 rounded-md bg-secondary px-3 py-2 text-[13px] font-medium hover:bg-secondary/80"
            >
              Dashboard <ArrowRight className="h-3 w-3" />
            </Link>
          ) : (
            <Link
              to="/app/target-practice"
              className="inline-flex items-center gap-1.5 rounded-md border border-primary/30 bg-primary/10 px-3 py-2 text-[13px] font-semibold text-primary hover:bg-primary/15"
            >
              Mission HQ <ArrowRight className="h-3 w-3" />
            </Link>
          )}
        </div>
      </div>

      <div className="grid gap-3 lg:grid-cols-4">
        <div className="flex items-center justify-center rounded-lg border border-border bg-card p-6 lg:col-span-1">
          <CircularProgress
            value={Math.round(data.accuracy_pct)}
            size={140}
            current={data.correct_count}
            total={total}
            label="Accuracy"
          />
        </div>
        <div className="grid gap-3 sm:grid-cols-3 lg:col-span-3">
          <Big label="Score" value={`${data.score}/${total}`} sub="Hits this round" tone="primary" icon={Trophy} />
          <Big label="Nailed it" value={`${data.correct_count}`} sub="Green lights" tone="success" />
          <Big
            label="Missed / skipped"
            value={`${data.incorrect_count}`}
            sub={isTarget ? "Feeds Mission weak topics" : "Feeds your weak-topic radar"}
          />
        </div>
      </div>

      {!isTarget && data.weak_topics.length > 0 ? (
        <div className="rounded-lg border border-warning/30 bg-warning/5 px-4 py-3">
          <div className="text-[12px] font-semibold text-warning">Topics whispering “practice me”</div>
          <div className="mt-2 flex flex-wrap gap-2">
            {data.weak_topics.map((w) => (
              <span
                key={w.topic_id}
                className="rounded-md border border-border bg-card px-2 py-1 text-[11px] text-muted-foreground"
              >
                {w.topic_name ?? "Topic"} · <span className="font-mono text-foreground">{Math.round(w.accuracy_pct)}%</span>
              </span>
            ))}
          </div>
        </div>
      ) : null}

      <div className="rounded-lg border border-border bg-card">
        <div className="border-b border-border px-5 py-3">
          <h3 className="text-[14px] font-semibold">Answer review</h3>
          <p className="mt-0.5 text-[12px] text-muted-foreground">
            Full stems, your pick in red when wrong, the right answer in green — no hide-and-seek.
          </p>
        </div>
        <div className="divide-y divide-border">
          {data.detailed.map((row, idx) => {
            const options: Record<(typeof OPTS)[number], string> = {
              A: row.option_a ?? "",
              B: row.option_b ?? "",
              C: row.option_c ?? "",
              D: row.option_d ?? "",
            };
            const optionsHi: Record<(typeof OPTS)[number], string> = {
              A: row.option_a_hi ?? "",
              B: row.option_b_hi ?? "",
              C: row.option_c_hi ?? "",
              D: row.option_d_hi ?? "",
            };
            return (
              <div key={row.question_id} className="px-5 py-5">
                <div className="mb-3 flex items-start gap-3">
                  <span
                    className={cn(
                      "mt-0.5 grid h-7 w-7 shrink-0 place-items-center rounded-md text-[12px] font-semibold",
                      row.is_correct ? "bg-success/15 text-success" : "bg-destructive/15 text-destructive",
                    )}
                  >
                    {row.is_correct ? <Check className="h-3.5 w-3.5" /> : <X className="h-3.5 w-3.5" />}
                  </span>
                  <div className="min-w-0 flex-1">
                    <div className="mb-1 flex flex-wrap items-center gap-2">
                      <span className="font-mono text-[11px] text-muted-foreground">Q{idx + 1}</span>
                      <span
                        className={cn(
                          "rounded px-1.5 py-0.5 text-[10px] font-semibold uppercase tracking-wide",
                          row.is_correct ? "bg-success/15 text-success" : "bg-destructive/15 text-destructive",
                        )}
                      >
                        {row.is_correct ? "Correct" : row.selected_option ? "Wrong" : "Skipped"}
                      </span>
                    </div>
                    <QuestionStem
                      text={
                        (row.question_text && row.question_text.trim()) ||
                        [row.option_a, row.option_b, row.option_c, row.option_d].some(Boolean)
                          ? row.question_text?.trim() || `Question ${idx + 1}`
                          : "Question text unavailable"
                      }
                      textHi={row.question_text_hi}
                      className="text-[14px] leading-relaxed"
                      appearedIn={row.appeared_in || ""}
                      isPyq={Boolean(row.is_pyq)}
                    />
                  </div>
                </div>

                <div className="ml-10 space-y-2">
                  {OPTS.map((opt) => {
                    const text = options[opt];
                    if (!text) return null;
                    const textHi = optionsHi[opt];
                    const isCorrect = opt === row.correct_option;
                    const isSelected = opt === row.selected_option;
                    const wrongPick = isSelected && !isCorrect;
                    return (
                      <div
                        key={opt}
                        className={cn(
                          "flex gap-2.5 rounded-md border px-3 py-2.5 text-[13px] leading-snug",
                          isCorrect && "border-success/45 bg-success/10 text-foreground",
                          wrongPick && "border-destructive/45 bg-destructive/10 text-foreground",
                          !isCorrect && !wrongPick && "border-border/70 bg-secondary/20 text-muted-foreground",
                        )}
                      >
                        <span
                          className={cn(
                            "mt-0.5 inline-flex h-5 w-5 shrink-0 items-center justify-center rounded font-mono text-[11px] font-semibold",
                            isCorrect && "bg-success/25 text-success",
                            wrongPick && "bg-destructive/25 text-destructive",
                            !isCorrect && !wrongPick && "bg-secondary text-muted-foreground",
                          )}
                        >
                          {opt}
                        </span>
                        <span className="min-w-0 flex-1">
                          <OptionText text={text} textHi={textHi} />
                          {isCorrect ? (
                            <span className="mt-1 inline-block text-[10px] font-semibold uppercase tracking-wide text-success">Correct</span>
                          ) : null}
                          {wrongPick ? (
                            <span className="mt-1 inline-block text-[10px] font-semibold uppercase tracking-wide text-destructive">Your pick</span>
                          ) : null}
                          {isSelected && isCorrect ? (
                            <span className="ml-2 text-[10px] font-semibold uppercase tracking-wide text-success">Your pick</span>
                          ) : null}
                        </span>
                      </div>
                    );
                  })}

                  {row.explanation ? (
                    <div className="rounded-md border border-border/80 bg-surface-2 px-3 py-2.5 text-[12px] leading-relaxed text-muted-foreground">
                      <span className="font-semibold text-foreground">Why: </span>
                      {row.explanation}
                      {row.explanation_hi ? (
                        <p className="mt-2 border-t border-border/60 pt-2 text-muted-foreground">
                          <span className="font-semibold text-foreground">व्याख्या: </span>
                          {row.explanation_hi}
                        </p>
                      ) : null}
                    </div>
                  ) : null}
                </div>
              </div>
            );
          })}
        </div>
      </div>
    </div>
  );
}

const Big = ({
  label,
  value,
  sub,
  tone,
  icon: Icon,
}: {
  label: string;
  value: string;
  sub: string;
  tone?: "primary" | "success";
  icon?: ElementType;
}) => (
  <div className="rounded-lg border border-border bg-card p-5">
    <div className="flex items-center justify-between">
      <span className="text-[11px] font-medium uppercase tracking-wider text-muted-foreground">{label}</span>
      {Icon ? (
        <Icon
          className={`h-3.5 w-3.5 ${
            tone === "primary" ? "text-primary" : tone === "success" ? "text-success" : "text-muted-foreground"
          }`}
        />
      ) : null}
    </div>
    <div className="mt-2 font-mono text-2xl font-semibold">{value}</div>
    <div className="mt-1 text-[11px] text-muted-foreground">{sub}</div>
  </div>
);
