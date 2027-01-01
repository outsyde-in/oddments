// Newest version when online, saved copy when offline.
const N='oddments-3',F=['./','cards.json','manifest.webmanifest','icon-buttons-192.png','icon-buttons-512.png'];
self.addEventListener('install',e=>{self.skipWaiting();e.waitUntil(caches.open(N).then(c=>c.addAll(F)))});
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('oddments-')&&x!==N).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const r=e.request,u=new URL(r.url);
 if(r.method!=='GET'||!(u.origin===location.origin||/^fonts\.(googleapis|gstatic)\.com$/.test(u.hostname)))return;
 e.respondWith(fetch(r).then(x=>{if(x.ok||x.type==='opaque'){const y=x.clone();e.waitUntil(caches.open(N).then(c=>c.put(r,y)))}return x})
  .catch(async()=>await caches.match(r)||(r.mode==='navigate'?await caches.match('./'):null)||Response.error()))});
