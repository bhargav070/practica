import { useMemo, useState } from "react";
import { Link } from "react-router-dom";
import { useQuery } from "@tanstack/react-query";
import {
  ArrowUpRight,
  BookMarked,
  Compass,
  ExternalLink,
  Library,
  Newspaper,
  Sparkles,
} from "lucide-react";
import { api } from "@/lib/api";
import { cn } from "@/lib/utils";

type CaItem = {
  id: string;
  title: string;
  summary: string;
  why_exam_relevant: string;
  url: string;
  source_name: string;
  category: string;
  region: string;
  published_on?: string | null;
  is_featured: boolean;
};

type CaSource = {
  id: string;
  name: string;
  url: string;
  blurb: string;
  category: string;
  sort_order: number;
};

type CaFeed = {
  items: CaItem[];
  featured: CaItem[];
  sources: CaSource[];
  categories: string[];
};

const CATEGORY_LABELS: Record<string, string> = {
  national: "National",
  international: "International",
  economy: "Economy",
  science: "S&T",
  environment: "Environment",
  schemes: "Schemes",
  rajasthan: "Rajasthan",
  "awards-sports": "Awards & Sports",
};

const GUIDE_STEPS = [
  {
    title: "Map the headline",
    text: "Ask which static topic it touches — Polity body, Budget term, map feature, convention, or scheme design.",
  },
  {
    title: "Prefer primary sources",
    text: "PIB, PRS, RBI, ISRO, MoEFCC and state portals beat viral forwards for exam-safe facts.",
  },
  {
    title: "Ignore noise",
    text: "Celebrity gossip and unverifiable claims rarely appear. Focus on institutions, policy, science and geography.",
  },
  {
    title: "Revise with GK",
    text: "After reading, drill the matching topic in the GK Journey so news becomes recallable.",
  },
];

function formatDate(iso?: string | null) {
  if (!iso) return "";
  try {
    return new Date(iso).toLocaleDateString("en-IN", {
      day: "numeric",
      month: "short",
      year: "numeric",
    });
  } catch {
    return iso;
  }
}

