import { Link, useNavigate } from "react-router-dom";
import { Search, ChevronRight, Sparkles, Flame, Layers, Lock } from "lucide-react";
import { useQuery } from "@tanstack/react-query";
import { useMemo, useState } from "react";
import { toast } from "sonner";
import { api } from "@/lib/api";
import type { SubjectDto } from "@/types/api";
import { useSelectedExam } from "@/hooks/useSelectedExam";
import { cn } from "@/lib/utils";
import { useUiSounds } from "@/hooks/useUiSounds";
import { ProgressBar } from "@/components/practica/Progress";

const SUBJECT_ACCENTS = [
  "from-primary/25 via-primary/5 to-transparent",
  "from-sky-500/20 via-sky-500/5 to-transparent",
  "from-amber-500/20 via-amber-500/5 to-transparent",
  "from-violet-500/20 via-violet-500/5 to-transparent",
  "from-rose-500/20 via-rose-500/5 to-transparent",
  "from-teal-500/20 via-teal-500/5 to-transparent",
  "from-orange-500/20 via-orange-500/5 to-transparent",
];

function vibe(pct: number) {
  if (pct >= 80) return { label: "On fire", tone: "success" as const };
  if (pct >= 40) return { label: "In progress", tone: "primary" as const };
  if (pct > 0) return { label: "Just started", tone: "warning" as const };
  return { label: "New quest", tone: "muted" as const };
}

