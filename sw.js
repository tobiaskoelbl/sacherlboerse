// Immer zuerst frisch aus dem Netz, ohne Internet die letzte Fassung. Fotos werden nicht gespeichert.
const LAGER='sacherl-1';
self.addEventListener('install',e=>{self.skipWaiting();e.waitUntil(caches.open(LAGER).then(c=>c.addAll(['./','daten.json','manifest.webmanifest','icon-192.png'])))});
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==LAGER).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!=='GET'||u.origin!==location.origin)return;
 e.respondWith(fetch(e.request,{cache:'no-cache'}).then(r=>{if(r.ok){const k=r.clone();e.waitUntil(caches.open(LAGER).then(c=>c.put(e.request,k)))}return r}).catch(()=>caches.match(e.request,{ignoreSearch:true}).then(r=>r||Response.error())))});
