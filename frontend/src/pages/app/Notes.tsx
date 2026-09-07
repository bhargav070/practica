import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { Link, useParams } from "react-router-dom";
import { useQuery } from "@tanstack/react-query";
import { BookOpen, ChevronRight, Clock, Eraser, Highlighter, List, X } from "lucide-react";
import { api } from "@/lib/api";
import type { TopicNote, TopicNoteSummary } from "@/types/api";
import NoteRenderer from "@/components/practica/NoteRenderer";
import { cn } from "@/lib/utils";

type StoredHighlight = { id: string; text: string };

function ChapterActions({
  subjectId,
  nextTopicId,
  nextLabel,
  className,
}: {
  subjectId?: string;
  nextTopicId?: string;
  nextLabel?: string;
  className?: string;
}) {
  return (
    <div className={cn("flex flex-wrap gap-2", className)}>
      <Link
        to={`/app/subjects/${subjectId}`}
        className="inline-flex items-center gap-1.5 rounded-md bg-primary px-4 py-2 text-[13px] font-semibold text-primary-foreground hover:bg-primary/90"
      >
        Practice this chapter
      </Link>
      {nextTopicId ? (
        <Link
          to={`/app/subjects/${subjectId}/notes/${nextTopicId}`}
          className="inline-flex items-center gap-1.5 rounded-md border border-border px-4 py-2 text-[13px] font-medium hover:bg-secondary"
        >
          Next chapter
          {nextLabel ? <span className="hidden text-muted-foreground sm:inline">· {nextLabel}</span> : null}
          <ChevronRight className="h-3.5 w-3.5" />
        </Link>
      ) : (
        <span className="inline-flex items-center rounded-md border border-dashed border-border px-4 py-2 text-[12px] text-muted-foreground">
          You&apos;re on the last chapter 🎉
        </span>
      )}
    </div>
  );
}

function storageKey(topicId: string) {
  return `practica.notes.highlights.${topicId}`;
}

function loadHighlights(topicId: string): StoredHighlight[] {
  try {
    const raw = localStorage.getItem(storageKey(topicId));
    if (!raw) return [];
    const parsed = JSON.parse(raw);
    return Array.isArray(parsed) ? parsed : [];
  } catch {
    return [];
  }
}

function saveHighlights(topicId: string, items: StoredHighlight[]) {
  localStorage.setItem(storageKey(topicId), JSON.stringify(items));
}

function applyHighlights(root: HTMLElement, highlights: StoredHighlight[]) {
  root.querySelectorAll("mark[data-practica-hl]").forEach((mark) => {
    const parent = mark.parentNode;
    if (!parent) return;
    while (mark.firstChild) parent.insertBefore(mark.firstChild, mark);
    parent.removeChild(mark);
    parent.normalize();
  });

  for (const hl of highlights) {
    if (!hl.text || hl.text.length < 2) continue;
    const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
    let node: Node | null = walker.nextNode();
    while (node) {
      const value = node.nodeValue ?? "";
      const idx = value.indexOf(hl.text);
      if (idx >= 0 && node.parentElement && node.parentElement.tagName !== "MARK") {
        const range = document.createRange();
        range.setStart(node, idx);
        range.setEnd(node, idx + hl.text.length);
        const mark = document.createElement("mark");
        mark.dataset.practicaHl = hl.id;
        mark.className = "rounded px-0.5 bg-amber-300/70 text-foreground dark:bg-amber-400/40";
        try {
          range.surroundContents(mark);
        } catch {
          // Ignore complex partial-element selections
        }
        break;
      }
      node = walker.nextNode();
    }
  }
}

function ChapterNav({
  summaries,
  subjectId,
  activeTopicId,
  onSelect,
}: {
  summaries: TopicNoteSummary[];
  subjectId?: string;
  activeTopicId?: string;
  onSelect?: () => void;
}) {
  return (
    <>
      <div className="mb-3 flex items-center gap-2 px-1 text-[11px] font-semibold uppercase tracking-wider text-muted-foreground">
        <BookOpen className="h-3.5 w-3.5 text-primary" />
        Chapters
      </div>
      <nav className="space-y-2">
        {summaries.map((s, i) => {
          const active = s.topic_id === activeTopicId;
          return (
            <Link
              key={s.topic_id}
              to={`/app/subjects/${subjectId}/notes/${s.topic_id}`}
              onClick={onSelect}
              className={cn(
                "block rounded-xl border px-3 py-2.5 text-[13px] transition-all",
                active
                  ? "border-primary/40 bg-primary/10 shadow-[inset_3px_0_0_0_hsl(var(--primary))]"
                  : "border-border/80 bg-background/40 hover:border-primary/25 hover:bg-secondary/60",
              )}
            >
              <div className="flex items-start gap-2.5">
                <span
                  className={cn(
                    "mt-0.5 inline-flex h-5 min-w-[1.25rem] shrink-0 items-center justify-center rounded-md font-mono text-[11px] font-semibold",
                    active ? "bg-primary text-primary-foreground" : "bg-secondary text-muted-foreground",
                  )}
                >
                  {i + 1}
                </span>
                <span className={cn("leading-snug", active ? "font-semibold text-foreground" : "font-medium")}>
                  {s.topic_name}
                </span>
              </div>
              {s.reading_time_min ? (
                <div
                  className={cn(
                    "mt-1.5 flex items-center gap-1 pl-7 text-[10px]",
                    active ? "text-primary/80" : "text-muted-foreground",
                  )}
                >
                  <Clock className="h-2.5 w-2.5" />
                  {s.reading_time_min} min
                </div>
              ) : null}
            </Link>
          );
        })}
        {summaries.length === 0 ? (
          <p className="px-2 py-4 text-[12px] text-muted-foreground">Notes coming soon for this subject.</p>
        ) : null}
      </nav>
    </>
  );
}