export default function Subjects() {
  const { examCode } = useSelectedExam();
  const nav = useNavigate();
  const [q, setQ] = useState("");
  const sounds = useUiSounds();

  const { data: rows = [], isLoading } = useQuery({
    queryKey: ["subjects", examCode],
    queryFn: async () => {
      try {
        const { data } = await api.get<SubjectDto[]>("/subjects", { params: { exam_code: examCode } });
        return data;
      } catch (e: unknown) {
        const status = (e as { response?: { status?: number } }).response?.status;
        if (status === 402) toast.error("Unlock this catalogue on the Pricing page.");
        throw e;
      }
    },
  });

  const filtered = useMemo(
    () => rows.filter((s) => s.name.toLowerCase().includes(q.toLowerCase())),
    [rows, q],
  );

  const overallPct = useMemo(() => {
    if (!rows.length) return 0;
    const total = rows.reduce((a, s) => a + (s.question_count || 0), 0);
    const cleared = rows.reduce(
      (a, s) => a + ((s.progress_pct ?? 0) / 100) * (s.question_count || 0),
      0,
    );
    return total ? Math.round((cleared / total) * 100) : 0;
  }, [rows]);

  return (
    <div className="space-y-6">
      <div className="flex flex-col gap-4 sm:flex-row sm:items-end sm:justify-between">
        <div>
          <div className="text-[11px] uppercase tracking-wider text-muted-foreground">
            {examCode.replace(/_/g, " ").toUpperCase()} catalogue
          </div>
          <h1 className="mt-1 text-2xl font-semibold tracking-tight">Subject map</h1>
          <p className="mt-1 text-[13px] text-muted-foreground">
            Pick a subject card to open its chapters — progress fills as you clear unique questions.
          </p>
        </div>
        <div className="relative w-full sm:w-72">
          <Search className="pointer-events-none absolute left-2.5 top-2.5 h-3.5 w-3.5 text-muted-foreground" />
          <input
            value={q}
            onChange={(e) => setQ(e.target.value)}
            placeholder="Find a subject…"
            className="w-full rounded-md border border-input bg-background py-2 pl-8 pr-3 text-[13px] outline-none focus:border-primary focus:ring-2 focus:ring-primary/30"
          />
        </div>
      </div>

      {!isLoading && rows.length > 0 ? (
        <div className="flex flex-wrap items-center gap-3 rounded-xl border border-border bg-card/80 px-4 py-3 text-[12px] text-muted-foreground">
          <span className="inline-flex items-center gap-1.5 font-medium text-foreground">
            <Sparkles className="h-3.5 w-3.5 text-primary" />
            Catalogue clear rate
          </span>
          <span className="font-mono text-foreground">{overallPct}%</span>
          <div className="h-2 min-w-[8rem] flex-1 sm:max-w-xs">
            <ProgressBar value={overallPct} className="h-2" />
          </div>
          <span className="inline-flex items-center gap-1.5">
            <Layers className="h-3.5 w-3.5" />
            {rows.length} subjects
          </span>
        </div>
      ) : null}

      {isLoading ? <p className="text-muted-foreground">Loading map…</p> : null}

      {!isLoading && filtered.length === 0 ? (
        <p className="rounded-xl border border-dashed border-border px-4 py-10 text-center text-[13px] text-muted-foreground">
          No subjects match that search.
        </p>
      ) : null}

      {!isLoading && rows.some((s) => s.is_locked) ? (
        <p className="rounded-md border border-border bg-secondary/40 px-3 py-2 text-[12px] text-muted-foreground">
          Free plan unlocks the first 2 subjects (top 3 chapters each).{" "}
          <Link to="/pricing" className="font-medium text-primary hover:underline">
            Upgrade
          </Link>{" "}
          for unlimited practice on this course.
        </p>
      ) : null}

      <div className="grid gap-3 sm:grid-cols-2 xl:grid-cols-3">
        {filtered.map((s, i) => {
          const pct = Math.round(s.progress_pct ?? 0);
          const meta = vibe(pct);
          const locked = Boolean(s.is_locked);
          const accent = SUBJECT_ACCENTS[i % SUBJECT_ACCENTS.length];
          return (
            <button
              key={s.id}
              type="button"
              onClick={() => {
                sounds.navigate();
                if (locked) {
                  toast.message("Subject locked", { description: "Upgrade your plan to unlock more subjects." });
                  nav("/pricing");
                  return;
                }
                nav(`/app/subjects/${s.id}`);
              }}
              className={cn(
                "quest-tile group relative overflow-hidden rounded-2xl border border-border p-0 text-left",
                "focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-primary/40",
                "active:scale-[0.99]",
                locked && "opacity-80",
              )}
              style={{ animationDelay: `${Math.min(i, 12) * 30}ms` }}
            >
              <div className={cn("pointer-events-none absolute inset-0 bg-gradient-to-br opacity-90", accent)} />
              <div className="relative flex min-h-[10.5rem] flex-col justify-between p-4 sm:p-5">
                <div className="flex items-start justify-between gap-3">
                  <div className="min-w-0">
                    <div className="flex flex-wrap items-center gap-2">
                      <span className="inline-flex items-center gap-1 rounded-md bg-background/70 px-1.5 py-0.5 text-[10px] font-semibold uppercase tracking-wide text-muted-foreground backdrop-blur-sm">
                        <Layers className="h-2.5 w-2.5" />
                        Subject
                      </span>
                      <span className="font-mono text-[11px] text-muted-foreground">
                        {String(i + 1).padStart(2, "0")}
                      </span>
                      {locked ? (
                        <span className="inline-flex items-center gap-1 rounded bg-secondary px-1.5 py-0.5 text-[10px] font-semibold uppercase tracking-wide text-muted-foreground">
                          <Lock className="h-2.5 w-2.5" /> Locked
                        </span>
                      ) : (
                        <span
                          className={cn(
                            "rounded px-1.5 py-0.5 text-[10px] font-semibold uppercase tracking-wide",
                            meta.tone === "success" && "bg-success/15 text-success",
                            meta.tone === "primary" && "bg-primary/15 text-primary",
                            meta.tone === "warning" && "bg-warning/15 text-warning",
                            meta.tone === "muted" && "bg-secondary text-muted-foreground",
                          )}
                        >
                          {meta.label}
                        </span>
                      )}
                    </div>
                    <h3 className="mt-2.5 text-[16px] font-semibold leading-snug tracking-tight">{s.name}</h3>
                  </div>
                  <span className="grid h-9 w-9 shrink-0 place-items-center rounded-xl border border-border/80 bg-background/60 text-muted-foreground transition-colors group-hover:border-primary/40 group-hover:text-primary">
                    {locked ? <Lock className="h-3.5 w-3.5" /> : <ChevronRight className="h-4 w-4" />}
                  </span>
                </div>

                <div className="mt-4 space-y-2 border-t border-border/60 pt-3">
                  <div className="flex items-center justify-between text-[11px] text-muted-foreground">
                    <span className="inline-flex items-center gap-1">
                      <Flame className="h-3 w-3 text-warning" />
                      {s.attempted_count ?? 0} attempted
                    </span>
                    <span className="font-mono text-foreground">{pct}%</span>
                  </div>
                  <ProgressBar
                    value={pct}
                    tone={pct >= 80 ? "success" : pct >= 40 ? "primary" : pct > 0 ? "warning" : "primary"}
                    className="h-2"
                  />
                  <div className="flex items-center justify-between gap-2 text-[11px] text-muted-foreground">
                    {s.avg_accuracy_pct != null ? (
                      <span>
                        Hit rate <span className="font-mono text-foreground">{Math.round(s.avg_accuracy_pct)}%</span>
                      </span>
                    ) : (
                      <span>Open chapters to practice</span>
                    )}
                    <span className="font-medium text-primary opacity-0 transition-opacity group-hover:opacity-100">
                      Open →
                    </span>
                  </div>
                </div>
              </div>
            </button>
          );
        })}
      </div>
    </div>
  );
}
