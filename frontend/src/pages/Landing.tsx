import { Link, useNavigate, useLocation } from "react-router-dom";
import { ArrowRight, Zap, Target, BarChart3, Brain, Check, Activity } from "lucide-react";
import { useEffect } from "react";
import Navbar from "@/components/practica/Navbar";
import { PracticaMark } from "@/components/practica/PracticaLogo";
import { StatusBadge } from "@/components/practica/Badges";
import { COMING_SOON_EXAMS, examLabel, useExams } from "@/hooks/useExams";
import { saveExamCode } from "@/hooks/useSelectedExam";
import { useAuth } from "@/context/auth-context";

const features = [
  { icon: Zap, title: "Topic-wise drilling", body: "Hammer one weak topic at a time. No more aimless scrolling through 1,200-page PDFs." },
  { icon: Target, title: "Real exam simulation", body: "Full mocks with the exact pattern, timing and negative-marking of UPSC, SSC and IBPS." },
  { icon: Activity, title: "Weakness tracking", body: "Every wrong answer feeds a model that surfaces what you actually need to revise." },
  { icon: BarChart3, title: "Honest analytics", body: "Accuracy curves, time-per-question, subject heatmaps. Know exactly where you stand." },
  { icon: Brain, title: "Spaced revision", body: "Questions you got wrong come back at the right interval. Forgetting curve, defeated." },
  { icon: Check, title: "Built for daily use", body: "Sub-second loads, keyboard shortcuts, dark UI. Designed for 4-hour study sessions." },
];

