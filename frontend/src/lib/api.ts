import axios, { AxiosError } from "axios";
import { API_URL, LS_ACCESS, LS_REFRESH } from "./constants";

export const api = axios.create({
  baseURL: API_URL,
  timeout: 25000,
  headers: { Accept: "application/json" },
});

export function attachAuth(accessToken: string | null) {
  if (!accessToken) {
    api.defaults.headers.common.Authorization = "";
    return;
  }
  api.defaults.headers.common.Authorization = `Bearer ${accessToken}`;
}

/** Call after hydration from localStorage. */
export function readStoredTokens() {
  const access = localStorage.getItem(LS_ACCESS);
  attachAuth(access);
  return {
    access,
    refresh: localStorage.getItem(LS_REFRESH),
  };
}

export function persistTokens(access: string | null, refresh: string | null) {
  if (access) localStorage.setItem(LS_ACCESS, access);
  else localStorage.removeItem(LS_ACCESS);
  if (refresh) localStorage.setItem(LS_REFRESH, refresh);
  else localStorage.removeItem(LS_REFRESH);
  attachAuth(access);
}

export async function refreshAccess(): Promise<boolean> {
  const refresh = localStorage.getItem(LS_REFRESH);
  if (!refresh) return false;
  try {
    const { data } = await axios.post<{ access_token: string; refresh_token: string }>(`${API_URL}/auth/refresh`, {
      refresh_token: refresh,
    });
    persistTokens(data.access_token, data.refresh_token);
    return true;
  } catch {
    persistTokens(null, null);
    return false;
  }
}

api.interceptors.response.use(
  (r) => r,
  async (error: AxiosError) => {
    const status = error.response?.status;
    const original = error.config;
    if (status === 401 && original && !(original as { _retry?: boolean })._retry) {
      (original as { _retry?: boolean })._retry = true;
      const ok = await refreshAccess();
      if (ok) return api.request(original);
    }
    return Promise.reject(error);
  }
);
