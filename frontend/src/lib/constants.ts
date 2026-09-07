function normalizeApiUrl(raw: string) {
  const trimmed = raw.replace(/\/+$/, "");
  return trimmed.endsWith("/api/v1") ? trimmed : `${trimmed}/api/v1`;
}

export const API_URL = normalizeApiUrl(import.meta.env.VITE_API_URL ?? "http://127.0.0.1:8000/api/v1");

export const LS_ACCESS = "practica_access_token";
export const LS_REFRESH = "practica_refresh_token";
export const LS_EXAM_CODE = "practica_selected_exam_code";
