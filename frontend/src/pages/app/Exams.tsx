import { useMemo } from "react";
import { StatusBadge } from "@/components/practica/Badges";
import { ArrowRight, Lock } from "lucide-react";
import { useNavigate } from "react-router-dom";
import { toast } from "sonner";
import type { ExamDto } from "@/types/api";
import { saveExamCode, useSelectedExam } from "@/hooks/useSelectedExam";
import { COMING_SOON_EXAMS, examLabel, useExams } from "@/hooks/useExams";
import { cn } from "@/lib/utils";
import { useUiSounds } from "@/hooks/useUiSounds";

export default function Exams() {
  const { examCode } = useSelectedExam();
  const nav = useNavigate();
  const sounds = useUiSounds();
  const { data: exams = [], isLoading } = useExams();

  const live = exams.filter((e) => e.is_live);
  const preview = [
    ...exams.filter((e) => !e.is_live),
    ...COMING_SOON_EXAMS.filter((soon) => !exams.some((e) => e.code === soon.code)),
  ];

  const grouped = useMemo(() => {
    const map = new Map<string, ExamDto[]>();
    for (const exam of live) {
      const cat = exam.category || "Other";
      const list = map.get(cat) ?? [];
      list.push(exam);
      map.set(cat, list);
    }
    return [...map.entries()];
  }, [live]);

  function selectExam(exam: ExamDto) {
    sounds.click();
    saveExamCode(exam.code);
    if (exam.is_locked) {
      toast.message("Catalogue locked", {
        description: "Buy this course (₹500) or Premium (₹1500) for full access.",
      });
      nav("/pricing");
      return;
    }
    nav("/app/subjects");
  }

  return (
    <div className="space-y-8">
      <div>
        <h1 className="text-2xl font-semibold tracking-tight">Exams</h1>
        <p className="mt-1 text-[13px] text-muted-foreground">
          Active catalogue: <span className="font-mono text-foreground">{examCode}</span>
          {isLoading ? " — loading…" : ` — ${live.length} live courses.`} Locked courses stay visible so you can upgrade anytime.
        </p>
      </div>

      {grouped.map(([category, rows]) => (
        <section key={category}>
          <div className="mb-3 flex items-center gap-2 text-[12px] uppercase tracking-wider text-muted-foreground">
            <span className="dot bg-success" /> {category}
          </div>
          <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4">
            {rows.map((e) => {
              const locked = Boolean(e.is_locked);
              return (
                <button
                  key={e.id}
                  type="button"
                  onClick={() => selectExam(e)}
                  className={cn(
                    "group rounded-lg border border-border bg-card p-4 text-left transition-all hover:border-primary/40 hover:bg-card cursor-pointer",
                    examCode === e.code && !locked && "border-primary/50 ring-1 ring-primary/30",
                    locked && "opacity-90",
                  )}
                >
                  <div className="flex items-start justify-between">
                    <div className="grid h-10 w-10 place-items-center rounded-md bg-secondary font-mono text-[11px] font-bold">
                      {examLabel(e).slice(0, 4)}
                    </div>
                    {locked ? (
                      <span className="inline-flex items-center gap-1 rounded-md bg-secondary px-2 py-0.5 text-[10px] font-semibold uppercase tracking-wide text-muted-foreground">
                        <Lock className="h-3 w-3" /> Locked
                      </span>
                    ) : (
                      <StatusBadge status="available" />
                    )}
                  </div>
                  <div className="mt-3 text-[14px] font-semibold">{e.name}</div>
                  <div className="mt-0.5 text-[11px] text-muted-foreground">
                    {(e.description || "").slice(0, 120)}
                    {(e.description || "").length > 120 ? "…" : ""}
                  </div>
                  <div className="mt-2 font-mono text-[11px] text-muted-foreground">
                    {(e.question_count ?? 0).toLocaleString()} Q
                    {e.topic_count ? ` · ${e.topic_count} chapters` : ""}
                  </div>
                  {e.access_level === "free" ? (
                    <p className="mt-2 text-[11px] text-muted-foreground">Free peek · 2 subjects · 3 chapters · 1 mock</p>
                  ) : null}
                  <div
                    className={cn(
                      "mt-4 inline-flex w-full items-center justify-center gap-1.5 rounded-md px-3 py-1.5 text-[12px] font-semibold",
                      locked
                        ? "border border-border bg-secondary text-foreground"
                        : "bg-primary text-primary-foreground group-hover:bg-primary/90",
                    )}
                  >
                    {locked ? (
                      <>
                        Unlock course <Lock className="h-3 w-3" />
                      </>
                    ) : (
                      <>
                        {examCode === e.code ? "Selected — open subjects" : "Use catalogue"} <ArrowRight className="h-3 w-3" />
                      </>
                    )}
                  </div>
                </button>
              );
            })}
          </div>
        </section>
      ))}

      {preview.length > 0 ? (
        <section>
          <div className="mb-3 flex items-center gap-2 text-[12px] uppercase tracking-wider text-muted-foreground">
            <span className="dot bg-muted-foreground" /> Coming soon
          </div>
          <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4">
            {preview.map((e) => (
              <div key={e.id} className="rounded-lg border border-dashed border-border bg-card/40 p-4 opacity-80">
                <div className="flex items-start justify-between">
                  <div className="grid h-10 w-10 place-items-center rounded-md bg-muted/40 font-mono text-[11px] font-bold text-muted-foreground">
                    {examLabel(e).slice(0, 4)}
                  </div>
                  <StatusBadge status="coming-soon" />
                </div>
                <div className="mt-3 text-[14px] font-semibold">{e.name}</div>
                <div className="mt-0.5 text-[11px] text-muted-foreground">{e.description}</div>
                <button type="button" disabled className="mt-4 w-full rounded-md border border-border px-3 py-1.5 text-[12px] text-muted-foreground">
                  Coming soon
                </button>
              </div>
            ))}
          </div>
        </section>
      ) : null}
    </div>
  );
}
