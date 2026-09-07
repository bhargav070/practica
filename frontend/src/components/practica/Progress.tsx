import { useState } from "react";
import { cn } from "@/lib/utils";

export function ProgressBar({
  value,
  className,
  tone = "primary",
}: {
  value: number;
  className?: string;
  tone?: "primary" | "success" | "warning" | "destructive" | "info";
}) {
  const toneCls = {
    primary: "bg-primary",
    success: "bg-success",
    warning: "bg-warning",
    destructive: "bg-destructive",
    info: "bg-info",
  }[tone];
  return (
    <div className={cn("h-1.5 w-full overflow-hidden rounded-full bg-secondary", className)}>
      <div
        className={cn("h-full rounded-full transition-all", toneCls)}
        style={{ width: `${Math.min(100, Math.max(0, value))}%` }}
      />
    </div>
  );
}

type CircularProgressProps = {
  /** 0–100 ring fill */
  value: number;
  size?: number;
  stroke?: number;
  label?: string;
  /** Shown inside on hover instead of % */
  current?: number;
  total?: number;
  className?: string;
};

/** Ring / pie-style progress. Shows % by default; hover reveals current/total when provided. */
export function CircularProgress({
  value,
  size = 80,
  stroke = 6,
  label,
  current,
  total,
  className,
}: CircularProgressProps) {
  const [hovered, setHovered] = useState(false);
  const pct = Math.min(100, Math.max(0, value));
  const r = (size - stroke) / 2;
  const c = 2 * Math.PI * r;
  const offset = c - (pct / 100) * c;
  const showFraction = hovered && current != null && total != null;

  return (
    <div
      className={cn("relative inline-flex flex-col items-center", className)}
      style={{ width: size }}
      onMouseEnter={() => setHovered(true)}
      onMouseLeave={() => setHovered(false)}
    >
      <div className="relative inline-flex items-center justify-center" style={{ width: size, height: size }}>
        <svg width={size} height={size} className="-rotate-90" aria-hidden>
          <circle
            cx={size / 2}
            cy={size / 2}
            r={r}
            stroke="hsl(var(--secondary))"
            strokeWidth={stroke}
            fill="none"
          />
          <circle
            cx={size / 2}
            cy={size / 2}
            r={r}
            stroke="hsl(var(--primary))"
            strokeWidth={stroke}
            fill="none"
            strokeDasharray={c}
            strokeDashoffset={offset}
            strokeLinecap="round"
            className="transition-all duration-500"
          />
        </svg>
        <div className="absolute inset-0 flex flex-col items-center justify-center px-1 text-center">
          {showFraction ? (
            <span className="font-mono text-[13px] font-semibold leading-tight text-foreground">
              {current}
              <span className="text-muted-foreground">/{total}</span>
            </span>
          ) : (
            <>
              <span className="font-mono text-base font-semibold">{Math.round(pct)}%</span>
              {label && !(current != null && total != null) ? (
                <span className="text-[10px] text-muted-foreground">{label}</span>
              ) : null}
            </>
          )}
        </div>
      </div>
      {label && current != null && total != null ? (
        <span className="mt-1 text-[10px] text-muted-foreground">{label}</span>
      ) : null}
    </div>
  );
}
