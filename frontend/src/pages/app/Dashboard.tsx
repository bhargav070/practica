import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { useQuery } from "@tanstack/react-query";
import { Flame, Play } from "lucide-react";
import { ResponsiveContainer, LineChart, Line, XAxis, YAxis, Tooltip, CartesianGrid } from "recharts";
import { ProgressBar, CircularProgress } from "@/components/practica/Progress";
import { Tooltip as UiTooltip, TooltipContent, TooltipTrigger } from "@/components/ui/tooltip";
import {
  AlertDialog,
  AlertDialogAction,
  AlertDialogCancel,
  AlertDialogContent,
  AlertDialogDescription,
  AlertDialogFooter,
  AlertDialogHeader,
  AlertDialogTitle,
} from "@/components/ui/alert-dialog";
import { api } from "@/lib/api";
import { useSelectedExam, saveExamCode } from "@/hooks/useSelectedExam";

type WeakTopic = {
  topic_id: string;
  topic_name?: string;
  subject_id?: string;
  subject_name?: string;
  exam_code?: string;
  accuracy_pct: number;
  attempts?: number;
};

type ExamProgress = {
  exam_id: string;
  exam_code: string;
  exam_name: string;
  attempted: number;
  cleared?: number;
  total: number;
  pct: number;
  avg_accuracy_pct: number;
  has_activity?: boolean;
};

type SubjectProgress = {
  subject_id: string;
  subject_name: string;
  exam_code: string;
  attempted: number;
  cleared?: number;
  answers?: number;
  total: number;
  pct?: number;
  avg_accuracy_pct: number;
};

type SessionRow = {
  attempt_id: string;
  label: string;
  subject_name: string;
  score: number;
  accuracy_pct: number;
  questions: number;
  submitted_at: string;
};

