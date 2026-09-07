import { Clock, Play, Swords } from "lucide-react";
import { useNavigate } from "react-router-dom";
import { useQuery } from "@tanstack/react-query";
import { useState } from "react";
import { toast } from "sonner";
import { api } from "@/lib/api";
import type { MockTestItem } from "@/types/api";
import { formatCountdown, formatDurationLabel } from "@/lib/exam-timing";
import { useSelectedExam } from "@/hooks/useSelectedExam";
import { cn } from "@/lib/utils";
import { useUiSounds } from "@/hooks/useUiSounds";

export default function MockTests() {
  const nav = useNavigate();
  const { examCode } = useSelectedExam();
  const [startingId, setStartingId] = useState<string | null>(null);
  const sounds = useUiSounds();

  const { data: mocks = [], isLoading } = useQuery({
    queryKey: ["mocks", examCode],
    queryFn: async () => {
      const { data } = await api.get<MockTestItem[]>("/tests/mocks", { params: { exam_code: examCode } });
      return data;
    },
  });

  async function startMock(mock: MockTestItem) {
    sounds.click();
    setStartingId(mock.id);
    try {
      const { data } = await api.post<{ test_id: string }>("/tests/create-mock", {
        exam_code: mock.exam_code,
        mock_id: mock.id,
      });
      nav(`/app/practice/${data.test_id}`);
    } catch (e: unknown) {
      const status = (e as { response?: { status?: number; data?: { detail?: string } } }).response?.status;
      const detail = (e as { response?: { data?: { detail?: string } } }).response?.data?.detail;
      if (status === 402) {
        toast.error(typeof detail === "string" ? detail : "Buy a plan for unlimited mocks on this course.");
        nav("/pricing");
      } else {
        toast.error("Could not start mock test (check entitlement or question bank).");
      }
    } finally {
      setStartingId(null);
    }
  }

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-semibold tracking-tight">Mock Arena</h1>
        <p className="mt-1 text-[13px] text-muted-foreground">
          Full-length boss fights with the real exam pattern — {examCode.toUpperCase()} mixes subjects, locks the Q
          count, and starts the countdown.
        </p>
      </div>

      {isLoading ? <p className="text-[13px] text-muted-foreground">Loading arena…</p> : null}

      {!isLoading && mocks.length === 0 ? (
        <p className="rounded-xl border border-dashed border-border bg-card p-8 text-center text-[13px] text-muted-foreground">
          No mock tests are configured for this exam yet.
        </p>
      ) : null}

      <div className="grid gap-3 md:grid-cols-2">
        {mocks.map((m, i) => {
          const busy = startingId === m.id;
          return (
            <button
              key={m.id}
              type="button"
              disabled={busy}
              onClick={() => void startMock(m)}
              className={cn(
                "group relative overflow-hidden rounded-xl border border-border bg-card p-5 text-left transition-all",
                "hover:border-primary/45 hover:bg-primary/[0.04] hover:shadow-md",
                "focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-primary/40",
                "disabled:opacity-70",
              )}
            >
              <div className="pointer-events-none absolute -right-8 top-0 h-28 w-28 rounded-full bg-primary/5 transition-transform group-hover:scale-125" />
              <div className="relative flex items-start justify-between gap-3">
                <div className="min-w-0">
                  <div className="inline-flex items-center gap-1.5 text-[11px] font-semibold uppercase tracking-wider text-primary">
                    <Swords className="h-3.5 w-3.5" /> Boss {String(i + 1).padStart(2, "0")}
                  </div>
                  <h3 className="mt-1.5 text-[16px] font-semibold tracking-tight">{m.name}</h3>
                  <p className="mt-1 text-[12px] leading-relaxed text-muted-foreground">{m.description}</p>
                </div>
                <span className="inline-flex shrink-0 items-center gap-1 rounded-md bg-primary px-2.5 py-1.5 text-[12px] font-semibold text-primary-foreground">
                  <Play className="h-3 w-3" /> {busy ? "…" : "Fight"}
                </span>
              </div>
              <div className="relative mt-4 flex flex-wrap gap-2 text-[11px]">
                <span className="rounded-md border border-border bg-secondary/50 px-2 py-1 font-mono text-muted-foreground">
                  {m.num_questions}Q
                </span>
                <span className="inline-flex items-center gap-1 rounded-md border border-border bg-secondary/50 px-2 py-1 font-mono text-muted-foreground">
                  <Clock className="h-3 w-3" /> {formatDurationLabel(m.time_limit_sec)}
                </span>
                <span className="rounded-md border border-border bg-secondary/50 px-2 py-1 text-muted-foreground">
                  Mixed syllabus
                </span>
              </div>
            </button>
          );
        })}
      </div>

      <p className="text-[12px] text-muted-foreground">
        Timer counts down from {mocks[0] ? formatCountdown(mocks[0].time_limit_sec) : "02:00:00"} to zero — just like
        the real paper.
      </p>
    </div>
  );
}
