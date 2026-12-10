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
