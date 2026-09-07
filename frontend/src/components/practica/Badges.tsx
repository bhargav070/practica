import { cn } from "@/lib/utils";

export const StatusBadge = ({ status }: { status: "available" | "coming-soon" }) => {
  if (status === "available") {
    return (
      <span className="inline-flex items-center gap-1.5 rounded-full border border-success/30 bg-success/10 px-2 py-0.5 text-[11px] font-medium text-success">
        <span className="dot bg-success animate-pulse-soft" /> Available
      </span>
    );
  }
  return (
    <span className="inline-flex items-center gap-1.5 rounded-full border border-border bg-muted/60 px-2 py-0.5 text-[11px] font-medium text-muted-foreground">
      Coming soon
    </span>
  );
};

export const DifficultyBadge = ({ d }: { d: "easy" | "medium" | "hard" }) => {
  const map = {
    easy: "text-success border-success/30 bg-success/10",
    medium: "text-warning border-warning/30 bg-warning/10",
    hard: "text-destructive border-destructive/30 bg-destructive/10",
  };
  return (
    <span className={cn("inline-flex rounded px-1.5 py-0.5 text-[10px] font-semibold uppercase tracking-wide border", map[d])}>
      {d}
    </span>
  );
};

export const ProgressStatus = ({ status }: { status: "not-started" | "in-progress" | "mastered" }) => {
  const map = {
    "not-started": { label: "Not started", cls: "text-muted-foreground bg-muted/50" },
    "in-progress": { label: "In progress", cls: "text-info bg-info/10" },
    "mastered": { label: "Mastered", cls: "text-primary bg-primary/15" },
  } as const;
  const { label, cls } = map[status];
  return <span className={cn("inline-flex rounded px-1.5 py-0.5 text-[10px] font-medium", cls)}>{label}</span>;
};
