export type Row = {
  label: string;
  value?: string;
  pct?: number;
  emphasis?: boolean;
};

export type BlockData = {
  lines?: string[];
  accentLine?: number;
  kicker?: string;
  headline?: string;
  sub?: string;
  rows?: Row[];
  bridge?: string;
  items?: Row[];
  punchline?: string;
  cards?: {title: string; text?: string; icon?: string}[];
  chip?: string;
  button?: string;
  source?: string;
  sourceAt?: number;
  sourceBox?: [number, number, number, number];
  [key: string]: unknown;
};

export type Block = {
  id: string;
  machine: string;
  start: number;
  dur: number;
  voiceStart?: number;
  audio?: string;
  chunks: string[];
  spoken?: string[];
  afterSeg?: (number | null)[];
  cutSec?: number[];
  captionTimes: [number, number][];
  beats?: number[];
  data: BlockData;
};

export type StoryType = {
  title?: string;
  fps: number;
  width: number;
  height: number;
  durationInFrames?: number;
  blocks: Block[];
  qaSpec?: Record<string, unknown>;
  factSheet?: unknown[];
};
