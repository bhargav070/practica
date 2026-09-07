import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { Avatar, AvatarFallback, AvatarImage } from "@/components/ui/avatar";
import { ProgressBar } from "@/components/practica/Progress";
import { Flame, Star, Sparkles, GraduationCap, Briefcase, Camera, Plus, Trash2 } from "lucide-react";
import { Link } from "react-router-dom";
import { useEffect, useRef, useState } from "react";
import { toast } from "sonner";
import { api } from "@/lib/api";
import type { Me, SubscriptionState } from "@/types/api";
import { useAuth } from "@/context/auth-context";
import { cn } from "@/lib/utils";

type Edu = { school: string; degree: string; field: string; start_year: string; end_year: string; description: string };
type Exp = { title: string; organization: string; start_year: string; end_year: string; description: string };

const emptyEdu = (): Edu => ({ school: "", degree: "", field: "", start_year: "", end_year: "", description: "" });
const emptyExp = (): Exp => ({ title: "", organization: "", start_year: "", end_year: "", description: "" });

export default function Profile() {
  const { user: ctxUser, fetchMe } = useAuth();
  const qc = useQueryClient();
  const fileRef = useRef<HTMLInputElement>(null);

  const { data: me } = useQuery({
    queryKey: ["me"],
    queryFn: async () => {
      const { data } = await api.get<Me>("/me");
      return data;
    },
  });
  const u = me ?? (ctxUser as Me | null);

  const { data: sub } = useQuery({
    queryKey: ["billing", "subscription"],
    queryFn: async () => {
      const { data } = await api.get<SubscriptionState>("/billing/subscription");
      return data;
    },
  });

  const [fullName, setFullName] = useState("");
  const [headline, setHeadline] = useState("");
  const [bio, setBio] = useState("");
  const [education, setEducation] = useState<Edu[]>([]);
  const [experience, setExperience] = useState<Exp[]>([]);
  const [avatarPreview, setAvatarPreview] = useState<string | null>(null);

  useEffect(() => {
    if (!u) return;
    setFullName(u.full_name ?? "");
    setHeadline(u.headline ?? "");
    setBio(u.bio ?? "");
    setEducation((u.education as Edu[])?.length ? (u.education as Edu[]) : []);
    setExperience((u.experience as Exp[])?.length ? (u.experience as Exp[]) : []);
    setAvatarPreview(u.avatar_url ?? null);
  }, [u]);

  const save = useMutation({
    mutationFn: async (payload: Record<string, unknown>) => {
      const { data } = await api.patch<Me>("/me", payload);
      return data;
    },
    onSuccess: async () => {
      toast.success("Profile updated");
      await qc.invalidateQueries({ queryKey: ["me"] });
      await fetchMe();
    },
    onError: () => toast.error("Could not save profile"),
  });

  function onPickAvatar(file: File | null) {
    if (!file) return;
    if (!file.type.startsWith("image/")) {
      toast.error("Please choose an image file");
      return;
    }
    if (file.size > 220_000) {
      toast.error("Keep avatar under ~200KB");
      return;
    }
    const reader = new FileReader();
    reader.onload = () => {
      const dataUrl = String(reader.result || "");
      setAvatarPreview(dataUrl);
      save.mutate({ avatar_url: dataUrl });
    };
    reader.readAsDataURL(file);
  }

  const stars = u?.stars ?? 0;
  const xp = u?.xp ?? 0;
  const nextXp = u?.next_star_xp;
  const xpProgress = nextXp ? Math.min(100, Math.round((xp / nextXp) * 100)) : 100;
  const initials = (u?.full_name || "U")
    .split(/\s+/)
    .filter(Boolean)
    .slice(0, 2)
    .map((s) => s[0]?.toUpperCase())
    .join("");

  return (
    <div className="space-y-6">
      <div className="overflow-hidden rounded-2xl border border-border bg-card shadow-sm">
        <div className="h-24 bg-gradient-to-r from-primary/25 via-emerald-400/15 to-teal-400/20" />
        <div className="relative px-5 pb-5 pt-0 sm:px-6">
          <div className="-mt-10 flex flex-col gap-4 sm:flex-row sm:items-end sm:justify-between">
            <div className="flex items-end gap-4">
              <div className="relative">
                <Avatar className="h-20 w-20 border-4 border-card shadow-md">
                  {avatarPreview ? <AvatarImage src={avatarPreview} alt="" /> : null}
                  <AvatarFallback className="bg-primary/20 text-lg font-semibold text-primary">{initials.slice(0, 2)}</AvatarFallback>
                </Avatar>
                <button
                  type="button"
                  onClick={() => fileRef.current?.click()}
                  className="absolute -bottom-1 -right-1 grid h-8 w-8 place-items-center rounded-full border border-border bg-background text-foreground shadow hover:bg-secondary"
                  title="Change photo"
                >
                  <Camera className="h-3.5 w-3.5" />
                </button>
                <input
                  ref={fileRef}
                  type="file"
                  accept="image/*"
                  className="hidden"
                  onChange={(e) => onPickAvatar(e.target.files?.[0] ?? null)}
                />
              </div>
              <div className="pb-1">
                <h1 className="text-2xl font-semibold tracking-tight">{u?.full_name ?? "…"}</h1>
                <p className="mt-0.5 text-[13px] text-muted-foreground">{u?.headline || "Add a headline for your public profile"}</p>
                <div className="mt-2 flex flex-wrap items-center gap-2">
                  <span className="inline-flex items-center gap-1 rounded-md border border-primary/30 bg-primary/10 px-2 py-0.5 text-[11px] font-semibold text-primary">
                    <Sparkles className="h-3 w-3" /> {u?.star_title ?? "Newcomer"}
                  </span>
                  {sub?.premium_all_exams ? (
                    <span className="rounded bg-secondary px-1.5 py-0.5 text-[10px] font-semibold uppercase">All catalogues</span>
                  ) : null}
                </div>
              </div>
            </div>
            <div className="rounded-xl border border-border bg-secondary/40 px-4 py-3">
              <div className="flex items-center gap-1">
                {Array.from({ length: 5 }).map((_, i) => (
                  <Star
                    key={i}
                    className={cn("h-4 w-4", i < stars ? "fill-warning text-warning" : "text-muted-foreground/40")}
                  />
                ))}
              </div>
              <div className="mt-1 font-mono text-[13px] font-semibold">{xp.toLocaleString()} XP</div>
              <div className="text-[11px] text-muted-foreground">
                {nextXp ? `${xp} / ${nextXp} to next star` : "Max rank reached"}
              </div>
              <ProgressBar value={xpProgress} className="mt-2" tone="warning" />
            </div>
          </div>
        </div>
      </div>

      <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-4">
        {[
          { i: Flame, l: "Streak", v: `${u?.streak_count ?? 0} days` },
          { i: Sparkles, l: "XP", v: `${xp.toLocaleString()}` },
          { i: Star, l: "Stars", v: `${stars} / 5` },
          { i: GraduationCap, l: "Practice", v: `${u?.questions_answered ?? 0} Qs · ${u?.avg_accuracy_pct ?? 0}%` },
        ].map((s) => (
          <div key={s.l} className="rounded-xl border border-border bg-card p-4 shadow-sm">
            <div className="flex items-center justify-between">
              <span className="text-[11px] uppercase tracking-wider text-muted-foreground">{s.l}</span>
              <s.i className="h-3.5 w-3.5 text-primary" />
            </div>
            <div className="mt-1.5 font-mono text-sm font-semibold leading-snug">{s.v}</div>
          </div>
        ))}
      </div>

      <div className="grid gap-6 lg:grid-cols-2">
        <div className="rounded-xl border border-border bg-card p-5 shadow-sm">
          <h3 className="text-[14px] font-semibold">Public profile</h3>
          <p className="mt-1 text-[12px] text-muted-foreground">Shown if you share Practica on other sites — no email or user id.</p>
          <div className="mt-4 space-y-3">
            <label className="block text-[12px] text-muted-foreground">
              Display name
              <input
                value={fullName}
                onChange={(e) => setFullName(e.target.value)}
                className="mt-1 w-full rounded-md border border-input bg-background px-3 py-2 text-[13px]"
              />
            </label>
            <label className="block text-[12px] text-muted-foreground">
              Headline
              <input
                value={headline}
                onChange={(e) => setHeadline(e.target.value)}
                placeholder="UPSC aspirant · Polity & History"
                className="mt-1 w-full rounded-md border border-input bg-background px-3 py-2 text-[13px]"
              />
            </label>
            <label className="block text-[12px] text-muted-foreground">
              Bio
              <textarea
                value={bio}
                onChange={(e) => setBio(e.target.value)}
                rows={4}
                placeholder="Short intro for your prep journey…"
                className="mt-1 w-full rounded-md border border-input bg-background px-3 py-2 text-[13px]"
              />
            </label>
            <button
              type="button"
              disabled={save.isPending}
              onClick={() => save.mutate({ full_name: fullName, headline, bio })}
              className="rounded-md bg-primary px-3 py-2 text-[13px] font-semibold text-primary-foreground hover:bg-primary/90 disabled:opacity-60"
            >
              Save profile
            </button>
          </div>
        </div>

        <div className="rounded-xl border border-border bg-card p-5 shadow-sm">
          <h3 className="text-[14px] font-semibold">Plan & XP</h3>
          <div className="mt-4 rounded-xl border border-primary/25 bg-gradient-to-br from-primary/10 to-transparent p-4">
            <div className="text-[14px] font-semibold">{sub?.sku ?? "free"}</div>
            <div className="mt-1 text-[12px] text-muted-foreground">
              Catalogues: {sub?.entitled_exam_codes?.length ? sub.entitled_exam_codes.join(", ").toUpperCase() : "none yet"}
            </div>
            <ProgressBar value={sub?.premium_all_exams ? 100 : sub?.entitled_exam_codes?.length ? 55 : 15} className="mt-4" />
            <p className="mt-3 text-[12px] text-muted-foreground">
              Earn XP by answering questions (+10) and correct answers (+5). High-accuracy tests grant bonus XP and unlock stars.
            </p>
          </div>
          <div className="mt-4 flex gap-2">
            <Link to="/pricing" className="rounded-md border border-border px-3 py-1.5 text-[12px] font-medium hover:bg-secondary">
              Manage plans
            </Link>
            <Link to="/app" className="rounded-md border border-border px-3 py-1.5 text-[12px] font-medium hover:bg-secondary">
              View dashboard
            </Link>
          </div>
        </div>
      </div>

      <div className="grid gap-6 lg:grid-cols-2">
        <div className="rounded-xl border border-border bg-card p-5 shadow-sm">
          <div className="flex items-center justify-between">
            <h3 className="inline-flex items-center gap-2 text-[14px] font-semibold">
              <GraduationCap className="h-4 w-4 text-primary" /> Education
            </h3>
            <button
              type="button"
              onClick={() => setEducation((prev) => [...prev, emptyEdu()])}
              className="inline-flex items-center gap-1 rounded-md border border-border px-2 py-1 text-[11px] hover:bg-secondary"
            >
              <Plus className="h-3 w-3" /> Add
            </button>
          </div>
          <div className="mt-4 space-y-4">
            {education.length === 0 ? (
              <p className="text-[13px] text-muted-foreground">Add degrees or courses you want visible on shared profiles.</p>
            ) : (
              education.map((row, idx) => (
                <div key={idx} className="space-y-2 rounded-lg border border-border/80 bg-secondary/30 p-3">
                  <div className="flex justify-end">
                    <button type="button" onClick={() => setEducation((p) => p.filter((_, i) => i !== idx))} className="text-muted-foreground hover:text-destructive">
                      <Trash2 className="h-3.5 w-3.5" />
                    </button>
                  </div>
                  <input placeholder="School / Institute" value={row.school} onChange={(e) => setEducation((p) => p.map((r, i) => (i === idx ? { ...r, school: e.target.value } : r)))} className="w-full rounded-md border border-input bg-background px-2.5 py-1.5 text-[12px]" />
                  <div className="grid grid-cols-2 gap-2">
                    <input placeholder="Degree" value={row.degree} onChange={(e) => setEducation((p) => p.map((r, i) => (i === idx ? { ...r, degree: e.target.value } : r)))} className="rounded-md border border-input bg-background px-2.5 py-1.5 text-[12px]" />
                    <input placeholder="Field" value={row.field} onChange={(e) => setEducation((p) => p.map((r, i) => (i === idx ? { ...r, field: e.target.value } : r)))} className="rounded-md border border-input bg-background px-2.5 py-1.5 text-[12px]" />
                  </div>
                  <div className="grid grid-cols-2 gap-2">
                    <input placeholder="Start year" value={row.start_year} onChange={(e) => setEducation((p) => p.map((r, i) => (i === idx ? { ...r, start_year: e.target.value } : r)))} className="rounded-md border border-input bg-background px-2.5 py-1.5 text-[12px]" />
                    <input placeholder="End year" value={row.end_year} onChange={(e) => setEducation((p) => p.map((r, i) => (i === idx ? { ...r, end_year: e.target.value } : r)))} className="rounded-md border border-input bg-background px-2.5 py-1.5 text-[12px]" />
                  </div>
                  <textarea placeholder="Notes" value={row.description} onChange={(e) => setEducation((p) => p.map((r, i) => (i === idx ? { ...r, description: e.target.value } : r)))} rows={2} className="w-full rounded-md border border-input bg-background px-2.5 py-1.5 text-[12px]" />
                </div>
              ))
            )}
            <button
              type="button"
              disabled={save.isPending}
              onClick={() => save.mutate({ education })}
              className="rounded-md bg-primary px-3 py-2 text-[13px] font-semibold text-primary-foreground hover:bg-primary/90 disabled:opacity-60"
            >
              Save education
            </button>
          </div>
        </div>

        <div className="rounded-xl border border-border bg-card p-5 shadow-sm">
          <div className="flex items-center justify-between">
            <h3 className="inline-flex items-center gap-2 text-[14px] font-semibold">
              <Briefcase className="h-4 w-4 text-primary" /> Experience
            </h3>
            <button
              type="button"
              onClick={() => setExperience((prev) => [...prev, emptyExp()])}
              className="inline-flex items-center gap-1 rounded-md border border-border px-2 py-1 text-[11px] hover:bg-secondary"
            >
              <Plus className="h-3 w-3" /> Add
            </button>
          </div>
          <div className="mt-4 space-y-4">
            {experience.length === 0 ? (
              <p className="text-[13px] text-muted-foreground">Internships, jobs, or teaching roles you want listed publicly.</p>
            ) : (
              experience.map((row, idx) => (
                <div key={idx} className="space-y-2 rounded-lg border border-border/80 bg-secondary/30 p-3">
                  <div className="flex justify-end">
                    <button type="button" onClick={() => setExperience((p) => p.filter((_, i) => i !== idx))} className="text-muted-foreground hover:text-destructive">
                      <Trash2 className="h-3.5 w-3.5" />
                    </button>
                  </div>
                  <input placeholder="Title" value={row.title} onChange={(e) => setExperience((p) => p.map((r, i) => (i === idx ? { ...r, title: e.target.value } : r)))} className="w-full rounded-md border border-input bg-background px-2.5 py-1.5 text-[12px]" />
                  <input placeholder="Organization" value={row.organization} onChange={(e) => setExperience((p) => p.map((r, i) => (i === idx ? { ...r, organization: e.target.value } : r)))} className="w-full rounded-md border border-input bg-background px-2.5 py-1.5 text-[12px]" />
                  <div className="grid grid-cols-2 gap-2">
                    <input placeholder="Start year" value={row.start_year} onChange={(e) => setExperience((p) => p.map((r, i) => (i === idx ? { ...r, start_year: e.target.value } : r)))} className="rounded-md border border-input bg-background px-2.5 py-1.5 text-[12px]" />
                    <input placeholder="End year" value={row.end_year} onChange={(e) => setExperience((p) => p.map((r, i) => (i === idx ? { ...r, end_year: e.target.value } : r)))} className="rounded-md border border-input bg-background px-2.5 py-1.5 text-[12px]" />
                  </div>
                  <textarea placeholder="Description" value={row.description} onChange={(e) => setExperience((p) => p.map((r, i) => (i === idx ? { ...r, description: e.target.value } : r)))} rows={2} className="w-full rounded-md border border-input bg-background px-2.5 py-1.5 text-[12px]" />
                </div>
              ))
            )}
            <button
              type="button"
              disabled={save.isPending}
              onClick={() => save.mutate({ experience })}
              className="rounded-md bg-primary px-3 py-2 text-[13px] font-semibold text-primary-foreground hover:bg-primary/90 disabled:opacity-60"
            >
              Save experience
            </button>
          </div>
        </div>
      </div>
    </div>
  );
}
