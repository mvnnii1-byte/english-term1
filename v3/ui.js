/* Wave 2 UI: print button, word count + writing time, your answer beside the book model.
   Reads and writes nothing except the page it sits on; the progress key stays untouched. */
(function () {
  var CSS = '#printbtn{font-size:15px}.wc{font:12px/1.5 ui-monospace,SFMono-Regular,Menlo,monospace;color:#8A8A8A;margin:4px 0 10px}';
  var st = document.createElement('style'); st.textContent = CSS; document.head.appendChild(st);

  // 1a. search every word
  var tb0 = document.querySelector('.topbar .tbin');
  if (tb0) {
    var sr = document.createElement('a');
    sr.className = 'tbtn'; sr.id = 'wordsearchbtn'; sr.href = '/english-term1/v3/words.html';
    sr.title = 'Search every word'; sr.setAttribute('aria-label', 'Search every word');
    sr.textContent = 'Aa';
    sr.style.fontFamily = 'ui-monospace,SFMono-Regular,Menlo,monospace';
    sr.style.fontSize = '13px'; sr.style.letterSpacing = '0';
    tb0.appendChild(sr);
  }

  // 1. print this page
  var tb = document.querySelector('.topbar .tbin');
  if (tb) {
    var b = document.createElement('button');
    b.className = 'tbtn'; b.id = 'printbtn'; b.type = 'button';
    b.title = 'Print this page'; b.setAttribute('aria-label', 'Print this page');
    b.textContent = '🖨';
    b.addEventListener('click', function () { window.print(); });
    tb.appendChild(b);
  }

  function fmt(s) { return Math.floor(s / 60) + ':' + ('0' + (s % 60)).slice(-2); }

  // 2. words + time under every writing box
  var boxes = document.querySelectorAll('textarea.wans');
  for (var i = 0; i < boxes.length; i++) (function (t) {
    var line = document.createElement('div');
    line.className = 'wc';
    t.parentNode.insertBefore(line, t.nextSibling);
    var t0 = null, iv = null;
    function words() { var v = t.value.trim(); return v ? v.split(/\s+/).length : 0; }
    function upd() {
      var secs = t0 ? Math.floor((Date.now() - t0) / 1000) : 0;
      line.textContent = words() + ' words · ' + fmt(secs);
    }
    t.addEventListener('input', function () {
      if (!t0) { t0 = Date.now(); iv = setInterval(upd, 1000); }
      upd();
    });
    upd();
  })(boxes[i]);

  // 3. your answer beside the book model
  var opens = document.querySelectorAll('article.qopen');
  for (var j = 0; j < opens.length; j++) (function (a) {
    var ta = a.querySelector('textarea.wans'),
        panel = a.querySelector('.ans'),
        btn = a.querySelector('.btn-step.rev');
    if (!ta || !panel || !btn) return;
    btn.addEventListener('click', function () {
      setTimeout(function () {
        var old = panel.querySelector('.mine');
        if (old) old.parentNode.removeChild(old);
        if (!ta.value.trim()) return;
        var d = document.createElement('div');
        d.className = 'mine';
        d.style.cssText = 'margin:10px 0;padding:10px 12px;border:1px solid #414141;border-radius:8px;background:#0F0F0F';
        var h = document.createElement('div');
        h.className = 'ins'; h.style.marginBottom = '6px'; h.textContent = 'Your answer';
        var p = document.createElement('div');
        p.style.whiteSpace = 'pre-wrap'; p.textContent = ta.value;
        d.appendChild(h); d.appendChild(p);
        panel.insertBefore(d, panel.firstChild);
      }, 0);
    });
  })(opens[j]);
})();

/* Wave 3: listen without text, and a reading-speed readout on the reading pages. */
(function () {
  var CSS = '.blind{font-size:14px}';
  var st = document.createElement('style'); st.textContent = CSS; document.head.appendChild(st);

  // 1. listen without the text: hide the printed passage while the recording plays
  var psg = document.querySelector('.passage');
  var aud = document.querySelector('audio');
  var row = document.querySelector('.player');
  if (psg && aud && row) {
    var b = document.createElement('button');
    b.type = 'button'; b.className = 'pbtn blind'; b.id = 'blindbtn';
    b.textContent = 'Hide the text';
    b.addEventListener('click', function () {
      var hidden = psg.style.display === 'none';
      psg.style.display = hidden ? '' : 'none';
      b.textContent = hidden ? 'Hide the text' : 'Show the text';
    });
    row.insertBefore(b, row.firstChild.nextSibling || null);
  }

  // 2. reading speed: how many words a minute he actually reads this text
  if (/\/reading\.html$/.test(location.pathname)) {
    var bps = document.querySelectorAll('.bp');
    if (!bps.length) return;
    var words = 0;
    for (var i = 0; i < bps.length; i++) {
      var t = (bps[i].textContent || '').trim();
      if (t) words += t.split(/\s+/).length;
    }
    var bar = document.createElement('div');
    bar.className = 'lab';
    bar.style.cssText = 'display:flex;align-items:center;gap:12px;margin:6px 0 12px;flex-wrap:wrap';
    var out = document.createElement('span');
    out.id = 'wpmout'; out.className = 'ins';
    out.textContent = words + ' words';
    out.style.whiteSpace = 'nowrap';
    var btn = document.createElement('button');
    btn.type = 'button'; btn.className = 'tbtn'; btn.id = 'wpmbtn';
    btn.style.cssText = 'font-size:13px;padding:6px 12px;width:auto;min-width:104px;height:auto;'
      + 'white-space:nowrap;border-radius:20px;border:1px solid #414141';
    btn.textContent = 'Start timing';
    var t0 = 0, iv = 0;
    btn.addEventListener('click', function () {
      if (!t0) {
        t0 = Date.now();
        btn.textContent = 'Stop timing';
        out.textContent = words + ' words · 0:00';
        iv = setInterval(function () {
          var s = Math.floor((Date.now() - t0) / 1000);
          out.textContent = words + ' words · ' + Math.floor(s / 60) + ':' + ('0' + (s % 60)).slice(-2);
        }, 500);
      } else {
        clearInterval(iv);
        var s2 = Math.max(1, Math.round((Date.now() - t0) / 1000));
        var wpm = Math.round(words * 60 / s2);
        out.textContent = words + ' words in ' + Math.floor(s2 / 60) + ':' + ('0' + (s2 % 60)).slice(-2)
          + ' · ' + wpm + ' words a minute';
        t0 = 0;
        btn.textContent = 'Time it again';
      }
    });
    bar.appendChild(btn); bar.appendChild(out);
    var first = bps[0].parentNode;
    first.insertBefore(bar, first.firstChild);
  }
})();

