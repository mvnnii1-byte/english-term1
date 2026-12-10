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
    bar.style.cssText = 'display:flex;align-items:center;gap:10px;margin:6px 0 12px';
    var out = document.createElement('span');
    out.id = 'wpmout'; out.className = 'ins';
    out.textContent = words + ' words';
    var btn = document.createElement('button');
    btn.type = 'button'; btn.className = 'tbtn'; btn.id = 'wpmbtn';
    btn.style.cssText = 'font-size:13px;padding:6px 10px';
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
