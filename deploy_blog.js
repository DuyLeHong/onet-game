// Edit-on-live deploy of the blog (run in a dash.cloudflare.com tab). Keeps every live file and Duy's dash edits.
// await __blog({raw:'https://raw.githubusercontent.com/DuyLeHong/onet-game/<sha>/blog.json', dry:true})  -> builds into window.__chg
// await __blog({raw:..., dry:false}) -> uploads changed files and deploys to production.
window.__blog = async (C) => {
  const st = window.__bst = { step: 'start' };
  try {
    const acc = '39249e3780584101d9602c1ec644f0d1', P = 'learn-korean-hangul', api = p => '/api/v4' + p, live = 'https://learn-korean-hangul.pages.dev';
    const D = await (await fetch(C.raw)).json(); const TODAY = D.published;
    const deps = await (await fetch(api(`/accounts/${acc}/pages/projects/${P}/deployments?per_page=1`))).json();
    const depId = deps.result[0].id; st.base = depId.slice(0, 8);
    const det = (await (await fetch(api(`/accounts/${acc}/pages/projects/${P}/deployments/${depId}/?force=true`))).json()).result;
    const manifest = { ...det.files };
    const meta = JSON.parse((await (await fetch(api(`/accounts/${acc}/pages/projects/${P}/deployments/${depId}/build_metadata`))).json()).result.metadata || '{}');
    let headers = '';
    for (const r of (meta.headers?.parsedHeaders?.rules || [])) { headers += r.path + '\n'; for (const [k, v] of Object.entries(r.headers || {})) headers += `  ${k}: ${v}\n`; for (const u of (r.unsetHeaders || [])) headers += `  ! ${u}\n`; }
    const rr = meta.redirects?.parsedRedirects?.rules || []; let redirects = ''; for (const r of rr) redirects += `${r.from} ${r.to} ${r.status || 302}\n`;
    st.hdrRules = (meta.headers?.parsedHeaders?.rules || []).length;
    const get = async p => { const r = await fetch(live + p, { cache: 'no-store' }); if (!r.ok) throw new Error('fetch ' + p + ' ' + r.status); return r.text(); };
    const enc = new TextEncoder(); const changed = {};
    // images -> webp (max 1200 wide)
    st.step = 'images'; const dims = {};
    for (const [name, file] of Object.entries(D.images)) {
      const q = 'https://commons.wikimedia.org/w/api.php?origin=*&format=json&action=query&prop=imageinfo&iiprop=url&iiurlwidth=1200&titles=' + encodeURIComponent('File:' + file);
      const j = await (await fetch(q)).json(); const ii = Object.values(j.query.pages)[0].imageinfo[0];
      const blob = await (await fetch(ii.thumburl || ii.url)).blob(); const bmp = await createImageBitmap(blob);
      const w = Math.min(1200, bmp.width), h = Math.round(bmp.height * w / bmp.width);
      const cv = new OffscreenCanvas(w, h); cv.getContext('2d').drawImage(bmp, 0, 0, w, h);
      const out = await cv.convertToBlob({ type: 'image/webp', quality: 0.8 });
      changed[`/blog/img/${name}.webp`] = new Uint8Array(await out.arrayBuffer()); dims[name] = [w, h];
    }
    st.dims = dims;
    const fill = s => s.replace(/\{([WH]):([a-z0-9]+)\}/g, (_, k, n) => dims[n][k === 'W' ? 0 : 1]);
    // phrase audio sprites from the live phrase pages: ko -> data-a
    st.step = 'audio'; const AU = {};
    const topics = Object.keys(manifest).filter(k => /^\/phrases\/[^/]+\/index\.html$/.test(k));
    for (const k of topics) { const d = new DOMParser().parseFromString(await get(k.replace('index.html', '')), 'text/html'); for (const b of d.querySelectorAll('button[data-a][data-say]')) AU[b.dataset.say.replace(/[?.!]$/, '')] ??= b.dataset.a; }
    st.audio = Object.keys(AU).length;
    // templates
    st.step = 'build';
    const tpl = { en: await get('/romanization/'), vi: await get('/vi/romanization/') };
    const pth = (lang, key) => { const p = '/' + (key ? key.replace(/^\/|\/$/g, '') + '/' : ''); return lang === 'en' ? p : '/vi' + p; };
    const NAVLBL = 'Blog';
    const CSS = '.post{max-width:780px;margin:0 auto}.post h2{margin-top:38px;line-height:1.25}.post p,.post li{font-size:17px;line-height:1.65}.bf{margin:26px 0}.bf img{width:100%;height:auto;border-radius:14px;display:block;background:#eef1f7}.bf figcaption{font-size:14px;color:#47567a;margin-top:8px}.bf .cr{display:block;font-size:12px;color:#6a7896;margin-top:2px}.bf .cr a{color:inherit}.toc{background:#f4f7fc;border:1px solid #e3e8f2;border-radius:12px;padding:14px 18px;margin:22px 0}.toc ol{margin:8px 0 0;padding-inline-start:22px}.toc li{font-size:15px}.tw{overflow-x:auto;margin:14px 0}.tw table{min-width:0}.tw td,.tw th{padding:8px 10px;text-align:start;vertical-align:middle}.rr{color:#47567a}.phead .meta{font-size:14px;opacity:.85;margin-top:12px}.post-card img{width:100%;height:auto;aspect-ratio:16/10;object-fit:cover;border-radius:10px;margin-bottom:10px}.post-card .more{display:inline-block;margin-top:8px;color:#0047a0;font-weight:600}.post .app,.wrap>.app{margin:30px 0}#faq{padding-block:20px}';
    const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
    const newUrls = [];
    const addNav = (doc, lang, cur) => {
      const nav = doc.querySelector('nav.main'); if (!nav || nav.querySelector(`a[href="${pth(lang, 'blog')}"]`)) return false;
      const a = doc.createElement('a'); a.href = pth(lang, 'blog'); a.textContent = NAVLBL; if (cur) a.setAttribute('aria-current', 'page'); nav.appendChild(a); return true;
    };
    for (const pg of D.pages) {
      const doc = new DOMParser().parseFromString(tpl[pg.lang], 'text/html');
      const u = live + pth(pg.lang, pg.key), ue = live + pth('en', pg.key);
      doc.title = pg.title;
      const set = (sel, attr, v) => { const el = doc.querySelector(sel); if (el) el.setAttribute(attr, v); };
      set('meta[name="description"]', 'content', pg.meta); set('link[rel="canonical"]', 'href', u);
      for (const l of doc.querySelectorAll('link[rel="alternate"][hreflang]')) l.href = l.hreflang === 'vi' ? live + pth('vi', pg.key) : ue;
      set('meta[property="og:type"]', 'content', pg.type); set('meta[property="og:title"]', 'content', pg.title); set('meta[property="og:description"]', 'content', pg.meta);
      set('meta[property="og:url"]', 'content', u); set('meta[property="og:image"]', 'content', pg.og_img); set('meta[name="twitter:title"]', 'content', pg.title);
      set('meta[name="twitter:description"]', 'content', pg.meta); set('meta[name="twitter:image"]', 'content', pg.og_img);
      for (const m of doc.querySelectorAll('meta[property="og:image:width"],meta[property="og:image:height"]')) m.remove();
      if (pg.type === 'article') { const m = doc.createElement('meta'); m.setAttribute('property', 'article:published_time'); m.content = TODAY; doc.head.appendChild(m); }
      for (const s of doc.querySelectorAll('script[type="application/ld+json"]')) s.remove();
      const tplLd = JSON.parse(new DOMParser().parseFromString(tpl[pg.lang], 'text/html').querySelector('script[type="application/ld+json"]').textContent);
      const common = (tplLd['@graph'] || []).filter(x => x['@type'] === 'WebSite' || x['@type'] === 'Organization');
      const ld = doc.createElement('script'); ld.type = 'application/ld+json';
      ld.textContent = JSON.stringify({ '@context': 'https://schema.org', '@graph': [...common, ...pg.ld] }).replace(/<\//g, '<\\/'); doc.head.appendChild(ld);
      const sty = doc.createElement('style'); sty.textContent = CSS; doc.head.appendChild(sty);
      // header / footer links that point to the template page
      for (const el of doc.querySelectorAll('a[href],option[value]')) {
        if (el.closest('nav.main')) continue;
        const at = el.tagName === 'A' ? 'href' : 'value', v = el.getAttribute(at);
        if (v === '/romanization/') el.setAttribute(at, pth('en', pg.key)); else if (v === '/vi/romanization/') el.setAttribute(at, pth('vi', pg.key));
      }
      for (const a of doc.querySelectorAll('nav.main a[aria-current]')) a.removeAttribute('aria-current');
      addNav(doc, pg.lang, true);
      let main = fill(pg.main).replace(/<button class="say" type="button" data-say="([^"]+)"/g, (m, ko) => { const k = ko.replace(/&amp;/g, '&').replace(/[?.!]$/, ''); return AU[k] ? m + ` data-a="${AU[k]}"` : m; });
      doc.querySelector('main').innerHTML = main;
      for (const t of doc.querySelectorAll('footer time')) { t.setAttribute('datetime', TODAY); t.textContent = pg.lang === 'vi' ? 'Cập nhật: 19/12/2026' : 'Last updated: 19 December 2026'; }
      changed[pth(pg.lang, pg.key) + 'index.html'] = enc.encode('<!DOCTYPE html>\n' + doc.documentElement.outerHTML);
      newUrls.push(u);
    }
    // existing pages: nav link (+ blog section on the two home pages)
    st.step = 'nav'; const navTouched = [];
    for (const k of Object.keys(manifest).filter(k => k.endsWith('.html') && !k.startsWith('/blog') && !k.startsWith('/vi/blog'))) {
      const p = k.replace(/index\.html$/, ''); const html = await get(p);
      if (!html.includes('<nav class="main"')) continue;
      const lang = p.startsWith('/vi/') ? 'vi' : 'en';
      let out = html;
      const navEnd = out.indexOf('</nav>', out.indexOf('<nav class="main"'));
      if (!out.slice(out.indexOf('<nav class="main"'), navEnd).includes(`href="${pth(lang, 'blog')}"`)) out = out.slice(0, navEnd) + `<a href="${pth(lang, 'blog')}">${NAVLBL}</a>` + out.slice(navEnd);
      if ((p === '/' || p === '/vi/') && !out.includes('id="blog"')) {
        const h = lang === 'vi' ? 'Bài viết mới trên blog' : 'From the blog';
        const sec = `<section id="blog"><h2>${h}</h2><div class="grid">${D.home_cards[lang]}</div></section>`;
        const i = out.indexOf('<section id="faq"'); out = i > 0 ? out.slice(0, i) + sec + out.slice(i) : out.replace('</main>', sec + '</main>');
        out = out.replace(/"dateModified":"[^"]*"/g, `"dateModified":"${TODAY}"`).replace(/"dateModified": "[^"]*"/g, `"dateModified": "${TODAY}"`);
      }
      if (out !== html) { changed[k] = enc.encode(out); navTouched.push(p); }
    }
    st.nav = navTouched.length;
    // sitemap
    st.step = 'sitemap'; let sm = await get('/sitemap.xml');
    const blocks = D.pages.filter(p => p.lang === 'en').map(p => {
      const en = live + pth('en', p.key), vi = live + pth('vi', p.key);
      const alt = `\n<xhtml:link rel="alternate" hreflang="en" href="${en}"/>\n<xhtml:link rel="alternate" hreflang="vi" href="${vi}"/>\n<xhtml:link rel="alternate" hreflang="x-default" href="${en}"/>`;
      return [en, vi].filter(x => !sm.includes(`<loc>${x}</loc>`)).map(x => `<url><loc>${x}</loc><lastmod>${TODAY}</lastmod>${alt}</url>`).join('\n');
    }).filter(Boolean).join('\n');
    for (const hp of [live + '/', live + '/vi/']) sm = sm.replace(new RegExp('(<loc>' + hp.replace(/[.*+?^${}()|[\]\\/]/g, '\\$&') + '</loc>)<lastmod>[^<]*</lastmod>'), `$1<lastmod>${TODAY}</lastmod>`);
    if (blocks) sm = sm.replace('</urlset>', blocks + '\n</urlset>');
    changed['/sitemap.xml'] = enc.encode(sm);
    const smUrls = [...sm.matchAll(/<loc>([^<]+)<\/loc>/g)].map(m => m[1]); window.__urls = smUrls; st.smUrls = smUrls.length;
    // llms
    st.step = 'llms';
    for (const p of ['/llms.txt', '/llms-full.txt']) {
      if (!manifest[p]) continue; let x = await get(p); if (x.includes('/blog/')) continue;
      x = x.replace(/\n- Last updated: [^\n]*/g, '').replace(/\s*$/, '') + D.llms + `\n- Last updated: ${TODAY}\n`; changed[p] = enc.encode(x);
    }
    st.changed = Object.keys(changed).length; st.newUrls = newUrls; st.navPages = navTouched;
    window.__chg = changed;
    if (C.dry) { st.step = 'dry'; return st; }
    // upload + deploy
    st.step = 'upload';
    const hex = b => [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, '0')).join('');
    const MIME = { html: 'text/html', txt: 'text/plain', xml: 'application/xml', jpg: 'image/jpeg', webp: 'image/webp' };
    const b64 = u => { let s = ''; for (let i = 0; i < u.length; i += 0x8000) s += String.fromCharCode.apply(null, u.subarray(i, i + 0x8000)); return btoa(s); };
    const batch = [];
    for (const [k, d] of Object.entries(changed)) { const h = hex(await crypto.subtle.digest('SHA-256', d)).slice(0, 32); manifest[k] = h; batch.push({ key: h, value: b64(d), metadata: { contentType: MIME[k.split('.').pop()] || 'application/octet-stream' }, base64: true }); }
    const tok = await (await fetch(api(`/accounts/${acc}/pages/projects/${P}/upload-token`))).json();
    const H = { Authorization: 'Bearer ' + tok.result.jwt, 'Content-Type': 'application/json' };
    for (let i = 0; i < batch.length; i += 20) { const up = await (await fetch(api('/pages/assets/upload'), { method: 'POST', headers: H, body: JSON.stringify(batch.slice(i, i + 20)) })).json(); if (!up.success) throw new Error('upload ' + JSON.stringify(up.errors)); }
    await fetch(api('/pages/assets/upsert-hashes'), { method: 'POST', headers: H, body: JSON.stringify({ hashes: Object.values(manifest) }) });
    st.step = 'deploy';
    const fd = new FormData(); fd.append('manifest', JSON.stringify(manifest)); fd.append('branch', 'main');
    if (headers) fd.append('_headers', new File([headers], '_headers'));
    if (redirects) fd.append('_redirects', new File([redirects], '_redirects'));
    const dep = await (await fetch(api(`/accounts/${acc}/pages/projects/${P}/deployments`), { method: 'POST', body: fd })).json();
    if (!dep.success) throw new Error('deploy ' + JSON.stringify(dep.errors));
    st.id = dep.result.id.slice(0, 8); st.step = 'done';
  } catch (e) { st.error = st.step + ': ' + String(e && e.message || e); }
  return st;
};
'ok'
