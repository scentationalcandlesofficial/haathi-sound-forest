// Offline support, with two caches:
//  CACHE  (one per release): the app's own files. On a new release each file is checked with the server
//         ("changed since?"); a file that did not change is copied from the old copy instead of downloaded again.
//  MEDIA  (kept across releases): story and book audio, pictures, Hindi voice bundles and anything else saved
//         while playing, so stories saved for offline survive app updates.
// Anything already saved is used at once and checked again in the background with the same cheap question.
// Requests to other websites are left alone.
const CACHE='haathi-v55';
const MEDIA='haathi-media-v1';
const FILES=['./','index.html','app.js','clips.js','sounds.js','discover-data.js','gk/gk-data.js','gk/gk-clips.js','stories/stories.js','stories/pilot.js','stories/timing.js','train/train.js','stories/pic/crow2_cover.webp','stories/pic/crow2_cover_fig.webp','books/books.js','riddles/riddles.js','config.json','manifest.json','icon-192.png','icon-512.png','fonts/haathi-read-400.woff2','fonts/haathi-read-700.woff2','fonts/baloo2.woff2',
  'img/clay/bg-home-evening.webp','img/clay/bg-home-morning.webp','img/clay/bg-home-night.webp','img/clay/bg-path.webp','img/clay/bg-start.webp','img/clay/btn-home.webp','img/clay/door-gk.webp','img/clay/door-make.webp','img/clay/door-play.webp','img/clay/door-stories.webp','img/clay/door-world.webp','img/clay/haathi-cheer.webp','img/clay/haathi-hello.webp','img/clay/haathi-listen.webp','img/clay/haathi-point.webp','img/clay/haathi-read.webp','img/clay/haathi-sleepy.webp','img/clay/haathi-think.webp','img/clay/haathi-wave.webp'];
const SHELL=new Set(FILES.map(f=>f==='./'?'':f));

/* ask the server only whether a saved file changed: 304 means "no", and nothing is downloaded */
function askHeaders(old){const h={};if(old){const e=old.headers.get('ETag'),m=old.headers.get('Last-Modified');if(e)h['If-None-Match']=e;else if(m)h['If-Modified-Since']=m}return h}
async function fresh(url,old){const r=await fetch(url,{cache:'no-store',headers:askHeaders(old)});return(r.status===304&&old)?old:r}
const relPath=url=>{const sc=self.registration.scope;return url.startsWith(sc)?url.slice(sc.length).split('?')[0].split('#')[0]:null};

self.addEventListener('install',e=>{e.waitUntil((async()=>{const c=await caches.open(CACHE);
  await Promise.all(FILES.map(async f=>{const old=await caches.match(f);const r=await fresh(f,old);
    if(r!==old&&!r.ok)throw new Error('could not save '+f+' ('+r.status+')');await c.put(f,r===old?old.clone():r)}));
  await self.skipWaiting()})())});

self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==CACHE&&k!==MEDIA).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});

self.addEventListener('fetch',e=>{const req=e.request;if(req.method!=='GET')return;
  const rel=relPath(req.url);if(rel===null)return;            // another website: straight to the network
  if(req.headers.has('range'))return;                           // part of a file (audio seeking): the browser handles it
  const store=SHELL.has(rel)?CACHE:MEDIA,nav=req.mode==='navigate';
  e.respondWith((async()=>{const hit=await caches.match(req,{ignoreSearch:nav});
    const update=(async()=>{try{const r=await fresh(req.url,hit);
        if(r!==hit&&r.ok&&r.status===200){await (await caches.open(store)).put(nav?(rel||'./'):req,r.clone())}
        return r}catch(err){return hit||Response.error()}})();
    if(hit){e.waitUntil(update.catch(()=>{}));return hit}
    return update})())});
