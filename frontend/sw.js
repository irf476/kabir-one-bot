const C="kabir-one-bot-v30-prod-13dec";
self.addEventListener("install",e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(["./manifest.json","./assets/icon-192.png","./assets/icon-512.png","./assets/emergency-numbers-195.json"])).catch(()=>{}));self.skipWaiting();});
self.addEventListener("activate",e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==C).map(k=>caches.delete(k)))).then(()=>clients.claim()));});
self.addEventListener("fetch",e=>{
  const req=e.request;
  if(req.mode==="navigate"||req.destination==="document"){
    e.respondWith(fetch(req).then(r=>{const cp=r.clone();caches.open(C).then(c=>c.put("./index.html",cp));return r;}).catch(()=>caches.match("./index.html")));
    return;
  }
  e.respondWith(caches.match(req).then(r=>r||fetch(req)));
});
