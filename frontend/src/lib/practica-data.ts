// Mock data for Practica — replace with API/Lovable Cloud later.

export type ExamStatus = "available" | "coming-soon";

export interface Exam {
  id: string;
  code: string;
  name: string;
  fullName: string;
  status: ExamStatus;
  category: string;
  questions: number;
  aspirants: string;
}

export const exams: Exam[] = [
  { id: "upsc", code: "UPSC", name: "UPSC CSE", fullName: "Civil Services Examination", status: "available", category: "Central", questions: 12480, aspirants: "1.1M" },
  { id: "ssc-cgl", code: "SSC", name: "SSC CGL", fullName: "Combined Graduate Level", status: "available", category: "Central", questions: 9820, aspirants: "880K" },
  { id: "ibps-po", code: "BANK", name: "IBPS PO", fullName: "Probationary Officer", status: "available", category: "Banking", questions: 7640, aspirants: "640K" },
  { id: "rrb", code: "RRB", name: "Railways NTPC", fullName: "Non-Technical Popular Categories", status: "available", category: "Railways", questions: 6210, aspirants: "520K" },
  { id: "reet", code: "REET", name: "REET", fullName: "Rajasthan Eligibility Exam for Teachers", status: "coming-soon", category: "State", questions: 0, aspirants: "—" },
  { id: "rpsc-1", code: "RPSC", name: "RPSC Grade 1", fullName: "School Lecturer", status: "coming-soon", category: "State", questions: 0, aspirants: "—" },
  { id: "rpsc-2", code: "RPSC", name: "RPSC Grade 2", fullName: "Senior Teacher", status: "coming-soon", category: "State", questions: 0, aspirants: "—" },
  { id: "cds", code: "DEF", name: "CDS", fullName: "Combined Defence Services", status: "coming-soon", category: "Defence", questions: 0, aspirants: "—" },
];

export type Difficulty = "easy" | "medium" | "hard";

export interface Subject {
  id: string;
  name: string;
  questions: number;
  attempted: number;
  accuracy: number;
  status: "not-started" | "in-progress" | "mastered";
}

export const subjects: Subject[] = [
  { id: "polity", name: "Indian Polity", questions: 1240, attempted: 820, accuracy: 78, status: "in-progress" },
  { id: "history", name: "Modern History", questions: 980, attempted: 410, accuracy: 64, status: "in-progress" },
  { id: "geography", name: "Geography", questions: 1100, attempted: 1100, accuracy: 88, status: "mastered" },
  { id: "economy", name: "Indian Economy", questions: 860, attempted: 220, accuracy: 52, status: "in-progress" },
  { id: "science", name: "General Science", questions: 1320, attempted: 0, accuracy: 0, status: "not-started" },
  { id: "env", name: "Environment & Ecology", questions: 540, attempted: 180, accuracy: 71, status: "in-progress" },
  { id: "ca", name: "Current Affairs", questions: 2100, attempted: 940, accuracy: 69, status: "in-progress" },
  { id: "csat", name: "CSAT / Aptitude", questions: 720, attempted: 0, accuracy: 0, status: "not-started" },
];

export interface Topic {
  id: string;
  name: string;
  questions: number;
  attempted: number;
  accuracy: number;
  difficulty: Difficulty;
  status: "not-started" | "in-progress" | "mastered";
}

export const topicsBySubject: Record<string, Topic[]> = {
  polity: [
    { id: "preamble", name: "Preamble & Basic Structure", questions: 84, attempted: 84, accuracy: 92, difficulty: "easy", status: "mastered" },
    { id: "fr", name: "Fundamental Rights", questions: 142, attempted: 120, accuracy: 81, difficulty: "medium", status: "in-progress" },
    { id: "dpsp", name: "Directive Principles", questions: 78, attempted: 60, accuracy: 74, difficulty: "medium", status: "in-progress" },
    { id: "parliament", name: "Parliament", questions: 168, attempted: 140, accuracy: 76, difficulty: "hard", status: "in-progress" },
    { id: "judiciary", name: "Judiciary", questions: 132, attempted: 90, accuracy: 68, difficulty: "hard", status: "in-progress" },
    { id: "amend", name: "Constitutional Amendments", questions: 96, attempted: 0, accuracy: 0, difficulty: "hard", status: "not-started" },
    { id: "panchayati", name: "Panchayati Raj", questions: 64, attempted: 64, accuracy: 88, difficulty: "easy", status: "mastered" },
    { id: "emergency", name: "Emergency Provisions", questions: 52, attempted: 30, accuracy: 60, difficulty: "medium", status: "in-progress" },
  ],
};

