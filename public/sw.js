const SHELL_CACHE = 'warm-jazz-shell-v1';
const AUDIO_CACHE = 'warm-jazz-audio-v1';

const SHELL_ASSETS = [
  './',
  './index.html',
  './manifest.webmanifest',
  './icon.svg',
];

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(SHELL_CACHE).then((cache) => cache.addAll(SHELL_ASSETS)).then(() => self.skipWaiting())
  );
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys().then((keys) =>
      Promise.all(
        keys
          .filter((k) => k !== SHELL_CACHE && k !== AUDIO_CACHE)
          .map((k) => caches.delete(k))
      )
    ).then(() => self.clients.claim())
  );
});

async function serveCachedAudioWithRange(request) {
  const cache = await caches.open(AUDIO_CACHE);
  const urlWithoutSearch = request.url.split('?')[0];
  const cached = (await cache.match(urlWithoutSearch)) || (await cache.match(request));
  if (!cached) {
    return fetch(request);
  }

  const rangeHeader = request.headers.get('range');
  if (!rangeHeader) {
    return cached;
  }

  const buf = await cached.arrayBuffer();
  const total = buf.byteLength;
  const match = /bytes=(\d*)-(\d*)/.exec(rangeHeader);
  const start = match && match[1] ? parseInt(match[1], 10) : 0;
  const end = match && match[2] ? Math.min(parseInt(match[2], 10), total - 1) : total - 1;
  const sliced = buf.slice(start, end + 1);

  return new Response(sliced, {
    status: 206,
    statusText: 'Partial Content',
    headers: {
      'Content-Type': cached.headers.get('Content-Type') || 'audio/mpeg',
      'Content-Range': `bytes ${start}-${end}/${total}`,
      'Accept-Ranges': 'bytes',
      'Content-Length': String(sliced.byteLength),
    },
  });
}

self.addEventListener('fetch', (event) => {
  const { request } = event;
  if (request.method !== 'GET') return;

  const url = new URL(request.url);

  // 1. Offline Audio MP3 requests (Range-aware for seeking & background playback!)
  if (url.pathname.endsWith('.mp3')) {
    event.respondWith(serveCachedAudioWithRange(request));
    return;
  }

  // 2. catalog.json: Network-First so new tracks appear online, fallback to cache offline
  if (url.pathname.endsWith('/data/catalog.json')) {
    event.respondWith(
      fetch(request)
        .then((res) => {
          const clone = res.clone();
          caches.open(SHELL_CACHE).then((c) => c.put('./data/catalog.json', clone));
          return res;
        })
        .catch(() => caches.match('./data/catalog.json'))
    );
    return;
  }

  // 3. App Shell & Static Assets: Stale-While-Revalidate / Cache fallback
  if (url.origin === self.location.origin) {
    event.respondWith(
      caches.match(request).then((cached) => {
        const net = fetch(request)
          .then((res) => {
            if (res.ok) {
              const clone = res.clone();
              caches.open(SHELL_CACHE).then((c) => c.put(request, clone));
            }
            return res;
          })
          .catch(() => cached);
        return cached || net;
      })
    );
  }
});