/* Wave 3b: tap a word in the reading text and see its book meaning (the same
   card the lesson's vocabulary page carries: the book's definition, its Arabic,
   and the word's own recording). Nothing is added to the text: only the words
   the book already lists become tappable. */
(function () {
  if (!/\/reading\.html$/.test(location.pathname)) return;
  var paras = document.querySelectorAll('.bp');
  if (!paras.length) return;
  var CSS = '.wm{cursor:pointer;border-bottom:1px dotted #6A6A6A}'
    + '#wmpop{position:fixed;left:0;right:0;bottom:0;z-index:60;background:#0F0F0F;border-top:1px solid #414141;'
    + 'padding:12px 16px 16px;display:none;font-family:ui-monospace,SFMono-Regular,Menlo,monospace}'
    + '#wmpop.on{display:block}#wmpop .h{display:flex;justify-content:space-between;align-items:center;gap:12px}'
    + '#wmpop .w{font-size:17px;color:#EDEDED}#wmpop .d{font-size:13px;color:#C9C9C9;margin-top:6px;line-height:1.5}'
    + '#wmpop .a{font-size:13px;color:#8A8A8A;margin-top:4px;direction:rtl;text-align:right}'
    + '#wmpop button{font:inherit;font-size:13px;background:transparent;color:#EDEDED;border:1px solid #414141;'
    + 'border-radius:20px;padding:5px 10px;cursor:pointer}';
  var st = document.createElement('style'); st.textContent = CSS; document.head.appendChild(st);

  var pop = document.createElement('div');
  pop.id = 'wmpop';
  pop.innerHTML = '<div class="h"><span class="w"></span><span><button type="button" class="p">Play</button> '
    + '<button type="button" class="x">Close</button></span></div><div class="d"></div><div class="a"></div>';
  document.body.appendChild(pop);
  var pw = pop.querySelector('.w'), pd = pop.querySelector('.d'), pa = pop.querySelector('.a'), pb = pop.querySelector('.p');
  pop.querySelector('.x').addEventListener('click', function () { pop.classList.remove('on'); });
  var curAu = '';
  pb.addEventListener('click', function () {
    if (!curAu) return;
    new Audio('/english-term1/v3/audio/' + curAu + '.mp3').play();
  });

  function show(rec) {
    pw.textContent = rec.w; pd.textContent = rec.def || ''; pa.textContent = rec.ar || '';
    curAu = rec.au || ''; pb.style.display = curAu ? '' : 'none';
    pop.classList.add('on');
  }

  fetch('vocab.html').then(function (r) { return r.text(); }).then(function (html) {
    var box = document.createElement('div');
    box.innerHTML = html;
    var map = {};
    var cards = box.querySelectorAll('.vw[data-w]');
    for (var i = 0; i < cards.length; i++) {
      var c = cards[i], w = (c.getAttribute('data-w') || '').trim();
      if (!w || map[w.toLowerCase()]) continue;
      var dfn = c.querySelector('.dfn'), ar = c.querySelector('.arv'), au = c.querySelector('.spk[data-au]');
      map[w.toLowerCase()] = { w: w, def: dfn ? dfn.textContent.trim() : '',
        ar: ar ? ar.textContent.trim() : '', au: au ? au.getAttribute('data-au') : '' };
    }
    var keys = Object.keys(map).sort(function (a, b) { return b.length - a.length; });
    if (!keys.length) return;
    var esc = function (s) { return s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'); };
    var rx = new RegExp('\\b(' + keys.map(esc).join('|') + ')\\b', 'gi');
    for (var p = 0; p < paras.length; p++) {
      var walker = document.createTreeWalker(paras[p], NodeFilter.SHOW_TEXT, null, false);
      var nodes = [];
      while (walker.nextNode()) nodes.push(walker.currentNode);
      for (var n = 0; n < nodes.length; n++) (function (node) {
        var txt = node.nodeValue, out = document.createDocumentFragment(), last = 0, m;
        rx.lastIndex = 0;
        while ((m = rx.exec(txt))) {
          var rec = map[m[1].toLowerCase()];
          if (!rec) continue;
          if (m.index > last) out.appendChild(document.createTextNode(txt.slice(last, m.index)));
          var sp = document.createElement('span');
          sp.className = 'wm'; sp.textContent = m[0];
          sp.addEventListener('click', function (e) { e.stopPropagation(); show(rec); });
          out.appendChild(sp);
          last = m.index + m[0].length;
        }
        if (!last) return;
        if (last < txt.length) out.appendChild(document.createTextNode(txt.slice(last)));
        node.parentNode.replaceChild(out, node);
      })(nodes[n]);
    }
  }).catch(function () {});
})();

/* Wave 4a: three-level word review on words.html. Level 1 recognise the Arabic,
   level 2 recall the word from the Arabic, level 3 produce it from the English
   meaning. Everything comes from the book's own word list already on the page. */
(function () {
  if (!/\/words\.html$/.test(location.pathname)) return;
  var dataEl = document.getElementById('wdata');
  if (!dataEl) return;
  var ALL = [];
  try { ALL = JSON.parse(dataEl.textContent); } catch (e) { return; }
  ALL = ALL.filter(function (x) { return x && x.w && x.a; });
  if (ALL.length < 8) return;

  var st = document.createElement('style');
  st.textContent = ''
    + '#rvbar{display:flex;gap:8px;flex-wrap:wrap;margin:14px 0 6px}'
    + '#rvbar button{font:inherit;font-size:13px;background:transparent;color:#EDEDED;border:1px solid #414141;'
    + 'border-radius:20px;padding:7px 14px;white-space:nowrap}'
    + '#rvbar button[aria-pressed="true"]{background:#EDEDED;color:#0F0F0F;border-color:#EDEDED}'
    + '#rvp{border:1px solid #414141;border-radius:14px;padding:16px;margin:10px 0 18px;display:none}'
    + '#rvp.on{display:block}'
    + '#rvp .qh{font-size:12px;color:#8A8A8A;letter-spacing:.04em;text-transform:uppercase}'
    + '#rvp .q{font-size:20px;color:#EDEDED;margin:10px 0 4px;line-height:1.35}'
    + '#rvp .hint{font-size:13px;color:#8A8A8A;margin-bottom:12px}'
    + '#rvp .opts{display:grid;gap:8px;margin-top:12px}'
    + '#rvp .opt{font:inherit;font-size:15px;text-align:left;background:transparent;color:#EDEDED;'
    + 'border:1px solid #414141;border-radius:10px;padding:12px 14px;direction:rtl}'
    + '#rvp .opt.right{border-color:#EDEDED;background:#1C1C1C}'
    + '#rvp .opt.wrong{border-style:dashed;color:#8A8A8A}'
    + '#rvp input{font:inherit;font-size:16px;width:100%;box-sizing:border-box;background:#151515;color:#EDEDED;'
    + 'border:1px solid #414141;border-radius:10px;padding:12px 14px;margin-top:10px}'
    + '#rvp .row{display:flex;gap:8px;flex-wrap:wrap;margin-top:12px}'
    + '#rvp .row button{font:inherit;font-size:14px;background:transparent;color:#EDEDED;border:1px solid #414141;'
    + 'border-radius:20px;padding:9px 16px}'
    + '#rvp .fb{font-size:14px;margin-top:12px;color:#C9C9C9;min-height:20px}'
    + '#rvp .score{font-size:13px;color:#8A8A8A;margin-top:6px}';

  var bar = document.createElement('div');
  bar.id = 'rvbar';
  var labels = ['1 \u00b7 Recognise', '2 \u00b7 Recall', '3 \u00b7 Produce'];
  var p = document.createElement('div');
  p.id = 'rvp';

  var head = document.querySelector('.srch');
  var wrap = document.querySelector('.wrap') || document.body;
  wrap.insertBefore(bar, head || wrap.firstChild);
  wrap.insertBefore(p, head || wrap.firstChild);

  var level = 0, qs = [], at = 0, right = 0, answered = false;
  var store = {};
  try { store = JSON.parse(localStorage.getItem('eng2.v2') || '{}') || {}; } catch (e) { store = {}; }
  if (!store.rv) store.rv = { l1: 0, l2: 0, l3: 0 };

  function save() { try { localStorage.setItem('eng2.v2', JSON.stringify(store)); } catch (e) {} }
  function shuffle(a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)); var t = a[i]; a[i] = a[j]; a[j] = t; } return a; }

  function build(lv) {
    var pool = shuffle(ALL).slice(0, 10);
    qs = pool.map(function (w) {
      var others = shuffle(ALL.filter(function (x) { return x.w !== w.w && x.a !== w.a; })).slice(0, 3);
      return { w: w, others: others };
    });
    at = 0; right = 0;
    render();
  }

  function render() {
    if (at >= qs.length) return done();
    var q = qs[at].w, o = qs[at].others;
    answered = false;
    var h = '';
    if (level === 1) {
      h += '<div class="qh">Level 1 \u00b7 ' + (at + 1) + ' of ' + qs.length + '</div>'
        + '<div class="q">' + esc(q.w) + '</div><div class="hint">Which meaning does the book give it?</div>'
        + '<div class="opts">';
      shuffle([q].concat(o)).forEach(function (x) {
        h += '<button class="opt" data-ok="' + (x.w === q.w ? '1' : '0') + '">' + esc(x.a) + '</button>';
      });
      h += '</div>';
    } else if (level === 2) {
      h += '<div class="qh">Level 2 \u00b7 ' + (at + 1) + ' of ' + qs.length + '</div>'
        + '<div class="q" dir="rtl" style="text-align:right">' + esc(q.a) + '</div>'
        + '<div class="hint">Write the English word.</div>'
        + '<input id="rvin" type="text" autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="the word">';
    } else {
      h += '<div class="qh">Level 3 \u00b7 ' + (at + 1) + ' of ' + qs.length + '</div>'
        + '<div class="q" style="font-size:16px">' + esc(q.d || q.e || '') + '</div>'
        + '<div class="hint">Write the word the book uses for it.</div>'
        + '<input id="rvin" type="text" autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="the word">';
    }
    h += '<div class="fb" id="rvfb"></div>'
      + '<div class="row">' + (level === 1 ? '' : '<button id="rvck">Check</button>')
      + '<button id="rvsh">Show answer</button>'
      + '<button id="rvnx">Next</button></div>'
      + '<div class="score">Best so far: level ' + level + ' \u00b7 ' + (store.rv['l' + level] || 0) + ' / 10</div>';
    p.innerHTML = h;
    p.classList.add('on');
    var ins = p.querySelector('#rvin');
    if (ins) { ins.addEventListener('keydown', function (e) { if (e.key === 'Enter') check(); }); ins.focus(); }
    Array.prototype.forEach.call(p.querySelectorAll('.opt'), function (b) {
      b.addEventListener('click', function () {
        if (answered) return;
        answered = true;
        if (b.getAttribute('data-ok') === '1') { b.className = 'opt right'; right++; fb('Right.'); }
        else {
          b.className = 'opt wrong';
          Array.prototype.forEach.call(p.querySelectorAll('.opt'), function (o2) {
            if (o2.getAttribute('data-ok') === '1') o2.className = 'opt right';
          });
          fb('The book means: ' + q.a);
        }
      });
    });
    p.querySelector('#rvck') && p.querySelector('#rvck').addEventListener('click', check);
    p.querySelector('#rvsh').addEventListener('click', function () {
      answered = true;
      fb('Answer: ' + q.w + (q.a ? ' \u00b7 ' + q.a : ''));
    });
    p.querySelector('#rvnx').addEventListener('click', function () { at++; render(); });
  }

  function tidy(s) {
    return String(s).toLowerCase()
      .replace(/[\u2018\u2019]/g, "'")
      .replace(/[\u2010-\u2015]/g, '-')
      .replace(/\s*-\s*/g, '-')
      .replace(/[^a-z0-9' -]/g, ' ')
      .replace(/^(a|an|the)\s+/, '')
      .replace(/\s+/g, ' ').trim();
  }

  function check() {
    if (answered) return;
    var ins = p.querySelector('#rvin');
    if (!ins) return;
    var got = tidy(ins.value);
    var q = qs[at].w;
    var want = tidy(q.w);
    if (!got) return;
    answered = true;
    if (got === want) { right++; fb('Right.'); return; }
    if (got.replace(/ /g, '') === want.replace(/ /g, '')) { right++; fb('Right (spacing only).'); return; }
    var a = got.split(' ')[0], b = want.split(' ')[0];
    if (a.length > 3 && b.length > 3 && (b.indexOf(a) === 0 || a.indexOf(b) === 0)) {
      right++; fb('Right, close enough. The book writes it: ' + q.w); return;
    }
    fb('Not quite. The word is: ' + q.w);
  }

  function fb(t) { var e = p.querySelector('#rvfb'); if (e) e.textContent = t; }

  function done() {
    if (right > (store.rv['l' + level] || 0)) { store.rv['l' + level] = right; save(); }
    p.innerHTML = '<div class="qh">Level ' + level + ' \u00b7 finished</div>'
      + '<div class="q">' + right + ' / ' + qs.length + ' right</div>'
      + '<div class="row"><button id="rvag">Ten more</button>'
      + (level < 3 ? '<button id="rvup">Level ' + (level + 1) + '</button>' : '')
      + '</div>';
    p.classList.add('on');
    p.querySelector('#rvag').addEventListener('click', function () { build(level); });
    var up = p.querySelector('#rvup');
    if (up) up.addEventListener('click', function () { setLevel(level + 1); });
  }

  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }

  function setLevel(lv) {
    level = lv;
    Array.prototype.forEach.call(bar.querySelectorAll('button'), function (b, i) {
      b.setAttribute('aria-pressed', i + 1 === lv ? 'true' : 'false');
    });
    build(lv);
  }

  labels.forEach(function (t, i) {
    var b = document.createElement('button');
    b.type = 'button';
    b.textContent = t;
    b.addEventListener('click', function () { setLevel(i + 1); });
    bar.appendChild(b);
  });
  var hint = document.createElement('div');
  hint.style.cssText = 'font-size:12px;color:#8A8A8A;margin:0 0 14px';
  hint.textContent = 'Review the words in three steps: see it, recall it, produce it.';
  bar.parentNode.insertBefore(hint, bar.nextSibling);
  document.head.appendChild(st);
})();