export default function Notes() {
  const { subjectId, topicId } = useParams();
  const articleRef = useRef<HTMLElement>(null);
  const [highlightMode, setHighlightMode] = useState(false);
  const [highlights, setHighlights] = useState<StoredHighlight[]>([]);
  const [mobileNavOpen, setMobileNavOpen] = useState(false);

  const { data: summaries = [] } = useQuery({
    queryKey: ["notes", "subject", subjectId],
    queryFn: async () => {
      const { data } = await api.get<TopicNoteSummary[]>(`/subjects/${subjectId}/notes`);
      return data;
    },
    enabled: Boolean(subjectId),
  });

  const activeTopicId = topicId ?? summaries[0]?.topic_id;
  const activeChapterIndex = summaries.findIndex((s) => s.topic_id === activeTopicId);

  const { data: note, isLoading } = useQuery({
    queryKey: ["notes", "topic", activeTopicId],
    queryFn: async () => {
      const { data } = await api.get<TopicNote>(`/topics/${activeTopicId}/notes`);
      return data;
    },
    enabled: Boolean(activeTopicId),
  });

  useEffect(() => {
    if (!activeTopicId) return;
    setHighlights(loadHighlights(activeTopicId));
  }, [activeTopicId]);

  useEffect(() => {
    if (!articleRef.current || !note) return;
    const id = window.setTimeout(() => {
      if (articleRef.current) applyHighlights(articleRef.current, highlights);
    }, 40);
    return () => window.clearTimeout(id);
  }, [highlights, note]);

  // Close drawer when switching to desktop layout
  useEffect(() => {
    const mql = window.matchMedia("(min-width: 1024px)");
    const onChange = () => {
      if (mql.matches) setMobileNavOpen(false);
    };
    mql.addEventListener("change", onChange);
    return () => mql.removeEventListener("change", onChange);
  }, []);

  useEffect(() => {
    if (!mobileNavOpen) return;
    const prev = document.body.style.overflow;
    document.body.style.overflow = "hidden";
    return () => {
      document.body.style.overflow = prev;
    };
  }, [mobileNavOpen]);

  const persist = useCallback(
    (next: StoredHighlight[]) => {
      if (!activeTopicId) return;
      setHighlights(next);
      saveHighlights(activeTopicId, next);
    },
    [activeTopicId],
  );

  const onMouseUp = useCallback(() => {
    if (!highlightMode || !articleRef.current) return;
    const sel = window.getSelection();
    if (!sel || sel.isCollapsed || sel.rangeCount === 0) return;
    const text = sel.toString().trim();
    if (text.length < 2 || text.length > 280) return;
    const range = sel.getRangeAt(0);
    if (!articleRef.current.contains(range.commonAncestorContainer)) return;
    if (highlights.some((h) => h.text === text)) {
      sel.removeAllRanges();
      return;
    }
    persist([...highlights, { id: `${Date.now()}-${Math.random().toString(36).slice(2, 7)}`, text }]);
    sel.removeAllRanges();
  }, [highlightMode, highlights, persist]);

  const clearHighlights = () => persist([]);

  const readingLabel = useMemo(() => {
    if (!note) return null;
    return `${note.reading_time_min} min read`;
  }, [note]);

  const nextChapter = useMemo(() => {
    if (activeChapterIndex < 0 || activeChapterIndex >= summaries.length - 1) return null;
    return summaries[activeChapterIndex + 1];
  }, [activeChapterIndex, summaries]);

  const chapterActions = (
    <ChapterActions
      subjectId={subjectId}
      nextTopicId={nextChapter?.topic_id}
      nextLabel={nextChapter ? `${activeChapterIndex + 2}. ${nextChapter.topic_name}` : undefined}
    />
  );

  return (
    <div className="space-y-6">
      <div className="flex items-center gap-1 text-[12px] text-muted-foreground">
        <Link to="/app/notes" className="hover:text-foreground">
          Notes
        </Link>
        <ChevronRight className="h-3 w-3" />
        <Link to={`/app/subjects/${subjectId}`} className="hover:text-foreground">
          {note?.subject_name ?? "Subject"}
        </Link>
        <ChevronRight className="h-3 w-3" />
        <span className="text-foreground">Chapter note</span>
      </div>

      {/* Mobile / tablet chapter picker */}
      <div className="lg:hidden">
        <button
          type="button"
          onClick={() => setMobileNavOpen(true)}
          className="inline-flex w-full items-center justify-between gap-2 rounded-md border border-border bg-card px-3 py-2.5 text-[13px] font-medium hover:bg-secondary"
        >
          <span className="inline-flex items-center gap-2">
            <List className="h-4 w-4 text-primary" />
            Chapters
          </span>
          {activeChapterIndex >= 0 ? (
            <span className="rounded bg-secondary px-1.5 py-0.5 font-mono text-[11px] text-muted-foreground">
              Lv {activeChapterIndex + 1}/{summaries.length || "—"}
            </span>
          ) : null}
        </button>
      </div>

      {mobileNavOpen ? (
        <div className="fixed inset-0 z-50 lg:hidden">
          <button
            type="button"
            aria-label="Close chapters"
            className="absolute inset-0 bg-background/70 backdrop-blur-sm"
            onClick={() => setMobileNavOpen(false)}
          />
          <aside className="absolute inset-y-0 left-0 flex w-[min(20rem,88vw)] flex-col border-r border-border bg-card shadow-xl animate-fade-in">
            <div className="flex items-center justify-between border-b border-border px-3 py-3">
              <span className="text-[13px] font-semibold">Chapters</span>
              <button
                type="button"
                onClick={() => setMobileNavOpen(false)}
                className="rounded-md p-1.5 hover:bg-secondary"
                aria-label="Close"
              >
                <X className="h-4 w-4" />
              </button>
            </div>
            <div className="flex-1 overflow-y-auto p-3">
              <ChapterNav
                summaries={summaries}
                subjectId={subjectId}
                activeTopicId={activeTopicId}
                onSelect={() => setMobileNavOpen(false)}
              />
            </div>
          </aside>
        </div>
      ) : null}

      <div className="grid gap-6 lg:grid-cols-[260px_1fr]">
        <aside className="hidden rounded-2xl border border-border bg-card p-3 lg:block lg:sticky lg:top-4 lg:self-start">
          <ChapterNav summaries={summaries} subjectId={subjectId} activeTopicId={activeTopicId} />
        </aside>

        <article
          ref={articleRef}
          onMouseUp={onMouseUp}
          className={cn(
            "rounded-2xl border border-border bg-card p-6 md:p-8",
            highlightMode && "ring-2 ring-amber-400/50",
          )}
        >
          {isLoading ? (
            <p className="text-[13px] text-muted-foreground">Loading notes…</p>
          ) : note ? (
            <>
              <div className="mb-6 border-b border-border pb-5">
                <div className="flex flex-wrap items-start justify-between gap-3">
                  <div>
                    <div className="text-[11px] uppercase tracking-wider text-primary">{note.subject_name}</div>
                    <h1 className="mt-1 text-2xl font-semibold tracking-tight">
                      {activeChapterIndex >= 0 ? (
                        <span className="mr-2 font-mono text-primary">{activeChapterIndex + 1}.</span>
                      ) : null}
                      {note.title}
                    </h1>
                    <p className="mt-2 text-[14px] text-muted-foreground">{note.summary}</p>
                    <div className="mt-3 flex items-center gap-1.5 text-[12px] text-muted-foreground">
                      <Clock className="h-3.5 w-3.5" />
                      {readingLabel}
                    </div>
                  </div>
                  <div className="flex flex-wrap gap-2">
                    <button
                      type="button"
                      onClick={() => setHighlightMode((v) => !v)}
                      className={cn(
                        "inline-flex items-center gap-1.5 rounded-md border px-3 py-1.5 text-[12px] font-medium transition-colors",
                        highlightMode
                          ? "border-amber-500/50 bg-amber-400/20 text-foreground"
                          : "border-border bg-secondary/40 hover:bg-secondary",
                      )}
                    >
                      <Highlighter className="h-3.5 w-3.5" />
                      {highlightMode ? "Highlighting on" : "Highlight"}
                    </button>
                    <button
                      type="button"
                      onClick={clearHighlights}
                      disabled={!highlights.length}
                      className="inline-flex items-center gap-1.5 rounded-md border border-border px-3 py-1.5 text-[12px] font-medium hover:bg-secondary disabled:opacity-40"
                    >
                      <Eraser className="h-3.5 w-3.5" />
                      Clear
                    </button>
                  </div>
                </div>
                {highlightMode ? (
                  <p className="mt-3 text-[12px] text-amber-700 dark:text-amber-300">
                    Select any line or phrase in the notes to highlight it. Highlights are saved on this device.
                  </p>
                ) : null}
                <div className="mt-4">{chapterActions}</div>
              </div>
              <NoteRenderer blocks={note.content_blocks} />
              <div className="mt-8 border-t border-border pt-5">{chapterActions}</div>
            </>
          ) : (
            <p className="text-[13px] text-muted-foreground">Select a chapter with notes from the sidebar.</p>
          )}
        </article>
      </div>
    </div>
  );
}
