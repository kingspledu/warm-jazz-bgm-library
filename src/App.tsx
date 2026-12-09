import React, { useEffect, useMemo, useRef, useState } from 'react';
import {
  Play,
  Pause,
  Download,
  Search,
  Moon,
  Sun,
  ListMusic,
  Mic,
  Volume2,
  X,
  Copy,
  Check,
  ExternalLink,
  Sliders,
  SkipBack,
  SkipForward,
  FileText,
  Sparkles,
  Repeat,
  Repeat1,
  Shuffle,
  HardDriveDownload,
  WifiOff,
  Trash2,
  FolderArchive,
  Flag,
  Send,
} from 'lucide-react';
import type { CatalogData, CueSheetItem, QaReviewState, RemakeRequest, Track } from './types';
import {
  downloadPackAsZip,
  getCachedAudioUrls,
  getTrackUrl,
  removePackFromOfflineCache,
  savePackToOfflineCache,
} from './utils/offline';

const CATEGORIES = [
  'ALL',
  'MAIN',
  'CUE-01',
  'CUE-02',
  'CUE-03',
  'CUE-04',
  'CUE-05',
  'CUE-06',
  'CUE-07',
  'CUE-08',
  'CUE-09',
  'CUE-10',
  'CHAR',
  'TRNS',
];

const SAMPLE_DIALOGUE =
  "You know, I used to think an ordinary Tuesday afternoon didn't mean much. Then we walked past the corner bakery, heard that little piano drifting through the open window, and somehow everything felt warm again.";

const REMAKE_REASONS = [
  'Not Great — Try Again',
  'Voice / Spoken Artifact',
  'Abrupt Intro / False Ending',
  'Mood / Style Mismatch',
  'Repetitive / Monotonous',
  'Audio Glitch / Clipping',
];

const GITHUB_REPO_URL = 'https://github.com/kingspledu/warm-jazz-bgm-library';

function formatTime(sec: number): string {
  if (!Number.isFinite(sec) || sec < 0) return '0:00';
  const m = Math.floor(sec / 60);
  const s = Math.floor(sec % 60);
  return `${m}:${s.toString().padStart(2, '0')}`;
}

function Waveform({
  peaks,
  progress,
  onSeek,
}: {
  peaks: number[];
  progress: number;
  onSeek: (ratio: number) => void;
}) {
  const canvasRef = useRef<HTMLCanvasElement | null>(null);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const ctx = canvas.getContext('2d');
    if (!ctx) return;

    const dpr = window.devicePixelRatio || 1;
    const width = canvas.clientWidth || 500;
    const height = canvas.clientHeight || 46;
    canvas.width = width * dpr;
    canvas.height = height * dpr;
    ctx.scale(dpr, dpr);
    ctx.clearRect(0, 0, width, height);

    const style = getComputedStyle(document.documentElement);
    const idleColor = style.getPropertyValue('--wave-idle').trim() || '#d5c7b0';
    const activeColor = style.getPropertyValue('--wave-active').trim() || '#b86b24';

    const bars = peaks.length || 120;
    const gap = 2;
    const barW = Math.max(2, (width - gap * (bars - 1)) / bars);

    for (let i = 0; i < bars; i++) {
      const p = peaks[i] ?? 0.2;
      const barH = Math.max(4, p * (height - 6));
      const x = i * (barW + gap);
      const y = (height - barH) / 2;
      const ratio = i / bars;
      ctx.fillStyle = ratio <= progress ? activeColor : idleColor;
      ctx.beginPath();
      ctx.roundRect(x, y, barW, barH, 2);
      ctx.fill();
    }
  }, [peaks, progress]);

  const handleClick = (e: React.MouseEvent<HTMLCanvasElement>) => {
    const rect = e.currentTarget.getBoundingClientRect();
    const ratio = Math.min(1, Math.max(0, (e.clientX - rect.left) / rect.width));
    onSeek(ratio);
  };

  return <canvas ref={canvasRef} className="waveform-canvas" onClick={handleClick} />;
}

