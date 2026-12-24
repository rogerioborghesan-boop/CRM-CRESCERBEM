// Necessário para o CRM poder ser instalado como app. Sempre busca a versão nova na internet;
// sem sinal, abre a última versão guardada no aparelho.
const CACHE='crm-cb-v1';
self.addEventListener('install',e=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));
self.addEventListener('fetch',e=>{
  if(e.request.url.includes('/videos/'))return; // vídeo vai direto, sem ocupar a memória do celular
  const r=e.request;if(r.method!=='GET'||new URL(r.url).origin!==location.origin)return;
  e.respondWith(fetch(r).then(resp=>{const c=resp.clone();caches.open(CACHE).then(k=>k.put(r,c));return resp}).catch(()=>caches.match(r)));
});
