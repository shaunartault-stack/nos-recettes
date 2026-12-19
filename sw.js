// Service worker du livre de recettes.
// - index.html, recipes.json, manifest : réseau d'abord (les nouvelles recettes arrivent toutes seules), cache si hors ligne.
// - images (pages/, thumbs/, icons/) et polices : cache d'abord (un fichier modifié doit changer de nom, ex. r5-0-v2.webp).
const VERSION = 'v1';
const SHELL = 'shell-' + VERSION;
const MEDIA = 'media-v1';
const CORE = ['./', 'index.html', 'recipes.json', 'manifest.webmanifest', 'icons/icon-192.png', 'icons/icon-180.png', 'icons/icon-512.png'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(SHELL).then(c => c.addAll(CORE)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k.startsWith('shell-') && k !== SHELL).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});

const isMedia = url => /\/(pages|thumbs|icons)\//.test(url.pathname) || url.host.includes('fonts.g');

self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (isMedia(url)) {
    e.respondWith(caches.open(MEDIA).then(async c => {
      const hit = await c.match(req, {ignoreSearch: true});
      if (hit) return hit;
      const res = await fetch(req);
      if (res.ok || res.type === 'opaque') c.put(req, res.clone());
      return res;
    }));
    return;
  }
  if (url.origin !== location.origin) return;
  e.respondWith(fetch(req).then(res => {
    if (res.ok) { const copy = res.clone(); caches.open(SHELL).then(c => c.put(req, copy)) }
    return res;
  }).catch(async () => (await caches.match(req, {ignoreSearch: true})) || (req.mode === 'navigate' ? caches.match('index.html') : Response.error())));
});

// Téléchargement des pages en arrière-plan pour la lecture hors ligne
self.addEventListener('message', e => {
  if (!e.data || e.data.type !== 'precache') return;
  e.waitUntil(caches.open(MEDIA).then(async c => {
    for (const u of e.data.urls) {
      if (await c.match(u)) continue;
      try { const res = await fetch(u); if (res.ok) await c.put(u, res) } catch {}
    }
  }));
});