export default function Dashboard() {
  const nav = useNavigate();
  const { examCode } = useSelectedExam();
  const [switchTarget, setSwitchTarget] = useState<WeakTopic | null>(null);

  const { data: overview, isError: overviewError } = useQuery({
    queryKey: ["analytics", "overview"],
    queryFn: async () => {
      const { data } = await api.get<{
        overall_accuracy_pct: number;
        tests_attempted: number;
        questions_answered?: number;
        unique_questions?: number;
        correct_answers?: number;
        streak_days: number;
        weak_topics: WeakTopic[];
        xp?: number;
        stars?: number;
      }>("/analytics/overview");
      return data;
    },
  });

  const { data: progress, isError: progressError, isLoading } = useQuery({
    queryKey: ["analytics", "progress"],
    queryFn: async () => {
      const { data } = await api.get<{
        exams: ExamProgress[];
        top_subjects: SubjectProgress[];
        sessions: SessionRow[];
        accuracy_trend: { ix: string; acc: number }[];
        totals: { questions_answered: number; unique_questions: number; subjects_touched: number };
      }>("/analytics/progress");
      return data;
    },
  });

  const weakList = (overview?.weak_topics ?? []).slice(0, 15);
  const activeExams = (progress?.exams ?? []).filter((e) => e.has_activity || e.attempted > 0);
  const examCards = activeExams.length ? activeExams : (progress?.exams ?? []).filter((e) => e.total > 0);

  function openWeakTopic(w: WeakTopic) {
    if (!w.subject_id) return;
    const topicExam = (w.exam_code || "").toLowerCase();
    if (topicExam && topicExam !== examCode.toLowerCase()) {
      setSwitchTarget(w);
      return;
    }
    nav(`/app/subjects/${w.subject_id}`);
  }

  function confirmExamSwitch() {
    if (!switchTarget?.subject_id) return;
    const next = (switchTarget.exam_code || "").toLowerCase();
    if (next) saveExamCode(next);
    const sid = switchTarget.subject_id;
    setSwitchTarget(null);
    nav(`/app/subjects/${sid}`);
  }

  return (
    <div className="space-y-6">
      <div className="flex flex-col items-start justify-between gap-3 md:flex-row md:items-center">
        <div>
          <h1 className="text-2xl font-semibold tracking-tight">Dashboard</h1>
          <p className="mt-1 text-[13px] text-muted-foreground">
            Mission HQ and scoreboard in one place — streak, coverage, weak spots, and next runs.
          </p>
        </div>
        <div className="flex flex-wrap items-center gap-2">
          <div className="flex items-center gap-2 rounded-md border border-border bg-card px-3 py-2">
            <Flame className="h-4 w-4 text-warning" />
            <span className="font-mono text-[13px] font-semibold">{overview?.streak_days ?? "—"}-day streak</span>
          </div>
          <Link
            to="/app/subjects"
            className="inline-flex items-center gap-1.5 rounded-md bg-primary px-3 py-2 text-[13px] font-semibold text-primary-foreground hover:bg-primary/90"
          >
            <Play className="h-3.5 w-3.5" /> Practice
          </Link>
          <Link
            to="/app/target-practice"
            className="rounded-md border border-primary/40 bg-primary/10 px-3 py-2 text-[13px] font-medium text-primary hover:bg-primary/15"
          >
            Mission
          </Link>
          <Link to="/app/mock-tests" className="rounded-md border border-border px-3 py-2 text-[13px] hover:bg-secondary">
            Mocks
          </Link>
        </div>
      </div>

      {(overviewError || progressError) && (
        <p className="rounded-md border border-destructive/30 bg-destructive/10 px-3 py-2 text-[13px] text-destructive">
          Could not load dashboard. Check that the API is running and you are signed in.
        </p>
      )}

      <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-5">
        {[
          { l: "Tests", v: String(overview?.tests_attempted ?? "—") },
          { l: "Questions answered", v: String(overview?.questions_answered ?? progress?.totals?.questions_answered ?? "—") },
          { l: "Unique Qs", v: String(overview?.unique_questions ?? progress?.totals?.unique_questions ?? "—") },
          { l: "Avg accuracy", v: overview ? `${overview.overall_accuracy_pct}%` : "—" },
          { l: "Streak", v: `${overview?.streak_days ?? "—"}` },
        ].map((s) => (
          <div key={s.l} className="rounded-xl border border-border bg-card p-4 shadow-sm">
            <div className="text-[11px] uppercase tracking-wider text-muted-foreground">{s.l}</div>
            <div className="mt-1.5 font-mono text-2xl font-semibold">{s.v}</div>
          </div>
        ))}
      </div>

      <div className="rounded-xl border border-border bg-card p-5 shadow-sm">
        <h3 className="text-[14px] font-semibold">Exam coverage</h3>
        <p className="mt-1 text-[12px] text-muted-foreground">
          Ring shows clear progress. Hover a circle to see done / total questions.
        </p>
        <div className="mt-6 flex flex-wrap gap-8">
          {isLoading ? (
            <p className="text-[13px] text-muted-foreground">Loading…</p>
          ) : examCards.length === 0 ? (
            <p className="text-[13px] text-muted-foreground">No catalogue data yet. Complete a practice set to populate this.</p>
          ) : (
            examCards.map((ex) => (
              <UiTooltip key={ex.exam_id}>
                <TooltipTrigger asChild>
                  <button
                    type="button"
                    className="group flex flex-col items-center gap-2 rounded-xl border border-transparent p-3 transition-all hover:border-primary/30 hover:bg-primary/5"
                  >
                    <CircularProgress
                      value={Math.min(100, Math.round(ex.pct) || ((ex.cleared ?? 0) > 0 ? 1 : 0))}
                      size={100}
                      current={ex.cleared ?? Math.round((ex.pct / 100) * ex.total)}
                      total={ex.total}
                    />
                    <div className="text-center">
                      <div className="text-[13px] font-semibold group-hover:text-primary">{ex.exam_name}</div>
                      <div className="mt-0.5 font-mono text-[11px] text-muted-foreground">{ex.avg_accuracy_pct}% acc</div>
                    </div>
                  </button>
                </TooltipTrigger>
                <TooltipContent side="top" className="max-w-xs text-[12px]">
                  <div className="font-semibold">{ex.exam_name}</div>
                  <div className="mt-1 font-mono">
                    {ex.cleared ?? Math.round((ex.pct / 100) * ex.total)} / {ex.total} questions cleared
                  </div>
                  <div className="mt-0.5">
                    {ex.attempted} attempted · Average accuracy: {ex.avg_accuracy_pct}%
                  </div>
                </TooltipContent>
              </UiTooltip>
            ))
          )}
        </div>
      </div>

      <div className="grid gap-6 lg:grid-cols-2">
        <div className="rounded-xl border border-border bg-card p-5 shadow-sm">
          <h3 className="text-[14px] font-semibold">Accuracy trend</h3>
          <div className="mt-4 h-56">
            {(progress?.accuracy_trend?.length ?? 0) < 1 ? (
              <p className="flex h-full items-center justify-center text-[13px] text-muted-foreground">No attempts yet.</p>
            ) : (
              <ResponsiveContainer>
                <LineChart data={progress!.accuracy_trend} margin={{ top: 5, right: 8, left: -20, bottom: 0 }}>
                  <CartesianGrid stroke="hsl(var(--border))" strokeDasharray="3 3" vertical={false} />
                  <XAxis dataKey="ix" stroke="hsl(var(--muted-foreground))" fontSize={11} tickLine={false} axisLine={false} />
                  <YAxis stroke="hsl(var(--muted-foreground))" fontSize={11} tickLine={false} axisLine={false} domain={[0, 100]} />
                  <Tooltip
                    contentStyle={{
                      background: "hsl(var(--card))",
                      border: "1px solid hsl(var(--border))",
                      borderRadius: 8,
                      fontSize: 12,
                    }}
                  />
                  <Line type="monotone" dataKey="acc" stroke="hsl(var(--primary))" strokeWidth={2} dot={{ r: 3 }} />
                </LineChart>
              </ResponsiveContainer>
            )}
          </div>
        </div>

        <div className="rounded-xl border border-border bg-card p-5 shadow-sm">
          <h3 className="text-[14px] font-semibold">Top subjects practiced</h3>
          <p className="mt-1 text-[12px] text-muted-foreground">Ranked by answers submitted.</p>
          <div className="mt-4 space-y-4">
            {(progress?.top_subjects?.length ?? 0) === 0 ? (
              <p className="text-[13px] text-muted-foreground">Practice a subject quiz to see rankings here.</p>
            ) : (
              progress!.top_subjects.map((s, i) => {
                const cleared = s.cleared ?? 0;
                const pct = s.pct != null ? Math.round(s.pct) : s.total ? Math.round((cleared / s.total) * 100) : 0;
                return (
                  <div key={s.subject_id}>
                    <div className="flex items-center justify-between gap-2 text-[12px]">
                      <div className="min-w-0">
                        <div className="truncate font-medium">
                          <span className="mr-1.5 font-mono text-muted-foreground">{i + 1}.</span>
                          {s.subject_name}
                        </div>
                        <div className="text-[11px] text-muted-foreground">
                          {s.exam_code.toUpperCase()} · {cleared}/{s.total} cleared · {s.attempted} unique ·{" "}
                          {s.answers ?? s.attempted} answers · {s.avg_accuracy_pct}% acc
                        </div>
                      </div>
                      <Link to={`/app/subjects/${s.subject_id}`} className="shrink-0 text-[11px] text-primary hover:underline">
                        Open
                      </Link>
                    </div>
                    <ProgressBar value={Math.max(pct, cleared > 0 ? 2 : 0)} className="mt-1.5" />
                  </div>
                );
              })
            )}
          </div>
        </div>
      </div>

      <div className="grid gap-6 lg:grid-cols-2">
        <div className="rounded-xl border border-border bg-card p-5 shadow-sm">
          <h3 className="text-[14px] font-semibold">Weak topics</h3>
          <p className="mt-1 text-[12px] text-muted-foreground">
            Attempted topics only · lowest accuracy first · top {Math.min(15, weakList.length || 15)}.
          </p>
          <div className="mt-4 space-y-2">
            {weakList.length === 0 ? (
              <p className="py-8 text-center text-[13px] text-muted-foreground">
                No attempted topics yet — run a subject drill to fill this list.
              </p>
            ) : (
              weakList.map((w, i) => {
                const className =
                  "flex w-full items-center gap-3 rounded-lg border border-border/80 px-3 py-2.5 text-left transition-colors hover:border-primary/40 hover:bg-primary/5";
                return (
                  <button key={w.topic_id} type="button" onClick={() => openWeakTopic(w)} className={className}>
                    <span className="font-mono text-[11px] text-muted-foreground">{String(i + 1).padStart(2, "0")}</span>
                    <div className="min-w-0 flex-1">
                      <div className="truncate text-[13px] font-medium">{w.topic_name ?? "Topic"}</div>
                      <div className="truncate text-[11px] text-muted-foreground">
                        {w.subject_name}
                        {w.exam_code ? ` · ${w.exam_code.toUpperCase()}` : ""}
                        {w.attempts ? ` · ${w.attempts} answered` : ""}
                      </div>
                    </div>
                    <div className="shrink-0 text-right">
                      <div
                        className={`font-mono text-[13px] font-semibold ${
                          w.accuracy_pct < 40 ? "text-destructive" : w.accuracy_pct < 70 ? "text-warning" : "text-foreground"
                        }`}
                      >
                        {Math.round(w.accuracy_pct)}%
                      </div>
                      <ProgressBar
                        value={w.accuracy_pct}
                        tone={w.accuracy_pct < 40 ? "destructive" : w.accuracy_pct < 70 ? "warning" : "primary"}
                        className="mt-1 w-14"
                      />
                    </div>
                  </button>
                );
              })
            )}
          </div>
        </div>

        <div className="rounded-xl border border-border bg-card shadow-sm">
          <div className="border-b border-border px-5 py-3">
            <h3 className="text-[14px] font-semibold">Recent sessions</h3>
          </div>
          <div className="divide-y divide-border">
            {(progress?.sessions?.length ?? 0) === 0 ? (
              <p className="px-5 py-6 text-[13px] text-muted-foreground">No sessions yet.</p>
            ) : (
              progress!.sessions.map((s) => (
                <Link
                  key={s.attempt_id}
                  to={`/app/results/${s.attempt_id}`}
                  className="flex items-center justify-between gap-3 px-5 py-3 transition-colors hover:bg-secondary/40"
                >
                  <div className="min-w-0">
                    <div className="truncate text-[13px] font-medium">{s.label}</div>
                    <div className="font-mono text-[11px] text-muted-foreground">
                      {s.submitted_at.slice(0, 16).replace("T", " ")} · {s.questions}Q
                    </div>
                  </div>
                  <div className="shrink-0 text-right">
                    <div className="font-mono text-[13px] font-semibold">{s.accuracy_pct}%</div>
                    <div className="text-[11px] text-primary">Review</div>
                  </div>
                </Link>
              ))
            )}
          </div>
        </div>
      </div>

      <AlertDialog open={Boolean(switchTarget)} onOpenChange={(open) => !open && setSwitchTarget(null)}>
        <AlertDialogContent>
          <AlertDialogHeader>
            <AlertDialogTitle>Switch selected exam?</AlertDialogTitle>
            <AlertDialogDescription>
              This topic belongs to{" "}
              <span className="font-mono font-medium text-foreground">
                {(switchTarget?.exam_code || "").toUpperCase() || "another exam"}
              </span>
              , but your current catalogue is{" "}
              <span className="font-mono font-medium text-foreground">{examCode.toUpperCase()}</span>. Switch exams to open
              it?
            </AlertDialogDescription>
          </AlertDialogHeader>
          <AlertDialogFooter>
            <AlertDialogCancel>Keep current exam</AlertDialogCancel>
            <AlertDialogAction onClick={confirmExamSwitch}>Switch &amp; open</AlertDialogAction>
          </AlertDialogFooter>
        </AlertDialogContent>
      </AlertDialog>
    </div>
  );
}
