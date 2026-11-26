/**
 * Access/refresh JWTs are stored in localStorage (see persistTokens).
 * Tradeoff: XSS can steal tokens. httpOnly cookies need CSRF + SameSite and a
 * coordinated backend Set-Cookie. Deferred until HTTPS and a single API origin
 * are guaranteed in production.
 */
import { createContext, useCallback, useContext, useEffect, useMemo, useState, type ReactNode } from "react";

import { api, attachAuth, persistTokens, readStoredTokens, refreshAccess } from "@/lib/api";

import { LS_ACCESS, LS_REFRESH } from "@/lib/constants";

import type { Me, TokenPair } from "@/types/api";



type AuthState = {

  accessToken: string | null;

  refreshToken: string | null;

  user: Me | null;

  loading: boolean;

  setUser: (u: Me | null) => void;

  setTokens: (pair: TokenPair | null) => void;

  logout: () => void;

  fetchMe: () => Promise<void>;

};



const AuthContext = createContext<AuthState | null>(null);



export function AuthProvider({ children }: { children: ReactNode }) {

  const [accessToken, setAccessToken] = useState<string | null>(() =>

    typeof window !== "undefined" ? localStorage.getItem(LS_ACCESS) : null

  );

  const [refreshToken, setRefreshToken] = useState<string | null>(() =>

    typeof window !== "undefined" ? localStorage.getItem(LS_REFRESH) : null

  );

  const [user, setUser] = useState<Me | null>(null);

  const [loading, setLoading] = useState(true);



  const setTokens = useCallback((pair: TokenPair | null) => {

    if (!pair) {

      setAccessToken(null);

      setRefreshToken(null);

      persistTokens(null, null);

      return;

    }

    setAccessToken(pair.access_token);

    setRefreshToken(pair.refresh_token);

    persistTokens(pair.access_token, pair.refresh_token);

    attachAuth(pair.access_token);

  }, []);



  const logout = useCallback(() => {

    setUser(null);

    setTokens(null);

  }, [setTokens]);



  const fetchMe = useCallback(async () => {

    const storedAccess = localStorage.getItem(LS_ACCESS);

    const storedRefresh = localStorage.getItem(LS_REFRESH);

    if (!storedAccess && !storedRefresh) {

      setUser(null);

      return;

    }



    const loadProfile = async () => {

      const { data } = await api.get<Me>("/me");

      setUser(data);

      setAccessToken(localStorage.getItem(LS_ACCESS));

      setRefreshToken(localStorage.getItem(LS_REFRESH));

    };



    try {

      await loadProfile();

    } catch {

      const refreshed = await refreshAccess();

      if (refreshed) {

        try {

          await loadProfile();

          return;

        } catch {

          /* fall through */

        }

      }

      if (!localStorage.getItem(LS_REFRESH)) {

        setUser(null);

        setTokens(null);

      }

    }

  }, [setTokens]);



  useEffect(() => {

    let cancelled = false;



    async function bootstrap() {

      const { access, refresh } = readStoredTokens();

      setAccessToken(access);

      setRefreshToken(refresh);



      if (!access && refresh) {

        await refreshAccess();

        setAccessToken(localStorage.getItem(LS_ACCESS));

        setRefreshToken(localStorage.getItem(LS_REFRESH));

      }



      if (!cancelled) {

        setLoading(false);

      }

    }



    void bootstrap();

    return () => {

      cancelled = true;

    };

  }, []);



  useEffect(() => {

    if (loading) return;

    void fetchMe();

  }, [loading, fetchMe]);



  const value = useMemo<AuthState>(

    () => ({

      accessToken,

      refreshToken,

      user,

      loading,

      setUser,

      setTokens,

      logout,

      fetchMe,

    }),

    [accessToken, refreshToken, user, loading, setTokens, logout, fetchMe]

  );



  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;

}



export function useAuth() {

  const ctx = useContext(AuthContext);

  if (!ctx) throw new Error("useAuth must be used inside AuthProvider");

  return ctx;

}