export default function Landing() {
  const nav = useNavigate();
  const { hash } = useLocation();
  const { accessToken } = useAuth();
  const { data: apiExams = [] } = useExams();
  const liveExams = apiExams.filter((e) => e.is_live);
  const examCards = [
    ...liveExams,
    ...COMING_SOON_EXAMS.filter((soon) => !apiExams.some((e) => e.code === soon.code)),
  ];

  useEffect(() => {
    if (!hash) return;
    const id = hash.replace("#", "");
    const el = document.getElementById(id);
    if (el) el.scrollIntoView({ behavior: "smooth", block: "start" });
  }, [hash]);

  function onExamClick(code: string, live: boolean) {
    if (!live) return;
    saveExamCode(code);
    if (!accessToken) {
      nav("/login", { state: { from: "/app/exams", examHint: code } });
      return;
    }
    nav("/app/exams");
  }

  return (
    <div className="min-h-screen bg-background">
      <Navbar />

      {/* HERO */}
      <section className="relative overflow-hidden border-b border-border">
        <div className="absolute inset-0 bg-grid opacity-40 [mask-image:radial-gradient(ellipse_at_center,black_20%,transparent_70%)]" />
        <div className="relative mx-auto max-w-[1400px] px-4 py-20 md:px-6 md:py-28">
          <div className="mx-auto max-w-3xl text-center">
            <div className="mb-6 inline-flex items-center gap-2.5">
              <PracticaMark className="h-10 w-10" />
              <span className="text-2xl font-semibold tracking-tight md:text-3xl">Practica</span>
            </div>
            <div className="mb-6 inline-flex items-center gap-2 rounded-full border border-border bg-secondary/60 px-3 py-1 text-[12px] text-muted-foreground">
              <span className="dot bg-primary animate-pulse-soft" />
              Built by aspirants, for aspirants
            </div>
            <h1 className="text-balance text-4xl font-semibold tracking-tight md:text-6xl">
              Practice smarter for <span className="text-primary">government exams</span>.
            </h1>
            <p className="mx-auto mt-5 max-w-xl text-balance text-base text-muted-foreground md:text-lg">
            Practica is a platform for UPSC, SSC, Banking, Railways, Teaching, GATE, JEE and NEET. Drill topics, simulate exams, track weaknesses — all in one fast workspace.
            </p>
            <div className="mt-8 flex items-center justify-center gap-3">
              <Link
                to="/signup"
                className="inline-flex items-center gap-1.5 rounded-md bg-primary px-4 py-2.5 text-[13px] font-semibold text-primary-foreground transition-all hover:bg-primary/90 glow-primary"
              >
                Start practicing — free <ArrowRight className="h-3.5 w-3.5" />
              </Link>
              <Link to="/pricing" className="rounded-md border border-border px-4 py-2.5 text-[13px] font-medium hover:bg-secondary">
                See pricing
              </Link>
            </div>
            <div className="mt-6 flex items-center justify-center gap-6 text-[12px] text-muted-foreground">
              <span className="font-mono">{liveExams.reduce((n, e) => n + (e.question_count || 0), 0).toLocaleString()}+ questions</span>
              <span>·</span>
              <span className="font-mono">{liveExams.length || "—"} exams live</span>
              <span>·</span>
              <span className="font-mono">No credit card</span>
            </div>
          </div>

          {/* Product preview */}
          <div className="mx-auto mt-16 max-w-5xl">
            <div className="rounded-xl border border-border bg-card shadow-2xl">
              <div className="flex items-center gap-1.5 border-b border-border px-3 py-2">
                <div className="h-2.5 w-2.5 rounded-full bg-destructive/60" />
                <div className="h-2.5 w-2.5 rounded-full bg-warning/60" />
                <div className="h-2.5 w-2.5 rounded-full bg-success/60" />
                <span className="ml-2 font-mono text-[11px] text-muted-foreground">practica.app/practice</span>
              </div>
              <div className="grid grid-cols-12 gap-0">
                <div className="col-span-8 border-r border-border p-6">
                  <div className="mb-3 flex items-center gap-2">
                    <span className="rounded bg-success/10 px-1.5 py-0.5 text-[10px] font-semibold uppercase text-success border border-success/30">Easy</span>
                    <span className="text-[11px] text-muted-foreground">Polity · Fundamental Rights</span>
                  </div>
                  <h3 className="text-[15px] font-medium leading-relaxed">
                    Which Article of the Indian Constitution abolishes 'Untouchability' and forbids its practice in any form?
                  </h3>
                  <div className="mt-5 space-y-2">
                    {["Article 14", "Article 15", "Article 17", "Article 21"].map((o, i) => (
                      <div
                        key={o}
                        className={`flex items-center gap-3 rounded-md border px-3 py-2.5 text-[13px] ${
                          i === 2 ? "border-primary/50 bg-primary/10" : "border-border"
                        }`}
                      >
                        <span className="kbd">{String.fromCharCode(65 + i)}</span>
                        {o}
                      </div>
                    ))}
                  </div>
                </div>
                <div className="col-span-4 p-4">
                  <div className="mb-3 flex items-center justify-between">
                    <span className="text-[11px] font-medium text-muted-foreground">QUESTIONS</span>
                    <span className="font-mono text-[11px] text-warning">12:42</span>
                  </div>
                  <div className="grid grid-cols-5 gap-1.5">
                    {Array.from({ length: 25 }).map((_, i) => (
                      <div
                        key={i}
                        className={`grid aspect-square place-items-center rounded text-[11px] font-mono ${
                          i < 8 ? "bg-success/20 text-success" :
                          i === 8 ? "bg-primary text-primary-foreground" :
                          i < 11 ? "bg-warning/20 text-warning" :
                          "bg-secondary text-muted-foreground"
                        }`}
                      >
                        {i + 1}
                      </div>
                    ))}
                  </div>
                  <div className="mt-4 space-y-1.5 text-[11px]">
                    <div className="flex items-center gap-2"><span className="dot bg-success" /> Answered <span className="ml-auto font-mono">8</span></div>
                    <div className="flex items-center gap-2"><span className="dot bg-warning" /> Marked <span className="ml-auto font-mono">3</span></div>
                    <div className="flex items-center gap-2"><span className="dot bg-muted-foreground" /> Unseen <span className="ml-auto font-mono">14</span></div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* FEATURES */}
      <section id="features" className="border-b border-border py-20">
        <div className="mx-auto max-w-[1400px] px-4 md:px-6">
          <div className="mb-12 max-w-2xl">
            <div className="text-[12px] font-medium uppercase tracking-wider text-primary">Features</div>
            <h2 className="mt-2 text-3xl font-semibold tracking-tight md:text-4xl">Everything you need. Nothing you don't.</h2>
          </div>
          <div className="grid gap-px rounded-xl border border-border bg-border md:grid-cols-2 lg:grid-cols-3 overflow-hidden">
            {features.map((f) => (
              <div key={f.title} className="bg-card p-6">
                <div className="mb-4 grid h-9 w-9 place-items-center rounded-md border border-border bg-secondary">
                  <f.icon className="h-4 w-4 text-primary" />
                </div>
                <h3 className="text-[15px] font-semibold">{f.title}</h3>
                <p className="mt-1.5 text-[13px] leading-relaxed text-muted-foreground">{f.body}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* EXAMS */}
      <section id="exams" className="border-b border-border py-20">
        <div className="mx-auto max-w-[1400px] px-4 md:px-6">
          <div className="mb-10 flex items-end justify-between">
            <div>
              <div className="text-[12px] font-medium uppercase tracking-wider text-primary">Exams</div>
              <h2 className="mt-2 text-3xl font-semibold tracking-tight md:text-4xl">One platform. Every exam.</h2>
            </div>
            <Link to="/signup" className="hidden text-[13px] text-muted-foreground hover:text-foreground md:block">
              Browse all exams →
            </Link>
          </div>
          <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-4">
            {examCards.map((e) => {
              const live = Boolean(e.is_live);
              return (
              <button
                key={e.id}
                type="button"
                disabled={!live}
                onClick={() => onExamClick(e.code, live)}
                className="group rounded-lg border border-border bg-card p-4 text-left transition-all hover:border-primary/40 hover:bg-primary/5 disabled:cursor-not-allowed disabled:opacity-70"
              >
                <div className="mb-3 flex items-start justify-between">
                  <div className="grid h-9 w-9 place-items-center rounded-md bg-secondary font-mono text-[11px] font-bold text-muted-foreground group-hover:bg-primary/15 group-hover:text-primary">
                    {examLabel(e).slice(0, 4)}
                  </div>
                  <StatusBadge status={live ? "available" : "coming-soon"} />
                </div>
                <div className="text-[14px] font-semibold">{e.name}</div>
                <div className="mt-0.5 text-[11px] text-muted-foreground">{e.category || e.description}</div>
                <div className="mt-4 flex items-center justify-between border-t border-border pt-3 text-[11px] text-muted-foreground">
                  <span className="font-mono">
                    {live && (e.question_count ?? 0) > 0 ? `${(e.question_count ?? 0).toLocaleString()} Qs` : live ? "Catalogue" : "Soon"}
                  </span>
                  <span className="font-mono">{e.category || ""}</span>
                </div>
              </button>
              );
            })}
          </div>
        </div>
      </section>

      {/* PRICING TEASER */}
      <section className="border-b border-border py-20">
        <div className="mx-auto max-w-3xl px-4 text-center md:px-6">
          <h2 className="text-3xl font-semibold tracking-tight md:text-4xl">Simple, honest pricing.</h2>
          <p className="mt-3 text-muted-foreground">Free forever for topic practice. Upgrade for full mocks and analytics.</p>
          <Link to="/pricing" className="mt-6 inline-flex items-center gap-1.5 rounded-md bg-primary px-4 py-2.5 text-[13px] font-semibold text-primary-foreground hover:bg-primary/90">
            See plans <ArrowRight className="h-3.5 w-3.5" />
          </Link>
        </div>
      </section>

      <footer className="py-10">
        <div className="mx-auto flex max-w-[1400px] flex-col items-center justify-between gap-4 px-4 md:flex-row md:px-6">
          <div className="flex items-center gap-2 text-[12px] text-muted-foreground">
            <PracticaMark className="h-5 w-5" />
            Practica © {new Date().getFullYear()} — Your prep buddy.
          </div>
          <div className="flex gap-5 text-[12px] text-muted-foreground">
            <a href="#" className="hover:text-foreground">Privacy</a>
            <a href="#" className="hover:text-foreground">Terms</a>
            <a href="#" className="hover:text-foreground">Contact</a>
          </div>
        </div>
      </footer>
    </div>
  );
}
