import { useEffect, useRef, useState } from "react";
import { useNavigate, useSearchParams } from "react-router-dom";
import { toast } from "sonner";
import axios from "axios";
import { API_URL } from "@/lib/constants";
import { useAuth } from "@/context/auth-context";
import type { TokenPair } from "@/types/api";

export default function LoginGoogleCallback() {
  const [params] = useSearchParams();
  const nav = useNavigate();
  const { setTokens } = useAuth();
  const [msg, setMsg] = useState("Signing you in…");
  const handled = useRef(false);

  useEffect(() => {
    async function run() {
      const code = params.get("code");
      const redirect = `${window.location.origin}/login/google/callback`;
      if (!code || handled.current) return;
      handled.current = true;
      try {
        const { data } = await axios.post<TokenPair>(`${API_URL}/auth/google/exchange`, {
          code,
          redirect_uri: redirect,
        });
        setTokens(data);
        toast.success("Signed in with Google");
        nav("/app", { replace: true });
      } catch (e: unknown) {
        const detail = (e as { response?: { data?: { detail?: string } } }).response?.data?.detail;
        const msg =
          typeof detail === "string"
            ? detail
            : "Google sign-in failed. Check OAuth client IDs, redirect URI, and backend env.";
        setMsg(msg);
        toast.error(msg);
        setTimeout(() => nav("/login", { replace: true }), 2000);
      }
    }
    void run();
  }, [nav, params, setTokens]);

  return (
    <div className="flex min-h-screen items-center justify-center bg-background px-6 text-[13px] text-muted-foreground">
      <p>{msg}</p>
    </div>
  );
}