export interface Question {
  id: string;
  index: number;
  text: string;
  options: string[];
  correct: number;
  explanation: string;
  topic: string;
  difficulty: Difficulty;
}

export const sampleQuestions: Question[] = [
  {
    id: "q1", index: 1,
    text: "Which Article of the Indian Constitution abolishes 'Untouchability' and forbids its practice in any form?",
    options: ["Article 14", "Article 15", "Article 17", "Article 21"],
    correct: 2,
    explanation: "Article 17 abolishes untouchability and its practice in any form is forbidden. The enforcement of any disability arising out of untouchability shall be an offence punishable in accordance with law.",
    topic: "Fundamental Rights", difficulty: "easy",
  },
  {
    id: "q2", index: 2,
    text: "The concept of 'Judicial Review' in the Indian Constitution has been borrowed from which country?",
    options: ["United Kingdom", "United States of America", "Canada", "Australia"],
    correct: 1,
    explanation: "Judicial Review is borrowed from the USA. It empowers the courts to examine the constitutionality of legislative enactments and executive orders.",
    topic: "Judiciary", difficulty: "medium",
  },
  {
    id: "q3", index: 3,
    text: "Who among the following is the ex-officio Chairman of the Rajya Sabha?",
    options: ["The President", "The Vice-President", "The Prime Minister", "The Speaker of Lok Sabha"],
    correct: 1,
    explanation: "Article 64 states that the Vice-President of India shall be the ex-officio Chairman of the Council of States (Rajya Sabha).",
    topic: "Parliament", difficulty: "easy",
  },
  {
    id: "q4", index: 4,
    text: "The 42nd Constitutional Amendment Act, 1976 added which of the following words to the Preamble?",
    options: ["Sovereign, Democratic", "Socialist, Secular, Integrity", "Republic, Justice", "Liberty, Equality, Fraternity"],
    correct: 1,
    explanation: "The 42nd Amendment (1976) added the words 'Socialist', 'Secular' and 'Integrity' to the Preamble of the Constitution.",
    topic: "Constitutional Amendments", difficulty: "medium",
  },
  {
    id: "q5", index: 5,
    text: "Which of the following Fundamental Rights is available only to citizens of India and not to foreigners?",
    options: ["Right to Equality before law (Art. 14)", "Protection of life and personal liberty (Art. 21)", "Six freedoms under Article 19", "Right against exploitation (Art. 23)"],
    correct: 2,
    explanation: "The six freedoms guaranteed under Article 19 are available only to citizens of India. Articles 14, 21 and 23 are available to all persons including foreigners.",
    topic: "Fundamental Rights", difficulty: "hard",
  },
];

export interface RecentTest {
  id: string; name: string; subject: string; date: string; score: number; total: number; accuracy: number; time: string;
}

export const recentTests: RecentTest[] = [
  { id: "t1", name: "Polity — Mixed Drill #14", subject: "Indian Polity", date: "2h ago", score: 38, total: 50, accuracy: 76, time: "42:18" },
  { id: "t2", name: "Geography — Physical", subject: "Geography", date: "Yesterday", score: 22, total: 25, accuracy: 88, time: "18:40" },
  { id: "t3", name: "Modern History Sprint", subject: "History", date: "2d ago", score: 19, total: 30, accuracy: 63, time: "24:02" },
  { id: "t4", name: "Full Mock — UPSC Prelims", subject: "Mixed", date: "4d ago", score: 84, total: 100, accuracy: 84, time: "1:58:11" },
  { id: "t5", name: "Economy Basics", subject: "Economy", date: "6d ago", score: 14, total: 25, accuracy: 56, time: "20:33" },
];

export const accuracyOverTime = [
  { day: "Mon", acc: 62 }, { day: "Tue", acc: 68 }, { day: "Wed", acc: 64 },
  { day: "Thu", acc: 72 }, { day: "Fri", acc: 78 }, { day: "Sat", acc: 74 }, { day: "Sun", acc: 81 },
];

export const subjectStrength = [
  { subject: "Geography", score: 88 },
  { subject: "Polity", score: 78 },
  { subject: "Env", score: 71 },
  { subject: "Curr. Affairs", score: 69 },
  { subject: "History", score: 64 },
  { subject: "Economy", score: 52 },
];
