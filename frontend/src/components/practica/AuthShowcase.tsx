import { BarChart3, Target, Zap, CheckCircle2 } from "lucide-react";
import { Logo } from "@/components/practica/Navbar";

const highlights = [
  { icon: Zap, title: "Timed topic drills", body: "Practice under real exam pacing with instant explanations." },
  { icon: Target, title: "Syllabus-wide plans", body: "Target practice builds sets that cover every subject in proportion." },
  { icon: BarChart3, title: "Progress you can trust", body: "See coverage circles and accuracy per exam — not vanity streaks." },
];

export default function AuthShowcase({
  headline = "Practice that respects your calendar.",
  sub = "Pick a plan, unlock a catalogue, and start drilling the same day.",
}: {
  headline?: string;
  sub?: string;
}) {
  return (
    <div className="relative hidden border-r border-border bg-surface-1 lg:block">
      <div className="absolute inset-0 bg-grid opacity-40 [mask-image:radial-gradient(ellipse_at_top_left,black_15%,transparent_65%)]" />
      <div className="absolute -right-16 top-24 h-64 w-64 rounded-full bg-primary/15 blur-3xl" />
      <div className="absolute bottom-20 left-10 h-40 w-40 rounded-full bg-primary/10 blur-2xl" />

      <div className="relative flex h-full flex-col justify-between p-10">
        <Logo />

        <div className="space-y-8">
          <div className="space-y-3">
            <div className="font-mono text-[12px] text-primary">// exam-ready habits</div>
            <h2 className="max-w-md text-balance text-3xl font-semibold leading-snug tracking-tight">{headline}</h2>
            <p className="max-w-sm text-[14px] text-muted-foreground">{sub}</p>
          </div>

          <div className="space-y-3">
            {highlights.map((h) => (
              <div
                key={h.title}
                className="flex gap-3 rounded-lg border border-border/80 bg-card/80 p-3 backdrop-blur-sm transition-colors hover:border-primary/35 hover:bg-primary/5"
              >
                <div className="grid h-9 w-9 shrink-0 place-items-center rounded-md bg-primary/15 text-primary">
                  <h.icon className="h-4 w-4" />
                </div>
                <div>
                  <div className="text-[13px] font-semibold">{h.title}</div>
                  <p className="mt-0.5 text-[12px] leading-relaxed text-muted-foreground">{h.body}</p>
                </div>
              </div>
            ))}
          </div>

          <div className="rounded-xl border border-primary/25 bg-primary/10 p-4">
            <div className="flex items-center gap-2 text-[12px] font-semibold text-primary">
              <CheckCircle2 className="h-3.5 w-3.5" /> What you unlock
            </div>
            <ul className="mt-2 space-y-1.5 text-[12px] text-muted-foreground">
              <li>· Full subject catalogue for your exam</li>
              <li>· Mocks, notes, and analytics</li>
              <li>· Target practice by days left & pace</li>
            </ul>
          </div>
        </div>

        <p className="font-mono text-[11px] text-muted-foreground">Practica · government exam prep</p>
      </div>
    </div>
  );
}
