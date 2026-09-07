import { useMemo, useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { useQuery } from "@tanstack/react-query";
import {
  ArrowLeft,
  BookMarked,
  BookOpen,
  ChevronRight,
  Clock,
  Layers,
  Lock,
  Search,
} from "lucide-react";
import { toast } from "sonner";
import { api } from "@/lib/api";
import { useSelectedExam } from "@/hooks/useSelectedExam";
import { cn } from "@/lib/utils";
import type { SubjectDto } from "@/types/api";
import type { TopicNoteSummary } from "@/types/notes";

type TopicNoteRow = TopicNoteSummary & {
  subject_id?: string | null;
  subject_name?: string | null;
};

type SubjectNotesGroup = {
  subject_id: string;
  subject_name: string;
  is_locked?: boolean;
  topics: TopicNoteRow[];
};

/** Soft accent stripes so subjects feel distinct from chapter cards. */
const SUBJECT_ACCENTS = [
  "from-primary/25 via-primary/5 to-transparent",
  "from-sky-500/20 via-sky-500/5 to-transparent",
  "from-amber-500/20 via-amber-500/5 to-transparent",
  "from-violet-500/20 via-violet-500/5 to-transparent",
  "from-rose-500/20 via-rose-500/5 to-transparent",
  "from-teal-500/20 via-teal-500/5 to-transparent",
  "from-orange-500/20 via-orange-500/5 to-transparent",
];

async function fetchNotesViaSubjects(examCode: string): Promise<SubjectNotesGroup[]> {
  const { data: subjects } = await api.get<SubjectDto[]>("/subjects", { params: { exam_code: examCode } });
  const groups = await Promise.all(
    subjects.map(async (s) => {
      try {
        const { data: topics } = await api.get<TopicNoteSummary[]>(`/subjects/${s.id}/notes`);
        if (!topics.length) return null;
        return {
          subject_id: s.id,
          subject_name: s.name,
          is_locked: Boolean(s.is_locked),
          topics: topics.map((t) => ({
            ...t,
            subject_id: s.id,
            subject_name: s.name,
            is_locked: Boolean(t.is_locked || s.is_locked),
          })),
        } satisfies SubjectNotesGroup;
      } catch {
        return null;
      }
    }),
  );
  return groups.filter((g): g is SubjectNotesGroup => Boolean(g));
}

export default function NotesHub() {
  const { examCode } = useSelectedExam();
  const navigate = useNavigate();
  const [selectedId, setSelectedId] = useState<string | null>(null);
  const [q, setQ] = useState("");

  const { data: groups = [], isLoading, isError, error } = useQuery({
    queryKey: ["notes", "exam", examCode],
    queryFn: async () => {
      try {
        return await fetchNotesViaSubjects(examCode);
      } catch (e: unknown) {
        const status = (e as { response?: { status?: number } }).response?.status;
        if (status === 402) toast.error("Unlock this catalogue on the Pricing page.");
        if (status === 404 || status === 405) {
          const { data } = await api.get<SubjectNotesGroup[]>("/notes", { params: { exam_code: examCode } });
          return data;
        }
        throw e;
      }
    },
  });

  const selected = useMemo(
    () => groups.find((g) => g.subject_id === selectedId) ?? null,
    [groups, selectedId],
  );

  const filteredSubjects = useMemo(() => {
    const needle = q.trim().toLowerCase();
    if (!needle) return groups;
    return groups.filter(
      (g) =>
        g.subject_name.toLowerCase().includes(needle) ||
        g.topics.some((t) => t.topic_name.toLowerCase().includes(needle) || t.title.toLowerCase().includes(needle)),
    );
  }, [groups, q]);

  const filteredChapters = useMemo(() => {
    if (!selected) return [];
    const needle = q.trim().toLowerCase();
    if (!needle) return selected.topics;
    return selected.topics.filter(
      (t) =>
        t.topic_name.toLowerCase().includes(needle) ||
        t.title.toLowerCase().includes(needle) ||
        (t.summary || "").toLowerCase().includes(needle),
    );
  }, [selected, q]);

  const totalChapters = useMemo(() => groups.reduce((n, g) => n + g.topics.length, 0), [groups]);

  return (
    <div className="space-y-6">
      <div className="flex flex-col gap-4 sm:flex-row sm:items-end sm:justify-between">
        <div>
          <div className="text-[11px] uppercase tracking-wider text-muted-foreground">
            {examCode.toUpperCase()} notes
          </div>
          <h1 className="mt-1 text-2xl font-semibold tracking-tight">Study notes</h1>
          <p className="mt-1 max-w-xl text-[13px] text-muted-foreground">
            {selected
              ? "Pick a chapter card to open the full note."
              : "Notes are open for every student. Choose a subject, then open a chapter card."}
          </p>
        </div>
        <div className="relative w-full sm:w-72">
          <Search className="pointer-events-none absolute left-2.5 top-2.5 h-3.5 w-3.5 text-muted-foreground" />
          <input
            value={q}
            onChange={(e) => setQ(e.target.value)}
            placeholder={selected ? "Find a chapter…" : "Find a subject…"}
            className="w-full rounded-md border border-input bg-background py-2 pl-8 pr-3 text-[13px] outline-none focus:border-primary focus:ring-2 focus:ring-primary/30"
          />
        </div>
      </div>

      {!isLoading && groups.length > 0 ? (
        <div className="flex flex-wrap items-center gap-3 rounded-xl border border-border bg-card/80 px-4 py-3 text-[12px] text-muted-foreground">
          <span className="inline-flex items-center gap-1.5 font-medium text-foreground">
            <Layers className="h-3.5 w-3.5 text-primary" />
            {groups.length} subjects
          </span>
          <span className="text-border">·</span>
          <span className="inline-flex items-center gap-1.5">
            <BookOpen className="h-3.5 w-3.5" />
            {totalChapters} chapter notes
          </span>
          {selected ? (
            <>
              <span className="text-border">·</span>
              <span className="text-foreground">
                Viewing <span className="font-medium">{selected.subject_name}</span>
              </span>
            </>
          ) : null}
        </div>
      ) : null}

      {isLoading ? <p className="text-[13px] text-muted-foreground">Loading notes…</p> : null}

      {isError ? (
        <p className="rounded-md border border-destructive/30 bg-destructive/10 px-3 py-2 text-[13px] text-destructive">
          Could not load notes
          {(error as { response?: { status?: number } })?.response?.status === 503
            ? " — database is unavailable. Start Postgres and restart the API."
            : ". Check that the API is running and you are signed in."}
        </p>
      ) : null}

      {!isLoading && !isError && groups.length === 0 ? (
        <p className="rounded-xl border border-dashed border-border px-4 py-10 text-center text-[13px] text-muted-foreground">
          No notes found for this exam yet.
        </p>
      ) : null}

      {/* ——— Subject cards ——— */}
      {!selected && filteredSubjects.length > 0 ? (
        <div className="grid gap-3 sm:grid-cols-2 xl:grid-cols-3">
          {filteredSubjects.map((g, gi) => {
            const locked = Boolean(g.is_locked);
            const accent = SUBJECT_ACCENTS[gi % SUBJECT_ACCENTS.length];
            return (
              <button
                key={g.subject_id}
                type="button"
                onClick={() => {
                  if (locked) {
                    toast.message("Subject locked", { description: "Upgrade to unlock more subjects." });
                    navigate("/pricing");
                    return;
                  }
                  setSelectedId(g.subject_id);
                  setQ("");
                }}
                className={cn(
                  "quest-tile group relative overflow-hidden rounded-2xl border border-border p-0 text-left",
                  "focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-primary/40",
                  "active:scale-[0.99]",
                  locked && "opacity-80",
                )}
                style={{ animationDelay: `${Math.min(gi, 12) * 30}ms` }}
              >
                <div className={cn("pointer-events-none absolute inset-0 bg-gradient-to-br opacity-90", accent)} />
                <div className="relative flex min-h-[9.5rem] flex-col justify-between p-4 sm:p-5">
                  <div className="flex items-start justify-between gap-3">
                    <div className="min-w-0">
                      <div className="flex flex-wrap items-center gap-2">
                        <span className="inline-flex items-center gap-1 rounded-md bg-background/70 px-1.5 py-0.5 text-[10px] font-semibold uppercase tracking-wide text-muted-foreground backdrop-blur-sm">
                          <Layers className="h-2.5 w-2.5" />
                          Subject
                        </span>
                        <span className="font-mono text-[11px] text-muted-foreground">
                          {String(gi + 1).padStart(2, "0")}
                        </span>
                        {locked ? (
                          <span className="inline-flex items-center gap-1 rounded bg-secondary px-1.5 py-0.5 text-[10px] font-semibold uppercase tracking-wide text-muted-foreground">
                            <Lock className="h-2.5 w-2.5" /> Locked
                          </span>
                        ) : null}
                      </div>
                      <h3 className="mt-2.5 text-[16px] font-semibold leading-snug tracking-tight">{g.subject_name}</h3>
                    </div>
                    <span className="grid h-9 w-9 shrink-0 place-items-center rounded-xl border border-border/80 bg-background/60 text-muted-foreground transition-colors group-hover:border-primary/40 group-hover:text-primary">
                      {locked ? <Lock className="h-3.5 w-3.5" /> : <ChevronRight className="h-4 w-4" />}
                    </span>
                  </div>

                  <div className="mt-4 flex items-center justify-between gap-2 border-t border-border/60 pt-3">
                    <span className="inline-flex items-center gap-1.5 text-[12px] text-muted-foreground">
                      <BookMarked className="h-3.5 w-3.5 text-primary" />
                      <span className="font-mono text-foreground">{g.topics.length}</span> chapters
                    </span>
                    <span className="text-[11px] font-medium text-primary opacity-0 transition-opacity group-hover:opacity-100">
                      Open chapters →
                    </span>
                  </div>
                </div>
              </button>
            );
          })}
        </div>
      ) : null}

      {!selected && !isLoading && filteredSubjects.length === 0 && groups.length > 0 ? (
        <p className="rounded-xl border border-dashed border-border px-4 py-10 text-center text-[13px] text-muted-foreground">
          No subjects match that search.
        </p>
      ) : null}

      {/* ——— Chapter cards (different visual language) ——— */}
      {selected ? (
        <div className="space-y-4">
          <div className="flex flex-wrap items-center justify-between gap-3">
            <button
              type="button"
              onClick={() => {
                setSelectedId(null);
                setQ("");
              }}
              className="inline-flex items-center gap-1.5 rounded-md border border-border bg-card px-3 py-2 text-[12px] font-medium hover:bg-secondary"
            >
              <ArrowLeft className="h-3.5 w-3.5" />
              All subjects
            </button>
            <div className="flex flex-wrap items-center gap-2">
              {selected.is_locked ? (
                <Link
                  to="/pricing"
                  className="inline-flex items-center gap-1.5 rounded-md border border-border px-2.5 py-1.5 text-[11px] font-medium text-muted-foreground hover:bg-secondary"
                >
                  <Lock className="h-3 w-3" /> Unlock subject
                </Link>
              ) : (
                <Link
                  to={`/app/subjects/${selected.subject_id}`}
                  className="inline-flex items-center gap-1 text-[12px] text-primary hover:underline"
                >
                  Practice subject <ChevronRight className="h-3 w-3" />
                </Link>
              )}
            </div>
          </div>

          <div className="rounded-2xl border border-primary/20 bg-primary/5 px-4 py-3 sm:px-5">
            <div className="text-[10px] font-semibold uppercase tracking-wider text-primary">Subject</div>
            <h2 className="mt-0.5 text-lg font-semibold tracking-tight">{selected.subject_name}</h2>
            <p className="mt-1 text-[12px] text-muted-foreground">
              {selected.topics.length} chapter note{selected.topics.length === 1 ? "" : "s"} · card view
            </p>
          </div>

          {filteredChapters.length === 0 ? (
            <p className="rounded-xl border border-dashed border-border px-4 py-10 text-center text-[13px] text-muted-foreground">
              No chapters match that search.
            </p>
          ) : (
            <div className="grid gap-3 sm:grid-cols-2 xl:grid-cols-3">
              {filteredChapters.map((t, i) => {
                const locked = Boolean(t.is_locked || selected.is_locked);
                const originalIndex = selected.topics.findIndex((x) => x.topic_id === t.topic_id);
                const idx = originalIndex >= 0 ? originalIndex : i;
                const to = locked
                  ? "/pricing"
                  : `/app/subjects/${selected.subject_id}/notes/${t.topic_id}`;

                return (
                  <Link
                    key={t.topic_id}
                    to={to}
                    onClick={() => {
                      if (locked) {
                        toast.message("Chapter locked", { description: "Upgrade to unlock more chapters." });
                      }
                    }}
                    className={cn(
                      "group flex h-full flex-col rounded-xl border border-border/90 bg-card p-4 transition-all",
                      "hover:border-primary/35 hover:shadow-[0_0_0_1px_hsl(var(--primary)/0.12)]",
                      "focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-primary/40",
                      locked && "opacity-80",
                    )}
                  >
                    <div className="flex items-start justify-between gap-2">
                      <div className="flex flex-wrap items-center gap-1.5">
                        <span className="inline-flex items-center gap-1 rounded-md bg-secondary px-1.5 py-0.5 text-[10px] font-semibold uppercase tracking-wide text-muted-foreground">
                          <BookOpen className="h-2.5 w-2.5" />
                          Chapter
                        </span>
                        <span className="font-mono text-[11px] text-muted-foreground">
                          {String(idx + 1).padStart(2, "0")}
                        </span>
                        {locked ? (
                          <span className="inline-flex items-center gap-1 rounded bg-secondary px-1.5 py-0.5 text-[10px] font-semibold uppercase tracking-wide text-muted-foreground">
                            <Lock className="h-2.5 w-2.5" /> Locked
                          </span>
                        ) : null}
                      </div>
                      <span className="grid h-8 w-8 shrink-0 place-items-center rounded-lg bg-secondary/70 text-muted-foreground transition-colors group-hover:bg-primary/15 group-hover:text-primary">
                        {locked ? <Lock className="h-3.5 w-3.5" /> : <BookOpen className="h-3.5 w-3.5" />}
                      </span>
                    </div>

                    <h3 className="mt-3 text-[14px] font-semibold leading-snug tracking-tight text-foreground">
                      {t.topic_name}
                    </h3>
                    <p className="mt-1.5 line-clamp-2 flex-1 text-[12px] leading-relaxed text-muted-foreground">
                      {t.summary || t.title}
                    </p>

                    <div className="mt-4 flex items-center justify-between border-t border-dashed border-border pt-3 text-[11px] text-muted-foreground">
                      <span className="inline-flex items-center gap-1">
                        <Clock className="h-3 w-3" />
                        {t.reading_time_min} min read
                      </span>
                      <span className="font-medium text-primary opacity-0 transition-opacity group-hover:opacity-100">
                        Read →
                      </span>
                    </div>
                  </Link>
                );
              })}
            </div>
          )}
        </div>
      ) : null}
    </div>
  );
}
