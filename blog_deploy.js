// Adds blog posts to a live Cloudflare Pages site by editing the live deployment (keeps every other file).
// Run in a dash.cloudflare.com tab: await window.__blog({project, data: <blog.json>, dry})
window.__blog = async (C) => {
  const S = window.__bst = window.__bst || {}; const st = S[C.project] = { step: 'start' };
  try {
    const acc = '39249e3780584101d9602c1ec644f0d1', api = p => '/api/v4' + p, live = `https://${C.project}.pages.dev`;
    const D = C.data, TODAY = D.today, LANGS = ['en', 'vi'];
    const deps = await (await fetch(api(`/accounts/${acc}/pages/projects/${C.project}/deployments?per_page=1`))).json();
    const depId = deps.result[0].id; st.base = depId.slice(0, 8);
    const det = (await (await fetch(api(`/accounts/${acc}/pages/projects/${C.project}/deployments/${depId}/?force=true`))).json()).result;
    const manifest = { ...det.files };
    const meta = JSON.parse((await (await fetch(api(`/accounts/${acc}/pages/projects/${C.project}/deployments/${depId}/build_metadata`))).json()).result.metadata || '{}');
    let headers = '';
    for (const r of (meta.headers?.parsedHeaders?.rules || [])) {
      headers += r.path + '\n';
      for (const [k, v] of Object.entries(r.headers || {})) headers += `  ${k}: ${v}\n`;
      for (const u of (r.unsetHeaders || [])) headers += `  ! ${u}\n`;
    }
    let redirects = '';
    const rr = meta.redirects?.parsedRedirects?.rules || meta.redirects?.rules || [];
    for (const r of rr) redirects += `${r.from} ${r.to} ${r.status || 302}\n`;
    st.hdrRules = (meta.headers?.parsedHeaders?.rules || []).length; st.redirRules = rr.length;
    const changed = {}; const enc = new TextEncoder();
    const get = async p => { const r = await fetch(live + p, { cache: 'no-store' }); if (!r.ok) throw new Error('fetch ' + p + ' ' + r.status); return r.text(); };
    const E = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
    const put = (p, html) => { changed[p.endsWith('/') ? p + 'index.html' : p] = enc.encode(html); };

    // ---- images: Wikimedia Commons -> 1200px webp (display) + jpg (og)
    st.step = 'images';
    const files = [...new Set(Object.values(D.img).map(i => i.file))];
    const ij = await (await fetch('https://commons.wikimedia.org/w/api.php?action=query&format=json&origin=*&prop=imageinfo&iiprop=url&iiurlwidth=1280&titles=' + encodeURIComponent(files.map(f => 'File:' + f).join('|')))).json();
    const thumb = {}, page = {};
    for (const p of Object.values(ij.query.pages)) { thumb[p.title.slice(5)] = p.imageinfo[0].thumburl; page[p.title.slice(5)] = p.imageinfo[0].descriptionurl; }
    const IM = {};
    for (const [key, im] of Object.entries(D.img)) {
      const base = im.same || key;
      if (!IM[base]) {
        const blob = await (await fetch(thumb[im.file])).blob();
        const bmp = await createImageBitmap(blob);
        const w = 1200, h = Math.round(bmp.height * w / bmp.width);
        const cv = new OffscreenCanvas(w, h); cv.getContext('2d').drawImage(bmp, 0, 0, w, h);
        const webp = new Uint8Array(await (await cv.convertToBlob({ type: 'image/webp', quality: 0.8 })).arrayBuffer());
        const jpg = new Uint8Array(await (await cv.convertToBlob({ type: 'image/jpeg', quality: 0.82 })).arrayBuffer());
        changed[`/blog/img/${base}.webp`] = webp; changed[`/blog/img/${base}.jpg`] = jpg;
        IM[base] = { w, h, kb: Math.round(webp.length / 1024) };
      }
      IM[key] = { ...IM[base], src: `/blog/img/${base}.webp`, jpg: `/blog/img/${base}.jpg`, page: page[im.file] };
    }
    st.images = Object.fromEntries(Object.entries(IM).map(([k, v]) => [k, v.w + 'x' + v.h + ' ' + v.kb + 'KB']));
    const credit = (key, lang) => { const im = D.img[key], u = D.ui[lang]; return `${u.photo}: <a href="${IM[key].page}" rel="noopener">${E(im.author)}</a>, <a href="${im.licurl}" rel="license noopener">${E(im.lic)}</a>, ${u.via}`; };
    const figure = (key, lang, hero) => `<figure class="bimg${hero ? ' hero-img' : ''}"><img src="${IM[key].src}" width="${IM[key].w}" height="${IM[key].h}" alt="${E(D.img[key][lang])}"${hero ? ' fetchpriority="high"' : ' loading="lazy"'} decoding="async"><figcaption>${E(D.img[key][lang])} <small>${credit(key, lang)}</small></figcaption></figure>`;

    // ---- templates: live grammar index pages
    st.step = 'templates';
    const TPL = { en: await get('/russian-grammar/'), vi: await get('/vi/ngu-phap-tieng-nga/') };
    const CSS = `<style id="blog-css">.blog article{max-width:760px;margin:0 auto}.blog .bmeta{opacity:.75;font-size:14px;margin:-4px 0 16px}.blog .bimg{margin:20px 0}.blog .bimg img{width:100%;height:auto;border-radius:14px;display:block}.blog .bimg figcaption{font-size:14px;opacity:.85;margin-top:6px;line-height:1.45}.blog .bimg small{display:block;opacity:.8;font-size:12px}.blog .btoc{border:1px solid rgba(128,128,128,.3);border-radius:12px;padding:12px 18px;margin:16px 0}.blog .btoc ol{margin:6px 0 0;padding-left:20px}.blog article h2{margin-top:32px}.blog article li{margin:4px 0}.blog .faq details{border-bottom:1px solid rgba(128,128,128,.25);padding:10px 0}.blog .faq summary{font-weight:600;cursor:pointer}.blog .plist{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:16px;margin:16px 0}.blog .pcard{display:block;text-decoration:none;color:inherit;border:1px solid rgba(128,128,128,.3);border-radius:14px;overflow:hidden}.blog .pcard img{width:100%;aspect-ratio:16/9;object-fit:cover;display:block}.blog .pcard div{padding:12px 14px}.blog .pcard b{display:block;line-height:1.35;margin-bottom:6px}.blog .pcard span{font-size:14px;opacity:.8}</style>`;
    const other = l => l === 'en' ? 'vi' : 'en';
    const build = (lang, paths, o) => {
      // paths: {en, vi}; o: {title, desc, crumbs:[[name,path]], main, ld:[], ogImg, article}
      const doc = new DOMParser().parseFromString(TPL[lang], 'text/html');
      const url = live + paths[lang];
      doc.title = o.title;
      const setm = (sel, v) => { const m = doc.querySelector(sel); if (m) m.setAttribute('content', v); };
      setm('meta[name="description"]', o.desc);
      doc.querySelector('link[rel="canonical"]').href = url;
      for (const l of doc.querySelectorAll('link[rel="alternate"][hreflang]')) l.href = live + (l.hreflang === 'x-default' ? paths.en : paths[l.hreflang]);
      setm('meta[property="og:type"]', o.article ? 'article' : 'website');
      setm('meta[property="og:title"]', o.title); setm('meta[name="twitter:title"]', o.title);
      setm('meta[property="og:description"]', o.desc); setm('meta[name="twitter:description"]', o.desc);
      setm('meta[property="og:url"]', url);
      if (o.ogImg) { setm('meta[property="og:image"]', live + o.ogImg.jpg); setm('meta[name="twitter:image"]', live + o.ogImg.jpg); setm('meta[property="og:image:width"]', String(o.ogImg.w)); setm('meta[property="og:image:height"]', String(o.ogImg.h)); }
      if (o.article) for (const [p, v] of [['article:published_time', TODAY], ['article:modified_time', TODAY], ['article:author', D.ui[lang].by]]) { const m = doc.createElement('meta'); m.setAttribute('property', p); m.content = v; doc.querySelector('meta[property="og:url"]').after(m); }
      for (const a of doc.querySelectorAll('nav.langsel a[hreflang]')) { a.setAttribute('href', paths[a.hreflang]); if (a.hreflang === lang) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current'); }
      for (const a of doc.querySelectorAll('nav.topnav a')) a.removeAttribute('aria-current');
      for (const nav of doc.querySelectorAll('nav.topnav')) if (!nav.querySelector('a[href="' + D.ui[lang].index + '"]')) { const a = doc.createElement('a'); a.href = D.ui[lang].index; a.textContent = D.ui[lang].blog; nav.append(a); }
      const cr = doc.querySelector('nav.crumbs');
      cr.innerHTML = o.crumbs.map(([n, p], i) => i === o.crumbs.length - 1 ? `<span>${E(n)}</span>` : `<a href="${p}">${E(n)}</a>`).join(' › ');
      const main = doc.querySelector('main');
      const cta = main.querySelector('section.appcta')?.outerHTML || '';
      main.className = 'wrap tool blog';
      main.innerHTML = o.main + cta;
      doc.head.insertAdjacentHTML('beforeend', CSS);
      // JSON-LD
      for (const s of doc.querySelectorAll('script[type="application/ld+json"]')) s.remove();
      const graph = [{ '@type': 'WebPage', '@id': url + '#webpage', url, name: o.title, description: o.desc, inLanguage: lang, isPartOf: { '@id': live + '/#website' }, datePublished: TODAY, dateModified: TODAY, ...(o.ogImg ? { primaryImageOfPage: { '@id': url + '#image' } } : {}) },
        { '@type': 'BreadcrumbList', itemListElement: o.crumbs.map(([n, p], i) => ({ '@type': 'ListItem', position: i + 1, name: n, item: live + p })) }, ...o.ld];
      const ld = doc.createElement('script'); ld.type = 'application/ld+json'; ld.textContent = JSON.stringify({ '@context': 'https://schema.org', '@graph': graph }); doc.head.append(ld);
      // footer date
      for (const t of doc.querySelectorAll('footer time')) { t.setAttribute('datetime', TODAY); t.textContent = D.ui[lang].date_fmt; }
      return '<!DOCTYPE html>\n' + doc.documentElement.outerHTML;
    };
    const pubLD = lang => ({ '@type': 'Organization', name: 'Duy Le', url: live + D.ui[lang].home_path });
    const card = (p, lang) => { const d = p[lang]; return `<a class="pcard" href="${d.slug}"><img src="${IM[d.img].src}" width="${IM[d.img].w}" height="${IM[d.img].h}" alt="" loading="lazy" decoding="async"><div><b>${E(d.h1)}</b><span>${E(d.desc)}</span></div></a>`; };

    // ---- posts
    st.step = 'posts';
    const newUrls = [];
    for (const p of D.posts) {
      const paths = { en: p.en.slug, vi: p.vi.slug };
      for (const lang of LANGS) {
        const d = p[lang], u = D.ui[lang], url = live + d.slug;
        const body = d.body.replace(/\{\{img:(\w+)\}\}/g, (m, k) => figure(k, lang, false));
        const toc = `<nav class="btoc" aria-label="${E(u.toc)}"><b>${E(u.toc)}</b><ol>${d.toc.map(([id, h]) => `<li><a href="#${id}">${h}</a></li>`).join('')}${d.faq.length ? `<li><a href="#faq">${E(u.faq)}</a></li>` : ''}</ol></nav>`;
        const faq = `<section class="faq" id="faq"><h2>${E(u.faq)}</h2>${d.faq.map(([q, a]) => `<details><summary>${E(q)}</summary><p>${E(a)}</p></details>`).join('')}</section>`;
        const credits = [...new Set([d.img, ...[...d.body.matchAll(/\{\{img:(\w+)\}\}/g)].map(m => m[1])])];
        const rel = D.posts.filter(x => x !== p).map(x => card(x, lang)).join('');
        const main = `<article><h1>${E(d.h1)}</h1><p class="bmeta">${E(u.published)} <time datetime="${TODAY}">${E(u.date_fmt)}</time> · ${E(u.by)} · ${d.minutes} ${E(u.min)}</p><p class="lead">${E(d.lead)}</p>${figure(d.img, lang, true)}${toc}${body}${faq}</article><section><h2>${E(u.related)}</h2><div class="plist">${rel}</div></section>`;
        const ld = [{ '@type': 'BlogPosting', '@id': url + '#article', mainEntityOfPage: { '@id': url + '#webpage' }, headline: d.title.slice(0, 110), description: d.desc, inLanguage: lang, datePublished: TODAY, dateModified: TODAY, wordCount: d.words,
          author: { '@type': 'Person', name: u.by, url: 'https://apps.apple.com/developer/duy-le/id1229494014' }, publisher: pubLD(lang),
          image: { '@type': 'ImageObject', '@id': url + '#image', url: live + IM[d.img].jpg, width: IM[d.img].w, height: IM[d.img].h, caption: D.img[d.img][lang], creditText: D.img[d.img].author, license: D.img[d.img].licurl, acquireLicensePage: IM[d.img].page },
          isPartOf: { '@id': live + u.index + '#blog' } },
          { '@type': 'FAQPage', mainEntity: d.faq.map(([q, a]) => ({ '@type': 'Question', name: q, acceptedAnswer: { '@type': 'Answer', text: a } })) }];
        put(d.slug, build(lang, paths, { title: d.title, desc: d.desc, article: true, ogImg: IM[d.img], crumbs: [[u.home, u.home_path], [u.blog, u.index], [d.h1, d.slug]], main, ld }));
        newUrls.push([d.slug, paths]);
      }
    }
    // ---- blog index
    const ipaths = { en: D.ui.en.index, vi: D.ui.vi.index };
    for (const lang of LANGS) {
      const u = D.ui[lang];
      const main = `<h1>${E(u.index_h1)}</h1><p class="lead">${E(u.index_lead)}</p><div class="plist">${D.posts.map(p => card(p, lang)).join('')}</div>`;
      const ld = [{ '@type': 'Blog', '@id': live + u.index + '#blog', name: u.index_h1, description: u.index_desc, inLanguage: lang, publisher: pubLD(lang),
        blogPost: D.posts.map(p => ({ '@type': 'BlogPosting', headline: p[lang].title.slice(0, 110), url: live + p[lang].slug, datePublished: TODAY, image: live + IM[p[lang].img].jpg })) }];
      put(u.index, build(lang, ipaths, { title: u.index_title, desc: u.index_desc, ogImg: IM[D.posts[0][lang].img], crumbs: [[u.home, u.home_path], [u.blog, u.index]], main, ld }));
      newUrls.push([u.index, ipaths]);
    }

    // ---- home pages: blog section before .final
    st.step = 'home';
    const touchedUrls = [];
    const stampLD = doc => { for (const s of doc.querySelectorAll('script[type="application/ld+json"]')) s.textContent = s.textContent.replace(/"dateModified"\s*:\s*"[^"]*"/g, `"dateModified": "${TODAY}"`); };
    for (const lang of LANGS) {
      const u = D.ui[lang], p = u.home_path;
      const doc = new DOMParser().parseFromString(await get(p), 'text/html');
      if (!doc.getElementById('blog-home')) {
        const sec = doc.createElement('section'); sec.id = 'blog-home';
        sec.innerHTML = `<style>#blog-home .plist{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:16px;margin:16px 0}#blog-home .pcard{display:block;text-decoration:none;color:inherit;border:1px solid rgba(128,128,128,.3);border-radius:14px;overflow:hidden}#blog-home .pcard img{width:100%;aspect-ratio:16/9;object-fit:cover;display:block}#blog-home .pcard div{padding:12px 14px}#blog-home .pcard b{display:block;line-height:1.35;margin-bottom:6px}#blog-home .pcard span{font-size:14px;opacity:.8}</style><div class="wrap"><h2>${E(u.home_h)}</h2><div class="plist">${D.posts.map(x => card(x, lang)).join('')}</div><p><a href="${u.index}">${E(u.home_all)} ›</a></p></div>`;
        const fin = doc.querySelector('section.final');
        if (fin) fin.before(sec); else doc.querySelector('main').append(sec);
      }
      stampLD(doc);
      put(p, '<!DOCTYPE html>\n' + doc.documentElement.outerHTML); touchedUrls.push(p);
    }
    // ---- related tool pages: "read more" box before the app CTA
    for (const [p, keys] of Object.entries(D.links)) {
      const lang = p.startsWith('/vi/') ? 'vi' : 'en', u = D.ui[lang];
      const doc = new DOMParser().parseFromString(await get(p), 'text/html');
      if (doc.getElementById('blog-more')) continue;
      const box = doc.createElement('section'); box.id = 'blog-more'; box.className = 'card';
      box.innerHTML = `<h2>${E(u.more)}</h2><ul>${keys.map(k => D.posts.find(x => x.key === k)[lang]).map(d => `<li><a href="${d.slug}">${E(d.h1)}</a></li>`).join('')}</ul>`;
      const main = doc.querySelector('main'), cta = main.querySelector('section.appcta');
      if (cta) cta.before(box); else main.append(box);
      stampLD(doc);
      for (const t of doc.querySelectorAll('footer time')) { t.setAttribute('datetime', TODAY); t.textContent = u.date_fmt; }
      put(p, '<!DOCTYPE html>\n' + doc.documentElement.outerHTML); touchedUrls.push(p);
    }

    // ---- sitemap
    st.step = 'sitemap';
    let sm = await get('/sitemap.xml');
    if (/<sitemapindex/.test(sm)) throw new Error('sitemap index not handled');
    for (const p of touchedUrls) {
      const re = new RegExp('(<loc>' + (live + p).replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '</loc>\\s*)(<lastmod>[^<]*</lastmod>)?');
      sm = sm.replace(re, (a, l) => `${l}<lastmod>${TODAY}</lastmod>`);
    }
    let add = '';
    for (const [p, paths] of newUrls) {
      if (sm.includes(`<loc>${live + p}</loc>`)) continue;
      add += `  <url>\n    <loc>${live + p}</loc>\n    <lastmod>${TODAY}</lastmod>\n` + LANGS.map(l => `    <xhtml:link rel="alternate" hreflang="${l}" href="${live + paths[l]}"/>\n`).join('') + `    <xhtml:link rel="alternate" hreflang="x-default" href="${live + paths.en}"/>\n  </url>\n`;
    }
    sm = sm.replace('</urlset>', add + '</urlset>');
    changed['/sitemap.xml'] = enc.encode(sm);
    // ---- llms
    for (const f of ['/llms.txt', '/llms-full.txt']) {
      if (!manifest[f]) continue;
      let x = await get(f);
      if (x.includes('/blog/')) continue;
      x = x.replace(/\s*$/, '') + '\n\n## Blog\n' + D.posts.map(p => `- [${p.en.title}](${live + p.en.slug}): ${p.en.desc} Vietnamese: ${live + p.vi.slug}`).join('\n') + `\n- Blog index: ${live}/blog/ (English), ${live}/vi/blog/ (Vietnamese)\n- Last updated: ${TODAY}\n`;
      changed[f] = enc.encode(x);
    }
    st.newUrls = newUrls.map(x => x[0]); st.touched = touchedUrls;
    window.__blogUrls = [...newUrls.map(x => live + x[0]), ...touchedUrls.map(p => live + p), live + '/sitemap.xml'];
    st.key = Object.keys(manifest).map(k => (k.match(/^\/([0-9a-f]{32})\.txt$/) || [])[1]).filter(Boolean);

    // ---- upload + deploy
    st.step = 'upload';
    const hex = b => [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, '0')).join('');
    const MIME = { html: 'text/html', txt: 'text/plain', xml: 'application/xml', jpg: 'image/jpeg', webp: 'image/webp' };
    const b64 = u => { let s = ''; for (let i = 0; i < u.length; i += 0x8000) s += String.fromCharCode.apply(null, u.subarray(i, i + 0x8000)); return btoa(s); };
    const batch = [];
    for (const [k, d] of Object.entries(changed)) {
      const h = hex(await crypto.subtle.digest('SHA-256', d)).slice(0, 32); manifest[k] = h;
      batch.push({ key: h, value: b64(d), metadata: { contentType: MIME[k.split('.').pop()] || 'application/octet-stream' }, base64: true });
    }
    st.changed = Object.keys(changed).length;
    window.__bchg = changed;
    if (C.dry) { st.step = 'dry'; return st; }
    const tok = await (await fetch(api(`/accounts/${acc}/pages/projects/${C.project}/upload-token`))).json();
    const H = { Authorization: 'Bearer ' + tok.result.jwt, 'Content-Type': 'application/json' };
    for (let i = 0; i < batch.length; i += 10) {
      const up = await (await fetch(api('/pages/assets/upload'), { method: 'POST', headers: H, body: JSON.stringify(batch.slice(i, i + 10)) })).json();
      if (!up.success) throw new Error('upload ' + JSON.stringify(up.errors));
    }
    await fetch(api('/pages/assets/upsert-hashes'), { method: 'POST', headers: H, body: JSON.stringify({ hashes: Object.values(manifest) }) });
    st.step = 'deploy';
    const fd = new FormData(); fd.append('manifest', JSON.stringify(manifest)); fd.append('branch', 'main');
    if (headers) fd.append('_headers', new File([headers], '_headers'));
    if (redirects) fd.append('_redirects', new File([redirects], '_redirects'));
    const dep = await (await fetch(api(`/accounts/${acc}/pages/projects/${C.project}/deployments`), { method: 'POST', body: fd })).json();
    if (!dep.success) throw new Error('deploy ' + JSON.stringify(dep.errors));
    st.id = dep.result.id.slice(0, 8); st.step = 'done';
  } catch (e) { st.error = String(e && e.message || e) + ' @' + st.step; }
  return st;
};
'ok'
