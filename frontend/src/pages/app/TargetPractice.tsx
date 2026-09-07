import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { useNavigate } from "react-router-dom";
import { useMemo, useState } from "react";
import { toast } from "sonner";
import {
  Clock,
  Flame,
  Gauge,
  Lock,
  Play,
  RotateCcw,
  Sparkles,
  Target,
  Trophy,
  Zap,
  Plus,
  AlertTriangle,
} from "lucide-react";
import { api } from "@/lib/api";
import type { ExamDto } from "@/types/api";
import { useSelectedExam } from "@/hooks/useSelectedExam";
import { cn } from "@/lib/utils";
import { useUiSounds } from "@/hooks/useUiSounds";
import { ProgressBar, CircularProgress } from "@/components/practica/Progress";
import { Dialog, DialogContent, DialogFooter, DialogHeader, DialogTitle } from "@/components/ui/dialog";

type TargetSet = {
  set_index: number;
  label: string;
  num_questions: number;
  difficulty_mix: { easy?: number; medium?: number; hard?: number };
  status: string;
  test_id?: string | null;
  accuracy_pct?: number | null;
  attempts?: number;
};

type TargetPlan = {
  plan_id: string;
  exam_code: string;
  plan_name: string;
  days_left: number;
  pace: string;
  total_sets: number;
  current_set_index: number;
  sets: TargetSet[];
  progress_pct: number;
  sets_completed: number;
  sets_attempted: number;
  avg_accuracy_pct?: number | null;
  unlock_threshold_pct: number;
  status: string;
};

type PlanAnalytics = {
  plan_id: string;
  plan_name: string;
  progress_pct: number;
  sets_completed: number;
  sets_attempted: number;
  total_sets: number;
  avg_accuracy_pct?: number | null;
  clear_streak: number;
  unlock_threshold_pct: number;
  next_set_index?: number | null;
  weak_topics: Array<{
    topic_id: string;
    topic_name: string;
    subject_id?: string | null;
    subject_name?: string | null;
    accuracy_pct: number;
    attempts: number;
    wrong_count: number;
  }>;
};

const paces = [
  { id: "slow" as const, label: "Slow", hint: "Fewer questions / set · longer easy ramp" },
  { id: "moderate" as const, label: "Moderate", hint: "Balanced daily coverage" },
  { id: "fast" as const, label: "Fast", hint: "More sets · harder questions sooner" },
];

const tips = [
  "Clear a set at 90%+ to unlock the next — consistency beats cramming.",
  "Wrong answers here feed your weak-topic list. Drill those chapters next.",
  "Retry an attempted set anytime — your best score stays until you clear it.",
  "Pick a pace you can sustain for the days you have left.",
];

function statusMeta(status: string, threshold: number) {
  switch (status) {
    case "completed":
      return { label: "Cleared", tone: "success" as const };
    case "attempted":
      return { label: `Retry · need >${threshold}%`, tone: "warning" as const };
    case "in_progress":
      return { label: "In progress", tone: "info" as const };
    case "ready":
      return { label: "Ready", tone: "primary" as const };
    default:
      return { label: "Locked", tone: "muted" as const };
  }
}

