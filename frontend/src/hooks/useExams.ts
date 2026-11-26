import { useQuery } from "@tanstack/react-query";
import { api } from "@/lib/api";
import type { ExamDto } from "@/types/api";

export const COMING_SOON_EXAMS: ExamDto[] = [
  {
    id: "coming-rpsc-1",
    code: "rpsc_grade1",
    name: "RPSC Grade 1",
    description: "School Lecturer",
    is_live: false,
    short_label: "RPSC",
    category: "State",
  },
  {
    id: "coming-rpsc-2",
    code: "rpsc_grade2",
    name: "RPSC Grade 2",
    description: "Senior Teacher",
    is_live: false,
    short_label: "RPSC",
    category: "State",
  },
  {
    id: "coming-cds",
    code: "cds",
    name: "CDS",
    description: "Combined Defence Services",
    is_live: false,
    short_label: "CDS",
    category: "Defence",
  },
];

export function examLabel(exam: Pick<ExamDto, "short_label" | "code">): string {
  return (exam.short_label || exam.code || "EXAM").replace(/_/g, " ").toUpperCase();
}

export function useExams(options?: { liveOnly?: boolean }) {
  const liveOnly = options?.liveOnly ?? false;
  return useQuery({
    queryKey: ["exams"],
    queryFn: async () => {
      const { data } = await api.get<ExamDto[]>("/exams");
      return data;
    },
    select: (rows) => (liveOnly ? rows.filter((e) => e.is_live) : rows),
    staleTime: 60_000,
  });
}

export function useLiveExams() {
  return useExams({ liveOnly: true });
}
