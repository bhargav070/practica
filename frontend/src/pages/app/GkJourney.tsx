import { useMemo, useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { useQuery } from "@tanstack/react-query";
import {
  ArrowRight,
  BookOpen,
  Compass,
  Globe2,
  Landmark,
  Map,
  Play,
  Sparkles,
} from "lucide-react";
import { toast } from "sonner";
import { api } from "@/lib/api";
import type { SubjectDto, TopicDto } from "@/types/api";
import { cn } from "@/lib/utils";
import { ProgressBar } from "@/components/practica/Progress";

const EXAM = "gk";

const PATH_META: Record<
  string,
  { icon: typeof Map; accent: string; blurb: string; order: number }
> = {
  "Rajasthan GK": {
    icon: Landmark,
    accent: "from-amber-600/30 via-orange-500/10 to-transparent",
    blurb: "History, culture, geography, polity & economy of Rajasthan — RPSC-weighted.",
    order: 1,
  },
  "India GK": {
    icon: Map,
    accent: "from-emerald-600/25 via-teal-500/10 to-transparent",
    blurb: "National static GK — constitution facts, maps, schemes, parks & timelines.",
    order: 2,
  },
  "World GK": {
    icon: Globe2,
    accent: "from-sky-600/25 via-blue-500/10 to-transparent",
    blurb: "Organisations, landforms, indices and IR basics that recur across exams.",
    order: 3,
  },
  "Static Misc GK": {
    icon: Sparkles,
    accent: "from-rose-500/20 via-fuchsia-500/10 to-transparent",
    blurb: "Awards, books, sports, days and firsts — high-frequency prelims trivia.",
    order: 4,
  },
};

export default function GkJourney() {
  const nav = useNavigate();
  const [activeSubjectId, setActiveSubjectId] = useState<string | null>(null);
  const [creating, setCreating] = useState(false);

  const { data: subjects = [], isLoading } = useQuery({
    queryKey: ["subjects", EXAM],
    queryFn: async () => {
      const { data } = await api.get<SubjectDto[]>("/subjects", { params: { exam_code: EXAM } });
      return data;
    },
  });

  const ordered = useMemo(
    () =>
      [...subjects].sort((a, b) => {
        const ao = PATH_META[a.name]?.order ?? 99;
        const bo = PATH_META[b.name]?.order ?? 99;
        return ao - bo;
      }),
    [subjects],
  );

  const active = ordered.find((s) => s.id === activeSubjectId) ?? ordered[0] ?? null;

  const { data: topics = [], isLoading: topicsLoading } = useQuery({
    queryKey: ["topics", active?.id],
    queryFn: async () => {
      const { data } = await api.get<TopicDto[]>(`/subjects/${active!.id}/topics`);
      return data;
    },
    enabled: Boolean(active?.id),
  });

  const overallPct = useMemo(() => {
    if (!ordered.length) return 0;
    const total = ordered.reduce((a, s) => a + (s.question_count || 0), 0);
    const cleared = ordered.reduce(
      (a, s) => a + ((s.progress_pct ?? 0) / 100) * (s.question_count || 0),
      0,
    );
    return total ? Math.round((cleared / total) * 100) : 0;
  }, [ordered]);

  async function startTopic(topicId: string) {
    if (!active) return;
    setCreating(true);
    try {
      const { data } = await api.post<{ test_id: string }>("/tests/create", {
        subject_id: active.id,
        topic_ids: [topicId],
        num_questions: 10,
      });
      nav(`/app/practice/${data.test_id}`);
    } catch {
      toast.error("Could not start practice — seed questions for this topic first.");
    } finally {
      setCreating(false);
    }
  }

  return (
    <div className="space-y-8">
      <section className="relative overflow-hidden rounded-2xl border border-border bg-gradient-to-br from-background via-secondary/40 to-background px-5 py-8 md:px-10 md:py-12">
        <div
          className="pointer-events-none absolute inset-0 opacity-[0.35]"
          style={{
            backgroundImage:
              "radial-gradient(ellipse at 20% 0%, hsl(var(--primary) / 0.18), transparent 50%), radial-gradient(ellipse at 90% 80%, hsl(160 40% 40% / 0.12), transparent 45%)",
          }}
        />
        <div className="relative max-w-2xl space-y-3">
          <div className="inline-flex items-center gap-2 text-[11px] font-medium uppercase tracking-[0.14em] text-muted-foreground">
            <Compass className="h-3.5 w-3.5 text-primary" />
            Shared across all exams
          </div>
          <h1 className="font-serif text-3xl tracking-tight text-foreground md:text-4xl">
            General Knowledge Journey
          </h1>
          <p className="text-[15px] leading-relaxed text-muted-foreground">
            One hub for Rajasthan, India, World and Misc GK — notes first, then high-yield practice.
            Built so every catalogue does not need its own GK subject.
          </p>
          <div className="flex flex-wrap items-center gap-4 pt-2 text-[12px] text-muted-foreground">
            <span className="font-mono text-foreground">{overallPct}% path clear</span>
            <div className="h-2 w-40">
              <ProgressBar value={overallPct} className="h-2" />
            </div>
            <Link
              to="/app/current-affairs"
              className="inline-flex items-center gap-1 text-primary hover:underline"
            >
              Daily Current Affairs <ArrowRight className="h-3.5 w-3.5" />
            </Link>
          </div>
        </div>
      </section>

      <section className="grid gap-3 sm:grid-cols-2 xl:grid-cols-4">
        {isLoading
          ? Array.from({ length: 4 }).map((_, i) => (
              <div key={i} className="h-36 animate-pulse rounded-xl border border-border bg-secondary/40" />
            ))
          : ordered.map((s) => {
              const meta = PATH_META[s.name];
              const Icon = meta?.icon ?? BookOpen;
              const selected = active?.id === s.id;
              return (
                <button
                  key={s.id}
                  type="button"
                  onClick={() => setActiveSubjectId(s.id)}
                  className={cn(
                    "relative overflow-hidden rounded-xl border px-4 py-4 text-left transition-all",
                    selected
                      ? "border-primary bg-card shadow-sm ring-1 ring-primary/30"
                      : "border-border bg-card/70 hover:border-primary/40 hover:bg-card",
                  )}
                >
                  <div
                    className={cn(
                      "pointer-events-none absolute inset-0 bg-gradient-to-br opacity-80",
                      meta?.accent ?? "from-primary/15 to-transparent",
                    )}
                  />
                  <div className="relative space-y-2">
                    <Icon className="h-5 w-5 text-foreground/80" />
                    <div className="text-[15px] font-semibold tracking-tight">{s.name}</div>
                    <p className="text-[12px] leading-snug text-muted-foreground line-clamp-2">
                      {meta?.blurb ?? s.name}
                    </p>
                    <div className="flex items-center justify-between pt-1 text-[11px] text-muted-foreground">
                      <span>{s.topic_count} topics</span>
                      <span className="font-mono text-foreground">{Math.round(s.progress_pct ?? 0)}%</span>
                    </div>
                  </div>
                </button>
              );
            })}
      </section>

      {active ? (
        <section className="space-y-4">
          <div className="flex flex-col gap-2 sm:flex-row sm:items-end sm:justify-between">
            <div>
              <h2 className="text-lg font-semibold tracking-tight">{active.name}</h2>
              <p className="text-[13px] text-muted-foreground">
                Open notes, then run a 10-question drill on any topic.
              </p>
            </div>
            <Link
              to={`/app/subjects/${active.id}/notes`}
              className="inline-flex items-center gap-1.5 rounded-md border border-border px-3 py-1.5 text-[13px] font-medium hover:bg-secondary"
            >
              <BookOpen className="h-3.5 w-3.5" />
              All notes for this path
            </Link>
          </div>

          <div className="divide-y divide-border rounded-xl border border-border bg-card/60">
            {topicsLoading ? (
              <div className="p-6 text-[13px] text-muted-foreground">Loading topics…</div>
            ) : topics.length === 0 ? (
              <div className="p-6 text-[13px] text-muted-foreground">
                No topics yet — run <code className="font-mono">python seed_gk_data.py</code>.
              </div>
            ) : (
              topics.map((t, idx) => (
                <div
                  key={t.id}
                  className="flex flex-col gap-3 px-4 py-3.5 sm:flex-row sm:items-center sm:justify-between animate-fade-in"
                  style={{ animationDelay: `${Math.min(idx, 12) * 30}ms` }}
                >
                  <div className="min-w-0 flex-1">
                    <div className="flex items-center gap-2">
                      <span className="font-mono text-[11px] text-muted-foreground">
                        {String(idx + 1).padStart(2, "0")}
                      </span>
                      <span className="truncate text-[14px] font-medium">{t.name}</span>
                    </div>
                    <div className="mt-1.5 flex items-center gap-3 text-[11px] text-muted-foreground">
                      <span>{t.question_count} Qs</span>
                      <div className="h-1.5 w-24">
                        <ProgressBar value={Math.round(t.progress_pct ?? 0)} className="h-1.5" />
                      </div>
                      <span className="font-mono">{Math.round(t.progress_pct ?? 0)}%</span>
                    </div>
                  </div>
                  <div className="flex shrink-0 items-center gap-2">
                    <Link
                      to={`/app/subjects/${active.id}/notes/${t.id}`}
                      className="inline-flex items-center gap-1 rounded-md px-2.5 py-1.5 text-[12px] text-muted-foreground hover:bg-secondary hover:text-foreground"
                    >
                      <BookOpen className="h-3.5 w-3.5" />
                      Notes
                    </Link>
                    <button
                      type="button"
                      disabled={creating || t.question_count < 1}
                      onClick={() => startTopic(t.id)}
                      className="inline-flex items-center gap-1.5 rounded-md bg-primary px-3 py-1.5 text-[12px] font-medium text-primary-foreground disabled:opacity-50"
                    >
                      <Play className="h-3.5 w-3.5" />
                      Practice
                    </button>
                  </div>
                </div>
              ))
            )}
          </div>
        </section>
      ) : null}
    </div>
  );
}
