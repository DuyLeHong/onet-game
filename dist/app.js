// Learn Korean web tools: audio, dictionary search, romanizer, numbers. No dependencies.
(function () {
  var LANG = document.documentElement.lang === 'vi' ? 'vi' : 'en';
  var T = window.LK_T || {};
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var esc = function (s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); };

  // ---------- audio: sprites with Web Audio, Korean TTS as fallback ----------
  var ctx = null, sprites = {}, current = null;
  function getCtx() {
    if (!ctx) { var C = window.AudioContext || window.webkitAudioContext; if (C) ctx = new C(); }
    if (ctx && ctx.state === 'suspended') ctx.resume();
    return ctx;
  }
  function loadSprite(name) {
    if (!sprites[name]) {
      sprites[name] = fetch('/audio/' + name + '.m4a').then(function (r) { return r.arrayBuffer(); })
        .then(function (b) { return new Promise(function (ok, no) { getCtx().decodeAudioData(b, ok, no); }); });
    }
    return sprites[name];
  }
  function say(text) {
    if (!('speechSynthesis' in window)) return false;
    var u = new SpeechSynthesisUtterance(text); u.lang = 'ko-KR'; u.rate = 0.85;
    var v = speechSynthesis.getVoices().filter(function (x) { return /^ko/i.test(x.lang); })[0];
    if (v) u.voice = v;
    speechSynthesis.cancel(); speechSynthesis.speak(u); return true;
  }
  window.LKsay = say;
  function playBtn(btn) {
    var a = btn.getAttribute('data-a');
    if (a && getCtx()) {
      var p = a.split('|'), start = +p[1], dur = +p[2];
      btn.classList.add('busy');
      loadSprite(p[0]).then(function (buf) {
        btn.classList.remove('busy');
        if (current) try { current.stop(); } catch (e) {}
        var s = ctx.createBufferSource(); s.buffer = buf; s.connect(ctx.destination);
        s.start(0, start, dur + 0.05); current = s;
        btn.classList.add('on'); s.onended = function () { btn.classList.remove('on'); };
      }).catch(function () { btn.classList.remove('busy'); say(btn.getAttribute('data-say') || ''); });
      return;
    }
    say(btn.getAttribute('data-say') || '');
  }
  document.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('[data-a],[data-say]');
    if (b) { e.preventDefault(); playBtn(b); }
  });

  // ---------- romanizer ----------
  var rin = $('#rom-in');
  if (rin && window.KoRom) {
    var upd = function () {
      var v = rin.value;
      $('#rom-out').textContent = KoRom.romanize(v);
      $('#rom-pron').textContent = v.trim() ? '[' + KoRom.pron(v) + ']' : '';
    };
    rin.addEventListener('input', upd);
    document.querySelectorAll('[data-ex]').forEach(function (b) {
      b.addEventListener('click', function () { rin.value = b.getAttribute('data-ex'); upd(); rin.focus(); });
    });
    $('#rom-say') && $('#rom-say').addEventListener('click', function () { say(rin.value); });
    $('#rom-copy') && $('#rom-copy').addEventListener('click', function () {
      navigator.clipboard && navigator.clipboard.writeText($('#rom-out').textContent);
    });
    upd();
  }

  // ---------- numbers ----------
  var nin = $('#num-in');
  if (nin) {
    var D = ['', '일', '이', '삼', '사', '오', '육', '칠', '팔', '구'];
    var sino4 = function (n) { // 0..9999
      var s = '', u = ['천', '백', '십', ''], d = [1000, 100, 10, 1];
      for (var i = 0; i < 4; i++) {
        var q = Math.floor(n / d[i]) % 10;
        if (!q) continue;
        s += (q === 1 && i < 3 ? '' : D[q]) + u[i];
      }
      return s;
    };
    var sino = function (n) {
      if (n === 0) return '영';
      var big = ['', '만', '억', '조'], parts = [], i = 0;
      while (n > 0) {
        var g = n % 10000;
        if (g) parts.unshift((i === 1 && g === 1 ? '' : sino4(g)) + big[i]);
        n = Math.floor(n / 10000); i++;
      }
      return parts.join(' ');
    };
    var NT = ['', '열', '스물', '서른', '마흔', '쉰', '예순', '일흔', '여든', '아흔'];
    var NO = ['', '하나', '둘', '셋', '넷', '다섯', '여섯', '일곱', '여덟', '아홉'];
    var NA = ['', '한', '두', '세', '네', '다섯', '여섯', '일곱', '여덟', '아홉'];
    var native = function (n, attr) {
      if (n < 1 || n > 99) return '';
      var t = Math.floor(n / 10), o = n % 10;
      if (attr && n === 20) return '스무';
      return NT[t] + (attr ? NA[o] : NO[o]);
    };
    var rom = function (k) { return KoRom.romanize(k.replace(/십육/g, '심뉵').replace(/([열물])([여일])/g, function (m, a, b) { return a + (b === '여' ? '려' : '릴'); })); };
    var row = function (label, ko, note) {
      return '<tr><th>' + esc(label) + '</th><td><span class="ko">' + esc(ko) + '</span> <button class="say" data-say="' + esc(ko) + '" aria-label="' + esc(T.listen) + '">▶</button><br><small>' + esc(rom(ko)) + (note ? ' · ' + esc(note) : '') + '</small></td></tr>';
    };
    var updN = function () {
      var raw = nin.value.replace(/[^0-9]/g, '');
      var out = $('#num-out');
      if (!raw) { out.innerHTML = ''; return; }
      var n = Number(raw.slice(0, 16));
      if (n > 9999999999999999) n = 9999999999999999;
      var h = '<table>';
      h += row(T.sino, sino(n));
      if (n >= 1 && n <= 99) {
        h += row(T.native, native(n, false));
        h += row(T.count, native(n, true) + ' 개', T.countNote);
        h += row(T.age, native(n, true) + ' 살', T.ageNote);
      }
      if (n >= 1 && n <= 12) h += row(T.hour, native(n, true) + ' 시', T.hourNote);
      h += row(T.money, sino(n) + ' 원', T.moneyNote);
      if (n >= 1 && n <= 59) h += row(T.minute, sino(n) + ' 분', T.minuteNote);
      out.innerHTML = h + '</table>';
    };
    nin.addEventListener('input', updN);
    document.querySelectorAll('[data-n]').forEach(function (b) {
      b.addEventListener('click', function () { nin.value = b.getAttribute('data-n'); updN(); });
    });
    updN();
  }

  // ---------- dictionary ----------
  var din = $('#dict-in');
  if (din) {
    var meta = null, idx = [], loading = null, POS = T.pos || {};
    var fold = function (s) { return (s || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/đ/g, 'd'); };
    var load = function () {
      if (loading) return loading;
      loading = fetch('/dict/meta.json').then(function (r) { return r.json(); }).then(function (m) {
        meta = m;
        var next = function (i) {
          if (i >= m.shards) return Promise.resolve();
          return fetch('/dict/idx-' + LANG + '-' + i + '.json').then(function (r) { return r.json(); }).then(function (a) {
            a.forEach(function (w) { w.push(fold(w[5]) + ' ' + fold(w[6]), w[2].replace(/[\s-]/g, '')); idx.push(w); });
            if (i === 0) search();
            $('#dict-status').textContent = T.loaded.replace('{n}', idx.length.toLocaleString(LANG));
            return next(i + 1);
          });
        };
        return next(0);
      }).then(function () { search(); });
      return loading;
    };
    var isKo = function (s) { return /[가-힣ㄱ-ㆎ]/.test(s); };
    var search = function () {
      var q = din.value.trim();
      var out = $('#dict-out');
      if (!q) { out.innerHTML = ''; return; }
      if (!idx.length) { out.innerHTML = '<p class="muted">' + esc(T.loading) + '</p>'; return; }
      var res = [], fq = fold(q), cq = fq.replace(/[\s-]/g, ''), re = new RegExp('(^|[^a-z0-9])' + fq.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '([^a-z0-9]|$)');
      var ko = isKo(q), stem = q.replace(/[.?!]/g, ''), ql = q.toLowerCase(), hasMarks = fold(q) !== ql;
      for (var i = 0; i < idx.length; i++) {
        var w = idx[i], s = -1;
        if (ko) {
          var lem = w[1];
          if (lem === stem || lem === stem + '다') s = 0;
          else if (lem.indexOf(stem) === 0) s = 1;
          else if (stem.length > 1 && lem.indexOf(stem) > 0) s = 3;
        } else {
          var gl = w[9] || (w[9] = fold(w[5]).split(/\s*[,;]\s*/));
          if (w[8] === cq || gl[0] === fq) s = 0;
          else if (gl.indexOf(fq) > 0) s = 0.3;
          else if (re.test(w[7])) s = 0.6;
          else if (cq.length > 2 && w[8].indexOf(cq) === 0) s = 1.5;
          else if (fq.length > 3 && w[7].indexOf(fq) >= 0) s = 3;
        }
        if (s >= 0 && !ko && hasMarks && w[5].toLowerCase().indexOf(ql) < 0) s += 1;
        if (s >= 0) res.push([s, i]);
      }
      // Korean conjugated forms: try shorter stems + 다 (갔어요 -> 가다 is not covered; 먹어요 -> 먹다 is)
      if (ko && !res.length) {
        for (var cut = stem.length - 1; cut > 0 && !res.length; cut--) {
          var st = stem.slice(0, cut) + '다';
          for (var j = 0; j < idx.length; j++) if (idx[j][1] === st) res.push([0, j]);
        }
      }
      res.sort(function (a, b) { return a[0] - b[0] || a[1] - b[1]; });
      if (!res.length) { out.innerHTML = '<p class="muted">' + esc(T.none) + '</p>'; return; }
      out.innerHTML = res.slice(0, 40).map(function (r) {
        var w = idx[r[1]];
        return '<li><button class="w" data-id="' + w[0] + '"><b class="ko">' + esc(w[1]) + '</b> <span class="rom">' + esc(w[2]) + '</span> <span class="pos">' + esc(POS[w[3]] || '') + '</span>' +
          (w[4] ? ' <span class="lv l' + w[4] + '">' + esc(T.levels[w[4]]) + '</span>' : '') + '<br><span>' + esc(w[5]) + (w[6] ? ' · <i>' + esc(w[6]) + '</i>' : '') + '</span></button><div class="det" hidden></div></li>';
      }).join('');
      out.innerHTML = '<ul class="res">' + out.innerHTML + '</ul>';
    };
    var detCache = {};
    $('#dict-out').addEventListener('click', function (e) {
      var b = e.target.closest('button.w');
      if (!b) return;
      var box = b.nextElementSibling, id = +b.getAttribute('data-id'), sh = Math.floor(id / 1000);
      if (!box.hidden) { box.hidden = true; return; }
      box.hidden = false; box.innerHTML = '<p class="muted">…</p>';
      (detCache[sh] = detCache[sh] || fetch('/dict/d/' + sh + '.json').then(function (r) { return r.json(); })).then(function (d) {
        var x = d[id] || ['', '', '', [], []], lemma = b.querySelector('.ko').textContent, h = '';
        h += '<p><button class="say" data-say="' + esc(lemma) + '">▶ ' + esc(T.listen) + '</button>';
        if (x[0]) h += ' <span class="tag">' + esc(T.hanja) + ': ' + esc(x[0]) + '</span>';
        if (x[1] && LANG === 'vi') h += ' <span class="tag">Hán Việt: ' + esc(x[1]) + '</span>';
        if (x[2]) h += ' <span class="tag">' + esc(T.irr) + '</span>';
        h += '</p><ol>';
        x[3].forEach(function (s) {
          var g = LANG === 'vi' ? (s.vi || s.en) : (s.en || s.vi), df = LANG === 'vi' ? (s.viDef || s.enDef) : (s.enDef || s.viDef);
          h += '<li>' + (g ? '<b>' + esc(g) + '</b>' : '') + (df ? '<br>' + esc(df) : '') +
            (s.ex && s.ex.length ? '<br><span class="ko ex">' + esc(s.ex[0]) + '</span>' : '') + '</li>';
        });
        h += '</ol>';
        if (x[4].length) {
          h += '<p><b>' + esc(T.examples) + '</b></p><ul>' + x[4].map(function (e2) {
            return '<li><span class="ko">' + esc(e2[0]) + '</span> <button class="say" data-say="' + esc(e2[0]) + '" aria-label="' + esc(T.listen) + '">▶</button><br><small>' + esc(LANG === 'vi' && e2[2] ? e2[2] : e2[1]) + '</small></li>';
          }).join('') + '</ul>';
        }
        box.innerHTML = h;
      });
    });
    var timer;
    din.addEventListener('focus', load);
    din.addEventListener('input', function () { load(); clearTimeout(timer); timer = setTimeout(function () {
      search();
      try { history.replaceState(null, '', din.value.trim() ? '?q=' + encodeURIComponent(din.value.trim()) : location.pathname); } catch (e) {}
    }, 120); });
    document.querySelectorAll('[data-q]').forEach(function (b) {
      b.addEventListener('click', function () { din.value = b.getAttribute('data-q'); load(); search(); });
    });
    var q0 = new URLSearchParams(location.search).get('q');
    if (q0) { din.value = q0; load(); }
  }
})();
