import { useCallback, useSyncExternalStore } from "react";
import { LS_EXAM_CODE } from "@/lib/constants";

export const DEFAULT_EXAM_CODE = "upsc";

export function readExamCode(): string {
  try {
    return localStorage.getItem(LS_EXAM_CODE) ?? DEFAULT_EXAM_CODE;
  } catch {
    return DEFAULT_EXAM_CODE;
  }
}

export function saveExamCode(code: string) {
  localStorage.setItem(LS_EXAM_CODE, code.trim().toLowerCase());
  window.dispatchEvent(new Event("practica:exam-change"));
}

function subscribeExam(cb: () => void) {
  window.addEventListener("storage", cb);
  window.addEventListener("practica:exam-change", cb);
  return () => {
    window.removeEventListener("storage", cb);
    window.removeEventListener("practica:exam-change", cb);
  };
}

/** Shared selected catalogue code (exam `code`, e.g. upsc). */
export function useSelectedExam() {
  const code = useSyncExternalStore(subscribeExam, readExamCode);
  const setCode = useCallback((c: string) => saveExamCode(c), []);
  return { examCode: code, setExamCode: setCode };
}
