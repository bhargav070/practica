import { useState } from "react";
import { ChevronDown, Lightbulb, BookOpen } from "lucide-react";
import { ResponsiveContainer, BarChart, Bar, XAxis, YAxis, Tooltip, CartesianGrid } from "recharts";
import type { NoteBlock } from "@/types/api";
import { cn } from "@/lib/utils";

function Callout({ block }: { block: NoteBlock }) {
  const tone = block.tone ?? "info";
  return (
    <div
      className={cn(
        "rounded-lg border px-4 py-3 text-[13px] leading-relaxed",
        tone === "warning" && "border-amber-500/40 bg-amber-500/10",
        tone === "info" && "border-sky-500/40 bg-sky-500/10",
        tone === "success" && "border-emerald-500/40 bg-emerald-500/10",
        !["warning", "info", "success"].includes(tone) && "border-primary/30 bg-primary/5",
      )}
    >
      {block.text}
    </div>
  );
}

function LearnMore({ block, depth = 0 }: { block: NoteBlock; depth?: number }) {
  const [open, setOpen] = useState(false);
  if (depth > 2) return null;
  return (
    <div className="rounded-lg border border-dashed border-primary/35 bg-primary/[0.03]">
      <button
        type="button"
        onClick={() => setOpen((v) => !v)}
        className="flex w-full items-center justify-between gap-3 px-4 py-3 text-left"
      >
        <div>
          <div className="flex items-center gap-1.5 text-[11px] font-semibold uppercase tracking-wider text-primary">
            <BookOpen className="h-3.5 w-3.5" />
            Learn more
          </div>
          <div className="mt-0.5 text-[14px] font-medium">{block.title}</div>
          {block.summary ? <p className="mt-1 text-[12px] text-muted-foreground">{block.summary}</p> : null}
        </div>
        <ChevronDown className={cn("h-4 w-4 shrink-0 text-muted-foreground transition-transform", open && "rotate-180")} />
      </button>
      {open && block.blocks?.length ? (
        <div className="border-t border-border/60 px-4 py-4">
          <NoteRenderer blocks={block.blocks} depth={depth + 1} />
        </div>
      ) : null}
    </div>
  );
}

function Diagram({ block }: { block: NoteBlock }) {
  const nodes = block.nodes ?? [];
  const edges = block.edges ?? [];
  if (!nodes.length) return null;
  return (
    <div className="rounded-lg border border-border bg-secondary/20 p-4">
      {block.title ? <h3 className="mb-3 text-[14px] font-semibold">{block.title}</h3> : null}
      <div className="flex flex-wrap items-center justify-center gap-2">
        {nodes.map((node, idx) => (
          <div key={node.id} className="flex items-center gap-2">
            <div className="max-w-[160px] rounded-md border border-primary/30 bg-card px-3 py-2 text-center text-[12px] font-medium leading-snug shadow-sm">
              {node.label}
            </div>
            {idx < nodes.length - 1 ? (
              <span className="text-muted-foreground" aria-hidden>
                →
              </span>
            ) : null}
          </div>
        ))}
      </div>
      {edges.length ? (
        <ul className="mt-3 space-y-1 text-[12px] text-muted-foreground">
          {edges.map((e, i) => (
            <li key={i}>
              <span className="font-medium text-foreground">{e.from}</span>
              {" → "}
              <span className="font-medium text-foreground">{e.to}</span>
              {e.label ? ` (${e.label})` : ""}
            </li>
          ))}
        </ul>
      ) : null}
    </div>
  );
}

function isTimelineItems(items: NoteBlock["items"]): items is { year: string; event: string }[] {
  return Boolean(items?.length && typeof items[0] === "object" && items[0] !== null && "year" in (items[0] as object));
}

