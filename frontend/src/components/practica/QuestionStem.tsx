import { cn } from "@/lib/utils";

type StemBlock =
  | { type: "paragraph"; text: string }
  | { type: "list"; items: string[]; ordered?: boolean }
  | { type: "match"; title?: string; listI: string[]; listII: string[]; footer?: string }
  | { type: "assertion"; assertion: string; reason: string; footer?: string };

function parseStem(raw: string): StemBlock[] {
  const text = (raw || "").replace(/\r\n/g, "\n").trim();
  if (!text) return [];

  const ar = text.match(
    /^(?:Assertion|अभिकथन|दावा)\s*\([Aaए]\)\s*:\s*([\s\S]+?)\n(?:Reason|कारण)\s*\([Rrआर]\)\s*:\s*([\s\S]+?)(?:\n\n([\s\S]+))?$/i,
  );
  if (ar) {
    return [
      {
        type: "assertion",
        assertion: ar[1].trim(),
        reason: ar[2].trim(),
        footer: ar[3]?.trim() || undefined,
      },
    ];
  }

  const matchIdx = text.search(/\n(?:List-I|सूची-I)\b/i);
  if (matchIdx >= 0 || /^(?:List-I|सूची-I)\b/im.test(text)) {
    const stem = matchIdx >= 0 ? text.slice(0, matchIdx).trim() : "";
    const body = matchIdx >= 0 ? text.slice(matchIdx).trim() : text;
    const parts = body.split(/\n(?:List-II|सूची-II)\b/i);
    if (parts.length >= 2) {
      const leftChunk = parts[0].replace(/^(?:List-I|सूची-I)\b/i, "").trim();
      const rightAndFooter = parts[1];
      const rightSplit = rightAndFooter.split(/\n\n+/);
      const rightChunk = (rightSplit[0] || "").trim();
      const footer = rightSplit.slice(1).join("\n\n").trim() || undefined;

      const listI = leftChunk
        .split("\n")
        .map((l) => l.trim())
        .filter(Boolean)
        .map((l) => l.replace(/^[A-D]\.\s*/, ""));
      const listII = rightChunk
        .split("\n")
        .map((l) => l.trim())
        .filter(Boolean)
        .map((l) => l.replace(/^\d+\.\s*/, ""));

      if (listI.length && listII.length) {
        const blocks: StemBlock[] = [];
        if (stem) blocks.push({ type: "paragraph", text: stem });
        blocks.push({ type: "match", listI, listII, footer });
        return blocks;
      }
    }
  }

  const numbered = text.match(/^([\s\S]*?)\n\n((?:\d+\.\s+.+\n?)+)\n\n([\s\S]+)$/);
  if (numbered) {
    const items = numbered[2]
      .trim()
      .split("\n")
      .map((l) => l.trim())
      .filter(Boolean)
      .map((l) => l.replace(/^\d+\.\s*/, ""));
    if (items.length >= 2) {
      return [
        { type: "paragraph", text: numbered[1].trim() },
        { type: "list", items, ordered: true },
        { type: "paragraph", text: numbered[3].trim() },
      ];
    }
  }

  const chunks = text.split(/\n\n+/).map((c) => c.trim()).filter(Boolean);
  const blocks: StemBlock[] = [];
  for (const chunk of chunks) {
    const lines = chunk.split("\n").map((l) => l.trim()).filter(Boolean);
    const allNumbered = lines.length >= 2 && lines.every((l) => /^\d+\.\s+/.test(l));
    const allLetter = lines.length >= 2 && lines.every((l) => /^[A-D]\.\s+/.test(l));
    if (allNumbered || allLetter) {
      blocks.push({
        type: "list",
        ordered: allNumbered,
        items: lines.map((l) => l.replace(/^(\d+|[A-D])\.\s+/, "")),
      });
    } else if (lines.length > 1) {
      blocks.push({ type: "paragraph", text: lines.join("\n") });
    } else {
      blocks.push({ type: "paragraph", text: chunk });
    }
  }
  return blocks.length ? blocks : [{ type: "paragraph", text }];
}