export default function TargetPractice() {
  const { examCode } = useSelectedExam();
  const [daysLeft, setDaysLeft] = useState(30);
  const [pace, setPace] = useState<"slow" | "moderate" | "fast">("moderate");
  const [selectedExam, setSelectedExam] = useState(examCode);
  const [planDialogOpen, setPlanDialogOpen] = useState(false);
  const [confirmEnd, setConfirmEnd] = useState(false);
  const nav = useNavigate();
  const qc = useQueryClient();
  const sounds = useUiSounds();

  const tip = useMemo(() => tips[Math.floor(Date.now() / 86400000) % tips.length], []);

  const { data: exams = [] } = useQuery({
    queryKey: ["exams"],
    queryFn: async () => {
      const { data } = await api.get<ExamDto[]>("/exams");
      return data.filter((e) => e.is_live);
    },
  });

  const { data: plan, isLoading } = useQuery({
    queryKey: ["target-practice", "active", selectedExam],
    queryFn: async () => {
      const { data } = await api.get<TargetPlan | null>("/target-practice/plans/active", {
        params: { exam_code: selectedExam },
      });
      return data;
    },
    refetchOnMount: "always",
    staleTime: 0,
  });

  const { data: analytics } = useQuery({
    queryKey: ["target-practice", "analytics", plan?.plan_id],
    queryFn: async () => {
      const { data } = await api.get<PlanAnalytics>(`/target-practice/plans/${plan!.plan_id}/analytics`);
      return data;
    },
    enabled: Boolean(plan?.plan_id),
    refetchOnMount: "always",
    staleTime: 0,
  });

  const createPlan = useMutation({
    mutationFn: async () => {
      const { data } = await api.post<TargetPlan>("/target-practice/plans", {
        exam_code: selectedExam,
        days_left: daysLeft,
        pace,
      });
      return data;
    },
    onSuccess: (data) => {
      void qc.invalidateQueries({ queryKey: ["target-practice"] });
      setPlanDialogOpen(false);
      setConfirmEnd(false);
      toast.success(`${data.plan_name} is live — start Set 1`);
    },
    onError: (e: unknown) => {
      const detail = (e as { response?: { data?: { detail?: string } } }).response?.data?.detail;
      toast.error(typeof detail === "string" ? detail : "Could not create plan");
    },
  });

  const endCurrentPlan = useMutation({
    mutationFn: async () => {
      if (!plan) throw new Error("no plan");
      const { data } = await api.post<TargetPlan>(`/target-practice/plans/${plan.plan_id}/end`);
      return data;
    },
    onSuccess: () => {
      void qc.invalidateQueries({ queryKey: ["target-practice"] });
      setConfirmEnd(false);
      toast.message("Plan ended. Build a fresh one whenever you're ready.");
    },
    onError: (e: unknown) => {
      const detail = (e as { response?: { data?: { detail?: string } } }).response?.data?.detail;
      toast.error(typeof detail === "string" ? detail : "Could not end plan");
    },
  });

  const startSet = useMutation({
    mutationFn: async (setIndex: number) => {
      if (!plan) throw new Error("no plan");
      const { data } = await api.post<{ test_id: string }>(
        `/target-practice/plans/${plan.plan_id}/sets/${setIndex}/start`,
      );
      return data;
    },
    onSuccess: (data) => {
      sounds.click();
      void qc.invalidateQueries({ queryKey: ["target-practice"] });
      nav(`/app/practice/${data.test_id}`);
    },
    onError: (e: unknown) => {
      const status = (e as { response?: { status?: number; data?: { detail?: string } } }).response?.status;
      const detail = (e as { response?: { data?: { detail?: string } } }).response?.data?.detail;
      if (status === 402) {
        toast.error(typeof detail === "string" ? detail : "Buy a plan to exercise mission sets.");
        nav("/pricing");
        return;
      }
      toast.error(typeof detail === "string" ? detail : "Could not start set");
    },
  });

  const threshold = plan?.unlock_threshold_pct ?? 90;
  const progressPct = analytics?.progress_pct ?? plan?.progress_pct ?? 0;
  const weakTopics = analytics?.weak_topics ?? [];
  const clearStreak = analytics?.clear_streak ?? 0;

  return (
    <div className="space-y-6">
      <div className="flex flex-wrap items-start justify-between gap-4">
        <div>
          <div className="inline-flex items-center gap-1.5 rounded-md border border-primary/30 bg-primary/10 px-2 py-1 text-[11px] font-semibold text-primary">
            <Sparkles className="h-3 w-3" /> Mission mode
          </div>
          <h1 className="mt-2 text-2xl font-semibold tracking-tight">Mission HQ</h1>
          <p className="mt-1 max-w-xl text-[13px] text-muted-foreground">
            Climb the set ladder like a campaign. Clear each set above {threshold}% to unlock the next — your mission saves itself so you can hop back anytime.
          </p>
        </div>
        <div className="flex flex-wrap gap-2">
          {plan ? (
            <>
              <button
                type="button"
                onClick={() => setConfirmEnd(true)}
                className="rounded-md border border-border px-3 py-2 text-[12px] font-medium hover:bg-secondary"
              >
                End plan
              </button>
              <button
                type="button"
                onClick={() => {
                  setConfirmEnd(false);
                  setPlanDialogOpen(true);
                }}
                className="inline-flex items-center gap-1.5 rounded-md border border-primary/40 bg-primary/10 px-3 py-2 text-[12px] font-semibold text-primary hover:bg-primary/15"
              >
                <Plus className="h-3.5 w-3.5" /> New plan
              </button>
            </>
          ) : (
            <button
              type="button"
              onClick={() => setPlanDialogOpen(true)}
              className="inline-flex items-center gap-1.5 rounded-md bg-primary px-3 py-2 text-[13px] font-semibold text-primary-foreground hover:bg-primary/90"
            >
              <Plus className="h-3.5 w-3.5" /> Build a plan
            </button>
          )}
        </div>
      </div>

      {isLoading ? (
        <p className="text-[13px] text-muted-foreground">Loading your mission…</p>
      ) : null}

      {!isLoading && !plan ? (
        <div className="relative overflow-hidden rounded-xl border border-dashed border-primary/35 bg-card p-10 text-center">
          <div className="pointer-events-none absolute inset-0 bg-grid opacity-30" />
          <div className="relative mx-auto max-w-md space-y-4">
            <div className="mx-auto grid h-14 w-14 place-items-center rounded-2xl bg-primary/15 text-primary">
              <Target className="h-7 w-7" />
            </div>
            <h2 className="text-lg font-semibold">No active mission yet</h2>
            <p className="text-[13px] text-muted-foreground">
              Tell us how many days you have and how hard you want to push. We'll name your campaign and queue sequenced
              full-syllabus sets.
            </p>
            <button
              type="button"
              onClick={() => setPlanDialogOpen(true)}
              className="inline-flex items-center gap-1.5 rounded-md bg-primary px-4 py-2.5 text-[13px] font-semibold text-primary-foreground hover:bg-primary/90"
            >
              <Sparkles className="h-3.5 w-3.5" /> Launch your first plan
            </button>
            <p className="text-[12px] text-muted-foreground italic">“{tip}”</p>
          </div>
        </div>
      ) : null}

      {plan ? (
        <div className="grid gap-6 lg:grid-cols-5">
          {/* LEFT — plan identity + analytics */}
          <div className="space-y-4 lg:col-span-2">
            <div className="relative overflow-hidden rounded-xl border border-border bg-card p-5">
              <div className="pointer-events-none absolute -right-8 -top-8 h-32 w-32 rounded-full bg-primary/10 blur-2xl" />
              <div className="relative flex items-start justify-between gap-3">
                <div className="min-w-0">
                  <div className="font-mono text-[10px] uppercase tracking-wider text-primary">Active campaign</div>
                  <h2 className="mt-1 text-balance text-xl font-semibold leading-snug tracking-tight">{plan.plan_name}</h2>
                  <p className="mt-1.5 text-[12px] text-muted-foreground">
                    {plan.exam_code.toUpperCase()} · {plan.pace} pace · {plan.days_left} days left
                  </p>
                </div>
                <CircularProgress
                  value={Math.round(progressPct)}
                  size={72}
                  current={plan.sets_completed}
                  total={plan.total_sets}
                  label="sets"
                />
              </div>

              <div className="relative mt-5">
                <div className="mb-1.5 flex items-center justify-between text-[11px] text-muted-foreground">
                  <span>Plan progress</span>
                  <span className="font-mono">
                    {plan.sets_completed}/{plan.total_sets} sets
                  </span>
                </div>
                <ProgressBar value={progressPct} className="h-2.5" />
              </div>

              <div className="relative mt-4 grid grid-cols-3 gap-2">
                <div className="rounded-lg border border-border/80 bg-secondary/40 p-2.5 text-center">
                  <div className="flex items-center justify-center gap-1 text-[10px] uppercase tracking-wide text-muted-foreground">
                    <Flame className="h-3 w-3 text-warning" /> Streak
                  </div>
                  <div className="mt-1 font-mono text-lg font-semibold">{clearStreak}</div>
                </div>
                <div className="rounded-lg border border-border/80 bg-secondary/40 p-2.5 text-center">
                  <div className="flex items-center justify-center gap-1 text-[10px] uppercase tracking-wide text-muted-foreground">
                    <Trophy className="h-3 w-3 text-primary" /> Avg
                  </div>
                  <div className="mt-1 font-mono text-lg font-semibold">
                    {plan.avg_accuracy_pct != null ? `${Math.round(plan.avg_accuracy_pct)}%` : "—"}
                  </div>
                </div>
                <div className="rounded-lg border border-border/80 bg-secondary/40 p-2.5 text-center">
                  <div className="flex items-center justify-center gap-1 text-[10px] uppercase tracking-wide text-muted-foreground">
                    <Zap className="h-3 w-3 text-info" /> Tried
                  </div>
                  <div className="mt-1 font-mono text-lg font-semibold">{plan.sets_attempted}</div>
                </div>
              </div>
            </div>

            <div className="rounded-xl border border-border bg-card p-5">
              <div className="flex items-center gap-2">
                <AlertTriangle className="h-4 w-4 text-warning" />
                <h3 className="text-[14px] font-semibold">Combo breakers</h3>
              </div>
              <p className="mt-1 text-[12px] text-muted-foreground">
                Topics this campaign keeps tripping you on — patch them before the next set.
              </p>
              {weakTopics.length === 0 ? (
                <div className="mt-4 rounded-lg border border-dashed border-border px-3 py-6 text-center text-[12px] text-muted-foreground">
                  Clear a few questions and your soft spots will show up here.
                </div>
              ) : (
                <ul className="mt-3 space-y-2">
                  {weakTopics.map((w, i) => (
                    <li
                      key={w.topic_id}
                      className="flex items-center gap-3 rounded-lg border border-border/80 px-3 py-2.5 transition-colors hover:border-warning/40 hover:bg-warning/5"
                      style={{ animationDelay: `${i * 40}ms` }}
                    >
                      <span className="font-mono text-[11px] text-muted-foreground">{String(i + 1).padStart(2, "0")}</span>
                      <div className="min-w-0 flex-1">
                        <div className="truncate text-[13px] font-medium">{w.topic_name}</div>
                        <div className="truncate text-[11px] text-muted-foreground">
                          {w.subject_name} · {w.wrong_count} wrong / {w.attempts}Q
                        </div>
                      </div>
                      <div className="text-right">
                        <div
                          className={cn(
                            "font-mono text-[13px] font-semibold",
                            w.accuracy_pct < 40 ? "text-destructive" : "text-warning",
                          )}
                        >
                          {w.accuracy_pct}%
                        </div>
                        <ProgressBar
                          value={w.accuracy_pct}
                          tone={w.accuracy_pct < 40 ? "destructive" : "warning"}
                          className="mt-1 w-14"
                        />
                      </div>
                    </li>
                  ))}
                </ul>
              )}
            </div>

            <div className="rounded-xl border border-primary/25 bg-primary/5 p-4">
              <div className="flex gap-2 text-[12px] text-foreground">
                <Sparkles className="mt-0.5 h-3.5 w-3.5 shrink-0 text-primary" />
                <p className="leading-relaxed italic text-muted-foreground">“{tip}”</p>
              </div>
            </div>
          </div>

          {/* RIGHT — sets table */}
          <div className="rounded-xl border border-border bg-card p-5 lg:col-span-3">
            <div className="flex flex-wrap items-center justify-between gap-2">
              <h3 className="text-[14px] font-semibold">Set ladder</h3>
              <span className="rounded border border-border px-2 py-0.5 font-mono text-[10px] text-muted-foreground">
                Unlock next at &gt;{threshold}%
              </span>
            </div>
            <div className="mt-3 max-h-[36rem] space-y-2 overflow-y-auto pr-1">
              {plan.sets.map((s) => {
                const mix = s.difficulty_mix || {};
                const canStart = s.status === "ready" || s.status === "in_progress" || s.status === "attempted";
                const meta = statusMeta(s.status, threshold);
                const score = s.accuracy_pct ?? null;
                return (
                  <div
                    key={s.set_index}
                    className={cn(
                      "rounded-lg border px-3 py-3 transition-colors",
                      s.status === "completed" && "border-success/30 bg-success/5",
                      canStart && s.status !== "completed" && "border-primary/40 bg-primary/5",
                      s.status === "pending" && "opacity-55",
                      s.status === "attempted" && "border-warning/40 bg-warning/5",
                    )}
                  >
                    <div className="flex flex-wrap items-center justify-between gap-3">
                      <div className="min-w-0">
                        <div className="flex items-center gap-2">
                          {s.status === "pending" ? (
                            <Lock className="h-3.5 w-3.5 text-muted-foreground" />
                          ) : s.status === "completed" ? (
                            <Trophy className="h-3.5 w-3.5 text-success" />
                          ) : null}
                          <div className="text-[13px] font-semibold">{s.label}</div>
                        </div>
                        <div className="mt-0.5 font-mono text-[11px] text-muted-foreground">
                          {s.num_questions}Q · E{mix.easy ?? 0}/M{mix.medium ?? 0}/H{mix.hard ?? 0}
                          {s.attempts ? ` · ${s.attempts} attempt${s.attempts === 1 ? "" : "s"}` : ""}
                        </div>
                      </div>
                      <div className="flex items-center gap-2">
                        <span
                          className={cn(
                            "rounded border px-2 py-0.5 text-[10px] uppercase tracking-wide",
                            meta.tone === "success" && "border-success/40 text-success",
                            meta.tone === "warning" && "border-warning/40 text-warning",
                            meta.tone === "info" && "border-info/40 text-info",
                            meta.tone === "primary" && "border-primary/40 text-primary",
                            meta.tone === "muted" && "border-border text-muted-foreground",
                          )}
                        >
                          {meta.label}
                        </span>
                        {canStart ? (
                          <button
                            type="button"
                            disabled={startSet.isPending}
                            onClick={() => startSet.mutate(s.set_index)}
                            className="inline-flex items-center gap-1.5 rounded-md bg-primary px-3 py-1.5 text-[12px] font-semibold text-primary-foreground hover:bg-primary/90 disabled:opacity-60"
                          >
                            {s.status === "attempted" ? (
                              <>
                                <RotateCcw className="h-3 w-3" /> Retry
                              </>
                            ) : (
                              <>
                                <Play className="h-3 w-3" /> Start
                              </>
                            )}
                          </button>
                        ) : null}
                      </div>
                    </div>
                    {score != null ? (
                      <div className="mt-2.5">
                        <div className="mb-1 flex justify-between text-[10px] text-muted-foreground">
                          <span>Best score</span>
                          <span className="font-mono">
                            {score}% / {threshold}%+
                          </span>
                        </div>
                        <ProgressBar
                          value={score}
                          tone={score > threshold ? "success" : score >= 70 ? "warning" : "destructive"}
                          className="h-1.5"
                        />
                      </div>
                    ) : null}
                  </div>
                );
              })}
            </div>
          </div>
        </div>
      ) : null}

      {/* Build / rebuild plan dialog */}
      <Dialog open={planDialogOpen} onOpenChange={setPlanDialogOpen}>
        <DialogContent className="max-w-md">
          <DialogHeader>
            <DialogTitle>{plan ? "Start a new plan" : "Build a plan"}</DialogTitle>
          </DialogHeader>
          {plan ? (
            <p className="text-[12px] text-muted-foreground">
              Creating a new plan will archive <span className="font-medium text-foreground">{plan.plan_name}</span> and
              reset your set ladder for this exam.
            </p>
          ) : null}
          <div className="space-y-4">
            <div>
              <label className="text-[12px] font-medium text-muted-foreground">Exam</label>
              <select
                value={selectedExam}
                onChange={(e) => setSelectedExam(e.target.value)}
                className="mt-1 w-full rounded-md border border-input bg-background px-3 py-2 text-[13px]"
              >
                {exams.map((e) => (
                  <option key={e.id} value={e.code}>
                    {e.name}
                  </option>
                ))}
              </select>
            </div>
            <div>
              <label className="flex items-center gap-1.5 text-[12px] font-medium text-muted-foreground">
                <Clock className="h-3.5 w-3.5" /> Days left to prepare
              </label>
              <input
                type="number"
                min={1}
                max={365}
                value={daysLeft}
                onChange={(e) => setDaysLeft(Number(e.target.value) || 1)}
                className="mt-1 w-full rounded-md border border-input bg-background px-3 py-2 font-mono text-[13px]"
              />
            </div>
            <div>
              <label className="flex items-center gap-1.5 text-[12px] font-medium text-muted-foreground">
                <Gauge className="h-3.5 w-3.5" /> Pace
              </label>
              <div className="mt-2 grid gap-2">
                {paces.map((p) => (
                  <button
                    key={p.id}
                    type="button"
                    onClick={() => setPace(p.id)}
                    className={cn(
                      "rounded-md border px-3 py-2.5 text-left transition-colors",
                      pace === p.id ? "border-primary bg-primary/10" : "border-border hover:border-primary/40",
                    )}
                  >
                    <div className="text-[13px] font-semibold">{p.label}</div>
                    <div className="text-[11px] text-muted-foreground">{p.hint}</div>
                  </button>
                ))}
              </div>
            </div>
          </div>
          <DialogFooter>
            <button
              type="button"
              onClick={() => setPlanDialogOpen(false)}
              className="rounded-md border border-border px-3 py-2 text-[13px] hover:bg-secondary"
            >
              Cancel
            </button>
            <button
              type="button"
              disabled={createPlan.isPending}
              onClick={() => createPlan.mutate()}
              className="rounded-md bg-primary px-3 py-2 text-[13px] font-semibold text-primary-foreground hover:bg-primary/90 disabled:opacity-60"
            >
              {createPlan.isPending ? "Planning…" : plan ? "Replace & launch" : "Create plan"}
            </button>
          </DialogFooter>
        </DialogContent>
      </Dialog>

      <Dialog open={confirmEnd} onOpenChange={setConfirmEnd}>
        <DialogContent className="max-w-sm">
          <DialogHeader>
            <DialogTitle>End current plan?</DialogTitle>
          </DialogHeader>
          <p className="text-[13px] text-muted-foreground">
            {plan?.plan_name} will be closed. Progress stays in history, but you won't continue this ladder.
          </p>
          <DialogFooter>
            <button
              type="button"
              onClick={() => setConfirmEnd(false)}
              className="rounded-md border border-border px-3 py-2 text-[13px] hover:bg-secondary"
            >
              Keep going
            </button>
            <button
              type="button"
              disabled={endCurrentPlan.isPending}
              onClick={() => endCurrentPlan.mutate()}
              className="rounded-md bg-destructive px-3 py-2 text-[13px] font-semibold text-destructive-foreground hover:bg-destructive/90 disabled:opacity-60"
            >
              {endCurrentPlan.isPending ? "Ending…" : "End plan"}
            </button>
          </DialogFooter>
        </DialogContent>
      </Dialog>
    </div>
  );
}
