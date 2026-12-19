// Adds the blog (EN + VI) to the LIVE learn-french-words-grammar deployment (edit-on-live, keeps dash edits).
// Run in a dash.cloudflare.com tab: window.__POSTS_URL = raw URL of posts.json; await __blog({dry:true}) then __blog({}).
window.__blog = async (C) => {
  const st = window.__bst = { step: 'start' };
  try {
    const acc = '39249e3780584101d9602c1ec644f0d1', P = 'learn-french-words-grammar', api = p => '/api/v4' + p, B = `https://${P}.pages.dev`;
    const TODAY = '2026-12-19', NOW = '2026-12-19T22:30:00+07:00';
    const D = await (await fetch(window.__POSTS_URL, { cache: 'no-store' })).json();
    const deps = await (await fetch(api(`/accounts/${acc}/pages/projects/${P}/deployments?per_page=1`))).json();
    const depId = deps.result[0].id; st.base = depId.slice(0, 8);
    const det = (await (await fetch(api(`/accounts/${acc}/pages/projects/${P}/deployments/${depId}/?force=true`))).json()).result;
    const manifest = { ...det.files };
    const meta = JSON.parse((await (await fetch(api(`/accounts/${acc}/pages/projects/${P}/deployments/${depId}/build_metadata`))).json()).result.metadata || '{}');
    let headers = '';
    for (const r of (meta.headers?.parsedHeaders?.rules || [])) {
      headers += r.path + '\n';
      for (const [k, v] of Object.entries(r.headers || {})) headers += `  ${k}: ${v}\n`;
      for (const u of (r.unsetHeaders || [])) headers += `  ! ${u}\n`;
    }
    const rr = meta.redirects?.parsedRedirects?.rules || meta.redirects?.rules || [];
    let redirects = ''; for (const r of rr) redirects += `${r.from} ${r.to} ${r.status || 302}\n`;
    st.hdrRules = (meta.headers?.parsedHeaders?.rules || []).length; st.redirRules = rr.length;
    const changed = {}; const enc = new TextEncoder();
    const get = async p => { const r = await fetch(B + p, { cache: 'no-store' }); if (!r.ok) throw new Error('fetch ' + p + ' ' + r.status); return r.text(); };
    const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
    const unesc = s => { const t = document.createElement('textarea'); t.innerHTML = s; return t.value; };

    // images: Commons thumbs -> webp
    st.step = 'images';
    const titles = Object.values(D.images).map(i => 'File:' + i.file);
    const ij = await (await fetch('https://commons.wikimedia.org/w/api.php?origin=*&action=query&format=json&prop=imageinfo&iiprop=url&iiurlwidth=1200&titles=' + encodeURIComponent(titles.join('|')))).json();
    const byTitle = {}; for (const p of Object.values(ij.query.pages)) byTitle[p.title.replace(/^File:/, '')] = p.imageinfo[0];
    const norm = s => s.normalize('NFC').replace(/_/g, ' ');
    for (const [k, im] of Object.entries(D.images)) {
      const info = Object.entries(byTitle).find(([t]) => norm(t) === norm(im.file))?.[1];
      if (!info) throw new Error('no image ' + im.file);
      im.page = info.descriptionurl;
      const bmp = await createImageBitmap(await (await fetch(info.thumburl)).blob());
      const cv = document.createElement('canvas'); cv.width = im.w; cv.height = im.h;
      cv.getContext('2d').drawImage(bmp, 0, 0, im.w, im.h);
      const blob = await new Promise(r => cv.toBlob(r, 'image/webp', 0.8));
      if (!blob || blob.type !== 'image/webp') throw new Error('webp failed');
      changed[im.src] = new Uint8Array(await blob.arrayBuffer());
    }
    st.imgKB = Object.entries(changed).map(([k, v]) => k.split('/').pop() + ':' + Math.round(v.length / 1024));

    // templates
    st.step = 'templates';
    const L = {
      en: { tpl: '/grammar/', home: '/', blog: '/blog/', post: s => `/blog/${s}/`, store: 'us', loc: 'en_US', homeName: 'Home', blogName: 'Blog', by: 'By Duy Le, developer of Learn French', pub: 'Published', upd: 'Updated', photo: 'Photo', via: 'via Wikimedia Commons', faq: 'Frequently asked questions', more: 'More from the blog', read: 'Read the article', blogTitle: 'Learn French blog: study guides and tips', blogDesc: 'Practical guides for learning French: a 30-day beginner plan, French pronunciation rules, and how to prepare for DELF A1 and A2.', blogH1: 'Learn French blog', blogLead: 'Practical, no-nonsense guides for learning French on your own, from your first sounds to the DELF exam.', fromBlog: 'From the blog', allPosts: 'All articles', other: 'vi' },
      vi: { tpl: '/vi/ngu-phap/', home: '/vi/', blog: '/vi/blog/', post: s => `/vi/blog/${s}/`, store: 'vn', loc: 'vi_VN', homeName: 'Trang chủ', blogName: 'Blog', by: 'Tác giả: Duy Le, nhà phát triển app Learn French', pub: 'Đăng ngày', upd: 'Cập nhật', photo: 'Ảnh', via: 'qua Wikimedia Commons', faq: 'Câu hỏi thường gặp', more: 'Bài viết khác', read: 'Đọc bài', blogTitle: 'Blog học tiếng Pháp: lộ trình, phát âm, thi DELF', blogDesc: 'Bài hướng dẫn tự học tiếng Pháp: lộ trình 30 ngày cho người mới, quy tắc phát âm tiếng Pháp và cách ôn thi DELF A1, A2.', blogH1: 'Blog học tiếng Pháp', blogLead: 'Hướng dẫn thực tế để tự học tiếng Pháp, từ những âm đầu tiên đến kỳ thi DELF.', fromBlog: 'Bài viết mới trên blog', allPosts: 'Xem tất cả bài viết', other: 'en' },
    };
    const tpl = {}; for (const l of ['en', 'vi']) tpl[l] = await get(L[l].tpl);
    const CSS = `<style id="blog-css">.post{max-width:760px}.post .meta{color:var(--mute);font-size:14px;margin:-2px 0 18px}.post figure{margin:22px 0}.post figure img{display:block;width:100%;border-radius:14px;background:#dde5f5}.post figure.tall img{max-width:420px;margin:0 auto}.post figcaption{font-size:14px;color:var(--mute);margin-top:6px;text-align:center}.post figcaption .credit{display:block;font-size:12px}.post table{border-collapse:collapse;width:100%;margin:14px 0;background:var(--card);font-size:15px}.post th,.post td{border:1px solid #dbe3f3;padding:7px 9px;text-align:left}.post th{background:#eaf0fc}.post li{margin:4px 0}.post .faq details{background:var(--card);border-radius:12px;padding:10px 14px;margin:8px 0}.post .faq summary{font-weight:600;cursor:pointer}.bposts{display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:16px;margin:16px 0}.bpost{display:block;background:var(--card);border-radius:14px;overflow:hidden;text-decoration:none;color:var(--ink);box-shadow:0 1px 3px #0b1f4d1a}.bpost img{display:block;width:100%;aspect-ratio:3/2;object-fit:cover}.bpost b{display:block;padding:10px 14px 2px;color:var(--navy)}.bpost span{display:block;padding:0 14px 12px;font-size:14px;color:var(--mute)}</style>`;
    const fig = (k, l, hero) => {
      const im = D.images[k];
      return `<figure${im.h > im.w ? ' class="tall"' : ''}><img src="${B}${im.src}" width="${im.w}" height="${im.h}" alt="${esc(im['alt_' + l])}"${hero ? ' fetchpriority="high"' : ' loading="lazy"'} decoding="async"><figcaption>${esc(im['cap_' + l])}<span class="credit">${L[l].photo}: <a href="${im.page}" rel="noopener">${esc(im.author)}</a>, <a href="${im.licurl}" rel="noopener license">${im.lic}</a>, ${L[l].via}</span></figcaption></figure>`;
    };
    const altLinks = (en, vi) => `<link rel="alternate" hreflang="en" href="${B}${en}">\n<link rel="alternate" hreflang="vi" href="${B}${vi}">\n<link rel="alternate" hreflang="x-default" href="${B}${en}">`;
    const card = (post, l) => { const x = post[l], im = D.images[post.hero]; return `<a class="bpost" href="${B}${L[l].post(x.slug)}"><img src="${B}${im.src}" width="${im.w}" height="${im.h}" alt="${esc(im['alt_' + l])}" loading="lazy" decoding="async"><b>${esc(x.h1)}</b><span>${esc(x.read)}</span></a>`; };
    const build = (l, { path, enPath, viPath, title, desc, ogImage, ld, main, type }) => {
      const doc = new DOMParser().parseFromString(tpl[l], 'text/html');
      doc.title = title;
      const set = (sel, attr, v) => { const e = doc.querySelector(sel); if (e) e.setAttribute(attr, v); };
      set('meta[name="description"]', 'content', desc);
      set('link[rel="canonical"]', 'href', B + path);
      doc.querySelectorAll('link[rel="alternate"][hreflang]').forEach(e => e.remove());
      doc.querySelector('link[rel="canonical"]').insertAdjacentHTML('afterend', '\n' + altLinks(enPath, viPath));
      set('meta[property="og:type"]', 'content', type);
      set('meta[property="og:title"]', 'content', title); set('meta[property="og:description"]', 'content', desc);
      set('meta[property="og:url"]', 'content', B + path);
      if (ogImage) { set('meta[property="og:image"]', 'content', B + ogImage.src); set('meta[property="og:image:width"]', 'content', ogImage.w); set('meta[property="og:image:height"]', 'content', ogImage.h); set('meta[name="twitter:image"]', 'content', B + ogImage.src); }
      doc.querySelectorAll('script[type="application/ld+json"]').forEach(e => e.remove());
      const s = doc.createElement('script'); s.type = 'application/ld+json'; s.textContent = JSON.stringify(ld); doc.head.appendChild(s);
      doc.head.insertAdjacentHTML('beforeend', CSS);
      doc.querySelectorAll('nav.tools a[aria-current]').forEach(a => a.removeAttribute('aria-current'));
      const sel = doc.querySelector('header select');
      if (sel) sel.innerHTML = `<option value="${B}${enPath}"${l === 'en' ? ' selected' : ''}>English</option><option value="${B}${viPath}"${l === 'vi' ? ' selected' : ''}>Tiếng Việt</option>`;
      const m = doc.querySelector('main'); const cta = m.querySelector('aside.appcta');
      m.innerHTML = main;
      if (cta) { const a = cta.querySelector('a.btn'); if (a) a.href = a.href.replace(/ct=[^&]+/, 'ct=seo-blog-' + (path.split('/').filter(Boolean).pop()).slice(0, 30) + '-' + l); m.appendChild(cta); }
      doc.querySelectorAll('footer time').forEach(t => { t.setAttribute('datetime', TODAY); t.textContent = TODAY; });
      return '<!DOCTYPE html>\n' + doc.documentElement.outerHTML;
    };
    const site = { '@id': B + '/#website' };
    const author = { '@type': 'Person', name: 'Duy Le', url: 'https://apps.apple.com/developer/duy-le/id1229494014' };
    const publisher = { '@type': 'Organization', name: 'Learn French: Words & Grammar', logo: { '@type': 'ImageObject', url: B + '/icon-512.png' } };
    const newUrls = [];
    st.step = 'pages';
    for (const l of ['en', 'vi']) {
      const T = L[l];
      for (const post of D.posts) {
        const x = post[l], en = L.en.post(post.en.slug), vi = L.vi.post(post.vi.slug), path = T.post(x.slug);
        const body = x.body.replace(/\{B\}/g, B).replace(/\{IMG:(\w+)\}/g, (_, k) => fig(k, l, false));
        const faqs = post['faq_' + l];
        const others = D.posts.filter(p => p !== post).map(p => card(p, l)).join('');
        const main = `<p class="crumbs"><a href="${B}${T.home}">${T.homeName}</a> › <a href="${B}${T.blog}">${T.blogName}</a></p><article class="post"><h1>${esc(x.h1)}</h1><p class="meta">${T.by} · ${T.pub} <time datetime="${post.date}">${post.date}</time> · ${x.read}</p><p class="lead">${esc(x.lead)}</p>${fig(post.hero, l, true)}${body}<section class="faq"><h2>${T.faq}</h2>${faqs.map(([q, a]) => `<details><summary>${esc(q)}</summary><p>${esc(a)}</p></details>`).join('')}</section></article><h2>${T.more}</h2><div class="bposts">${others}</div>`;
        const hero = D.images[post.hero];
        const ld = { '@context': 'https://schema.org', '@graph': [
          { '@type': 'BlogPosting', '@id': B + path + '#article', mainEntityOfPage: B + path, headline: x.title, description: x.desc, inLanguage: l, datePublished: post.date, dateModified: TODAY, author, publisher, isPartOf: site,
            image: { '@type': 'ImageObject', url: B + hero.src, width: hero.w, height: hero.h, creditText: hero.author, license: hero.licurl, acquireLicensePage: hero.page } },
          { '@type': 'BreadcrumbList', itemListElement: [{ '@type': 'ListItem', position: 1, name: T.homeName, item: B + T.home }, { '@type': 'ListItem', position: 2, name: T.blogName, item: B + T.blog }, { '@type': 'ListItem', position: 3, name: x.h1, item: B + path }] },
          { '@type': 'FAQPage', mainEntity: faqs.map(([q, a]) => ({ '@type': 'Question', name: q, acceptedAnswer: { '@type': 'Answer', text: a } })) },
        ] };
        changed[path + 'index.html'] = enc.encode(build(l, { path, enPath: en, viPath: vi, title: x.title, desc: x.desc, ogImage: hero, ld, main, type: 'article' }));
        newUrls.push([path, en, vi, post.hero]);
      }
      // blog index
      const main = `<p class="crumbs"><a href="${B}${T.home}">${T.homeName}</a> › ${T.blogName}</p><h1>${T.blogH1}</h1><p class="lead">${T.blogLead}</p><div class="bposts">${D.posts.map(p => card(p, l)).join('')}</div>`;
      const ld = { '@context': 'https://schema.org', '@graph': [
        { '@type': 'Blog', '@id': B + T.blog + '#blog', url: B + T.blog, name: T.blogTitle, description: T.blogDesc, inLanguage: l, isPartOf: site, dateModified: TODAY, publisher,
          blogPost: D.posts.map(p => ({ '@type': 'BlogPosting', headline: p[l].title, url: B + T.post(p[l].slug), datePublished: p.date })) },
        { '@type': 'BreadcrumbList', itemListElement: [{ '@type': 'ListItem', position: 1, name: T.homeName, item: B + T.home }, { '@type': 'ListItem', position: 2, name: T.blogName, item: B + T.blog }] },
      ] };
      changed[T.blog + 'index.html'] = enc.encode(build(l, { path: T.blog, enPath: '/blog/', viPath: '/vi/blog/', title: T.blogTitle, desc: T.blogDesc, ogImage: D.images[D.posts[0].hero], ld, main, type: 'website' }));
      newUrls.push([T.blog, '/blog/', '/vi/blog/', null]);
    }
    // home pages: "From the blog" section
    st.step = 'home';
    for (const l of ['en', 'vi']) {
      const T = L[l]; const html = await get(T.home);
      if (html.includes('id="from-blog"')) { st.homeSkip = (st.homeSkip || '') + l; continue; }
      const doc = new DOMParser().parseFromString(html, 'text/html');
      const sec = doc.createElement('section'); sec.id = 'from-blog';
      sec.innerHTML = `<style>#from-blog{max-width:1000px;margin:40px auto;padding:0 18px;box-sizing:border-box}#from-blog .bposts{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:16px;margin:16px 0}#from-blog .bpost{display:block;background:#fff;border-radius:14px;overflow:hidden;text-decoration:none;color:inherit;box-shadow:0 1px 3px #0b1f4d1a}#from-blog .bpost img{display:block;width:100%;aspect-ratio:3/2;object-fit:cover}#from-blog .bpost b{display:block;padding:10px 14px 2px}#from-blog .bpost span{display:block;padding:0 14px 12px;font-size:14px;opacity:.7}</style><h2>${T.fromBlog}</h2><div class="bposts">${D.posts.map(p => card(p, l)).join('')}</div><p><a href="${B}${T.blog}">${T.allPosts} ›</a></p>`;
      const anchor = doc.querySelector('#app-video') || doc.querySelector('.faq, #faq');
      if (anchor) anchor.after(sec); else (doc.querySelector('main') || doc.body).appendChild(sec);
      for (const s of doc.querySelectorAll('script[type="application/ld+json"]')) s.textContent = s.textContent.replace(/"dateModified"\s*:\s*"[^"]*"/g, `"dateModified": "${TODAY}"`);
      doc.querySelectorAll('footer time').forEach(t => { t.setAttribute('datetime', TODAY); t.textContent = TODAY; });
      changed[T.home === '/' ? '/index.html' : T.home + 'index.html'] = enc.encode('<!DOCTYPE html>\n' + doc.documentElement.outerHTML);
    }
    // sitemap
    st.step = 'sitemap';
    let sm = await get('/sitemap.xml');
    if (/<sitemapindex/.test(sm)) throw new Error('sitemap index not handled');
    if (sm.includes('/blog/</loc>')) throw new Error('blog already in sitemap');
    for (const p of ['/', '/vi/']) sm = sm.replace(new RegExp('(<url>\\s*<loc>' + (B + p).replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '</loc>\\s*<lastmod>)[^<]*'), `$1${TODAY}`);
    if (!/xmlns:image=/.test(sm)) sm = sm.replace(/<urlset\b/, '<urlset xmlns:image="http://www.google.com/schemas/sitemap-image/1.1"');
    if (!/xmlns:xhtml=/.test(sm)) sm = sm.replace(/<urlset\b/, '<urlset xmlns:xhtml="http://www.w3.org/1999/xhtml"');
    const add = newUrls.map(([p, en, vi, hk]) => `<url><loc>${B}${p}</loc><lastmod>${TODAY}</lastmod><xhtml:link rel="alternate" hreflang="en" href="${B}${en}"/><xhtml:link rel="alternate" hreflang="vi" href="${B}${vi}"/><xhtml:link rel="alternate" hreflang="x-default" href="${B}${en}"/>${hk ? `<image:image><image:loc>${B}${D.images[hk].src}</image:loc></image:image>` : ''}</url>`).join('\n');
    sm = sm.replace(/<\/urlset>\s*$/, add + '\n</urlset>\n');
    changed['/sitemap.xml'] = enc.encode(sm);
    st.allUrls = [...sm.matchAll(/<loc>([^<]+)<\/loc>/g)].map(m => m[1]).filter(u => !/\.(webp|jpg|png)$/.test(u)).length;
    window.__blogUrls = [B + '/', B + '/vi/', ...newUrls.map(u => B + u[0]), B + '/sitemap.xml', B + '/llms.txt'];
    // llms
    st.step = 'llms';
    const sec = '\n\n## Blog (study guides)\n' + D.posts.map(p => `- [${p.en.title}](${B}${L.en.post(p.en.slug)}): ${p.en.desc} Vietnamese version: ${B}${L.vi.post(p.vi.slug)}`).join('\n') + `\n- Blog index: ${B}/blog/ (Vietnamese: ${B}/vi/blog/). Published ${TODAY}.\n- Last updated: ${TODAY}\n`;
    for (const p of ['/llms.txt', '/llms-full.txt']) {
      if (!manifest[p]) continue;
      let x = await get(p); if (x.includes('/blog/')) continue;
      x = x.replace(/\n- Last updated: [0-9-]+\s*$/, '').replace(/\s*$/, '') + sec;
      if (p === '/llms-full.txt') x += '\n' + D.posts.map(po => `\n### ${po.en.title}\n${po.en.lead}\n\n` + po.en.body.replace(/\{IMG:\w+\}/g, '').replace(/\{B\}/g, B).replace(/<a href="([^"]+)">([^<]+)<\/a>/g, '$2 ($1)').replace(/<\/(p|li|h2|tr|div)>/g, '\n').replace(/<[^>]+>/g, '').replace(/\n{3,}/g, '\n\n').trim().split('\n').map(unesc).join('\n')).join('\n') + '\n';
      changed[p] = enc.encode(x);
    }
    // upload + deploy
    st.step = 'upload';
    const hex = b => [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, '0')).join('');
    const MIME = { html: 'text/html', txt: 'text/plain', xml: 'application/xml', webp: 'image/webp' };
    const b64 = u => { let s = ''; for (let i = 0; i < u.length; i += 0x8000) s += String.fromCharCode.apply(null, u.subarray(i, i + 0x8000)); return btoa(s); };
    const batch = [];
    for (const [k, d] of Object.entries(changed)) {
      const h = hex(await crypto.subtle.digest('SHA-256', d)).slice(0, 32); manifest[k] = h;
      batch.push({ key: h, value: b64(d), metadata: { contentType: MIME[k.split('.').pop()] || 'application/octet-stream' }, base64: true });
    }
    st.changed = Object.keys(changed); st.files = Object.keys(manifest).length;
    window.__bchg = changed;
    if (C.dry) { st.step = 'dry'; return st; }
    const tok = await (await fetch(api(`/accounts/${acc}/pages/projects/${P}/upload-token`))).json();
    const H = { Authorization: 'Bearer ' + tok.result.jwt, 'Content-Type': 'application/json' };
    const up = await (await fetch(api('/pages/assets/upload'), { method: 'POST', headers: H, body: JSON.stringify(batch) })).json();
    if (!up.success) throw new Error('upload ' + JSON.stringify(up.errors));
    await fetch(api('/pages/assets/upsert-hashes'), { method: 'POST', headers: H, body: JSON.stringify({ hashes: Object.values(manifest) }) });
    st.step = 'deploy';
    const fd = new FormData(); fd.append('manifest', JSON.stringify(manifest)); fd.append('branch', 'main');
    if (headers) fd.append('_headers', new File([headers], '_headers'));
    if (redirects) fd.append('_redirects', new File([redirects], '_redirects'));
    const dep = await (await fetch(api(`/accounts/${acc}/pages/projects/${P}/deployments`), { method: 'POST', body: fd })).json();
    if (!dep.success) throw new Error('deploy ' + JSON.stringify(dep.errors));
    st.id = dep.result.id.slice(0, 8); st.step = 'done';
  } catch (e) { st.error = String(e && e.message || e); }
  return st;
};
'ok'
