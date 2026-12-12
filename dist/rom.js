// Korean -> Revised Romanization, applying the main sound changes inside each word.
(function (g) {
  var L = 'ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ'.split('');
  var V = ['a','ae','ya','yae','eo','e','yeo','ye','o','wa','wae','oe','yo','u','wo','we','wi','yu','eu','ui','i'];
  var T = ['','ㄱ','ㄲ','ㄳ','ㄴ','ㄵ','ㄶ','ㄷ','ㄹ','ㄺ','ㄻ','ㄼ','ㄽ','ㄾ','ㄿ','ㅀ','ㅁ','ㅂ','ㅄ','ㅅ','ㅆ','ㅇ','ㅈ','ㅊ','ㅋ','ㅌ','ㅍ','ㅎ'];
  var LR = {'ㄱ':'g','ㄲ':'kk','ㄴ':'n','ㄷ':'d','ㄸ':'tt','ㄹ':'r','ㅁ':'m','ㅂ':'b','ㅃ':'pp','ㅅ':'s','ㅆ':'ss','ㅇ':'','ㅈ':'j','ㅉ':'jj','ㅊ':'ch','ㅋ':'k','ㅌ':'t','ㅍ':'p','ㅎ':'h'};
  var TR = {'':'','ㄱ':'k','ㄴ':'n','ㄷ':'t','ㄹ':'l','ㅁ':'m','ㅂ':'p','ㅇ':'ng'};
  // final -> [stays, moves] when the next block starts with ㅇ
  var SPLIT = {'ㄳ':['ㄱ','ㅅ'],'ㄵ':['ㄴ','ㅈ'],'ㄶ':['ㄴ',''],'ㄺ':['ㄹ','ㄱ'],'ㄻ':['ㄹ','ㅁ'],'ㄼ':['ㄹ','ㅂ'],'ㄽ':['ㄹ','ㅅ'],'ㄾ':['ㄹ','ㅌ'],'ㄿ':['ㄹ','ㅍ'],'ㅀ':['ㄹ',''],'ㅄ':['ㅂ','ㅅ'],'ㅎ':['','']};
  var REP = {'':'','ㄱ':'ㄱ','ㄲ':'ㄱ','ㅋ':'ㄱ','ㄳ':'ㄱ','ㄺ':'ㄱ','ㄴ':'ㄴ','ㄵ':'ㄴ','ㄶ':'ㄴ','ㄷ':'ㄷ','ㅅ':'ㄷ','ㅆ':'ㄷ','ㅈ':'ㄷ','ㅊ':'ㄷ','ㅌ':'ㄷ','ㅎ':'ㄷ',
             'ㄹ':'ㄹ','ㄼ':'ㄹ','ㄽ':'ㄹ','ㄾ':'ㄹ','ㅀ':'ㄹ','ㅁ':'ㅁ','ㄻ':'ㅁ','ㅂ':'ㅂ','ㅍ':'ㅂ','ㅄ':'ㅂ','ㄿ':'ㅂ','ㅇ':'ㅇ'};
  var ASP = {'ㄱ':'ㅋ','ㄷ':'ㅌ','ㅈ':'ㅊ','ㅂ':'ㅍ'};
  var NAS = {'ㄱ':'ㅇ','ㄷ':'ㄴ','ㅂ':'ㅁ'};
  var HBASE = {'ㅎ':'','ㄶ':'ㄴ','ㅀ':'ㄹ'};

  function dec(ch) {
    var c = ch.charCodeAt(0) - 0xAC00;
    if (c < 0 || c > 11171) return null;
    return {l: L[Math.floor(c / 588)], v: Math.floor((c % 588) / 28), t: T[c % 28]};
  }
  function boundary(a, b) {
    var t = a.t, l = b.l;
    if (!t) return;
    // ㅎ final (also ㄶ ㅀ)
    if (t in HBASE) {
      if (ASP[l] && l !== 'ㅂ') { a.t = HBASE[t]; b.l = ASP[l]; return; }
      if (l === 'ㅅ') { a.t = HBASE[t]; b.l = 'ㅆ'; return; }
      if (l === 'ㅇ') { a.t = ''; if (HBASE[t]) b.l = HBASE[t]; return; }
      if (l === 'ㄴ') { a.t = t === 'ㅀ' ? 'ㄹ' : 'ㄴ'; b.l = t === 'ㅀ' ? 'ㄹ' : 'ㄴ'; return; }
    }
    // obstruent + ㅎ -> aspirated
    if (l === 'ㅎ') {
      if (t === 'ㄺ') { a.t = 'ㄹ'; b.l = 'ㅋ'; return; }
      if (t === 'ㄼ') { a.t = 'ㄹ'; b.l = 'ㅍ'; return; }
      if (t === 'ㄵ') { a.t = 'ㄴ'; b.l = 'ㅊ'; return; }
      var r = REP[t];
      if (t === 'ㅈ' || t === 'ㅊ') { a.t = ''; b.l = 'ㅊ'; return; }
      if (ASP[r]) { a.t = ''; b.l = ASP[r]; return; }
    }
    // linking
    if (l === 'ㅇ' && t !== 'ㅇ') {
      var mv;
      if (SPLIT[t]) { a.t = SPLIT[t][0]; mv = SPLIT[t][1]; } else { a.t = ''; mv = t; }
      if (mv) {
        if (b.v === 20 && (mv === 'ㄷ' || mv === 'ㅌ')) mv = mv === 'ㄷ' ? 'ㅈ' : 'ㅊ';
        b.l = mv;
      }
      return;
    }
    var rp = REP[t];
    if (t === 'ㄼ' && a.l === 'ㅂ' && a.v === 0) rp = 'ㅂ'; // 밟다 [밥따]
    a.t = rp;
    if (NAS[rp] && (l === 'ㄴ' || l === 'ㅁ')) { a.t = NAS[rp]; return; }
    if (NAS[rp] && l === 'ㄹ') { a.t = NAS[rp]; b.l = 'ㄴ'; return; }
    if ((rp === 'ㅁ' || rp === 'ㅇ') && l === 'ㄹ') { b.l = 'ㄴ'; return; }
    if (rp === 'ㄴ' && l === 'ㄹ') { a.t = 'ㄹ'; return; }
    if (rp === 'ㄹ' && l === 'ㄴ') { b.l = 'ㄹ'; return; }
  }
  function word(syl) {
    for (var i = 0; i + 1 < syl.length; i++) boundary(syl[i], syl[i + 1]);
    var out = '';
    for (var j = 0; j < syl.length; j++) {
      var s = syl[j];
      var li = s.l;
      if (li === 'ㄹ' && j > 0 && syl[j - 1].t === 'ㄹ') out += 'l';
      else out += LR[li];
      out += V[s.v];
      out += TR[REP[s.t]] || '';
    }
    return out;
  }
  function romanize(text) {
    var out = '', buf = [];
    var flush = function () { if (buf.length) { out += word(buf); buf = []; } };
    for (var i = 0; i < text.length; i++) {
      var d = dec(text[i]);
      if (d) buf.push(d); else { flush(); out += text[i]; }
    }
    flush();
    return out;
  }
  // pronunciation in Hangul, e.g. 감사합니다 -> 감사함니다
  function pron(text) {
    var out = '', buf = [];
    var flush = function () {
      for (var i = 0; i + 1 < buf.length; i++) boundary(buf[i], buf[i + 1]);
      for (var j = 0; j < buf.length; j++) {
        var s = buf[j], ti = T.indexOf(REP[s.t] || '');
        out += String.fromCharCode(0xAC00 + L.indexOf(s.l) * 588 + s.v * 28 + (ti < 0 ? 0 : ti));
      }
      buf = [];
    };
    for (var i = 0; i < text.length; i++) {
      var d = dec(text[i]);
      if (d) buf.push(d); else { flush(); out += text[i]; }
    }
    flush();
    return out;
  }
  g.KoRom = {romanize: romanize, pron: pron};
  if (typeof module !== 'undefined') module.exports = g.KoRom;
})(typeof window !== 'undefined' ? window : globalThis);
