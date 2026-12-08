import type { Track } from '../types';

export const AUDIO_CACHE_NAME = 'warm-jazz-audio-v1';

export function getTrackUrl(t: Track): string {
  const isLocal = window.location.hostname === 'localhost' || window.location.hostname === '127.0.0.1';
  return isLocal ? new URL(t.localAudioUrl, window.location.href).href : t.audioUrl;
}

export async function getCachedAudioUrls(): Promise<Set<string>> {
  if (!('caches' in window)) return new Set();
  const cache = await caches.open(AUDIO_CACHE_NAME);
  const reqs = await cache.keys();
  return new Set(reqs.map((r) => r.url.split('?')[0]));
}

export async function savePackToOfflineCache(
  tracks: Track[],
  onProgress: (done: number, total: number) => void,
  signal?: AbortSignal,
): Promise<number> {
  if (!('caches' in window)) {
    throw new Error('Offline Cache Storage is not supported in this browser.');
  }
  const cache = await caches.open(AUDIO_CACHE_NAME);
  let done = 0;
  onProgress(0, tracks.length);

  for (const t of tracks) {
    if (signal?.aborted) break;
    const url = getTrackUrl(t);
    const existing = await cache.match(url);
    if (!existing) {
      const res = await fetch(url, { signal });
      if (res.ok) {
        await cache.put(url, res);
      }
    }
    done++;
    onProgress(done, tracks.length);
  }
  return done;
}

export async function removePackFromOfflineCache(tracks: Track[]): Promise<void> {
  if (!('caches' in window)) return;
  const cache = await caches.open(AUDIO_CACHE_NAME);
  for (const t of tracks) {
    await cache.delete(getTrackUrl(t));
  }
}

// --- Zero-dependency RFC-compliant Store-Mode (Method 0) ZIP + M3U Builder ---
// MP3 files are already compressed, so Store-mode ZIP runs at memory speed with zero overhead.

const CRC_TABLE = (() => {
  const table = new Uint32Array(256);
  for (let n = 0; n < 256; n++) {
    let c = n;
    for (let k = 0; k < 8; k++) {
      c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1;
    }
    table[n] = c >>> 0;
  }
  return table;
})();

function crc32(bytes: Uint8Array): number {
  let c = 0xffffffff;
  for (let i = 0; i < bytes.length; i++) {
    c = CRC_TABLE[(c ^ bytes[i]) & 0xff] ^ (c >>> 8);
  }
  return (c ^ 0xffffffff) >>> 0;
}

function createStoreZip(entries: { name: string; data: Uint8Array }[]): Blob {
  const encoder = new TextEncoder();
  const parts: BlobPart[] = [];
  const centralParts: Uint8Array[] = [];
  let offset = 0;

  for (const entry of entries) {
    const nameBytes = encoder.encode(entry.name);
    const crc = crc32(entry.data);
    const size = entry.data.length;

    // Local file header (30 bytes + filename)
    const localHeader = new Uint8Array(30 + nameBytes.length);
    const lv = new DataView(localHeader.buffer);
    lv.setUint32(0, 0x04034b50, true); // signature
    lv.setUint16(4, 20, true); // version needed
    lv.setUint16(6, 0x0800, true); // UTF-8 flag
    lv.setUint16(8, 0, true); // method 0 = Store
    lv.setUint16(10, 0, true); // mod time
    lv.setUint16(12, 0, true); // mod date
    lv.setUint32(14, crc, true);
    lv.setUint32(18, size, true);
    lv.setUint32(22, size, true);
    lv.setUint16(26, nameBytes.length, true);
    lv.setUint16(28, 0, true);
    localHeader.set(nameBytes, 30);

    parts.push(localHeader, entry.data as unknown as BlobPart);

    // Central directory header (46 bytes + filename)
    const cd = new Uint8Array(46 + nameBytes.length);
    const cv = new DataView(cd.buffer);
    cv.setUint32(0, 0x02014b50, true);
    cv.setUint16(4, 20, true);
    cv.setUint16(6, 20, true);
    cv.setUint16(8, 0x0800, true);
    cv.setUint16(10, 0, true);
    cv.setUint16(12, 0, true);
    cv.setUint16(14, 0, true);
    cv.setUint32(16, crc, true);
    cv.setUint32(20, size, true);
    cv.setUint32(24, size, true);
    cv.setUint16(28, nameBytes.length, true);
    cv.setUint16(30, 0, true);
    cv.setUint16(32, 0, true);
    cv.setUint16(34, 0, true);
    cv.setUint16(36, 0, true);
    cv.setUint32(38, 0, true);
    cv.setUint32(42, offset, true);
    cd.set(nameBytes, 46);
    centralParts.push(cd);

    offset += localHeader.length + size;
  }

  let cdSize = 0;
  for (const cd of centralParts) {
    parts.push(cd as unknown as BlobPart);
    cdSize += cd.length;
  }

  // End of central directory (22 bytes)
  const eocd = new Uint8Array(22);
  const ev = new DataView(eocd.buffer);
  ev.setUint32(0, 0x06054b50, true);
  ev.setUint16(4, 0, true);
  ev.setUint16(6, 0, true);
  ev.setUint16(8, entries.length, true);
  ev.setUint16(10, entries.length, true);
  ev.setUint32(12, cdSize, true);
  ev.setUint32(16, offset, true);
  ev.setUint16(20, 0, true);
  parts.push(eocd);

  return new Blob(parts, { type: 'application/zip' });
}

export async function downloadPackAsZip(
  packLabel: string,
  tracks: Track[],
  onProgress: (done: number, total: number) => void,
  signal?: AbortSignal,
): Promise<void> {
  const entries: { name: string; data: Uint8Array }[] = [];
  const m3uLines = ['#EXTM3U', `#PLAYLIST:Warm Little Jazz Universe - ${packLabel}`];
  const cache = 'caches' in window ? await caches.open(AUDIO_CACHE_NAME) : null;

  let done = 0;
  onProgress(0, tracks.length);

  for (let i = 0; i < tracks.length; i++) {
    if (signal?.aborted) return;
    const t = tracks[i];
    const url = getTrackUrl(t);
    const cached = cache ? await cache.match(url) : null;
    const res = cached || (await fetch(url, { signal }));
    if (!res.ok) {
      done++;
      onProgress(done, tracks.length);
      continue;
    }
    const buf = new Uint8Array(await res.arrayBuffer());
    const idxStr = String(i + 1).padStart(2, '0');
    const safeName = `${idxStr}_${t.id}.mp3`;
    entries.push({ name: safeName, data: buf });
    m3uLines.push(`#EXTINF:${Math.round(t.durationSec || 160)},The Warm Little Jazz Trio - ${t.name}`);
    m3uLines.push(safeName);

    done++;
    onProgress(done, tracks.length);
  }

  if (signal?.aborted || entries.length === 0) return;

  const m3uBytes = new TextEncoder().encode(m3uLines.join('\r\n') + '\r\n');
  entries.unshift({ name: 'playlist.m3u', data: m3uBytes });

  const zipBlob = createStoreZip(entries);
  const a = document.createElement('a');
  a.href = URL.createObjectURL(zipBlob);
  a.download = `WarmJazz_${packLabel.replace(/[^a-zA-Z0-9_-]+/g, '_')}.zip`;
  document.body.appendChild(a);
  a.click();
  a.remove();
  setTimeout(() => URL.revokeObjectURL(a.href), 15000);
}
