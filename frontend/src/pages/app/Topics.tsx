import { Link, useNavigate, useParams } from "react-router-dom";
import { useQuery } from "@tanstack/react-query";
import { BookOpen, Check, ChevronRight, Layers, Lock, Play, Search } from "lucide-react";
import { useEffect, useMemo, useState } from "react";
import { toast } from "sonner";
import { api } from "@/lib/api";
import type { SubjectDto, TopicDto } from "@/types/api";
import { useSelectedExam } from "@/hooks/useSelectedExam";
import { formatDurationLabel, practiceTimeLimitSec } from "@/lib/exam-timing";
import { cn } from "@/lib/utils";
import { useUiSounds } from "@/hooks/useUiSounds";
import { ProgressBar } from "@/components/practica/Progress";

const SIZES = [10, 30, 50] as const;

export default function Topics() {
  const { subjectId } = useParams();
  const nav = useNavigate();
  const { examCode } = useSelectedExam();
  const [selectedTopicIds, setSelectedTopicIds] = useState<string[]>([]);
  const [nQ, setNQ] = useState<(typeof SIZES)[number]>(30);
  const [creating, setCreating] = useState(false);
  const [q, setQ] = useState("");
  const sounds = useUiSounds();

  const { data: subjects = [], isLoading: subLoading } = useQuery({
    queryKey: ["subjects", examCode],
    queryFn: async () => {
      try {
        const { data } = await api.get<SubjectDto[]>("/subjects", { params: { exam_code: examCode } });
        return data;
      } catch (e: unknown) {
        const status = (e as { response?: { status?: number } }).response?.status;
        if (status === 402) toast.error("No catalogue access — upgrade under Pricing.");
        throw e;
      }
    },
  });

  const subject = subjects.find((s) => s.id === subjectId);

  useEffect(() => {
    if (!subLoading && subject?.is_locked) {
      toast.message("Subject locked", { description: "Upgrade your plan to unlock this subject." });
      nav("/pricing", { replace: true });
    }
  }, [subLoading, subject?.is_locked, nav]);

  const { data: topics = [], isLoading: topLoading } = useQuery({
    queryKey: ["topics", subjectId],
    queryFn: async () => {
      try {
        const { data } = await api.get<TopicDto[]>(`/subjects/${subjectId}/topics`);
        return data;
      } catch (e: unknown) {
        const status = (e as { response?: { status?: number } }).response?.status;
        if (status === 402) {
          toast.error("Upgrade required to open this subject.");
          nav("/pricing");
        }
        throw e;
      }
    },
    enabled: Boolean(subjectId) && !subject?.is_locked,
  });

  const timeLimitLabel = formatDurationLabel(practiceTimeLimitSec(nQ));
  const selectedCount = selectedTopicIds.length;
  const subjectPct = Math.round(subject?.progress_pct ?? 0);

  const clearedChapters = useMemo(
    () => topics.filter((t) => (t.progress_pct ?? 0) >= 80).length,
    [topics],
  );

  const filteredTopics = useMemo(() => {
    const needle = q.trim().toLowerCase();
    if (!needle) return topics;
    return topics.filter((t) => t.name.toLowerCase().includes(needle));
  }, [topics, q]);

  async function start(topicIds: string[] = selectedTopicIds) {
    if (!subjectId) return;
    if (subject?.is_locked) {
      toast.message("Subject locked", { description: "Upgrade to unlock this subject." });
      nav("/pricing");
      return;
    }
    const lockedSelected = topicIds.filter((id) => topics.find((t) => t.id === id)?.is_locked);
    if (lockedSelected.length) {
      toast.message("Chapter locked", { description: "Upgrade to practice locked chapters." });
      nav("/pricing");
      return;
    }
    sounds.click();
    setCreating(true);
    try {
      const { data } = await api.post<{ test_id: string }>("/tests/create", {
        subject_id: subjectId,
        topic_ids: topicIds.length ? topicIds : [],
        num_questions: nQ,
      });
      nav(`/app/practice/${data.test_id}`);
    } catch (e: unknown) {
      const status = (e as { response?: { status?: number } }).response?.status;
      if (status === 402) {
        toast.error("Upgrade required to unlock this content.");
        nav("/pricing");
      } else {
        toast.error("Could not start test (entitlement / not enough questions).");
      }
    } finally {
      setCreating(false);
    }
  }

  function toggleTopic(topicId: string) {
    const topic = topics.find((t) => t.id === topicId);
    if (topic?.is_locked) {
      toast.message("Chapter locked", { description: "Free plan unlocks the top 3 chapters in unlocked subjects." });
      nav("/pricing");
      return;
    }
    sounds.toggle();
    setSelectedTopicIds((prev) => (prev.includes(topicId) ? prev.filter((x) => x !== topicId) : [...prev, topicId]));
  }

  if (subLoading) return <p className="text-[13px] text-muted-foreground">Loading subject…</p>;
  const name = subject?.name ?? "Subject";

  return (
    <div className="space-y-6 pb-28">
      <div className="flex items-center gap-1 text-[12px] text-muted-foreground">
        <Link to="/app/subjects" className="hover:text-foreground">
          Subjects
        </Link>
        <ChevronRight className="h-3 w-3" />
        <span className="text-foreground">{name}</span>
      </div>

      <div className="flex flex-col gap-4 sm:flex-row sm:items-end sm:justify-between">
        <div className="min-w-0">
          <div className="text-[11px] uppercase tracking-wider text-muted-foreground">{examCode.toUpperCase()}</div>
          <h1 className="text-2xl font-semibold tracking-tight">{name}</h1>
          <p className="mt-1 text-[13px] text-muted-foreground">
            Tap chapter cards to queue a run · leave none selected for a mixed subject blitz.
          </p>
        </div>
        <div className="flex w-full flex-col gap-2 sm:w-auto sm:flex-row sm:items-center">
          <div className="relative w-full sm:w-56">
            <Search className="pointer-events-none absolute left-2.5 top-2.5 h-3.5 w-3.5 text-muted-foreground" />
            <input
              value={q}
              onChange={(e) => setQ(e.target.value)}
              placeholder="Find a chapter…"
              className="w-full rounded-md border border-input bg-background py-2 pl-8 pr-3 text-[13px] outline-none focus:border-primary focus:ring-2 focus:ring-primary/30"
            />
          </div>
          <Link
            to={`/app/subjects/${subjectId}/notes`}
            className="inline-flex shrink-0 items-center justify-center gap-1.5 rounded-md border border-border bg-secondary px-3 py-2 text-[13px] font-medium hover:bg-secondary/80"
          >
            <BookOpen className="h-3.5 w-3.5" /> Study notes
          </Link>
        </div>
      </div>

      <div className="rounded-2xl border border-primary/20 bg-primary/5 px-4 py-3 sm:px-5">
        <div className="flex flex-wrap items-start justify-between gap-3">
          <div>
            <div className="inline-flex items-center gap-1 text-[10px] font-semibold uppercase tracking-wider text-primary">
              <Layers className="h-3 w-3" />
              Subject
            </div>
            <h2 className="mt-0.5 text-lg font-semibold tracking-tight">{name}</h2>
            <p className="mt-1 text-[12px] text-muted-foreground">
              <span className="font-mono text-foreground">{clearedChapters}</span>/{topics.length} chapters hot ·{" "}
              <span className="font-mono text-foreground">{subjectPct}%</span> questions cleared
            </p>
          </div>
          <div className="w-full max-w-xs sm:w-48">
            <ProgressBar value={subjectPct} className="h-2.5" />
          </div>
        </div>
      </div>

      <div className="flex flex-wrap items-center gap-2">
        {SIZES.map((c) => (
          <button
            key={c}
            type="button"
            onClick={() => {
              sounds.click();
              setNQ(c);
            }}
            className={
              nQ === c
                ? "rounded-md bg-primary px-3 py-1.5 text-[12px] font-semibold text-primary-foreground"
                : "rounded-md border border-border bg-secondary px-3 py-1.5 text-[12px]"
            }
          >
            {c}Q · {formatDurationLabel(practiceTimeLimitSec(c))}
          </button>
        ))}
        <button
          type="button"
          onClick={() => void start()}
          disabled={creating || topLoading || topics.length === 0}
          className="inline-flex items-center gap-1.5 rounded-md bg-primary px-3 py-2 text-[13px] font-semibold text-primary-foreground hover:bg-primary/90 disabled:opacity-60"
        >
          <Play className="h-3.5 w-3.5" /> {creating ? "Starting…" : `Start ${nQ}Q`}
        </button>
      </div>

      {topLoading ? <p className="text-[13px] text-muted-foreground">Loading chapters…</p> : null}

      {topics.some((t) => t.is_locked) ? (
        <p className="rounded-md border border-border bg-secondary/40 px-3 py-2 text-[12px] text-muted-foreground">
          Free plan unlocks the top 3 chapters.{" "}
          <Link to="/pricing" className="font-medium text-primary hover:underline">
            Upgrade
          </Link>{" "}
          for the full set.
        </p>
      ) : null}

      {!topLoading && filteredTopics.length === 0 ? (
        <p className="rounded-xl border border-dashed border-border px-4 py-10 text-center text-[13px] text-muted-foreground">
          No chapters match that search.
        </p>
      ) : null}

      <div className="grid gap-3 sm:grid-cols-2 xl:grid-cols-3">
        {filteredTopics.map((t) => {
          const i = topics.findIndex((x) => x.id === t.id);
          const selected = selectedTopicIds.includes(t.id);
          const pct = Math.round(t.progress_pct ?? 0);
          const attempted = t.attempted_count ?? 0;
          const locked = Boolean(t.is_locked);
          return (
            <button
              key={t.id}
              type="button"
              onClick={() => toggleTopic(t.id)}
              className={cn(
                "group flex h-full flex-col rounded-xl border bg-card p-4 text-left transition-all",
                "focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-primary/40",
                selected
                  ? "border-primary/45 shadow-[0_0_0_1px_hsl(var(--primary)/0.18)]"
                  : "border-border/90 hover:border-primary/35 hover:shadow-[0_0_0_1px_hsl(var(--primary)/0.12)]",
                locked && "opacity-80",
              )}
              data-selected={selected ? "true" : undefined}
            >
              <div className="flex items-start justify-between gap-2">
                <div className="flex flex-wrap items-center gap-1.5">
                  <span className="inline-flex items-center gap-1 rounded-md bg-secondary px-1.5 py-0.5 text-[10px] font-semibold uppercase tracking-wide text-muted-foreground">
                    <BookOpen className="h-2.5 w-2.5" />
                    Chapter
                  </span>
                  <span className="font-mono text-[11px] text-muted-foreground">
                    {String((i >= 0 ? i : 0) + 1).padStart(2, "0")}
                  </span>
                  {locked ? (
                    <span className="inline-flex items-center gap-1 rounded bg-secondary px-1.5 py-0.5 text-[10px] font-semibold uppercase tracking-wide text-muted-foreground">
                      <Lock className="h-2.5 w-2.5" /> Locked
                    </span>
                  ) : selected ? (
                    <span className="inline-flex items-center gap-1 rounded bg-primary/15 px-1.5 py-0.5 text-[10px] font-semibold uppercase tracking-wide text-primary">
                      <Check className="h-2.5 w-2.5" /> Queued
                    </span>
                  ) : null}
                </div>
                <span
                  className={cn(
                    "grid h-8 w-8 shrink-0 place-items-center rounded-lg transition-colors",
                    locked
                      ? "bg-secondary/70 text-muted-foreground"
                      : selected
                        ? "bg-primary text-primary-foreground"
                        : "bg-secondary/70 text-muted-foreground group-hover:bg-primary/15 group-hover:text-primary",
                  )}
                >
                  {locked ? <Lock className="h-3.5 w-3.5" /> : selected ? <Check className="h-3.5 w-3.5" /> : <BookOpen className="h-3.5 w-3.5" />}
                </span>
              </div>

              <h3 className="mt-3 text-[14px] font-semibold leading-snug tracking-tight">{t.name}</h3>
              {locked ? (
                <p className="mt-1.5 text-[12px] text-muted-foreground">Locked on free plan</p>
              ) : t.avg_accuracy_pct != null ? (
                <p className="mt-1.5 text-[12px] text-muted-foreground">
                  Hit rate <span className="font-mono text-foreground">{Math.round(t.avg_accuracy_pct)}%</span>
                </p>
              ) : (
                <p className="mt-1.5 text-[12px] text-muted-foreground">Tap to queue · or open notes</p>
              )}

              <div className="mt-4 flex-1">
                <div className="mb-1.5 flex justify-between text-[10px] text-muted-foreground">
                  <span>{attempted} attempted</span>
                  <span className="font-mono">{pct}%</span>
                </div>
                <ProgressBar
                  value={pct}
                  tone={pct >= 80 ? "success" : pct > 0 ? "primary" : "primary"}
                  className="h-1.5"
                />
              </div>

              <div className="mt-4 flex items-center justify-between border-t border-dashed border-border pt-3">
                {locked ? (
                  <Link
                    to="/pricing"
                    onClick={(e) => {
                      e.stopPropagation();
                      sounds.navigate();
                    }}
                    className="inline-flex items-center gap-1 rounded-md border border-border px-2 py-1 text-[11px] font-semibold text-muted-foreground hover:bg-secondary"
                  >
                    <Lock className="h-3 w-3" /> Unlock
                  </Link>
                ) : (
                  <Link
                    to={`/app/subjects/${subjectId}/notes/${t.id}`}
                    onClick={(e) => {
                      e.stopPropagation();
                      sounds.navigate();
                    }}
                    className="inline-flex items-center gap-1 rounded-md border border-primary/30 bg-primary/10 px-2 py-1 text-[11px] font-semibold text-primary hover:bg-primary/20"
                  >
                    <BookOpen className="h-3 w-3" /> Notes
                  </Link>
                )}
                <span className="text-[11px] font-medium text-primary opacity-0 transition-opacity group-hover:opacity-100">
                  {selected ? "Queued" : "Select →"}
                </span>
              </div>
            </button>
          );
        })}
      </div>

      <div className="fixed inset-x-0 bottom-0 z-30 border-t border-border bg-background/95 px-4 py-3 backdrop-blur supports-[backdrop-filter]:bg-background/85 md:hidden">
        <div className="flex items-center justify-between gap-3">
          <div className="min-w-0 text-[12px] text-muted-foreground">
            {selectedCount > 0 ? (
              <>
                <span className="font-semibold text-foreground">{selectedCount}</span> queued · {nQ}Q
              </>
            ) : (
              <>Mixed run · {nQ}Q · {timeLimitLabel}</>
            )}
          </div>
          <button
            type="button"
            onClick={() => void start()}
            disabled={creating || topLoading || topics.length === 0}
            className="inline-flex items-center gap-1.5 rounded-md bg-primary px-4 py-2 text-[13px] font-semibold text-primary-foreground hover:bg-primary/90 disabled:opacity-60"
          >
            <Play className="h-3.5 w-3.5" />
            {creating ? "Starting…" : "Start"}
          </button>
        </div>
      </div>
    </div>
  );
}
