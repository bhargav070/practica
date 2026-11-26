import { useState } from "react";
import axios from "axios";
import { API_URL } from "@/lib/constants";

const KEY_STORAGE = "practica_admin_key";

type Course = {
  code: string;
  name: string;
  lifecycle_state: string;
  is_live: boolean;
  content_version: number;
};

type CourseQuestion = {
  id: string;
  subject: string;
  topic: string;
  text: string;
  quality_state: string;
  withdrawn: boolean;
  is_active: boolean;
  version_no: number;
};

type AuditRow = {
  id: string;
  action: string;
  entity_type: string;
  entity_id: string;
  from_state: string | null;
  to_state: string | null;
  created_at: string;
};

type Ready = {
  status: string;
  database: string;
  redis: string;
  redis_required: boolean;
  queue: { configured: boolean; depth: number | null };
};

function messageFrom(error: unknown) {
  if (axios.isAxiosError(error)) {
    const detail = error.response?.data?.detail;
    if (typeof detail === "string") return detail;
    if (detail && typeof detail === "object" && "message" in detail) return String(detail.message);
    if (error.response?.status === 401) return "Admin key was rejected.";
  }
  return "Request failed.";
}

export default function AdminPage() {
  const [adminKey, setAdminKey] = useState(() => sessionStorage.getItem(KEY_STORAGE) ?? "");
  const [ready, setReady] = useState<Ready | null>(null);
  const [courses, setCourses] = useState<Course[]>([]);
  const [questions, setQuestions] = useState<CourseQuestion[]>([]);
  const [selectedCourse, setSelectedCourse] = useState("");
  const [audit, setAudit] = useState<AuditRow[]>([]);
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);

  const headers = { "X-Admin-Key": adminKey };

  async function load() {
    setBusy(true);
    setError("");
    sessionStorage.setItem(KEY_STORAGE, adminKey);
    try {
      const [readyRes, courseRes, auditRes] = await Promise.all([
        axios.get<Ready>(`${API_URL.replace(/\/api\/v1$/, "")}/health/ready`),
        axios.get<Course[]>(`${API_URL}/admin/courses`, { headers }),
        axios.get<AuditRow[]>(`${API_URL}/admin/audit`, { headers }),
      ]);
      setReady(readyRes.data);
      setCourses(courseRes.data);
      setAudit(auditRes.data);
      const code = selectedCourse || courseRes.data[0]?.code || "";
      setSelectedCourse(code);
      if (code) {
        const questionRes = await axios.get<CourseQuestion[]>(`${API_URL}/admin/courses/${code}/questions`, { headers });
        setQuestions(questionRes.data);
      }
    } catch (err) {
      setError(messageFrom(err));
    } finally {
      setBusy(false);
    }
  }

  async function move(code: string, action: "review" | "publish" | "disable" | "restore" | "archive") {
    if (action === "disable" && !window.confirm(`Disable ${code}? New tests stop. A test already in progress can still be submitted.`)) {
      return;
    }
    setBusy(true);
    setError("");
    try {
      await axios.post(`${API_URL}/admin/courses/${code}/${action}`, {}, { headers });
      await load();
    } catch (err) {
      setError(messageFrom(err));
      setBusy(false);
    }
  }

  async function loadQuestions(code: string) {
    setSelectedCourse(code);
    setBusy(true);
    setError("");
    try {
      const questionRes = await axios.get<CourseQuestion[]>(`${API_URL}/admin/courses/${code}/questions`, { headers });
      setQuestions(questionRes.data);
    } catch (err) {
      setError(messageFrom(err));
    } finally {
      setBusy(false);
    }
  }

  async function withdraw(id: string) {
    if (!window.confirm("Withdraw this question from new tests?")) return;
    setBusy(true);
    setError("");
    try {
      await axios.post(`${API_URL}/admin/questions/${id}/withdraw`, {}, { headers });
      await loadQuestions(selectedCourse);
    } catch (err) {
      setError(messageFrom(err));
      setBusy(false);
    }
  }

  return (
    <main className="mx-auto min-h-screen max-w-5xl space-y-8 bg-background px-4 py-8 text-foreground">
      <header className="space-y-1">
        <h1 className="text-2xl font-semibold tracking-tight">Course controls</h1>
        <p className="text-[13px] text-muted-foreground">
          Publish, disable, restore, and withdraw. The admin key stays in this browser tab only.
        </p>
      </header>

      <form
        className="flex flex-wrap items-end gap-3"
        onSubmit={(event) => {
          event.preventDefault();
          void load();
        }}
      >
        <label className="min-w-[16rem] flex-1 text-[12px] font-medium text-muted-foreground">
          Admin key
          <input
            type="password"
            autoComplete="off"
            value={adminKey}
            onChange={(event) => setAdminKey(event.target.value)}
            className="mt-1 w-full rounded-md border border-input bg-background px-3 py-2 text-[13px] text-foreground outline-none ring-primary/30 focus:border-primary focus:ring-2"
          />
        </label>
        <button
          type="submit"
          disabled={busy || !adminKey.trim()}
          className="rounded-md bg-primary px-3 py-2 text-[13px] font-semibold text-primary-foreground disabled:opacity-60"
        >
          {busy ? "Working…" : "Load"}
        </button>
      </form>

      {error ? <p className="text-[13px] text-destructive">{error}</p> : null}

      {ready ? (
        <section className="rounded-md border border-border p-4 text-[13px]">
          <h2 className="font-medium">Readiness</h2>
          <p className="mt-2 text-muted-foreground">
            Status {ready.status}. Database {ready.database}. Redis {ready.redis}
            {ready.redis_required ? " (required)" : ""}. Task queue is not configured, so there is no queue depth.
          </p>
        </section>
      ) : null}

      {courses.length > 0 ? (
        <section className="space-y-3">
          <h2 className="text-lg font-medium">Courses</h2>
          <div className="overflow-x-auto rounded-md border border-border">
            <table className="w-full text-left text-[13px]">
              <thead className="bg-muted/50 text-muted-foreground">
                <tr>
                  <th className="px-3 py-2 font-medium">Course</th>
                  <th className="px-3 py-2 font-medium">State</th>
                  <th className="px-3 py-2 font-medium">Actions</th>
                </tr>
              </thead>
              <tbody>
                {courses.map((course) => (
                  <tr key={course.code} className="border-t border-border">
                    <td className="px-3 py-2">
                      <div className="font-medium">{course.name}</div>
                      <div className="text-muted-foreground">{course.code}</div>
                    </td>
                    <td className="px-3 py-2">
                      {course.lifecycle_state}
                      {course.is_live ? "" : " · hidden"}
                    </td>
                    <td className="px-3 py-2">
                      <div className="flex flex-wrap gap-2">
                        {(["review", "publish", "disable", "restore", "archive"] as const).map((action) => (
                          <button
                            key={action}
                            type="button"
                            disabled={busy}
                            onClick={() => void move(course.code, action)}
                            className="rounded-md border border-border px-2 py-1 capitalize hover:bg-secondary disabled:opacity-60"
                          >
                            {action}
                          </button>
                        ))}
                      </div>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </section>
      ) : null}

      {selectedCourse ? (
        <section className="space-y-3">
          <div className="flex flex-wrap items-center gap-3">
            <h2 className="text-lg font-medium">Questions</h2>
            <select
              value={selectedCourse}
              onChange={(event) => void loadQuestions(event.target.value)}
              className="rounded-md border border-input bg-background px-2 py-1 text-[13px]"
            >
              {courses.map((course) => (
                <option key={course.code} value={course.code}>
                  {course.code}
                </option>
              ))}
            </select>
          </div>
          <ul className="space-y-2">
            {questions.map((question) => (
              <li key={question.id} className="rounded-md border border-border p-3 text-[13px]">
                <p>{question.text}</p>
                <p className="mt-1 text-muted-foreground">
                  {question.subject} · {question.topic} · {question.quality_state} · v{question.version_no}
                  {question.withdrawn ? " · withdrawn" : ""}
                </p>
                <button
                  type="button"
                  disabled={busy || question.withdrawn}
                  onClick={() => void withdraw(question.id)}
                  className="mt-2 rounded-md border border-border px-2 py-1 hover:bg-secondary disabled:opacity-60"
                >
                  Withdraw
                </button>
              </li>
            ))}
          </ul>
        </section>
      ) : null}

      {audit.length > 0 ? (
        <section className="space-y-3">
          <h2 className="text-lg font-medium">Recent actions</h2>
          <ul className="space-y-1 text-[12px] text-muted-foreground">
            {audit.map((row) => (
              <li key={row.id}>
                {row.created_at} · {row.action} · {row.entity_type} {row.entity_id}
                {row.to_state ? ` → ${row.to_state}` : ""}
              </li>
            ))}
          </ul>
        </section>
      ) : null}
    </main>
  );
}
