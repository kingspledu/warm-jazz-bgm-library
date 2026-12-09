export interface Track {
  id: string;
  name: string;
  category: string;
  cueType: string;
  batch: string;
  version: string;
  status: string;
  flowProject: string;
  flowSession: string;
  flowUrl: string;
  prompt: string;
  referenceAudio: string;
  targetBpm: number;
  targetBpmLabel: string;
  actualFeel: string;
  key: string;
  instruments: string[];
  durationSec: number;
  fileFormat: string;
  lufs: string;
  audioRepo: string;
  mp3Path: string;
  audioUrl: string;
  localAudioUrl: string;
  qaScore: number | null;
  qaIdentity: number | null;
  qaDialogue: number | null;
  userDecision: string;
  revisionNotes: string;
  createdDate: string;
  peaks: number[];
  pairId?: string;
}

export interface CatalogData {
  project: string;
  tagline: string;
  targetScale: number;
  generatedAt: string;
  tracks: Track[];
}

export interface CueSheetItem {
  trackId: string;
  scene: string;
  notes: string;
}

export interface QaReviewState {
  status: string;
  identity: number;
  continuity: number;
  scene: number;
  dialogue: number;
  instruments: number;
  technical: number;
  notes: string;
}

export interface RemakeRequest {
  trackId: string;
  name: string;
  category: string;
  batch: string;
  reasons: string[];
  note: string;
  createdAt: string;
}