export default function App() {
  const [catalog, setCatalog] = useState<CatalogData | null>(null);
  const [theme, setTheme] = useState<'light' | 'dark'>('light');
  const [search, setSearch] = useState('');
  const [category, setCategory] = useState('ALL');
  const [cueType, setCueType] = useState('ALL');
  const [statusFilter, setStatusFilter] = useState('ALL');
  const [maxBpm, setMaxBpm] = useState(160);

  // Audio playback
  const audioRef = useRef<HTMLAudioElement | null>(null);
  const [currentTrack, setCurrentTrack] = useState<Track | null>(null);
  const [isPlaying, setIsPlaying] = useState(false);
  const [currentTime, setCurrentTime] = useState(0);
  const [duration, setDuration] = useState(0);
  const [baseVolume, setBaseVolume] = useState(0.85);
  const [duckDb, setDuckDb] = useState<0 | -12 | -18>(0);
  const [voiceSimActive, setVoiceSimActive] = useState(false);
  const [repeatMode, setRepeatMode] = useState<'all' | 'one' | 'off'>('all');
  const [shuffleOn, setShuffleOn] = useState(false);
  const playedShuffleRef = useRef<Set<string>>(new Set());
  const [customQueue, setCustomQueue] = useState<Track[] | null>(null);

  // Offline Packs & PWA Cache
  const [offlineOnly, setOfflineOnly] = useState(false);
  const [offlineDrawerOpen, setOfflineDrawerOpen] = useState(false);
  const [cachedUrls, setCachedUrls] = useState<Set<string>>(new Set());
  const [packProgress, setPackProgress] = useState<{
    packKey: string;
    mode: 'cache' | 'zip';
    done: number;
    total: number;
  } | null>(null);
  const packAbortRef = useRef<AbortController | null>(null);

  // Drawers
  const [detailTrack, setDetailTrack] = useState<Track | null>(null);
  const [copiedId, setCopiedId] = useState<string | null>(null);
  const [cueSheetOpen, setCueSheetOpen] = useState(false);
  const [remakeDrawerOpen, setRemakeDrawerOpen] = useState(false);
  const [remakeModalTrack, setRemakeModalTrack] = useState<Track | null>(null);
  const [draftReasons, setDraftReasons] = useState<string[]>(['Not Great — Try Again']);
  const [draftNote, setDraftNote] = useState('');
  const [remakeCopied, setRemakeCopied] = useState(false);
  const [remakeRequests, setRemakeRequests] = useState<RemakeRequest[]>(() => {
    try {
      return JSON.parse(localStorage.getItem('jazz_remake_requests_v1') || '[]');
    } catch {
      return [];
    }
  });
  const [cueSheet, setCueSheet] = useState<CueSheetItem[]>(() => {
    try {
      return JSON.parse(localStorage.getItem('jazz_cue_sheet') || '[]');
    } catch {
      return [];
    }
  });

  // Local QA mode (?mode=qa)
  const isQaMode = useMemo(() => new URLSearchParams(window.location.search).get('mode') === 'qa', []);
  const [qaMap, setQaMap] = useState<Record<string, QaReviewState>>(() => {
    try {
      return JSON.parse(localStorage.getItem('jazz_qa_reviews') || '{}');
    } catch {
      return {};
    }
  });

  useEffect(() => {
    document.documentElement.setAttribute('data-theme', theme);
  }, [theme]);

  useEffect(() => {
    localStorage.setItem('jazz_cue_sheet', JSON.stringify(cueSheet));
  }, [cueSheet]);

  useEffect(() => {
    localStorage.setItem('jazz_qa_reviews', JSON.stringify(qaMap));
  }, [qaMap]);

  useEffect(() => {
    fetch(`./data/catalog.json?v=${Date.now()}`, { cache: 'no-store' })
      .then((r) => r.json())
      .then((data: CatalogData) => setCatalog(data))
      .catch((err) => console.error('Failed to load catalog.json', err));
    getCachedAudioUrls().then(setCachedUrls).catch(() => {});
  }, []);

  // Apply volume + ducking
  useEffect(() => {
    const audio = audioRef.current;
    if (!audio) return;
    const gain = duckDb === 0 ? 1 : Math.pow(10, duckDb / 20);
    audio.volume = Math.min(1, Math.max(0, baseVolume * gain));
  }, [baseVolume, duckDb]);

  const tracks = catalog?.tracks ?? [];

  const filteredTracks = useMemo(() => {
    const q = search.trim().toLowerCase();
    return tracks.filter((t) => {
      if (offlineOnly && !cachedUrls.has(getTrackUrl(t))) return false;
      if (category !== 'ALL' && t.category !== category) return false;
      if (cueType !== 'ALL' && t.cueType !== cueType) return false;
      const effectiveStatus = qaMap[t.id]?.status || t.status;
      if (statusFilter !== 'ALL' && effectiveStatus !== statusFilter) return false;
      if (t.targetBpm > maxBpm) return false;
      if (!q) return true;
      return (
        t.id.toLowerCase().includes(q) ||
        t.name.toLowerCase().includes(q) ||
        t.actualFeel.toLowerCase().includes(q) ||
        t.key.toLowerCase().includes(q) ||
        t.prompt.toLowerCase().includes(q) ||
        t.instruments.join(' ').toLowerCase().includes(q)
      );
    });
  }, [tracks, search, category, cueType, statusFilter, maxBpm, qaMap, offlineOnly, cachedUrls]);

  const offlinePacks = useMemo(() => {
    const packs: { index: number; label: string; tracks: Track[] }[] = [];
    const size = 30;
    for (let i = 0; i < filteredTracks.length; i += size) {
      const slice = filteredTracks.slice(i, i + size);
      const packNum = Math.floor(i / size) + 1;
      packs.push({
        index: packNum,
        label: `Pack ${packNum} (${i + 1}-${i + slice.length})`,
        tracks: slice,
      });
    }
    return packs;
  }, [filteredTracks]);

  const cachedTotalCount = useMemo(
    () => tracks.filter((t) => cachedUrls.has(getTrackUrl(t))).length,
    [tracks, cachedUrls],
  );

  const getPlayableUrl = (t: Track) => getTrackUrl(t);

  const playTrack = (track: Track, seekRatio?: number) => {
    const audio = audioRef.current;
    if (!audio) return;
    const sameTrack = currentTrack?.id === track.id;

    if (!sameTrack) {
      setCurrentTrack(track);
      audio.src = getPlayableUrl(track);
      audio.load();
      audio.onloadedmetadata = () => {
        setDuration(audio.duration || track.durationSec);
        if (seekRatio !== undefined) {
          audio.currentTime = (audio.duration || track.durationSec) * seekRatio;
        }
        audio.play().catch(() => {});
        setIsPlaying(true);
      };
    } else {
      if (seekRatio !== undefined) {
        audio.currentTime = (audio.duration || track.durationSec) * seekRatio;
        if (!isPlaying) {
          audio.play().catch(() => {});
          setIsPlaying(true);
        }
      } else if (isPlaying) {
        audio.pause();
        setIsPlaying(false);
      } else {
        audio.play().catch(() => {});
        setIsPlaying(true);
      }
    }
  };

  const toggleDialogueTest = () => {
    if (!('speechSynthesis' in window)) {
      alert('SpeechSynthesis is not supported in this browser.');
      return;
    }
    if (voiceSimActive) {
      window.speechSynthesis.cancel();
      setVoiceSimActive(false);
      setDuckDb(0);
      return;
    }
    window.speechSynthesis.cancel();
    const utter = new SpeechSynthesisUtterance(SAMPLE_DIALOGUE);
    utter.lang = 'en-US';
    utter.rate = 0.94;
    utter.onend = () => {
      setVoiceSimActive(false);
      setDuckDb(0);
    };
    setVoiceSimActive(true);
    setDuckDb(-12);
    window.speechSynthesis.speak(utter);
  };

  const toggleCueSheetItem = (track: Track) => {
    setCueSheet((prev) => {
      if (prev.some((i) => i.trackId === track.id)) {
        return prev.filter((i) => i.trackId !== track.id);
      }
      return [...prev, { trackId: track.id, scene: `Scene ${prev.length + 1}`, notes: track.actualFeel }];
    });
  };

  const exportCueSheetMd = () => {
    const lines = [
      '# Episode Scene Cue Map — The Warm Little Jazz Universe',
      '',
      '| Scene | Track ID | Track Name | Category | Cue Type | BPM | Notes |',
      '| :--- | :--- | :--- | :--- | :--- | :---: | :--- |',
    ];
    for (const item of cueSheet) {
      const t = tracks.find((tr) => tr.id === item.trackId);
      if (!t) continue;
      lines.push(
        `| ${item.scene} | \`${t.id}\` | ${t.name} | ${t.category} | ${t.cueType} | ${t.targetBpmLabel} | ${item.notes} |`,
      );
    }
    const blob = new Blob([lines.join('\n')], { type: 'text/markdown;charset=utf-8' });
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob);
    a.download = 'SCENE_CUE_MAP.md';
    a.click();
  };

  useEffect(() => {
    try {
      localStorage.setItem('jazz_remake_requests_v1', JSON.stringify(remakeRequests));
    } catch {
      // ignore storage quota errors
    }
  }, [remakeRequests]);

  const remakeMap = useMemo(() => {
    const m = new Map<string, RemakeRequest>();
    for (const r of remakeRequests) m.set(r.trackId, r);
    return m;
  }, [remakeRequests]);

  const openRemakeModal = (track: Track) => {
    const existing = remakeMap.get(track.id);
    setDraftReasons(existing?.reasons?.length ? existing.reasons : ['Not Great — Try Again']);
    setDraftNote(existing?.note || '');
    setRemakeModalTrack(track);
  };

  const toggleDraftReason = (reason: string) => {
    setDraftReasons((prev) =>
      prev.includes(reason) ? prev.filter((r) => r !== reason) : [...prev, reason],
    );
  };

  const saveRemakeRequest = () => {
    if (!remakeModalTrack) return;
    const reasons = draftReasons.length > 0 ? draftReasons : ['Not Great — Try Again'];
    const entry: RemakeRequest = {
      trackId: remakeModalTrack.id,
      name: remakeModalTrack.name,
      category: remakeModalTrack.category,
      batch: remakeModalTrack.batch,
      reasons,
      note: draftNote.trim(),
      createdAt: new Date().toISOString(),
    };
    setRemakeRequests((prev) => {
      const idx = prev.findIndex((r) => r.trackId === entry.trackId);
      if (idx >= 0) {
        const next = [...prev];
        next[idx] = entry;
        return next;
      }
      return [entry, ...prev];
    });
    setRemakeModalTrack(null);
  };

  const removeRemakeRequest = (trackId: string) => {
    setRemakeRequests((prev) => prev.filter((r) => r.trackId !== trackId));
  };

  const exportRemakeJson = () => {
    const payload = {
      exportedAt: new Date().toISOString(),
      count: remakeRequests.length,
      trackIds: remakeRequests.map((r) => r.trackId),
      requests: remakeRequests,
    };
    const blob = new Blob([JSON.stringify(payload, null, 2)], { type: 'application/json;charset=utf-8' });
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob);
    a.download = `remake_queue_${remakeRequests.length}tracks.json`;
    a.click();
  };

  const buildRemakeMarkdown = () => {
    const lines = [
      `## Track Remake Request (${remakeRequests.length} tracks)`,
      '',
      '| Track ID | Title | Batch | Reasons | Note |',
      '|---|---|---|---|---|',
      ...remakeRequests.map(
        (r) =>
          `| \`${r.trackId}\` | ${r.name} | ${r.batch} | ${r.reasons.join(', ')} | ${r.note.replace(/\|/g, '/') || '-'} |`,
      ),
      '',
      '```json',
      JSON.stringify(
        remakeRequests.map((r) => ({ id: r.trackId, reasons: r.reasons, note: r.note })),
        null,
        2,
      ),
      '```',
    ];
    return lines.join('\n');
  };

  const copyRemakeList = () => {
    navigator.clipboard.writeText(buildRemakeMarkdown());
    setRemakeCopied(true);
    setTimeout(() => setRemakeCopied(false), 1800);
  };

  const submitRemakeToGitHub = () => {
    const title = `[Remake Request] ${remakeRequests.length} track(s): ${remakeRequests
      .slice(0, 3)
      .map((r) => r.trackId)
      .join(', ')}${remakeRequests.length > 3 ? '...' : ''}`;
    const body = buildRemakeMarkdown();
    const url = `${GITHUB_REPO_URL}/issues/new?labels=remake-request&title=${encodeURIComponent(
      title,
    )}&body=${encodeURIComponent(body)}`;
    window.open(url, '_blank', 'noopener,noreferrer');
  };

  const updateQa = (trackId: string, patch: Partial<QaReviewState>) => {
    setQaMap((prev) => {
      const cur = prev[trackId] || {
        status: 'USER_REVIEW',
        identity: 26,
        continuity: 18,
        scene: 17,
        dialogue: 13,
        instruments: 9,
        technical: 5,
        notes: '',
      };
      return { ...prev, [trackId]: { ...cur, ...patch } };
    });
  };

  const exportQaCsv = () => {
    const headers = ['Track_ID', 'Status', 'Total_Score', 'Identity_30', 'Dialogue_15', 'Notes'];
    const rows = [headers.join(',')];
    for (const t of tracks) {
      const q = qaMap[t.id];
      if (!q) continue;
      const total = q.identity + q.continuity + q.scene + q.dialogue + q.instruments + q.technical;
      rows.push([t.id, q.status, total, q.identity, q.dialogue, `"${q.notes.replace(/"/g, '""')}"`].join(','));
    }
    const blob = new Blob([rows.join('\n')], { type: 'text/csv;charset=utf-8' });
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob);
    a.download = 'TRACK_REGISTER_QA_UPDATES.csv';
    a.click();
  };

  const activeQueue = customQueue && customQueue.length > 0 ? customQueue : filteredTracks;

  const stepTrack = (dir: -1 | 1, fromEnded = false) => {
    if (activeQueue.length === 0) return;
    if (!currentTrack) {
      playTrack(activeQueue[0]);
      return;
    }
    if (fromEnded && repeatMode === 'one') {
      playTrack(currentTrack, 0);
      return;
    }
    if (shuffleOn && dir === 1) {
      playedShuffleRef.current.add(currentTrack.id);
      let candidates = activeQueue.filter((t) => !playedShuffleRef.current.has(t.id));
      if (candidates.length === 0) {
        if (fromEnded && repeatMode === 'off') {
          setIsPlaying(false);
          return;
        }
        playedShuffleRef.current.clear();
        candidates = activeQueue.filter((t) => t.id !== currentTrack.id);
        if (candidates.length === 0) candidates = activeQueue;
      }
      const next = candidates[Math.floor(Math.random() * candidates.length)];
      playTrack(next);
      return;
    }
    const idx = activeQueue.findIndex((t) => t.id === currentTrack.id);
    if (idx === -1) {
      playTrack(activeQueue[0]);
      return;
    }
    const rawNext = idx + dir;
    if (fromEnded && repeatMode === 'off' && (rawNext < 0 || rawNext >= activeQueue.length)) {
      setIsPlaying(false);
      return;
    }
    const next = activeQueue[(rawNext + activeQueue.length) % activeQueue.length];
    playTrack(next);
  };

  const handlePlayAll = (shuffleStart: boolean, queueOverride?: Track[]) => {
    const targetQueue = queueOverride ?? filteredTracks;
    if (targetQueue.length === 0) return;
    setCustomQueue(queueOverride ?? null);
    setShuffleOn(shuffleStart);
    playedShuffleRef.current.clear();
    if (shuffleStart) {
      const first = targetQueue[Math.floor(Math.random() * targetQueue.length)];
      playedShuffleRef.current.add(first.id);
      playTrack(first);
    } else {
      playTrack(targetQueue[0]);
    }
  };

  const handleSavePackOffline = async (packKey: string, packTracks: Track[]) => {
    packAbortRef.current?.abort();
    const ctrl = new AbortController();
    packAbortRef.current = ctrl;
    setPackProgress({ packKey, mode: 'cache', done: 0, total: packTracks.length });
    try {
      await savePackToOfflineCache(
        packTracks,
        (done, total) => setPackProgress({ packKey, mode: 'cache', done, total }),
        ctrl.signal,
      );
      setCachedUrls(await getCachedAudioUrls());
    } catch (e) {
      if (!ctrl.signal.aborted) console.error('Offline cache failed:', e);
    } finally {
      setPackProgress(null);
    }
  };

  const handleDownloadPackZip = async (packKey: string, packTracks: Track[]) => {
    packAbortRef.current?.abort();
    const ctrl = new AbortController();
    packAbortRef.current = ctrl;
    setPackProgress({ packKey, mode: 'zip', done: 0, total: packTracks.length });
    try {
      await downloadPackAsZip(
        packKey,
        packTracks,
        (done, total) => setPackProgress({ packKey, mode: 'zip', done, total }),
        ctrl.signal,
      );
    } catch (e) {
      if (!ctrl.signal.aborted) console.error('ZIP build failed:', e);
    } finally {
      setPackProgress(null);
    }
  };

  const handleRemovePackOffline = async (packTracks: Track[]) => {
    await removePackFromOfflineCache(packTracks);
    setCachedUrls(await getCachedAudioUrls());
  };

  // Media Session API for background playback & lock-screen / Bluetooth earbud controls
  const mediaHandlersRef = useRef({ stepTrack, playTrack, currentTrack });
  mediaHandlersRef.current = { stepTrack, playTrack, currentTrack };

  useEffect(() => {
    if (!('mediaSession' in navigator)) return;
    if (currentTrack) {
      const iconUrl = new URL('./icon.svg', window.location.href).href;
      navigator.mediaSession.metadata = new MediaMetadata({
        title: currentTrack.name,
        artist: 'The Warm Little Jazz Trio',
        album: `The Warm Little Jazz Universe (${currentTrack.category})`,
        artwork: [{ src: iconUrl, sizes: '512x512', type: 'image/svg+xml' }],
      });
    }
    navigator.mediaSession.playbackState = isPlaying ? 'playing' : 'paused';
  }, [currentTrack, isPlaying]);

  useEffect(() => {
    if (!('mediaSession' in navigator)) return;
    const ms = navigator.mediaSession;
    const safeSet = (action: MediaSessionAction, fn: MediaSessionActionHandler) => {
      try {
        ms.setActionHandler(action, fn);
      } catch {
        // ignore unsupported action on some browsers
      }
    };
    safeSet('play', () => {
      audioRef.current?.play().catch(() => {});
      setIsPlaying(true);
    });
    safeSet('pause', () => {
      audioRef.current?.pause();
      setIsPlaying(false);
    });
    safeSet('previoustrack', () => mediaHandlersRef.current.stepTrack(-1));
    safeSet('nexttrack', () => mediaHandlersRef.current.stepTrack(1));
    safeSet('seekto', (details) => {
      if (audioRef.current && typeof details.seekTime === 'number') {
        audioRef.current.currentTime = details.seekTime;
      }
    });
    safeSet('seekbackward', (details) => {
      if (audioRef.current) {
        audioRef.current.currentTime = Math.max(0, audioRef.current.currentTime - (details.seekOffset || 10));
      }
    });
    safeSet('seekforward', (details) => {
      if (audioRef.current) {
        audioRef.current.currentTime = Math.min(
          audioRef.current.duration || 0,
          audioRef.current.currentTime + (details.seekOffset || 10),
        );
      }
    });
  }, []);

  const cycleRepeatMode = () => {
    setRepeatMode((prev) => (prev === 'all' ? 'one' : prev === 'one' ? 'off' : 'all'));
  };

  // QA keyboard shortcuts
  useEffect(() => {
    if (!isQaMode) return;
    const onKey = (e: KeyboardEvent) => {
      if (e.target instanceof HTMLInputElement || e.target instanceof HTMLTextAreaElement) return;
      if (e.code === 'Space' && currentTrack) {
        e.preventDefault();
        playTrack(currentTrack);
      } else if (e.key.toLowerCase() === 'a' && currentTrack) {
        updateQa(currentTrack.id, { status: 'APPROVED' });
      } else if (e.key.toLowerCase() === 'r' && currentTrack) {
        updateQa(currentTrack.id, { status: 'REJECTED' });
      } else if (e.key.toLowerCase() === 'e' && currentTrack) {
        updateQa(currentTrack.id, { status: 'REVISION_REQUIRED' });
      } else if (e.key.toLowerCase() === 'j') {
        stepTrack(1);
      } else if (e.key.toLowerCase() === 'k') {
        stepTrack(-1);
      }
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [isQaMode, currentTrack, isPlaying, filteredTracks]);

  const approvedCount = tracks.filter((t) => (qaMap[t.id]?.status || t.status) === 'APPROVED').length;
  const targetScale = catalog?.targetScale ?? 1200;

  return (
    <div>
      <audio
        ref={audioRef}
        crossOrigin="anonymous"
        onTimeUpdate={() => setCurrentTime(audioRef.current?.currentTime || 0)}
        onEnded={() => stepTrack(1, true)}
      />

      {/* Hero Header */}
      <header className="hero">
        <div className="container">
          <div className="hero-top">
            <div>
              <div className="eyebrow">
                <Sparkles size={13} />
                Mid-Century West Coast Cool Jazz · Audio Drama BGM Reference
              </div>
              <h1>The Warm Little Jazz Universe</h1>
              <p className="hero-sub">
                <strong>One Band. One World. One Sound.</strong> An open acoustic piano trio background music library
                built with Google Flow Music (Lyria 3.5), complete with full production prompts, QA scores, dialogue
                ducking tests, and 192 kbps MP3 downloads.
              </p>
            </div>
            <div className="hero-actions">
              <button className="btn btn-primary" onClick={() => handlePlayAll(false)} disabled={filteredTracks.length === 0}>
                <Play size={14} />
                Play All ({filteredTracks.length})
              </button>
              <button className="btn" onClick={() => handlePlayAll(true)} disabled={filteredTracks.length === 0}>
                <Shuffle size={14} />
                Shuffle All
              </button>
              <button className="btn" onClick={() => setOfflineDrawerOpen(true)}>
                <HardDriveDownload size={15} />
                Offline Packs ({cachedTotalCount})
              </button>
              <button className="btn" onClick={() => setCueSheetOpen(true)}>
                <ListMusic size={15} />
                Cue Sheet ({cueSheet.length})
              </button>
              <button
                className={`btn ${remakeRequests.length > 0 ? 'btn-active' : ''}`}
                onClick={() => setRemakeDrawerOpen(true)}
                title="View tracks flagged for remake / regeneration"
              >
                <Flag size={15} />
                Remake List ({remakeRequests.length})
              </button>
              <a
                className="btn"
                href="./docs.html"
                title="Browse full production bible, scripts, manifests & reproduction guide"
              >
                <FileText size={15} />
                Docs &amp; Archive
              </a>
              <button
                className="btn"
                onClick={() => setTheme((prev) => (prev === 'light' ? 'dark' : 'light'))}
                title="Toggle color theme"
              >
                {theme === 'light' ? <Moon size={15} /> : <Sun size={15} />}
                {theme === 'light' ? 'Dark' : 'Light'}
              </button>
            </div>
          </div>

          {/* Library Scale Progress */}
          <div className="progress-strip">
            <div className="progress-bar-wrap">
              <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: 12.5 }}>
                <span>
                  <strong>Catalog Progress:</strong> {tracks.length} published ({approvedCount} approved) /{' '}
                  {targetScale.toLocaleString()} target tracks
                </span>
                <span className="mono" style={{ color: 'var(--accent)' }}>
                  v1.0 · COMPLETE! (1,200 / 1,200 Tracks — Master Edition)
                </span>
              </div>
              <div className="progress-bar-track">
                <div
                  className="progress-bar-fill"
                  style={{ width: `${Math.max(1.5, (tracks.length / targetScale) * 100)}%` }}
                />
              </div>
            </div>
            <div style={{ fontSize: 12, color: 'var(--text-muted)' }}>
              Acoustic Piano · Upright Bass · Brushed Drums · Vibraphone
            </div>
          </div>
        </div>
      </header>

      <main className="container">
        {isQaMode && (
          <div className="qa-banner">
            <div>
              <strong>LOCAL QA REVIEW MODE ACTIVE</strong> — Shortcuts: <span className="mono">Space</span> Play/Pause,{' '}
              <span className="mono">A</span> Approve, <span className="mono">E</span> Revision,{' '}
              <span className="mono">R</span> Reject, <span className="mono">J/K</span> Next/Prev
            </div>
            <button className="btn btn-primary btn-sm" onClick={exportQaCsv}>
              <Download size={14} /> Export QA CSV
            </button>
          </div>
        )}

        {/* Filters */}
        <section className="filters">
          <div className="filter-row">
            <div className="search-box">
              <Search size={16} className="search-icon" />
              <input
                type="text"
                placeholder="Search by track name, ID, mood, key, instrument, or prompt..."
                value={search}
                onChange={(e) => setSearch(e.target.value)}
              />
            </div>
            <select className="select-input" value={cueType} onChange={(e) => setCueType(e.target.value)}>
              <option value="ALL">All Cue Types</option>
              <option value="Full Cue">Full Cue</option>
              <option value="Underscore">Underscore (Dialogue)</option>
              <option value="Stinger">Stinger / Logo</option>
            </select>
            <select className="select-input" value={statusFilter} onChange={(e) => setStatusFilter(e.target.value)}>
              <option value="ALL">All Statuses</option>
              <option value="APPROVED">Approved</option>
              <option value="USER_REVIEW">User Review (Candidates)</option>
              <option value="REVISION_REQUIRED">Revision Required</option>
            </select>
            <button
              className={`btn btn-sm ${offlineOnly ? 'btn-active' : ''}`}
              onClick={() => setOfflineOnly((v) => !v)}
              title="Show only tracks saved for offline playback"
            >
              <WifiOff size={14} />
              Offline Only ({cachedTotalCount})
            </button>
            <label style={{ display: 'flex', alignItems: 'center', gap: 6, fontSize: 12.5, color: 'var(--text-muted)' }}>
              <Sliders size={14} />
              Max BPM: <strong className="mono">{maxBpm}</strong>
              <input
                type="range"
                min={60}
                max={160}
                value={maxBpm}
                onChange={(e) => setMaxBpm(Number(e.target.value))}
                style={{ width: 90, accentColor: 'var(--accent)' }}
              />
            </label>
          </div>

          <div className="chip-row">
            {CATEGORIES.map((cat) => (
              <button
                key={cat}
                className={`chip ${category === cat ? 'active' : ''}`}
                onClick={() => setCategory(cat)}
              >
                {cat}
              </button>
            ))}
          </div>
        </section>

        {/* Track List */}
        <section className="track-list">
          {filteredTracks.length === 0 ? (
            <div className="track-card" style={{ textAlign: 'center', color: 'var(--text-muted)', padding: 40 }}>
              No tracks match the current filters.
            </div>
          ) : (
            filteredTracks.map((track) => {
              const active = currentTrack?.id === track.id;
              const progress = active && duration > 0 ? currentTime / duration : 0;
              const effectiveStatus = qaMap[track.id]?.status || track.status;
              const inSheet = cueSheet.some((i) => i.trackId === track.id);
              const badgeClass =
                effectiveStatus === 'APPROVED'
                  ? 'badge-approved'
                  : effectiveStatus === 'REJECTED'
                    ? 'badge-rejected'
                    : 'badge-review';

              const pairedTrack = track.pairId ? tracks.find((t) => t.id === track.pairId) : undefined;

              return (
                <article key={track.id} className={`track-card ${active ? 'playing' : ''}`}>
                  <div className="track-header">
                    <div className="track-left">
                      <button
                        className="play-circle"
                        onClick={() => playTrack(track)}
                        aria-label={active && isPlaying ? `Pause ${track.name}` : `Play ${track.name}`}
                      >
                        {active && isPlaying ? <Pause size={18} /> : <Play size={18} style={{ marginLeft: 2 }} />}
                      </button>
                      <div>
                        <h3 className="track-title">{track.name}</h3>
                        <div className="track-meta">
                          <span className="mono">{track.id}</span>
                          <span className="badge badge-cat">{track.category}</span>
                          <span className="badge badge-cat">{track.cueType}</span>
                          <span className={`badge ${badgeClass}`}>{effectiveStatus}</span>
                          {cachedUrls.has(getTrackUrl(track)) && (
                            <span className="badge badge-approved">Offline Ready</span>
                          )}
                          <span>• {track.targetBpmLabel}</span>
                          <span>• {track.key}</span>
                          <span>• {formatTime(track.durationSec)}</span>
                          {track.lufs && <span>• {track.lufs}</span>}
                        </div>
                      </div>
                    </div>

                    <div className="track-actions">
                      {pairedTrack && (
                        <button
                          className="btn btn-sm"
                          onClick={() => playTrack(pairedTrack, active ? progress : 0)}
                          title="A/B toggle between Full Cue and Underscore Cue at same timestamp"
                        >
                          A/B: {pairedTrack.cueType}
                        </button>
                      )}
                      <button
                        className={`btn btn-sm ${inSheet ? 'btn-active' : ''}`}
                        onClick={() => toggleCueSheetItem(track)}
                      >
                        <ListMusic size={13} />
                        {inSheet ? 'In Cue Sheet' : '+ Cue Sheet'}
                      </button>
                      <button
                        className={`btn btn-sm ${remakeMap.has(track.id) ? 'btn-active' : ''}`}
                        onClick={() => openRemakeModal(track)}
                        title="Flag this track for remake / regeneration"
                      >
                        <Flag size={13} />
                        {remakeMap.has(track.id) ? 'Flagged' : 'Remake'}
                      </button>
                      <button className="btn btn-sm" onClick={() => setDetailTrack(track)}>
                        <FileText size={13} />
                        Prompt &amp; Notes
                      </button>
                      <a
                        className="btn btn-sm btn-primary"
                        href={getPlayableUrl(track)}
                        download={`${track.id}_${track.version}.mp3`}
                      >
                        <Download size={13} />
                        MP3
                      </a>
                    </div>
                  </div>

                  <div className="waveform-wrap">
                    <Waveform peaks={track.peaks} progress={progress} onSeek={(r) => playTrack(track, r)} />
                    <span className="mono" style={{ fontSize: 12, color: 'var(--text-muted)', minWidth: 82 }}>
                      {active ? formatTime(currentTime) : '0:00'} / {formatTime(track.durationSec)}
                    </span>
                  </div>

                  {isQaMode && (
                    <div className="qa-inline">
                      <div style={{ display: 'flex', gap: 6, flexWrap: 'wrap' }}>
                        <button
                          className={`btn btn-sm ${effectiveStatus === 'APPROVED' ? 'btn-primary' : ''}`}
                          onClick={() => updateQa(track.id, { status: 'APPROVED' })}
                        >
                          Approve (A)
                        </button>
                        <button
                          className={`btn btn-sm ${effectiveStatus === 'REVISION_REQUIRED' ? 'btn-active' : ''}`}
                          onClick={() => updateQa(track.id, { status: 'REVISION_REQUIRED' })}
                        >
                          Revision (E)
                        </button>
                        <button
                          className="btn btn-sm"
                          onClick={() => updateQa(track.id, { status: 'REJECTED' })}
                        >
                          Reject (R)
                        </button>
                      </div>
                      <input
                        type="text"
                        className="select-input"
                        style={{ flex: 1, minWidth: 200 }}
                        placeholder="Quick QA listening note..."
                        value={qaMap[track.id]?.notes || ''}
                        onChange={(e) => updateQa(track.id, { notes: e.target.value })}
                      />
                    </div>
                  )}
                </article>
              );
            })
          )}
        </section>
      </main>

      {/* Track Detail Drawer */}
      {detailTrack && (
        <div className="drawer-backdrop" onClick={() => setDetailTrack(null)}>
          <div className="drawer" onClick={(e) => e.stopPropagation()}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start' }}>
              <div>
                <div className="mono" style={{ fontSize: 12, color: 'var(--accent)' }}>
                  {detailTrack.id} · {detailTrack.version} · {detailTrack.batch}
                </div>
                <h2 style={{ margin: '4px 0 0' }}>{detailTrack.name}</h2>
              </div>
              <button className="btn btn-sm" onClick={() => setDetailTrack(null)}>
                <X size={15} />
              </button>
            </div>

            <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 10, fontSize: 13 }}>
              <div><strong>Category:</strong> {detailTrack.category}</div>
              <div><strong>Cue Type:</strong> {detailTrack.cueType}</div>
              <div><strong>Target BPM:</strong> {detailTrack.targetBpmLabel}</div>
              <div><strong>Key / Feel:</strong> {detailTrack.key}</div>
              <div><strong>Duration:</strong> {formatTime(detailTrack.durationSec)}</div>
              <div><strong>Loudness:</strong> {detailTrack.lufs || 'Unmeasured'}</div>
              <div style={{ gridColumn: '1 / -1' }}>
                <strong>Instruments:</strong> {detailTrack.instruments.join(', ')}
              </div>
              <div style={{ gridColumn: '1 / -1' }}>
                <strong>Reference Audio:</strong> {detailTrack.referenceAudio}
              </div>
              <div style={{ gridColumn: '1 / -1' }}>
                <strong>Notes:</strong> {detailTrack.revisionNotes}
              </div>
            </div>

            <div>
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 6 }}>
                <strong style={{ fontSize: 13 }}>Google Flow Music Prompt</strong>
                <button
                  className="btn btn-sm"
                  onClick={() => {
                    navigator.clipboard.writeText(detailTrack.prompt);
                    setCopiedId(detailTrack.id);
                    setTimeout(() => setCopiedId(null), 1500);
                  }}
                >
                  {copiedId === detailTrack.id ? <Check size={13} /> : <Copy size={13} />}
                  {copiedId === detailTrack.id ? 'Copied' : 'Copy Prompt'}
                </button>
              </div>
              <div className="prompt-box">{detailTrack.prompt}</div>
            </div>

            <div style={{ display: 'flex', gap: 8, flexWrap: 'wrap' }}>
              <a
                className="btn btn-primary"
                href={getPlayableUrl(detailTrack)}
                download={`${detailTrack.id}_${detailTrack.version}.mp3`}
              >
                <Download size={14} /> Download 192kbps MP3
              </a>
              {detailTrack.flowUrl && (
                <a className="btn" href={detailTrack.flowUrl} target="_blank" rel="noreferrer">
                  <ExternalLink size={14} /> Open in Flow Music
                </a>
              )}
            </div>
          </div>
        </div>
      )}

      {/* Offline Packs (30 tracks/pack) Drawer */}
      {offlineDrawerOpen && (
        <div className="drawer-backdrop" onClick={() => setOfflineDrawerOpen(false)}>
          <div className="drawer" onClick={(e) => e.stopPropagation()}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
              <h2 style={{ margin: 0 }}>Offline Packs (30 / Pack)</h2>
              <button className="btn btn-sm" onClick={() => setOfflineDrawerOpen(false)}>
                <X size={15} />
              </button>
            </div>
            <p style={{ margin: 0, fontSize: 13, color: 'var(--text-muted)' }}>
              Save 30-track packs directly into your browser/PWA for <strong>offline &amp; background playback</strong>{' '}
              (with lock-screen &amp; earbud controls), or export a <strong>ZIP + M3U playlist</strong> for external
              players (VLC, Samsung Music, Files).
            </p>
            <div style={{ fontSize: 12.5, padding: '8px 12px', borderRadius: 8, background: 'var(--bg-subtle)' }}>
              <strong>Saved Offline:</strong> {cachedTotalCount} / {tracks.length} tracks ·{' '}
              <strong>Current View:</strong> {offlinePacks.length} packs ({filteredTracks.length} tracks)
            </div>

            {packProgress && (
              <div style={{ padding: 12, borderRadius: 10, border: '1px solid var(--accent)', background: 'var(--accent-soft)' }}>
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', fontSize: 12.5 }}>
                  <span>
                    {packProgress.mode === 'cache' ? 'Saving Offline:' : 'Building ZIP + M3U:'}{' '}
                    <strong>{packProgress.packKey}</strong> ({packProgress.done} / {packProgress.total})
                  </span>
                  <button
                    className="btn btn-sm"
                    onClick={() => packAbortRef.current?.abort()}
                  >
                    Cancel
                  </button>
                </div>
                <div className="progress-bar-track">
                  <div
                    className="progress-bar-fill"
                    style={{ width: `${Math.max(3, (packProgress.done / Math.max(1, packProgress.total)) * 100)}%` }}
                  />
                </div>
              </div>
            )}

            <div style={{ display: 'flex', flexDirection: 'column', gap: 10 }}>
              {offlinePacks.map((pack) => {
                const cachedInPack = pack.tracks.filter((t) => cachedUrls.has(getTrackUrl(t))).length;
                const allCached = cachedInPack === pack.tracks.length && pack.tracks.length > 0;
                const busy = packProgress !== null;
                return (
                  <div
                    key={pack.label}
                    style={{
                      padding: 12,
                      border: '1px solid var(--border)',
                      borderRadius: 10,
                      display: 'flex',
                      flexDirection: 'column',
                      gap: 8,
                    }}
                  >
                    <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                      <div>
                        <strong>{pack.label}</strong>
                        <div style={{ fontSize: 12, color: 'var(--text-muted)' }}>
                          {pack.tracks.length} tracks · ~{Math.round(pack.tracks.length * 4.5)} MB
                        </div>
                      </div>
                      <span className={`badge ${allCached ? 'badge-approved' : 'badge-cat'}`}>
                        {cachedInPack} / {pack.tracks.length} Cached
                      </span>
                    </div>
                    <div style={{ display: 'flex', gap: 6, flexWrap: 'wrap' }}>
                      <button
                        className="btn btn-sm btn-primary"
                        disabled={busy || allCached}
                        onClick={() => handleSavePackOffline(pack.label, pack.tracks)}
                      >
                        <HardDriveDownload size={13} />
                        {allCached ? 'Saved Offline' : 'Save Offline'}
                      </button>
                      <button
                        className="btn btn-sm"
                        onClick={() => {
                          handlePlayAll(false, pack.tracks);
                          setOfflineDrawerOpen(false);
                        }}
                      >
                        <Play size={13} />
                        Play Pack
                      </button>
                      <button
                        className="btn btn-sm"
                        disabled={busy}
                        onClick={() => handleDownloadPackZip(pack.label, pack.tracks)}
                      >
                        <FolderArchive size={13} />
                        ZIP + M3U
                      </button>
                      {cachedInPack > 0 && (
                        <button
                          className="btn btn-sm"
                          disabled={busy}
                          onClick={() => handleRemovePackOffline(pack.tracks)}
                          title="Remove offline cache for this pack"
                        >
                          <Trash2 size={13} />
                        </button>
                      )}
                    </div>
                  </div>
                );
              })}
            </div>
          </div>
        </div>
      )}

      {/* Episode Cue Sheet Drawer */}
      {cueSheetOpen && (
        <div className="drawer-backdrop" onClick={() => setCueSheetOpen(false)}>
          <div className="drawer" onClick={(e) => e.stopPropagation()}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
              <h2 style={{ margin: 0 }}>Episode Cue Sheet ({cueSheet.length})</h2>
              <button className="btn btn-sm" onClick={() => setCueSheetOpen(false)}>
                <X size={15} />
              </button>
            </div>
            <p style={{ margin: 0, fontSize: 13, color: 'var(--text-muted)' }}>
              Collect tracks for an audio drama episode, label each scene, and export as <code>SCENE_CUE_MAP.md</code>.
            </p>
            {cueSheet.length === 0 ? (
              <div style={{ padding: 24, textAlign: 'center', color: 'var(--text-muted)' }}>
                Click <strong>+ Cue Sheet</strong> on any track to add it here.
              </div>
            ) : (
              cueSheet.map((item, idx) => {
                const t = tracks.find((tr) => tr.id === item.trackId);
                if (!t) return null;
                return (
                  <div key={item.trackId} style={{ padding: 12, border: '1px solid var(--border)', borderRadius: 10 }}>
                    <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                      <strong>{t.name}</strong>
                      <button className="btn btn-sm" onClick={() => toggleCueSheetItem(t)}>
                        <X size={13} />
                      </button>
                    </div>
                    <div style={{ display: 'flex', gap: 8, marginTop: 8 }}>
                      <input
                        className="select-input"
                        style={{ width: 110 }}
                        value={item.scene}
                        onChange={(e) => {
                          const next = [...cueSheet];
                          next[idx] = { ...item, scene: e.target.value };
                          setCueSheet(next);
                        }}
                      />
                      <input
                        className="select-input"
                        style={{ flex: 1 }}
                        value={item.notes}
                        onChange={(e) => {
                          const next = [...cueSheet];
                          next[idx] = { ...item, notes: e.target.value };
                          setCueSheet(next);
                        }}
                      />
                    </div>
                  </div>
                );
              })
            )}
            {cueSheet.length > 0 && (
              <button className="btn btn-primary" onClick={exportCueSheetMd}>
                <Download size={14} /> Export SCENE_CUE_MAP.md
              </button>
            )}
          </div>
        </div>
      )}

      {/* Remake Request Modal (triggered from Player or Track Card) */}
      {remakeModalTrack && (
        <div className="drawer-backdrop" onClick={() => setRemakeModalTrack(null)}>
          <div
            className="drawer"
            style={{ maxWidth: 460, height: 'auto', maxHeight: '85vh', margin: 'auto', borderRadius: 16 }}
            onClick={(e) => e.stopPropagation()}
          >
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start' }}>
              <div>
                <div className="mono" style={{ fontSize: 12, color: 'var(--accent)' }}>
                  FLAG FOR REMAKE · {remakeModalTrack.id}
                </div>
                <h2 style={{ margin: '4px 0 0', fontSize: 18 }}>{remakeModalTrack.name}</h2>
              </div>
              <button className="btn btn-sm" onClick={() => setRemakeModalTrack(null)}>
                <X size={15} />
              </button>
            </div>
            <p style={{ margin: 0, fontSize: 13, color: 'var(--text-muted)' }}>
              Why should this track be regenerated? Pick one or more reasons and add an optional note.
            </p>
            <div style={{ display: 'flex', flexWrap: 'wrap', gap: 6 }}>
              {REMAKE_REASONS.map((reason) => {
                const selected = draftReasons.includes(reason);
                return (
                  <button
                    key={reason}
                    type="button"
                    className={`btn btn-sm ${selected ? 'btn-primary' : ''}`}
                    onClick={() => toggleDraftReason(reason)}
                  >
                    {selected && <Check size={12} />}
                    {reason}
                  </button>
                );
              })}
            </div>
            <textarea
              className="select-input"
              rows={3}
              placeholder="Optional note (e.g., 'voice heard at 0:42', 'too slow for comedy', 'try brighter piano')..."
              value={draftNote}
              onChange={(e) => setDraftNote(e.target.value)}
              style={{ width: '100%', resize: 'vertical', fontFamily: 'inherit' }}
            />
            <div style={{ display: 'flex', justifyContent: 'space-between', gap: 8 }}>
              {remakeMap.has(remakeModalTrack.id) ? (
                <button
                  className="btn btn-sm"
                  onClick={() => {
                    removeRemakeRequest(remakeModalTrack.id);
                    setRemakeModalTrack(null);
                  }}
                >
                  <Trash2 size={13} /> Remove Flag
                </button>
              ) : (
                <span />
              )}
              <div style={{ display: 'flex', gap: 8 }}>
                <button className="btn btn-sm" onClick={() => setRemakeModalTrack(null)}>
                  Cancel
                </button>
                <button className="btn btn-primary btn-sm" onClick={saveRemakeRequest}>
                  <Flag size={13} /> Save to Remake List
                </button>
              </div>
            </div>
          </div>
        </div>
      )}

      {/* Remake List Collection Drawer */}
      {remakeDrawerOpen && (
        <div className="drawer-backdrop" onClick={() => setRemakeDrawerOpen(false)}>
          <div className="drawer" onClick={(e) => e.stopPropagation()}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
              <h2 style={{ margin: 0 }}>Remake Request List ({remakeRequests.length})</h2>
              <button className="btn btn-sm" onClick={() => setRemakeDrawerOpen(false)}>
                <X size={15} />
              </button>
            </div>
            <p style={{ margin: 0, fontSize: 13, color: 'var(--text-muted)' }}>
              Flag tracks while listening using the <strong>Remake</strong> button on the player. Submit your list to
              the shared GitHub Remake Board or export <code>remake_queue.json</code> for batch regeneration.
            </p>
            {remakeRequests.length === 0 ? (
              <div style={{ padding: 24, textAlign: 'center', color: 'var(--text-muted)' }}>
                No tracks flagged yet. Click <strong>Remake</strong> on the bottom player while listening to any track!
              </div>
            ) : (
              <div style={{ display: 'flex', flexDirection: 'column', gap: 10, overflowY: 'auto', flex: 1 }}>
                {remakeRequests.map((req) => {
                  const t = tracks.find((tr) => tr.id === req.trackId);
                  return (
                    <div key={req.trackId} style={{ padding: 12, border: '1px solid var(--border)', borderRadius: 10 }}>
                      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', gap: 8 }}>
                        <div style={{ minWidth: 0 }}>
                          <div className="mono" style={{ fontSize: 11, color: 'var(--accent)' }}>
                            {req.trackId} · {req.batch}
                          </div>
                          <strong style={{ fontSize: 13.5 }}>{req.name}</strong>
                        </div>
                        <div style={{ display: 'flex', gap: 4 }}>
                          {t && (
                            <button
                              className="btn btn-sm"
                              onClick={() => playTrack(t)}
                              title="Audition track"
                            >
                              <Play size={12} />
                            </button>
                          )}
                          {t && (
                            <button
                              className="btn btn-sm"
                              onClick={() => openRemakeModal(t)}
                              title="Edit reason/note"
                            >
                              Edit
                            </button>
                          )}
                          <button
                            className="btn btn-sm"
                            onClick={() => removeRemakeRequest(req.trackId)}
                            title="Remove from list"
                          >
                            <X size={13} />
                          </button>
                        </div>
                      </div>
                      <div style={{ display: 'flex', flexWrap: 'wrap', gap: 4, marginTop: 6 }}>
                        {req.reasons.map((r) => (
                          <span
                            key={r}
                            style={{
                              fontSize: 11,
                              padding: '2px 7px',
                              borderRadius: 999,
                              background: 'var(--surface-alt)',
                              border: '1px solid var(--border)',
                            }}
                          >
                            {r}
                          </span>
                        ))}
                      </div>
                      {req.note && (
                        <div style={{ fontSize: 12, color: 'var(--text-muted)', marginTop: 6 }}>
                          Note: {req.note}
                        </div>
                      )}
                    </div>
                  );
                })}
              </div>
            )}
            {remakeRequests.length > 0 && (
              <div style={{ display: 'flex', flexDirection: 'column', gap: 8 }}>
                <button className="btn btn-primary" onClick={submitRemakeToGitHub}>
                  <Send size={14} /> Submit to GitHub Remake Board (Shared)
                </button>
                <div style={{ display: 'flex', gap: 8 }}>
                  <button className="btn" style={{ flex: 1 }} onClick={exportRemakeJson}>
                    <Download size={14} /> Export remake_queue.json
                  </button>
                  <button className="btn" style={{ flex: 1 }} onClick={copyRemakeList}>
                    {remakeCopied ? <Check size={14} /> : <Copy size={14} />}
                    {remakeCopied ? 'Copied!' : 'Copy List'}
                  </button>
                </div>
                <button
                  className="btn btn-sm"
                  onClick={() => setRemakeRequests([])}
                  style={{ color: 'var(--text-muted)' }}
                >
                  <Trash2 size={13} /> Clear All Flagged Tracks
                </button>
              </div>
            )}
          </div>
        </div>
      )}

      {/* Persistent Bottom Studio Player */}
      <footer className="bottom-player">
        <div className="player-inner">
          <div className="player-info">
            <div style={{ fontSize: 13, fontWeight: 700, whiteSpace: 'nowrap', overflow: 'hidden', textOverflow: 'ellipsis' }}>
              {currentTrack ? currentTrack.name : 'Select a track to audition'}
            </div>
            <div className="mono" style={{ fontSize: 11, color: 'var(--text-muted)' }}>
              {currentTrack ? `${currentTrack.id} · ${currentTrack.targetBpmLabel} · ${currentTrack.key}` : 'Ready'}
            </div>
          </div>

          <div className="player-controls">
            <button
              className={`btn btn-sm ${shuffleOn ? 'btn-active' : ''}`}
              onClick={() => {
                setShuffleOn((s) => !s);
                playedShuffleRef.current.clear();
              }}
              title={shuffleOn ? 'Shuffle: ON (random order)' : 'Shuffle: OFF (sequential)'}
            >
              <Shuffle size={14} />
            </button>
            <button className="btn btn-sm" onClick={() => stepTrack(-1)} disabled={!currentTrack}>
              <SkipBack size={14} />
            </button>
            <button
              className="play-circle"
              style={{ width: 38, height: 38 }}
              onClick={() => (currentTrack ? playTrack(currentTrack) : handlePlayAll(shuffleOn))}
              disabled={filteredTracks.length === 0}
            >
              {isPlaying ? <Pause size={16} /> : <Play size={16} style={{ marginLeft: 2 }} />}
            </button>
            <button className="btn btn-sm" onClick={() => stepTrack(1)} disabled={!currentTrack}>
              <SkipForward size={14} />
            </button>
            <button
              className={`btn btn-sm ${repeatMode !== 'off' ? 'btn-active' : ''}`}
              onClick={cycleRepeatMode}
              title={
                repeatMode === 'all'
                  ? 'Repeat: All (continuous loop)'
                  : repeatMode === 'one'
                    ? 'Repeat: One (loop current track)'
                    : 'Repeat: Off (stop at end)'
              }
            >
              {repeatMode === 'one' ? <Repeat1 size={14} /> : <Repeat size={14} />}
              <span style={{ fontSize: 11 }}>{repeatMode === 'all' ? 'All' : repeatMode === 'one' ? '1' : 'Off'}</span>
            </button>
            <span className="mono" style={{ fontSize: 11.5 }}>{formatTime(currentTime)}</span>
            <input
              type="range"
              className="seek-slider"
              min={0}
              max={duration || 1}
              step={0.1}
              value={currentTime}
              onChange={(e) => {
                if (audioRef.current) audioRef.current.currentTime = Number(e.target.value);
              }}
            />
            <span className="mono" style={{ fontSize: 11.5 }}>{formatTime(duration)}</span>
          </div>

          <div className="duck-controls">
            <button
              className={`btn btn-sm ${currentTrack && remakeMap.has(currentTrack.id) ? 'btn-active' : ''}`}
              disabled={!currentTrack}
              onClick={() => currentTrack && openRemakeModal(currentTrack)}
              title="Flag the currently playing track as not great / request remake"
            >
              <Flag size={13} />
              {currentTrack && remakeMap.has(currentTrack.id) ? 'Flagged' : 'Remake'}
            </button>
            {remakeRequests.length > 0 && (
              <button
                className="btn btn-sm"
                onClick={() => setRemakeDrawerOpen(true)}
                title="Open Remake Request List"
              >
                List ({remakeRequests.length})
              </button>
            )}
            <button
              className={`btn btn-sm ${voiceSimActive ? 'btn-primary' : ''}`}
              onClick={toggleDialogueTest}
              title="Play sample spoken dialogue over the BGM with automatic -12dB ducking"
            >
              <Mic size={13} />
              {voiceSimActive ? 'Stop Voice Test' : 'Dialogue Test'}
            </button>
            {([0, -12, -18] as const).map((db) => (
              <button
                key={db}
                className={`btn btn-sm ${duckDb === db ? 'btn-active' : ''}`}
                onClick={() => setDuckDb(db)}
              >
                {db === 0 ? '0dB' : `${db}dB`}
              </button>
            ))}
            <Volume2 size={15} style={{ color: 'var(--text-muted)' }} />
            <input
              type="range"
              min={0}
              max={1}
              step={0.05}
              value={baseVolume}
              onChange={(e) => setBaseVolume(Number(e.target.value))}
              style={{ width: 64, accentColor: 'var(--accent)' }}
            />
          </div>
        </div>
      </footer>
    </div>
  );
}
