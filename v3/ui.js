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