/* Wave 4b: gap-fill from the reading text. The sentences are the book's own
   sentences from this lesson; the missing words are words the book itself
   lists for the lesson, with the book's own meaning shown after answering. */
(function () {
  if (!/\/reading\.html$/.test(location.pathname)) return;
  var ps = document.querySelectorAll('.passage p');
  var anchor = document.querySelector('.passage');
  if (!ps.length) { ps = document.querySelectorAll('.bp'); anchor = ps.length ? ps[ps.length - 1] : null; }
  if (!ps.length || !anchor) return;
  var box = anchor;

  var st = document.createElement('style');
  st.textContent = ''
    + '#gfbar{margin:16px 0 6px}'
    + '#gfbar button{font:inherit;font-size:13px;background:transparent;color:#EDEDED;border:1px solid #414141;'
    + 'border-radius:20px;padding:8px 16px;white-space:nowrap}'
    + '#gfp{border:1px solid #414141;border-radius:14px;padding:16px;margin:12px 0 20px;display:none}'
    + '#gfp.on{display:block}'
    + '#gfp .it{padding:12px 0;border-top:1px solid #262626}'
    + '#gfp .it:first-of-type{border-top:0;padding-top:0}'
    + '#gfp .sn{font-size:15px;color:#EDEDED;line-height:1.7}'
    + '#gfp .sn b{letter-spacing:2px;color:#EDEDED}'
    + '#gfp .ops{display:flex;gap:8px;flex-wrap:wrap;margin-top:8px}'
    + '#gfp .ops button{font:inherit;font-size:14px;background:transparent;color:#EDEDED;border:1px solid #414141;'
    + 'border-radius:16px;padding:7px 13px}'
    + '#gfp .ops button.ok{background:#EDEDED;color:#0F0F0F;border-color:#EDEDED}'
    + '#gfp .ops button.no{border-style:dashed;color:#8A8A8A}'
    + '#gfp .fb{font-size:13px;color:#C9C9C9;margin-top:8px;min-height:18px}'
    + '#gfp .tot{font-size:13px;color:#8A8A8A;margin-top:14px}';

  var bar = document.createElement('div');
  bar.id = 'gfbar';
  var btn = document.createElement('button');
  btn.type = 'button';
  btn.textContent = 'Gap-fill practice';
  bar.appendChild(btn);
  var p = document.createElement('div');
  p.id = 'gfp';
  box.parentNode.insertBefore(bar, box.nextSibling);
  box.parentNode.insertBefore(p, bar.nextSibling);

  var map = null, state = [];

  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function shuffle(a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)); var t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  function norm(s) { return String(s).toLowerCase().replace(/[^a-z' -]/g, '').trim(); }

  function build() {
    var sents = [];
    var BAD = /(answer|question|choose|complete|fill|write|explain|justify|why|how|what|which|give|state|support|according to|in your own words)/i;
    Array.prototype.forEach.call(ps, function (el) {
      if (el.closest && el.closest('.q,.stem,.opts,.ins,.bar,.why,.where,.verdict,.meta,.more,.ans,.num,.nm,.idx,.ck,.pv,.h,.vtop,.ex,.dfn,.vw,.block-h,.vlist')) return;
      if (el.querySelector && el.querySelector('input,button,label')) return;
      var t = (el.textContent || '').replace(/\s+/g, ' ').trim();
      if (!t || t.length < 40) return;
      if (/[?]$/.test(t) || /^\s*(q\d|\d+[.)])/i.test(t)) return;
      t.split(/(?<=[.!?])\s+/).forEach(function (sn) {
        sn = sn.trim();
        if (!sn || /[?]$/.test(sn)) return;
        if (sn.split(' ').length < 9) return;
        if (/[_]{2,}|\b(True|False)\b/.test(sn)) return;
        if (BAD.test(sn) && sn.split(' ').length < 16) return;
        sents.push(sn);
      });
    });
    var out = [], used = {};
    shuffle(sents).forEach(function (s) {
      if (out.length >= 5) return;
      var toks = s.split(' ');
      var hits = toks.map(function (tok, i) { return { tok: tok, i: i, key: norm(tok) }; })
        .filter(function (x) { return x.key && map[x.key] && !used[x.key]; });
      if (!hits.length) return;
      var pick = hits[Math.floor(Math.random() * hits.length)];
      used[pick.key] = 1;
      var disp = pick.tok.replace(/^[^A-Za-z']+|[^A-Za-z']+$/g, '');
      var opts = shuffle([pick.key].concat(shuffle(Object.keys(map).filter(function (k) { return k !== pick.key && k.indexOf(' ') < 0; })).slice(0, 3)));
      out.push({ before: toks.slice(0, pick.i).join(' '), after: toks.slice(pick.i + 1).join(' '), word: pick.key, disp: disp, opts: opts, rec: map[pick.key] });
    });
    state = out;
    paint();
  }

  function paint() {
    if (!state.length) { p.innerHTML = '<div class="sn">No practice could be built from this text.</div>'; p.classList.add('on'); return; }
    var h = '';
    state.forEach(function (q, n) {
      h += '<div class="it" data-n="' + n + '"><div class="sn">' + esc(q.before) + ' <b>____</b> ' + esc(q.after) + '</div>'
        + '<div class="ops">';
      q.opts.forEach(function (o) { h += '<button type="button" data-w="' + esc(o) + '">' + esc(o) + '</button>'; });
      h += '</div><div class="fb"></div></div>';
    });
    h += '<div class="tot" id="gftot">0 of ' + state.length + ' right</div>'
      + '<div class="ops" style="margin-top:12px"><button type="button" id="gfnew">New set</button></div>';
    p.innerHTML = h;
    p.classList.add('on');
    var got = 0, answeredN = 0;
    Array.prototype.forEach.call(p.querySelectorAll('.it'), function (it) {
      var n = +it.getAttribute('data-n'), q = state[n], done = false;
      Array.prototype.forEach.call(it.querySelectorAll('.ops button'), function (b) {
        b.addEventListener('click', function () {
          if (done) return;
          done = true; answeredN++;
          var ok = b.getAttribute('data-w') === q.word;
          if (ok) { b.className = 'ok'; got++; }
          else {
            b.className = 'no';
            Array.prototype.forEach.call(it.querySelectorAll('.ops button'), function (o2) {
              if (o2.getAttribute('data-w') === q.word) o2.className = 'ok';
            });
          }
          var f = it.querySelector('.fb');
          f.textContent = (ok ? 'Right.' : 'The book has: ' + q.disp + '.')
            + (q.rec && q.rec.a ? ' \u00b7 ' + q.rec.a : '');
          p.querySelector('#gftot').textContent = got + ' of ' + state.length + ' right';
        });
      });
    });
    p.querySelector('#gfnew').addEventListener('click', build);
  }

  btn.addEventListener('click', function () {
    if (map) { build(); return; }
    btn.textContent = 'Building\u2026';
    fetch('vocab.html').then(function (r) { return r.text(); }).then(function (html) {
      var d = document.createElement('div');
      d.innerHTML = html;
      map = {};
      Array.prototype.forEach.call(d.querySelectorAll('.vw[data-w]'), function (c) {
        var w = norm(c.getAttribute('data-w') || '');
        if (!w) return;
        var q = function (s) { var e = c.querySelector(s); return e ? (e.textContent || '').trim() : ''; };
        map[w] = { d: q('.dfn'), a: q('.arv') };
      });
      btn.textContent = 'Gap-fill practice';
      build();
      p.scrollIntoView({ block: 'start' });
    }).catch(function () { btn.textContent = 'Gap-fill practice'; });
  });
  document.head.appendChild(st);
})();

/* Wave 5: record a speaking answer. The microphone audio never leaves the
   device - it lives in this page only. If the browser has no recorder or the
   permission is refused, the panel turns into a timer plus a box to write what
   was said, saved on this device. */
(function () {
  if (!/\/skills\.html$/.test(location.pathname)) return;
  var parts = document.querySelectorAll('.bpart');
  var target = null, fallback = null;
  Array.prototype.forEach.call(parts, function (b) {
    var h = b.querySelector('.block-h');
    var t = h ? (h.textContent || '') : '';
    if (/speaking model/i.test(t) && !target) target = b;   // the model the student speaks after
    if (/speaking/i.test(t) && !fallback) fallback = b;
  });
  if (!target) target = fallback;
  if (!target) return;

  var lesson = (location.pathname.match(/\/l(\d+)\//) || [])[1] || '0';
  var st = document.createElement('style');
  st.textContent = ''
    + '#spk{border:1px solid #414141;border-radius:14px;padding:16px;margin:16px 0 4px}'
    + '#spk .lab2{font-size:11px;color:#8A8A8A;letter-spacing:.06em;text-transform:uppercase}'
    + '#spk h5{font-size:16px;color:#EDEDED;margin:8px 0 4px;font-weight:600}'
    + '#spk .hint{font-size:13px;color:#8A8A8A;line-height:1.5}'
    + '#spk .row{display:flex;gap:8px;flex-wrap:wrap;margin-top:14px;align-items:center}'
    + '#spk button{font:inherit;font-size:14px;background:transparent;color:#EDEDED;border:1px solid #414141;'
    + 'border-radius:20px;padding:10px 18px;white-space:nowrap}'
    + '#spk button.rec{background:#EDEDED;color:#0F0F0F;border-color:#EDEDED}'
    + '#spk .time{font-size:22px;color:#EDEDED;font-variant-numeric:tabular-nums}'
    + '#spk audio{width:100%;margin-top:12px}'
    + '#spk textarea{font:inherit;font-size:15px;width:100%;box-sizing:border-box;min-height:96px;background:#151515;'
    + 'color:#EDEDED;border:1px solid #414141;border-radius:10px;padding:12px;margin-top:10px;resize:vertical}'
    + '#spk .saved{font-size:12px;color:#8A8A8A;margin-top:6px}';

  var p = document.createElement('div');
  p.id = 'spk';
  p.innerHTML = '<div class="lab2">Our addition</div>'
    + '<h5>Speak your answer</h5>'
    + '<div class="hint" id="spkh">Say your answer out loud, then hear it back. The recording stays on this device. Nothing is uploaded.</div>'
    + '<div class="row" id="spkr"><button type="button" class="rec" id="spkgo">Start recording</button>'
    + '<span class="time" id="spkt">0:00</span></div>'
    + '<div id="spkout"></div>';

  var anchor = target.querySelector('.block-h');
  if (anchor && anchor.parentNode) {
    var after = anchor;
    while (after.nextSibling && after.nextSibling.nodeType === 1 && !after.nextSibling.classList.contains('bpart')) after = after.nextSibling;
    target.insertBefore(p, after.nextSibling || null);
  } else target.appendChild(p);

  var go = p.querySelector('#spkgo'), tm = p.querySelector('#spkt'), out = p.querySelector('#spkout'), h = p.querySelector('#spkh');
  var rec = null, chunks = [], t0 = 0, tick = null, stream = null, url = null;

  function fmt(s) { return Math.floor(s / 60) + ':' + ('0' + (s % 60)).slice(-2); }
  function startTick(el) {
    el = el || tm;
    t0 = Date.now();
    el.textContent = '0:00';
    tick = setInterval(function () { el.textContent = fmt(Math.floor((Date.now() - t0) / 1000)); }, 250);
  }
  function stopTick() { if (tick) clearInterval(tick); tick = null; }

  function fallback(msg) {
    stopTick();
    if (stream) { stream.getTracks().forEach(function (t) { t.stop(); }); stream = null; }
    h.textContent = msg;
    go.style.display = 'none';
    tm.style.display = 'none';
    out.innerHTML = '<div class="row"><button type="button" id="spktb">Start timer</button>'
      + '<span class="time" id="spkt2">0:00</span></div>'
      + '<textarea id="spkw" placeholder="Write what you said, in your own words"></textarea>'
      + '<div class="saved" id="spks"></div>';
    var ta = out.querySelector('#spkw'), tb = out.querySelector('#spktb'), t2 = out.querySelector('#spkt2');
    var key = 'eng2.v2.spk.' + lesson;
    try { ta.value = localStorage.getItem(key) || ''; } catch (e) {}
    if (ta.value) out.querySelector('#spks').textContent = 'Saved on this device.';
    var running = false;
    tb.addEventListener('click', function () {
      running = !running;
      if (running) { startTick(t2); tb.textContent = 'Stop timer'; }
      else { stopTick(); tb.textContent = 'Start timer again'; }
    });
    ta.addEventListener('input', function () {
      try { localStorage.setItem(key, ta.value); } catch (e) {}
      out.querySelector('#spks').textContent = ta.value ? 'Saved on this device.' : '';
    });
  }

  go.addEventListener('click', function () {
    if (rec && rec.state === 'recording') { rec.stop(); return; }
    if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia || typeof MediaRecorder === 'undefined') {
      fallback('This browser cannot record. Use the timer and write what you said.');
      return;
    }
    h.textContent = 'Asking for the microphone\u2026';
    go.textContent = 'Waiting for the microphone';
    var watchdog = setTimeout(function () {
      if (!rec || rec.state !== 'recording') {
        fallback('No microphone answer yet. If you do not want to allow it, use the timer and write what you said.');
      }
    }, 6000);
    navigator.mediaDevices.getUserMedia({ audio: true }).then(function (s) {
      clearTimeout(watchdog);
      stream = s;
      chunks = [];
      rec = new MediaRecorder(s);
      rec.ondataavailable = function (e) { if (e.data && e.data.size) chunks.push(e.data); };
      rec.onstop = function () {
        stopTick();
        var secs = Math.round((Date.now() - t0) / 1000);
        if (stream) { stream.getTracks().forEach(function (t) { t.stop(); }); stream = null; }
        if (url) { try { URL.revokeObjectURL(url); } catch (e) {} }
        if (!chunks.length) { fallback('Nothing was recorded. Use the timer and write what you said.'); return; }
        url = URL.createObjectURL(new Blob(chunks, { type: chunks[0].type || 'audio/webm' }));
        out.innerHTML = '<audio controls src="' + url + '"></audio>'
          + '<div class="row"><button type="button" id="spkagain">Record again</button>'
          + '<button type="button" id="spkdel">Delete</button></div>'
          + '<div class="saved">Recorded ' + fmt(secs) + ' \u00b7 kept on this device only, gone when you close the page.</div>';
        go.textContent = 'Start recording';
        go.className = 'rec';
        out.querySelector('#spkagain').addEventListener('click', function () { out.innerHTML = ''; go.click(); });
        out.querySelector('#spkdel').addEventListener('click', function () {
          if (url) { try { URL.revokeObjectURL(url); } catch (e) {} }
          url = null; out.innerHTML = ''; tm.textContent = '0:00';
        });
      };
      rec.start();
      startTick();
      go.textContent = 'Stop';
      go.className = 'rec';
      tm.textContent = '0:00';
      h.textContent = 'Recording. Say your answer, then press Stop.';
    }).catch(function () {
      clearTimeout(watchdog);
      fallback('The microphone is not available. Use the timer and write what you said instead.');
    });
  });

  document.head.appendChild(st);
})();

/* Wave 7: a writing space for every JRE question. The answer is saved on this
   device, the timer and the word count are there to keep him honest about how
   long he really wrote, and the checklist is ours (labelled). If the book prints
   nothing after the question, the page says that instead of inventing a model. */
(function () {
  var ps = document.querySelectorAll('p.bp.callout, p.callout');
  if (!ps.length) return;
  var lesson = (location.pathname.match(/\/l(\d+)\//) || [])[1] || '0';
  var st = document.createElement('style');
  st.textContent = ''
    + '.wr{border:1px solid #2B2B2B;border-radius:12px;padding:14px;margin:8px 0 18px}'
    + '.wr .lab2{font-size:10px;letter-spacing:.08em;text-transform:uppercase;color:#8A8A8A}'
    + '.wr textarea{font:inherit;font-size:15px;width:100%;box-sizing:border-box;min-height:120px;background:#151515;'
    + 'color:#EDEDED;border:1px solid #414141;border-radius:10px;padding:12px;margin-top:8px;resize:vertical;line-height:1.5}'
    + '.wr .row{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin-top:10px}'
    + '.wr button{font:inherit;font-size:13px;background:transparent;color:#EDEDED;border:1px solid #414141;'
    + 'border-radius:20px;padding:8px 14px;white-space:nowrap}'
    + '.wr .stat{font-size:12px;color:#9A9A9A;font-variant-numeric:tabular-nums}'
    + '.wr .ck{display:flex;gap:8px;align-items:flex-start;font-size:13px;color:#C9C9C9;margin-top:8px;line-height:1.4}'
    + '.wr .ck input{margin:2px 0 0}'
    + '.wr .mod{display:none;margin-top:10px;font-size:13px;color:#C9C9C9;line-height:1.55}'
    + '.wr .mod.on{display:block}'
    + '.wr .cols{display:block}'
    + '@media(min-width:900px){.wr .cols{display:grid;grid-template-columns:1fr 1fr;gap:18px;align-items:start}'
    + '.wr .cols > .col{min-width:0}'
    + '.wr .cols > .col + .col{border-left:1px solid #262626;padding-left:18px}'
    + '.wr .cols > .col + .col .mod{display:block}'
    + '.wr .cols > .col + .col .sh{display:none}}';

  var made = 0;
  for (var i = 0; i < ps.length; i++) (function (p, idx) {
    var txt = (p.textContent || '').trim();
    if (!/^JRE QUESTION/i.test(txt)) return;
    if (p.nextSibling && p.nextSibling.nodeType === 1 && p.nextSibling.className === 'wr') return;
    // what the book prints after the question, if anything
    var next = p.nextSibling;
    while (next && next.nodeType !== 1) next = next.nextSibling;
    var printed = '';
    if (next && /^(p|div)$/i.test(next.tagName) && !/^JRE QUESTION/i.test(next.textContent || '')) {
      printed = (next.textContent || '').trim();
    }
    var key = 'eng2.v2.write.' + lesson + '.' + idx;
    var box = document.createElement('div');
    box.className = 'wr';
    box.innerHTML = '<div class="cols">'
      + '<div class="col">'
      + '<div class="lab2">Your answer</div>'
      + '<textarea placeholder="Write your answer here. It saves on this device as you type."></textarea>'
      + '<div class="row"><button type="button" class="tm">Start writing</button>'
      + '<span class="stat"><span class="wc">0</span> words &middot; <span class="wt">0:00</span></span>'
      + '<button type="button" class="cl">Clear</button></div>'
      + '<div class="lab2" style="margin-top:12px">Our addition &middot; check before you compare</div>'
      + '<label class="ck"><input type="checkbox"><span>I answered the question itself, not something near it.</span></label>'
      + '<label class="ck"><input type="checkbox"><span>I used the grammar of this lesson at least twice.</span></label>'
      + '<label class="ck"><input type="checkbox"><span>I read it once more for spelling and full stops.</span></label>'
      + '</div>'
      + '<div class="col">'
      + '<div class="lab2">What the book prints after the question</div>'
      + (printed
          ? '<div class="mod" style="display:block">The book prints it just below this box, as part of the book\u2019s own page. '
            + '<button type="button" class="sh" style="display:inline-block;margin-top:8px">Go to the book\u2019s text</button></div>'
          : '<div class="mod" style="display:block">The book does not print a model answer for this question.</div>')
      + '</div></div>';
    p.parentNode.insertBefore(box, p.nextSibling);
    made++;

    var ta = box.querySelector('textarea'), wc = box.querySelector('.wc'), wt = box.querySelector('.wt');
    var tb = box.querySelector('.tm'), cl = box.querySelector('.cl'), sh = box.querySelector('.sh'), mod = box.querySelector('.mod');
    var t0 = null, tick = null;
    try { ta.value = localStorage.getItem(key) || ''; } catch (e) {}
    function count() {
      var v = ta.value.trim();
      wc.textContent = v ? v.split(/\s+/).length : 0;
    }
    function fmt(s) { return Math.floor(s / 60) + ':' + ('0' + (s % 60)).slice(-2); }
    count();
    ta.addEventListener('input', function () {
      try { localStorage.setItem(key, ta.value); } catch (e) {}
      count();
    });
    tb.addEventListener('click', function () {
      if (tick) { clearInterval(tick); tick = null; tb.textContent = 'Start writing'; return; }
      t0 = Date.now();
      tb.textContent = 'Stop the clock';
      tick = setInterval(function () { wt.textContent = fmt(Math.round((Date.now() - t0) / 1000)); }, 500);
    });
    cl.addEventListener('click', function () {
      ta.value = '';
      try { localStorage.removeItem(key); } catch (e) {}
      count(); wt.textContent = '0:00';
      if (tick) { clearInterval(tick); tick = null; tb.textContent = 'Start writing'; }
    });
    if (sh) sh.addEventListener('click', function () {
      if (!next) return;
      if (!next.id) next.id = 'booktext-' + lesson + '-' + idx;
      try { next.scrollIntoView({ block: 'center', behavior: 'smooth' }); } catch (e) { next.scrollIntoView(); }
      var old = next.style.outline;
      next.style.outline = '2px solid #414141';
      next.style.outlineOffset = '6px';
      setTimeout(function () { next.style.outline = old; next.style.outlineOffset = ''; }, 1600);
    });
  })(ps[i], i);
  if (made) document.head.appendChild(st);
})();

/* Wave 7b: tap a sentence in the reading and hear it. The sentence is the
   book's own text; the voice is the device's own speech engine, so nothing is
   generated or stored. A tap on a word still opens the word meaning instead. */
(function () {
  if (!/\/reading\.html$/.test(location.pathname)) return;
  if (!('speechSynthesis' in window)) return;
  var ps = document.querySelectorAll('.bp');
  if (!ps.length) return;

  var hint = document.createElement('div');
  hint.style.cssText = 'font-size:12px;color:#8A8A8A;margin:10px 0 0';
  hint.textContent = 'Our addition \u00b7 tap any sentence in the text and it is read out loud.';
  var last = ps[ps.length - 1];
  last.parentNode.insertBefore(hint, last.nextSibling);

  function sentenceAt(el, x, y) {
    var text = el.textContent || '';
    var pos = 0;
    if (document.caretPositionFromPoint) {
      var cp = document.caretPositionFromPoint(x, y);
      if (cp && cp.offsetNode && el.contains(cp.offsetNode)) {
        pos = cp.offset;
      }
    } else if (document.caretRangeFromPoint) {
      var cr = document.caretRangeFromPoint(x, y);
      if (cr) pos = cr.startOffset;
    }
    var before = text.slice(0, pos);
    var start = Math.max(before.lastIndexOf('. '), before.lastIndexOf('? '), before.lastIndexOf('! '), before.lastIndexOf('.\n'));
    start = start < 0 ? 0 : start + 2;
    var rest = text.slice(pos);
    var m = rest.match(/[.!?](\s|$)/);
    var end = m ? pos + m.index + 1 : text.length;
    var sn = text.slice(start, end).trim();
    return sn.length > 2 ? sn : '';
  }

  Array.prototype.forEach.call(ps, function (p) {
    p.style.cursor = 'text';
    p.addEventListener('click', function (e) {
      if (e.target && e.target.closest && e.target.closest('.wm,button,a')) return;
      var sn = sentenceAt(p, e.clientX, e.clientY);
      if (!sn) return;
      try {
        window.speechSynthesis.cancel();
        var u = new SpeechSynthesisUtterance(sn);
        u.lang = 'en-GB';
        u.rate = 0.95;
        window.speechSynthesis.speak(u);
      } catch (err) {}
    });
  });
})();

/* Wave 8: small screens need bigger targets and a favicon that exists. */
(function () {
  var st = document.createElement('style');
  st.textContent = ''
    + '@media(max-width:600px){'
    + '.lrow a.go,.lrow .mid,.btn,.bigbtn,.tbtn,.card .btn,button,.opt,.lfoot a{min-height:44px;display:inline-flex;'
    + 'align-items:center;justify-content:center}'
    + '.lrow{padding:10px 0}'
    + '.vlist .vtop .spk{min-width:44px;min-height:44px}'
    + '.nav a,.back,.topbar a{min-height:44px;min-width:44px;display:inline-flex;align-items:center;justify-content:center}'
    + '.vw .w,.vw .pos{font-size:15px}'
    + '}';
  document.head.appendChild(st);
  if (!document.querySelector('link[rel="icon"]')) {
    var l = document.createElement('link');
    l.rel = 'icon';
    l.href = 'data:image/svg+xml,'
      + encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32">'
        + '<rect width="32" height="32" rx="6" fill="#0B0B0B"/>'
        + '<text x="16" y="22" font-family="monospace" font-size="16" fill="#EDEDED" text-anchor="middle">S</text></svg>');
    document.head.appendChild(l);
  }
})();

/* Book checklists: one real checkbox per printed line, remembered on the device. */
(function(){
  var P='eng2.v2.chk.';
  var boxes=document.querySelectorAll('.chk');
  for(var b=0;b<boxes.length;b++){(function(box){
    var key=box.getAttribute('data-chk')||'chk';
    var out=box.querySelector('[data-n]');
    var rows=box.querySelectorAll('.chkrow');
    function count(){
      var n=0;
      for(var i=0;i<rows.length;i++){if(rows[i].querySelector('input').checked)n++;}
      if(out)out.textContent=n+' of '+rows.length;
    }
    for(var i=0;i<rows.length;i++){(function(row,idx){
      var cb=row.querySelector('input'), k=P+key+'.'+(idx+1);
      try{if(localStorage.getItem(k)==='1'){cb.checked=true;row.className+=' done';}}catch(e){}
      cb.addEventListener('change',function(){
        try{if(cb.checked)localStorage.setItem(k,'1');else localStorage.removeItem(k);}catch(e){}
        row.className=cb.checked?row.className.replace(/\s*done/,'')+' done':row.className.replace(/\s*done/,'');
        count();
      });
    })(rows[i],i);}
    count();
  })(boxes[b]);}
})();

/* Peer assessment rows (Yes / No + a written comment), remembered on the device. */
(function(){
  var P='eng2.v2.chk.';
  var rows=document.querySelectorAll('.ynrow');
  for(var i=0;i<rows.length;i++){(function(row){
    var k=row.getAttribute('data-k');
    var btns=row.querySelectorAll('.ynb button');
    var inp=row.querySelector('.ync input');
    function paint(v){
      for(var b=0;b<btns.length;b++){btns[b].className=(btns[b].getAttribute('data-v')===v)?'on':'';}
    }
    try{var cur=localStorage.getItem(P+k);if(cur==='y'||cur==='n')paint(cur);
        var c=localStorage.getItem(P+k+'.c');if(c&&inp)inp.value=c;}catch(e){}
    for(var b=0;b<btns.length;b++){(function(btn){
      btn.addEventListener('click',function(){
        var v=btn.getAttribute('data-v');
        paint(v);
        try{localStorage.setItem(P+k,v);}catch(e){}
      });
    })(btns[b]);}
    if(inp){inp.addEventListener('input',function(){
      try{localStorage.setItem(P+k+'.c',inp.value);}catch(e){}
    });}
  })(rows[i]);}
})();