export default function CurrentAffairsPage() {
  const [category, setCategory] = useState<string | null>(null);

  const { data, isLoading, isError } = useQuery({
    queryKey: ["current-affairs", category],
    queryFn: async () => {
      const { data: feed } = await api.get<CaFeed>("/current-affairs", {
        params: category ? { category } : undefined,
      });
      return feed;
    },
  });

  const mastheadDate = useMemo(
    () =>
      new Date().toLocaleDateString("en-IN", {
        weekday: "long",
        day: "numeric",
        month: "long",
        year: "numeric",
      }),
    [],
  );

  const featured = data?.featured?.[0] ?? data?.items?.[0] ?? null;
  const rail = (data?.items ?? []).filter((i) => i.id !== featured?.id);
  const categories = data?.categories?.length
    ? data.categories
    : Object.keys(CATEGORY_LABELS);

  return (
    <div className="space-y-10">
      <section className="relative overflow-hidden border-b border-border pb-8">
        <div
          className="pointer-events-none absolute -right-16 -top-20 h-56 w-56 rounded-full opacity-40 blur-3xl"
          style={{ background: "radial-gradient(circle, hsl(35 70% 50% / 0.25), transparent 70%)" }}
        />
        <div className="animate-fade-in space-y-2">
          <div className="flex flex-wrap items-center gap-3 text-[11px] uppercase tracking-[0.16em] text-muted-foreground">
            <Newspaper className="h-3.5 w-3.5" />
            Current Affairs Desk
            <span className="text-border">|</span>
            <span className="font-mono normal-case tracking-normal">{mastheadDate}</span>
          </div>
          <h1 className="max-w-3xl font-serif text-3xl tracking-tight md:text-5xl md:leading-[1.1]">
            Know where to look. Know what matters.
          </h1>
          <p className="max-w-2xl text-[15px] leading-relaxed text-muted-foreground">
            A starting map of exam-relevant news, explainers and official portals — not a complete
            newspaper. Read these, then keep exploring trusted sources every day.
          </p>
          <div className="flex flex-wrap gap-3 pt-2">
            <Link
              to="/app/gk"
              className="inline-flex items-center gap-1.5 rounded-md bg-primary px-3.5 py-2 text-[13px] font-medium text-primary-foreground"
            >
              <Compass className="h-3.5 w-3.5" />
              Open GK Journey
            </Link>
            <a
              href="#sources"
              className="inline-flex items-center gap-1.5 rounded-md border border-border px-3.5 py-2 text-[13px] font-medium hover:bg-secondary"
            >
              <Library className="h-3.5 w-3.5" />
              Trusted sources
            </a>
          </div>
        </div>
      </section>

      <aside className="rounded-xl border border-amber-500/25 bg-amber-500/5 px-4 py-3 text-[13px] leading-relaxed text-foreground/90">
        <strong className="font-semibold">Do not stop here.</strong> These articles and links are a
        curated entry point. For better scores, read beyond this list every day, verify facts from
        primary sources, and revise matching chapters in the{" "}
        <Link to="/app/gk" className="text-primary underline-offset-2 hover:underline">
          GK Journey
        </Link>
        .
      </aside>

      <section className="grid gap-6 lg:grid-cols-[1.1fr_0.9fr]">
        <div className="space-y-4">
          <h2 className="flex items-center gap-2 text-sm font-semibold uppercase tracking-wider text-muted-foreground">
            <Sparkles className="h-4 w-4 text-primary" />
            How to read current affairs
          </h2>
          <ol className="grid gap-3 sm:grid-cols-2">
            {GUIDE_STEPS.map((step, i) => (
              <li
                key={step.title}
                className="rounded-lg border border-border/80 bg-card/50 px-4 py-3 animate-fade-in"
                style={{ animationDelay: `${i * 60}ms` }}
              >
                <div className="font-mono text-[11px] text-muted-foreground">0{i + 1}</div>
                <div className="mt-1 text-[14px] font-semibold">{step.title}</div>
                <p className="mt-1 text-[12px] leading-relaxed text-muted-foreground">{step.text}</p>
              </li>
            ))}
          </ol>
        </div>

        <div className="space-y-3 rounded-xl border border-border bg-gradient-to-b from-secondary/50 to-background p-5">
          <h2 className="text-sm font-semibold uppercase tracking-wider text-muted-foreground">
            What is usually relevant
          </h2>
          <ul className="space-y-2 text-[13px] text-muted-foreground">
            <li>• New Acts, SC constitutional rulings, body appointments</li>
            <li>• Flagship schemes — design, ministry, funding pattern</li>
            <li>• Budget, RBI policy, indices & multilateral reports</li>
            <li>• Environment treaties, species, protected areas</li>
            <li>• Space / defence / health missions with India link</li>
            <li>• Rajasthan schemes, projects & administrative changes (RPSC)</li>
          </ul>
        </div>
      </section>

      <section className="space-y-4">
        <div className="flex flex-wrap gap-2">
          <button
            type="button"
            onClick={() => setCategory(null)}
            className={cn(
              "rounded-full border px-3 py-1 text-[12px] transition-colors",
              !category
                ? "border-primary bg-primary/10 text-foreground"
                : "border-border text-muted-foreground hover:bg-secondary",
            )}
          >
            All
          </button>
          {categories.map((c) => (
            <button
              key={c}
              type="button"
              onClick={() => setCategory(c)}
              className={cn(
                "rounded-full border px-3 py-1 text-[12px] transition-colors",
                category === c
                  ? "border-primary bg-primary/10 text-foreground"
                  : "border-border text-muted-foreground hover:bg-secondary",
              )}
            >
              {CATEGORY_LABELS[c] ?? c}
            </button>
          ))}
        </div>

        {isLoading ? (
          <div className="h-48 animate-pulse rounded-xl border border-border bg-secondary/40" />
        ) : isError ? (
          <div className="rounded-xl border border-border p-6 text-[13px] text-muted-foreground">
            Could not load the feed. Seed with{" "}
            <code className="font-mono">python seed_current_affairs.py</code>.
          </div>
        ) : (
          <div className="space-y-6">
            {featured ? (
              <a
                href={featured.url}
                target="_blank"
                rel="noopener noreferrer"
                className="group block overflow-hidden border-y border-border py-6 transition-colors hover:bg-secondary/30"
              >
                <div className="text-[11px] uppercase tracking-[0.14em] text-muted-foreground">
                  Featured pick
                  {featured.published_on ? ` · ${formatDate(featured.published_on)}` : ""}
                </div>
                <h3 className="mt-2 max-w-3xl font-serif text-2xl tracking-tight group-hover:text-primary md:text-3xl">
                  {featured.title}
                </h3>
                <p className="mt-2 max-w-2xl text-[14px] text-muted-foreground">{featured.summary}</p>
                <p className="mt-3 max-w-2xl text-[13px] text-foreground/80">
                  <span className="font-medium">Why exams care: </span>
                  {featured.why_exam_relevant}
                </p>
                <div className="mt-4 inline-flex items-center gap-1.5 text-[12px] font-medium text-primary">
                  {featured.source_name || "Open article"}
                  <ExternalLink className="h-3.5 w-3.5" />
                </div>
              </a>
            ) : null}

            <div className="grid gap-4 md:grid-cols-2 xl:grid-cols-3">
              {rail.map((item, idx) => (
                <a
                  key={item.id}
                  href={item.url}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="group flex flex-col rounded-lg border border-transparent border-b-border pb-4 transition-all hover:border-border hover:bg-card/60 hover:px-3 hover:py-3 animate-fade-in"
                  style={{ animationDelay: `${Math.min(idx, 10) * 40}ms` }}
                >
                  <div className="flex items-center gap-2 text-[11px] text-muted-foreground">
                    <span className="rounded bg-secondary px-1.5 py-0.5">
                      {CATEGORY_LABELS[item.category] ?? item.category}
                    </span>
                    <span>{item.source_name}</span>
                  </div>
                  <h4 className="mt-2 text-[15px] font-semibold leading-snug group-hover:text-primary">
                    {item.title}
                  </h4>
                  <p className="mt-1.5 flex-1 text-[12px] leading-relaxed text-muted-foreground line-clamp-3">
                    {item.summary}
                  </p>
                  <p className="mt-2 text-[11px] text-foreground/70 line-clamp-2">
                    {item.why_exam_relevant}
                  </p>
                  <span className="mt-3 inline-flex items-center gap-1 text-[11px] font-medium text-primary">
                    Read source <ArrowUpRight className="h-3 w-3" />
                  </span>
                </a>
              ))}
            </div>
          </div>
        )}
      </section>

      <section className="space-y-4">
        <h2 className="text-sm font-semibold uppercase tracking-wider text-muted-foreground">
          Weekly reading rails
        </h2>
        <p className="max-w-2xl text-[13px] text-muted-foreground">
          Use this rotation so CA does not become random scrolling. Each rail is a starting list —
          follow links out, then add two more articles on your own.
        </p>
        <div className="grid gap-3 md:grid-cols-3">
          {[
            {
              title: "Institutions week",
              items: ["PIB appointments & bills", "PRS tracker", "RBI / Budget explainers"],
            },
            {
              title: "Planet & science week",
              items: ["Down To Earth / MoEFCC", "ISRO missions", "WHO or climate COP briefs"],
            },
            {
              title: "Rajasthan + world week",
              items: ["rajasthan.gov.in schemes", "MEA / UN News", "WTO or IMF report hooks"],
            },
          ].map((rail) => (
            <div key={rail.title} className="rounded-xl border border-border bg-card/50 px-4 py-3">
              <div className="text-[14px] font-semibold">{rail.title}</div>
              <ul className="mt-2 space-y-1 text-[12px] text-muted-foreground">
                {rail.items.map((item) => (
                  <li key={item}>• {item}</li>
                ))}
              </ul>
            </div>
          ))}
        </div>
      </section>

      <section id="sources" className="space-y-4 scroll-mt-20">
        <div className="flex items-center gap-2">
          <BookMarked className="h-4 w-4 text-primary" />
          <h2 className="text-lg font-semibold tracking-tight">Trusted sources library</h2>
        </div>
        <p className="max-w-2xl text-[13px] text-muted-foreground">
          Bookmark these. Rotate PIB + one explainer + one subject vertical (Env / S&T / State) daily.
        </p>
        <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-3">
          {(data?.sources ?? []).map((s) => (
            <a
              key={s.id}
              href={s.url}
              target="_blank"
              rel="noopener noreferrer"
              className="rounded-xl border border-border bg-card/70 p-4 transition-colors hover:border-primary/40 hover:bg-card"
            >
              <div className="flex items-start justify-between gap-2">
                <div className="text-[14px] font-semibold">{s.name}</div>
                <ExternalLink className="mt-0.5 h-3.5 w-3.5 shrink-0 text-muted-foreground" />
              </div>
              <p className="mt-1.5 text-[12px] leading-relaxed text-muted-foreground">{s.blurb}</p>
              <div className="mt-2 text-[10px] uppercase tracking-wider text-muted-foreground">
                {CATEGORY_LABELS[s.category] ?? s.category}
              </div>
            </a>
          ))}
        </div>
      </section>

      <p className="border-t border-border pt-6 text-center text-[12px] text-muted-foreground">
        This desk links out to original publishers. Practica stores titles and exam tips only — not full
        article copies. Keep reading widely; this page is your compass, not the whole map.
      </p>
    </div>
  );
}