function StemBlocks({
  blocks,
  locale,
}: {
  blocks: StemBlock[];
  locale: "en" | "hi";
}) {
  const isHi = locale === "hi";
  const labels = isHi
    ? { assertion: "अभिकथन (A)", reason: "कारण (R)", listI: "सूची-I", listII: "सूची-II" }
    : { assertion: "Assertion (A)", reason: "Reason (R)", listI: "List-I", listII: "List-II" };

  return (
    <>
      {blocks.map((b, i) => {
        if (b.type === "paragraph") {
          return (
            <p key={i} className="whitespace-pre-wrap font-medium text-foreground" lang={isHi ? "hi" : "en"}>
              {b.text}
            </p>
          );
        }
        if (b.type === "list") {
          const Tag = b.ordered ? "ol" : "ul";
          return (
            <Tag
              key={i}
              lang={isHi ? "hi" : "en"}
              className={cn(
                "space-y-2 rounded-lg border border-border/80 bg-secondary/40 px-4 py-3 text-[14px]",
                b.ordered ? "list-decimal pl-9" : "list-none",
              )}
            >
              {b.items.map((item, j) => (
                <li key={j} className="pl-1 text-foreground/90">
                  {!b.ordered ? (
                    <span className="mr-2 font-mono text-[12px] text-primary">{String.fromCharCode(65 + j)}.</span>
                  ) : null}
                  {item}
                </li>
              ))}
            </Tag>
          );
        }
        if (b.type === "assertion") {
          return (
            <div key={i} className="space-y-3" lang={isHi ? "hi" : "en"}>
              <div className="rounded-lg border border-primary/25 bg-primary/5 px-4 py-3">
                <div className="text-[11px] font-semibold tracking-wider text-primary">{labels.assertion}</div>
                <p className="mt-1.5 text-[14px] leading-relaxed">{b.assertion}</p>
              </div>
              <div className="rounded-lg border border-border bg-secondary/50 px-4 py-3">
                <div className="text-[11px] font-semibold tracking-wider text-muted-foreground">{labels.reason}</div>
                <p className="mt-1.5 text-[14px] leading-relaxed">{b.reason}</p>
              </div>
              {b.footer ? <p className="text-[14px] font-medium text-muted-foreground">{b.footer}</p> : null}
            </div>
          );
        }
        return (
          <div key={i} className="space-y-3" lang={isHi ? "hi" : "en"}>
            <div className="grid gap-3 md:grid-cols-2">
              <div className="rounded-lg border border-border bg-secondary/40 p-3">
                <div className="mb-2 text-[11px] font-semibold tracking-wider text-primary">{labels.listI}</div>
                <ul className="space-y-2">
                  {b.listI.map((item, j) => (
                    <li key={j} className="flex gap-2 text-[13px] leading-snug">
                      <span className="mt-0.5 flex h-5 w-5 shrink-0 items-center justify-center rounded bg-primary/15 font-mono text-[11px] font-semibold text-primary">
                        {String.fromCharCode(65 + j)}
                      </span>
                      <span>{item}</span>
                    </li>
                  ))}
                </ul>
              </div>
              <div className="rounded-lg border border-border bg-secondary/40 p-3">
                <div className="mb-2 text-[11px] font-semibold tracking-wider text-muted-foreground">{labels.listII}</div>
                <ul className="space-y-2">
                  {b.listII.map((item, j) => (
                    <li key={j} className="flex gap-2 text-[13px] leading-snug">
                      <span className="mt-0.5 flex h-5 w-5 shrink-0 items-center justify-center rounded bg-muted font-mono text-[11px] font-semibold text-foreground">
                        {j + 1}
                      </span>
                      <span>{item}</span>
                    </li>
                  ))}
                </ul>
              </div>
            </div>
            {b.footer ? <p className="text-[14px] font-medium text-muted-foreground">{b.footer}</p> : null}
          </div>
        );
      })}
    </>
  );
}

/** Bilingual stem: English + Hindi in matching panels (no language labels). */
export function QuestionStem({
  text,
  textHi,
  className,
  appearedIn,
  isPyq,
}: {
  text: string;
  textHi?: string;
  className?: string;
  appearedIn?: string;
  isPyq?: boolean;
}) {
  const en = (text || "").trim();
  const hi = (textHi || "").trim();
  const blocks = parseStem(en);
  const hiBlocks = hi ? parseStem(hi) : [];
  const panelClass = "space-y-3 rounded-md border border-border/80 bg-secondary/35 px-4 py-3";
  const badge = (appearedIn || "").trim() || (isPyq ? "Previous year paper" : "");

  return (
    <div className={cn("space-y-3 text-[15px] leading-relaxed md:text-[16px]", className)}>
      {badge ? (
        <div className="inline-flex items-center rounded border border-amber-700/30 bg-amber-500/10 px-2.5 py-1 text-[11px] font-medium tracking-wide text-amber-900 dark:text-amber-200">
          PYQ · {badge}
        </div>
      ) : null}
      <div className={panelClass}>
        {blocks.length ? <StemBlocks blocks={blocks} locale="en" /> : <p className="font-medium">{en}</p>}
      </div>

      {hi ? (
        <div className={panelClass} lang="hi">
          {hiBlocks.length ? (
            <StemBlocks blocks={hiBlocks} locale="hi" />
          ) : (
            <p className="whitespace-pre-wrap font-medium text-foreground">{hi}</p>
          )}
        </div>
      ) : null}
    </div>
  );
}

export function OptionText({ text, textHi }: { text: string; textHi?: string }) {
  const t = (text || "").trim();
  const hi = (textHi || "").trim();
  return (
    <span className="min-w-0 flex-1 space-y-1.5">
      <span className="block whitespace-pre-wrap break-words leading-snug text-foreground">{t || "—"}</span>
      {hi ? (
        <span className="block whitespace-pre-wrap break-words leading-snug text-foreground" lang="hi">
          {hi}
        </span>
      ) : null}
    </span>
  );
}

