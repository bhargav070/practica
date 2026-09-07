export type NoteTimelineItem = { year: string; event: string };

export type NoteDiagramNode = { id: string; label: string };
export type NoteDiagramEdge = { from: string; to: string; label?: string };

export type NoteBlock = {
  type: string;
  text?: string;
  title?: string;
  summary?: string;
  tone?: string;
  style?: string;
  headers?: string[];
  rows?: string[][];
  chart_type?: string;
  data?: { name: string; value: number }[];
  items?: NoteTimelineItem[] | string[];
  blocks?: NoteBlock[];
  nodes?: NoteDiagramNode[];
  edges?: NoteDiagramEdge[];
};

export type TopicNote = {
  topic_id: string;
  topic_name: string;
  subject_id: string;
  subject_name: string;
  title: string;
  summary: string;
  reading_time_min: number;
  content_blocks: NoteBlock[];
};

export type TopicNoteSummary = {
  topic_id: string;
  topic_name: string;
  title: string;
  summary: string;
  reading_time_min: number;
  is_locked?: boolean;
  subject_id?: string | null;
  subject_name?: string | null;
};

export type SubjectNotesGroup = {
  subject_id: string;
  subject_name: string;
  is_locked?: boolean;
  topics: TopicNoteSummary[];
};
