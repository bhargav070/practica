export type TokenPair = { access_token: string; refresh_token: string; token_type?: string };

export type Me = {
  id: string;
  email: string;
  full_name: string;
  streak_count: number;
  tier?: "free" | "paid" | "premium" | string;
  premium_all_exams: boolean;
  entitled_exam_codes: string[];
  avatar_url?: string | null;
  bio?: string;
  headline?: string;
  education?: {
    school: string;
    degree: string;
    field: string;
    start_year: string;
    end_year: string;
    description: string;
  }[];
  experience?: {
    title: string;
    organization: string;
    start_year: string;
    end_year: string;
    description: string;
  }[];
  xp?: number;
  stars?: number;
  star_title?: string;
  next_star_xp?: number | null;
  questions_answered?: number;
  correct_answers?: number;
  tests_completed?: number;
  avg_accuracy_pct?: number;
};

export type ExamDto = {
  id: string;
  code: string;
  name: string;
  description: string;
  is_live: boolean;
  access_level?: "full" | "free" | "locked" | string;
  is_locked?: boolean;
  short_label?: string;
  category?: string;
  question_count?: number;
  topic_count?: number;
};

export type SubjectDto = {
  id: string;
  name: string;
  question_count: number;
  topic_count: number;
  attempted_count?: number;
  progress_pct?: number;
  avg_accuracy_pct?: number | null;
  is_locked?: boolean;
  exam_code?: string;
};

export type TopicDto = {
  id: string;
  name: string;
  question_count: number;
  difficulty: string;
  attempted_count?: number;
  progress_pct?: number;
  avg_accuracy_pct?: number | null;
  is_locked?: boolean;
};


export type TestQuestionDto = {
  id: string;
  question_text: string;
  option_a: string;
  option_b: string;
  option_c: string;
  option_d: string;
  question_text_hi?: string;
  option_a_hi?: string;
  option_b_hi?: string;
  option_c_hi?: string;
  option_d_hi?: string;
  tags?: string[];
  source_type?: string;
  year?: number | null;
  is_pyq?: boolean;
  appeared_in?: string;
};

export type TestPayload = { test_id: string; time_limit_sec: number; test_kind?: string; questions: TestQuestionDto[] };

export type MockTestItem = {
  id: string;
  name: string;
  exam_code: string;
  num_questions: number;
  time_limit_sec: number;
  description: string;
};

export type SubmitResult = {
  attempt_id: string;
  test_id?: string | null;
  test_kind?: string;
  subject_id?: string | null;
  subject_name?: string | null;
  score: number;
  correct_count: number;
  incorrect_count: number;
  accuracy_pct: number;
  weak_topics: { topic_id: string; topic_name?: string; subject_id?: string; subject_name?: string; accuracy_pct: number }[];
  detailed: {
    question_id: string;
    question_text?: string;
    option_a?: string;
    option_b?: string;
    option_c?: string;
    option_d?: string;
    question_text_hi?: string;
    option_a_hi?: string;
    option_b_hi?: string;
    option_c_hi?: string;
    option_d_hi?: string;
    selected_option?: string | null;
    is_correct: boolean;
    correct_option: string;
    explanation: string;
    explanation_hi?: string;
    tags?: string[];
    source_type?: string;
    year?: number | null;
    is_pyq?: boolean;
    appeared_in?: string;
  }[];
  target?: {
    plan_id: string;
    plan_name: string;
    set_index: number;
    set_label: string;
    set_status?: string | null;
    unlocked_next: boolean;
    next_set_index?: number | null;
    unlock_threshold_pct: number;
    plan_status: string;
  } | null;
};


export type HistoryItem = { attempt_id: string; test_id: string; score: number; accuracy_pct: number; submitted_at: string };

export type PlanItem = { sku: string; title: string; amount_inr: number; amount_paise: number; description: string };

export type SubscriptionState = {
  sku: string;
  status: string;
  tier?: string;
  premium_all_exams: boolean;
  entitled_exam_codes: string[];
};

export type CheckoutCreateResponse = {
  checkout_id: string;
  provider: "razorpay" | "mock" | string;
  key_id: string;
  order_id: string;
  amount_paise: number;
  currency: string;
  sku: string;
  exam_code?: string | null;
  purpose: string;
  prefill: { name?: string; email?: string };
  mock_payment?: Record<string, unknown> | null;
};

export type CheckoutVerifyResponse = {
  kind: "signup" | "purchase" | string;
  access_token?: string | null;
  refresh_token?: string | null;
  token_type?: string | null;
  sku?: string | null;
  status?: string | null;
  premium_all_exams?: boolean | null;
  entitled_exam_codes?: string[] | null;
};

export type {
  NoteBlock,
  NoteDiagramEdge,
  NoteDiagramNode,
  NoteTimelineItem,
  TopicNote,
  TopicNoteSummary,
} from "@/types/notes";