export default function NoteRenderer({ blocks, depth = 0 }: { blocks: NoteBlock[]; depth?: number }) {
  return (
    <div className="space-y-5">
      {blocks.map((block, i) => {
        const key = `${depth}-${i}-${block.type}`;

        if (block.type === "heading") {
          return (
            <h2 key={key} className="scroll-mt-20 text-lg font-semibold tracking-tight" data-note-block={key}>
              {block.text}
            </h2>
          );
        }

        if (block.type === "paragraph" || block.type === "story") {
          const isStory = block.type === "story";
          return (
            <div
              key={key}
              data-note-block={key}
              className={cn(
                isStory && "rounded-lg border-l-4 border-primary/50 bg-secondary/30 px-4 py-3",
              )}
            >
              {isStory && block.title ? (
                <div className="mb-1.5 text-[11px] font-semibold uppercase tracking-wider text-primary">{block.title}</div>
              ) : null}
              <p className="text-[14px] leading-relaxed text-muted-foreground">{block.text}</p>
            </div>
          );
        }

        if (block.type === "list" && block.items) {
          const style = block.style === "number" ? "decimal" : "disc";
          const items = block.items as string[];
          return (
            <div key={key} data-note-block={key}>
              {block.title ? <h3 className="mb-2 text-[14px] font-semibold">{block.title}</h3> : null}
              <ul className={cn("space-y-1.5 pl-5 text-[14px] leading-relaxed text-muted-foreground", style === "decimal" ? "list-decimal" : "list-disc")}>
                {items.map((item, idx) => (
                  <li key={idx}>{item}</li>
                ))}
              </ul>
            </div>
          );
        }

        if (block.type === "steps" && block.items) {
          const items = block.items as string[];
          return (
            <div key={key} data-note-block={key} className="rounded-lg border border-border p-4">
              {block.title ? <h3 className="mb-3 text-[14px] font-semibold">{block.title}</h3> : null}
              <ol className="space-y-3">
                {items.map((item, idx) => (
                  <li key={idx} className="flex gap-3 text-[13px] leading-relaxed">
                    <span className="flex h-6 w-6 shrink-0 items-center justify-center rounded-full bg-primary/15 text-[11px] font-bold text-primary">
                      {idx + 1}
                    </span>
                    <span className="pt-0.5 text-muted-foreground">{item}</span>
                  </li>
                ))}
              </ol>
            </div>
          );
        }

        if (block.type === "timeline" && block.items && isTimelineItems(block.items)) {
          return (
            <div key={key} data-note-block={key} className="relative border-l border-border pl-5">
              {block.title ? <h3 className="mb-3 text-[14px] font-semibold">{block.title}</h3> : null}
              {block.items.map((item) => (
                <div key={`${item.year}-${item.event}`} className="relative mb-4 last:mb-0">
                  <span className="absolute -left-[1.35rem] top-1 h-2.5 w-2.5 rounded-full bg-primary" />
                  <div className="font-mono text-[12px] font-semibold text-primary">{item.year}</div>
                  <div className="mt-0.5 text-[13px]">{item.event}</div>
                </div>
              ))}
            </div>
          );
        }

        if (block.type === "trick") {
          return (
            <div key={key} data-note-block={key} className="rounded-lg border border-violet-500/30 bg-violet-500/5 p-4">
              <div className="flex items-center gap-1.5 text-[11px] font-semibold uppercase tracking-wider text-violet-600 dark:text-violet-300">
                <Lightbulb className="h-3.5 w-3.5" />
                Memory trick
              </div>
              <div className="mt-1 text-[14px] font-medium">{block.title}</div>
              <p className="mt-2 text-[13px] text-muted-foreground">{block.text}</p>
            </div>
          );
        }

        if (block.type === "table" && block.headers && block.rows) {
          return (
            <div key={key} data-note-block={key} className="overflow-x-auto rounded-lg border border-border">
              {block.title ? <div className="border-b border-border bg-secondary/40 px-4 py-2 text-[13px] font-semibold">{block.title}</div> : null}
              <table className="w-full text-[13px]">
                <thead>
                  <tr className="border-b border-border bg-secondary/50">
                    {block.headers.map((h) => (
                      <th key={h} className="px-4 py-2 text-left font-medium">
                        {h}
                      </th>
                    ))}
                  </tr>
                </thead>
                <tbody>
                  {block.rows.map((row, ri) => (
                    <tr key={ri} className="border-b border-border/60 last:border-0">
                      {row.map((cell, ci) => (
                        <td key={ci} className="px-4 py-2.5 align-top">
                          {cell}
                        </td>
                      ))}
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          );
        }

        if (block.type === "chart" && block.data) {
          return (
            <div key={key} data-note-block={key} className="rounded-lg border border-border bg-card p-4">
              {block.title ? <h3 className="mb-3 text-[14px] font-semibold">{block.title}</h3> : null}
              <div className="h-48">
                <ResponsiveContainer>
                  <BarChart data={block.data} margin={{ top: 5, right: 8, left: -20, bottom: 0 }}>
                    <CartesianGrid stroke="hsl(var(--border))" strokeDasharray="3 3" vertical={false} />
                    <XAxis dataKey="name" stroke="hsl(var(--muted-foreground))" fontSize={11} tickLine={false} axisLine={false} />
                    <YAxis stroke="hsl(var(--muted-foreground))" fontSize={11} tickLine={false} axisLine={false} />
                    <Tooltip contentStyle={{ background: "hsl(var(--card))", border: "1px solid hsl(var(--border))", borderRadius: 8 }} />
                    <Bar dataKey="value" fill="hsl(var(--primary))" radius={[4, 4, 0, 0]} />
                  </BarChart>
                </ResponsiveContainer>
              </div>
            </div>
          );
        }

        if (block.type === "callout") {
          return (
            <div key={key} data-note-block={key}>
              <Callout block={block} />
            </div>
          );
        }

        if (block.type === "learn_more") {
          return <LearnMore key={key} block={block} depth={depth} />;
        }

        if (block.type === "diagram") {
          return (
            <div key={key} data-note-block={key}>
              <Diagram block={block} />
            </div>
          );
        }

        return null;
      })}
    </div>
  );
}
