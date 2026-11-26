import { ChevronDown, Lock } from "lucide-react";
import { useNavigate } from "react-router-dom";
import { toast } from "sonner";
import {
  DropdownMenu,
  DropdownMenuContent,
  DropdownMenuItem,
  DropdownMenuLabel,
  DropdownMenuSeparator,
  DropdownMenuTrigger,
} from "@/components/ui/dropdown-menu";
import { saveExamCode, useSelectedExam } from "@/hooks/useSelectedExam";
import { examLabel, useLiveExams } from "@/hooks/useExams";
import { cn } from "@/lib/utils";

export default function ExamSwitcher() {
  const { examCode } = useSelectedExam();
  const { data: exams = [] } = useLiveExams();
  const nav = useNavigate();
  const current = exams.find((e) => e.code === examCode);
  const badge = current ? examLabel(current) : examCode.replace(/_/g, " ").toUpperCase();

  return (
    <DropdownMenu>
      <DropdownMenuTrigger
        className="hidden max-w-[9.5rem] items-center gap-1 rounded-md border border-border px-2 py-1 font-mono text-[11px] text-muted-foreground transition-colors hover:border-primary/40 hover:bg-primary/5 hover:text-foreground lg:inline-flex"
        title="Switch exam catalogue"
      >
        <span className="truncate">{badge}</span>
        <ChevronDown className="h-3 w-3 shrink-0 opacity-70" />
      </DropdownMenuTrigger>
      <DropdownMenuContent align="end" className="w-64">
        <DropdownMenuLabel className="text-[11px] font-medium uppercase tracking-wider text-muted-foreground">
          Catalogue
        </DropdownMenuLabel>
        <DropdownMenuSeparator />
        {exams.map((exam) => {
          const locked = Boolean(exam.is_locked);
          const active = exam.code === examCode;
          return (
            <DropdownMenuItem
              key={exam.id}
              className={cn("flex items-start justify-between gap-2", active && "bg-secondary")}
              onSelect={() => {
                saveExamCode(exam.code);
                if (locked) {
                  toast.message("Catalogue locked", {
                    description: "Buy this course or Premium to open full practice.",
                  });
                  nav("/pricing");
                  return;
                }
                nav("/app/subjects");
              }}
            >
              <span>
                <span className="block text-[13px] font-medium">{exam.name}</span>
                <span className="block text-[11px] text-muted-foreground">
                  {exam.category || examLabel(exam)}
                  {exam.question_count ? ` · ${exam.question_count.toLocaleString()} Q` : ""}
                </span>
              </span>
              {locked ? <Lock className="mt-0.5 h-3.5 w-3.5 shrink-0 text-muted-foreground" /> : null}
            </DropdownMenuItem>
          );
        })}
        <DropdownMenuSeparator />
        <DropdownMenuItem onSelect={() => nav("/app/exams")}>All exams…</DropdownMenuItem>
      </DropdownMenuContent>
    </DropdownMenu>
  );
}
