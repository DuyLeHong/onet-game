(() => {
  const B = document.body.dataset.base, L = document.body.dataset.lang;
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]));
  const fold = s => s.toLowerCase().replace(/œ/g, 'oe').replace(/æ/g, 'ae').replace(/’/g, "'").normalize('NFD').replace(/[̀-ͯ]/g, '').trim();
  const cache = {};
  const getJSON = u => cache[u] ||= fetch(B + u).then(r => r.json());

  // ---------------------------------------------------------------- audio
  // One AAC file per topic; clips are played from decoded buffers (Web Audio), so no range requests are needed.
  let sprites, ctx, src, current;
  const bufs = {};
  document.addEventListener('click', async e => {
    const btn = e.target.closest('.play'); if (!btn) return;
    ctx ||= new (window.AudioContext || window.webkitAudioContext)();
    if (ctx.state === 'suspended') ctx.resume();
    if (src) { try { src.stop(); } catch (_) {} }
    if (current) current.classList.remove('on');
    current = btn; btn.classList.add('on');
    sprites ||= await getJSON('data/sprites.json');
    const s = sprites[btn.dataset.a]; if (!s) return btn.classList.remove('on');
    bufs[s[0]] ||= fetch(B + 'audio/' + s[0] + '.m4a').then(r => r.arrayBuffer()).then(d => new Promise((ok, no) => ctx.decodeAudioData(d, ok, no)));
    const buf = await bufs[s[0]];
    if (current !== btn) return;
    src = ctx.createBufferSource(); src.buffer = buf; src.connect(ctx.destination);
    src.onended = () => btn.classList.remove('on');
    src.start(0, s[1], s[2] + 0.05);
  });

  // ---------------------------------------------------------------- drills
  document.addEventListener('click', e => {
    const b = e.target.closest('.drill .opts button'); if (!b) return;
    const li = b.closest('.drill'), list = b.closest('.drills');
    if (li.dataset.done) return; li.dataset.done = 1;
    const ok = b.dataset.ok === '1';
    b.classList.add(ok ? 'ok' : 'bad');
    $$('button', li).forEach(x => { if (x.dataset.ok === '1') x.classList.add('ok'); });
    const why = $('.why', li); why.hidden = false;
    $('.res', why).textContent = ok ? list.dataset.right : list.dataset.wrong + ' ' + why.dataset.ans + '.';
  });

  // ---------------------------------------------------------------- conjugation
  const I = (() => { const n = $('#i18n'); return n ? JSON.parse(n.textContent) : {}; })();
  function pron(i, f, que) {
    let p = ['je', 'tu', 'il/elle', 'nous', 'vous', 'ils/elles'][i];
    p = (i === 0 && /^[aeiouyhàâéèêëîïôûœ]/i.test(f)) ? "j'" : p + ' ';
    if (que) p = (/^[ie]/.test(p) ? "qu'" : 'que ') + p;
    return p + f;
  }
  function conjHTML(forms) {
    const f = forms.split('|'), at = i => f[i] || '', aux = at(35) || 'avoir', pp = at(33);
    const ap = aux === 'être' ? ['suis', 'es', 'est', 'sommes', 'êtes', 'sont'] : ['ai', 'as', 'a', 'avons', 'avez', 'ont'];
    const pc = [0, 1, 2, 3, 4, 5].map(i => pp ? ap[i] + ' ' + (aux === 'être' ? pp + (i < 3 ? '(e)' : '(e)s') : pp) : '');
    const six = o => [0, 1, 2, 3, 4, 5].map(i => at(o + i));
    const t = [[I.t_present, six(0)], [I.t_pc, pc], [I.t_imp, six(6)], [I.t_fut, six(12)], [I.t_cond, six(18)], [I.t_subj, six(24)]];
    let h = t.filter(x => x[1].some(Boolean)).map(([n, v], ti) => `<div class="tense"><h3>${esc(n)}</h3><ul>${v.map((x, i) => x ? `<li>${esc(pron(i, x, n === I.t_subj))}</li>` : '').join('')}</ul></div>`).join('');
    const imp = [at(30), at(31), at(32)].filter(Boolean);
    if (imp.length) h += `<div class="tense"><h3>${esc(I.t_imper)}</h3><ul>${imp.map(x => `<li>${esc(x)}</li>`).join('')}</ul></div>`;
    h += `<div class="tense"><h3>${esc(I.t_part)}</h3><ul><li>${esc(I.pp)}: <b>${esc(pp)}</b></li><li>${esc(I.ppr)}: <b>${esc(at(34))}</b></li><li>${esc(I.aux)}: <b>${esc(aux)}</b></li></ul></div>`;
    return `<div class="tenses">${h}</div>`;
  }
  // word row: [lemma, key, ipa, pos, gender, en, vi, rank, forms]
  const shard = k => (k.match(/^[a-z]{1,2}/) || ['_'])[0];
  async function lookup(q) {
    const k = fold(q); if (!k) return [];
    const sk = shard(k);
    const sh = await getJSON(`data/d/${sk}.json`);
    const keys = new Set([k, ...(sh.f[k] || [])]);
    const out = [];
    out.exact = 0;
    for (const lk of keys) {
      const s2 = shard(lk);
      const sh2 = s2 === sk ? sh : await getJSON(`data/d/${s2}.json`);
      sh2.w.filter(w => w[1] === lk).forEach(w => out.push(w));
    }
    out.exact = out.length;
    if (out.length < 8) sh.w.filter(w => w[1].startsWith(k) && w[1] !== k).slice(0, 12 - out.length).forEach(w => out.push(w));
    return out;
  }
  const meaning = w => (L === 'vi' && w[6]) ? w[6] + (w[5] ? ' · ' + w[5] : '') : w[5];
  const article = w => w[3] !== 'noun' || !w[4] ? '' : (/^[aeiouyhàâéèêëîïôûœ]/i.test(w[0]) && w[4] !== 'mf' ? "l'" : w[4] === 'f' ? 'la ' : w[4] === 'm' ? 'le ' : 'le/la ');
  function card(w, sv, full) {
    const pos = w[3] === 'noun' ? (w[4] === 'f' ? I.noun_f : w[4] === 'm' ? I.noun_m : (I.noun_mf || I.pos.noun)) : (I.pos[w[3]] || w[3]);
    let extra = '';
    if (w[3] === 'verb' && w[8]) {
      const link = sv.has(w[1]) ? `<p><a href="${B}${L === 'vi' ? 'vi/chia-dong-tu/' : 'conjugation/'}${w[1]}/">${esc(I.see_conj)} →</a></p>` : '';
      extra = full ? conjHTML(w[8]) + link : link;
    } else if (w[3] === 'noun' && w[8]) {
      const f = w[8].split('|'); if (f[1] && f[1] !== f[0]) extra = `<p class="pos">${esc(f[0])} → ${esc(f[1])}</p>`;
    } else if (w[3] === 'adj' && w[8]) extra = `<p class="pos">${w[8].split('|').map(esc).join(' · ')}</p>`;
    return `<div class="result"><div class="head"><span class="w">${esc(article(w) + w[0])}</span><span class="ipa">/${esc(w[2])}/</span><span class="pos">${esc(pos)}</span></div><p>${esc(meaning(w))}</p>${extra}</div>`;
  }
  async function reverse(q) {
    const top = await getJSON('data/top.json'), k = fold(q);
    if (k.length < 2) return [];
    const re = new RegExp('(^|[\\s,;(])(to )?' + k.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '($|[\\s,;)])');
    return top.w.filter(w => re.test(fold(w[5])) || (w[6] && re.test(fold(w[6])))).slice(0, 10);
  }
  const box = $('#results');
  if (box) {
    const tool = box.dataset.tool, input = $('#q');
    let timer, seq = 0;
    const run = async () => {
      const q = input.value.trim(), my = ++seq;
      if (!q) { box.innerHTML = ''; return; }
      box.innerHTML = `<p class="sub">${esc(I.loading)}</p>`;
      const top = await getJSON('data/top.json'), sv = new Set(top.sv);
      const all = await lookup(q);
      let res = all.map((w, i) => (w.ex = i < all.exact, w));
      if (tool === 'conj') res = res.filter(w => w[3] === 'verb' && w[8]);
      if (my !== seq) return;
      let html = res.map((w, i) => card(w, sv, i === 0 && (tool === 'conj' || w.ex || res.length === 1))).join('');
      if (tool === 'dict' && !all.exact) {
        const rv = await reverse(q);
        if (my !== seq) return;
        html = rv.map(w => card(w, sv, false)).join('') + html;
      }
      box.innerHTML = html || `<p class="sub">${esc(I.no_result)}</p>`;
      history.replaceState(null, '', '?q=' + encodeURIComponent(q));
    };
    input.addEventListener('input', () => { clearTimeout(timer); timer = setTimeout(run, 220); });
    const q0 = new URLSearchParams(location.search).get('q');
    if (q0) { input.value = q0; run(); }
  }

  // ---------------------------------------------------------------- Le ou La?
  const game = $('#game');
  if (game) {
    const d = game.dataset;
    let round = [], i = 0, score = 0;
    const vowel = w => /^[aeiouyhàâéèêëîïôûœ]/i.test(w[0]);
    async function start() {
      const top = await getJSON('data/top.json');
      const nouns = top.w.slice(0, 3000).filter(w => w[3] === 'noun' && (w[4] === 'm' || w[4] === 'f') && !w[0].includes(' '));
      round = []; while (round.length < 10) { const w = nouns[Math.floor(Math.random() * nouns.length)]; if (!round.includes(w)) round.push(w); }
      i = 0; score = 0; show();
    }
    function show() {
      if (i >= round.length) {
        game.innerHTML = `<p class="word">${esc(d.done.replace('{s}', score))}</p><button class="btn" id="gstart">${esc(d.again)}</button>`;
        return;
      }
      const w = round[i];
      game.innerHTML = `<p class="meta">${i + 1}/10 · ${esc(d.score)}: ${score}</p><p class="word">${esc(w[0])}</p><p class="ipa">/${esc(w[2])}/</p><p>${esc(meaning(w))}</p>` +
        `<div class="opts"><button data-g="m">le</button><button data-g="f">la</button></div><p class="why" id="gres"></p>`;
    }
    game.addEventListener('click', e => {
      if (e.target.id === 'gstart') return start();
      const b = e.target.closest('button[data-g]'); if (!b || game.dataset.lock) return;
      const w = round[i], ok = b.dataset.g === w[4];
      if (ok) score++;
      b.classList.add(ok ? 'ok' : 'bad');
      $(`button[data-g="${w[4]}"]`, game).classList.add('ok');
      const art = (w[4] === 'f' ? 'la' : 'le');
      $('#gres').textContent = (ok ? d.right : d.wrong) + ' ' + art + ' ' + w[0] + (vowel(w) ? ` (l'${w[0]})` : '');
      game.dataset.lock = 1;
      setTimeout(() => { delete game.dataset.lock; i++; show(); }, ok ? 900 : 1800);
    });
  }
})();
