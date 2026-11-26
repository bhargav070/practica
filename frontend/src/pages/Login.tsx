import { Link, useLocation, useNavigate } from "react-router-dom";
import { Logo } from "@/components/practica/Navbar";
import AuthShowcase from "@/components/practica/AuthShowcase";
import { useState } from "react";
import { toast } from "sonner";
import axios from "axios";
import { API_URL } from "@/lib/constants";
import { api } from "@/lib/api";
import { useAuth } from "@/context/auth-context";
import type { TokenPair } from "@/types/api";
import { saveExamCode } from "@/hooks/useSelectedExam";

export default function Login() {
  const nav = useNavigate();
  const loc = useLocation();
  const { setTokens } = useAuth();
  const [loading, setLoading] = useState(false);
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");

  const googleRedirectUri = `${window.location.origin}/login/google/callback`;

  // async function startGoogle() {
  //   setLoading(true);
  //   try {
  //     const { data } = await axios.get<{ url: string }>(`${API_URL}/auth/google/url`, {
  //       params: { redirect_uri: googleRedirectUri },
  //     });
  //     window.location.href = data.url;
  //   } catch {
  //     toast.error("Google login not configured or redirect URI denied.");
  //     setLoading(false);
  //   }
  // }

  async function startGoogle() {
    setLoading(true);
    try {
      const { data } = await axios.get<{ url: string }>(`${API_URL}/auth/google/url`, {
        params: { redirect_uri: googleRedirectUri },
      });
      window.location.href = data.url;
    } catch {
      toast.error("Google login not configured or redirect URI denied.");
      setLoading(false);
    }
  }

  return (
    <div className="grid min-h-screen lg:grid-cols-2">
      <AuthShowcase />

      <div className="flex items-center justify-center bg-background p-6">
        <form
          onSubmit={async (e) => {
            e.preventDefault();
            setLoading(true);
            try {
              const { data } = await api.post<TokenPair>("/auth/login", { email, password });
              setTokens(data);
              toast.success("Welcome back");
              const st = loc.state as { from?: string; examHint?: string } | null;
              if (st?.examHint) saveExamCode(st.examHint);
              const to = st?.from ?? "/app";
              nav(to, { replace: true });
            } catch {
              toast.error("Invalid email or password");
            } finally {
              setLoading(false);
            }
          }}
          className="w-full max-w-sm space-y-5"
        >
          <div className="lg:hidden">
            <Logo />
          </div>
          <div>
            <h1 className="text-2xl font-semibold tracking-tight">Welcome back</h1>
            <p className="mt-1 text-[13px] text-muted-foreground">Sign in with email or Google.</p>
          </div>

          <button
            type="button"
            onClick={() => void startGoogle()}
            disabled={loading}
            className="flex w-full items-center justify-center gap-2 rounded-md border border-border bg-card px-3 py-2.5 text-[13px] font-medium hover:bg-secondary disabled:opacity-60"
          >
            Continue with Google
          </button>

          <div className="relative text-center text-[11px] text-muted-foreground">
            <span className="bg-background px-2">or email</span>
            <hr className="absolute left-0 right-0 top-1/2 -z-10 border-border" />
          </div>

          <div className="space-y-3">
            <div>
              <label htmlFor="login-email" className="text-[12px] font-medium text-muted-foreground">Email</label>
              <input
                id="login-email"
                type="email"
                required
                autoComplete="email"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                className="mt-1 w-full rounded-md border border-input bg-background px-3 py-2 text-[13px] outline-none ring-primary/30 focus:border-primary focus:ring-2"
              />
            </div>
            <div>
              <label htmlFor="login-password" className="text-[12px] font-medium text-muted-foreground">Password</label>
              <input
                id="login-password"
                type="password"
                required
                autoComplete="current-password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                className="mt-1 w-full rounded-md border border-input bg-background px-3 py-2 text-[13px] outline-none ring-primary/30 focus:border-primary focus:ring-2"
              />
            </div>
          </div>

          <button
            type="submit"
            disabled={loading}
            className="w-full rounded-md bg-primary px-3 py-2.5 text-[13px] font-semibold text-primary-foreground transition-colors hover:bg-primary/90 disabled:opacity-60"
          >
            {loading ? "Logging in…" : "Log in"}
          </button>

          <div className="text-center text-[12px] text-muted-foreground">
            New to Practica?{" "}
            <Link to="/signup" className="text-foreground hover:text-primary">
              Create an account
            </Link>
          </div>
        </form>
      </div>
    </div>
  );
}
