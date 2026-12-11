/* Vocabulary hands-free player — walks the lesson's word list:
   the English word, then its example sentence, then the next word.
   One audio file per lesson, driven by a cue map (start of word / start of example / end).
   Controls: play-pause, previous, next, speed. Lock-screen controls via Media Session.
   Icon treatment copies the page's own speaker buttons: 1px #414141 circle, white fill when on. */
(function () {
  var holder = document.getElementById('vp-cues');
  if (!holder) return;
  var data;
  try { data = JSON.parse(holder.textContent); } catch (e) { return; }
  var raw = data.cues || [];
  var n = raw.length;
  if (!n) return;

  var items = Array.prototype.slice.call(document.querySelectorAll('.vw'));
  var cues = raw.map(function (c) {
    var o = { s: c[0], t: c[2] };
    if (c[1] != null) o.e = c[1];
    return o;
  });
  var words = cues.map(function (c, i) {
    var el = items[i];
    return {
      w: el && el.querySelector('.w') ? el.querySelector('.w').textContent.trim() : '',
      ar: el && el.querySelector('.armean .arv') ? el.querySelector('.armean .arv').textContent.trim() : '',
      el: el
    };
  });

  var BASE = (function () {
    var s = document.currentScript || document.querySelector('script[src*="vocabplayer.js"]');
    return s ? s.src.replace(/vocabplayer\.js.*$/, '') : '';
  })();
  var SRC = BASE + 'audio/vocab-l' + data.lesson + '.mp3';
  var RATES = [0.75, 1, 1.25, 1.5];

  var css = document.createElement('style');
  css.textContent =
    '.vp{position:fixed;left:0;right:0;bottom:var(--foot-h,58px);z-index:45;background:#0B0B0B;border-top:1px solid #2B2B2B;' +
    'padding:6px 12px calc(6px + env(safe-area-inset-bottom,0px));-webkit-tap-highlight-color:transparent}' +
    '.vp .vpi{max-width:min(96vw,1560px);margin:0 auto}' +
    '.vp .vpr{display:flex;align-items:flex-start;gap:8px;margin-bottom:5px;min-height:30px}' +
    '.vp .vpw{font-family:var(--disp,system-ui);font-size:13px;line-height:1.2;font-weight:600;color:#EDEDED;flex:1 1 auto;min-width:0;overflow:hidden;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow-wrap:anywhere}' +
    '.vp .vpa{font-family:var(--ar,system-ui);font-size:12.5px;line-height:1.2;color:#9A9A9A;direction:rtl;flex:0 0 auto;max-width:38%;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;text-align:right;padding-top:1px}' +
    '.vp .vpn{font-family:var(--mono,monospace);font-size:10px;color:#7A7A7A;flex:none;font-variant-numeric:tabular-nums;padding-top:3px}' +
    '.vp .vpbar{height:2px;background:#2B2B2B;position:relative;overflow:hidden;margin-bottom:6px}' +
    '.vp .vpbar i{position:absolute;inset-inline-start:0;top:0;height:100%;background:#EDEDED;width:0}' +
    '.vp .vpb{display:flex;align-items:center;justify-content:center;gap:10px}' +
    '.vp button,.vp .vpdl{border:1px solid #414141;background:transparent;color:#EDEDED;cursor:pointer;padding:0;' +
    'display:grid;place-items:center;font-family:var(--mono,monospace);line-height:1;border-radius:50%;' +
    'width:42px;height:42px;font-size:12px;touch-action:manipulation;flex:none}' +
    '.vp button:active{background:#EDEDED;color:#0A0A0A}' +
    '.vp .vpplay{width:48px;height:48px;font-size:15px}' +
    '.vp .vpplay.on{background:#EDEDED;color:#0A0A0A}' +
    '.vp .vpspd{border-radius:0}' +
    '.vp .vpdl{text-decoration:none}' +
    '.vp .vpdl:active{background:#EDEDED;color:#0A0A0A}' +
    '.vp .vpause{display:none;gap:4px}' +
    '.vp .vpause i{display:block;width:3px;height:13px;background:currentColor}' +
    '.vp .vpd{font-size:9px;letter-spacing:-1px}' +
    '.vp .vpplay.on .vptri{display:none}' +
    '.vp .vpplay.on .vpause{display:flex}' +
    '.vw{padding-inline-start:9px}' +
    '.vw.vpcur{outline:1px solid #EDEDED;outline-offset:-1px}' +
    '.vw.vpcur .w{color:#fff}';
  document.head.appendChild(css);

  var bar = document.createElement('div');
  bar.className = 'vp';
  bar.setAttribute('role', 'region');
  bar.setAttribute('aria-label', 'Vocabulary player');
  bar.innerHTML =
    '<div class="vpi">' +
      '<div class="vpr"><span class="vpw">—</span><span class="vpa"></span><span class="vpn"></span></div>' +
      '<div class="vpbar"><i></i></div>' +
      '<div class="vpb">' +
        '<button type="button" data-vp="prev" aria-label="Previous word"><span class="vpd">&#9664;&#9664;</span></button>' +
        '<button class="vpplay" type="button" data-vp="play" aria-label="Play">' +
          '<span class="vptri">&#9654;</span><span class="vpause"><i></i><i></i></span>' +
        '</button>' +
        '<button type="button" data-vp="next" aria-label="Next word"><span class="vpd">&#9654;&#9654;</span></button>' +
        '<button class="vpspd" type="button" data-vp="speed" aria-label="Speed">1&times;</button>' +
        '<a class="vpdl" href="' + SRC + '" download aria-label="Download this lesson as one MP3" title="Download MP3">&#8595;</a>' +
      '</div>' +
    '</div>';
  document.body.appendChild(bar);
  document.body.style.paddingBottom = 'calc(var(--foot-h,58px) + 130px)';

  var elW = bar.querySelector('.vpw'), elA = bar.querySelector('.vpa'), elN = bar.querySelector('.vpn');
  var elBar = bar.querySelector('.vpbar i');
  var btnPlay = bar.querySelector('[data-vp="play"]'), btnSpd = bar.querySelector('[data-vp="speed"]');
  var rate = 1;
  try { var r0 = parseFloat(localStorage.getItem('vp_rate')); if (RATES.indexOf(r0) > -1) rate = r0; } catch (e) {}

  var a = null, idx = 0, playing = false, marked = null, seeking = false;

  function ensure() {
    if (a) return a;
    a = new Audio();
    a.preload = 'metadata';
    a.src = SRC;
    a.setAttribute('playsinline', '');
    a.style.cssText = 'position:absolute;width:0;height:0;opacity:0;pointer-events:none';
    document.body.appendChild(a);
    a.playbackRate = rate;
    a.addEventListener('timeupdate', tick);
    a.addEventListener('ended', function () { setPlaying(false); });
    a.addEventListener('pause', function () { if (!seeking) setPlaying(false); });
    a.addEventListener('play', function () { setPlaying(true); });
    return a;
  }

  function paint(i) {
    var c = cues[i], w = words[i] || {};
    elW.textContent = w.w || ('#' + (i + 1));
    elA.textContent = w.ar || '';
    elN.textContent = (i + 1) + '/' + n;
    elBar.style.width = (((i + 1) / n) * 100).toFixed(2) + '%';
    if (marked && marked !== w.el) marked.classList.remove('vpcur');
    if (w.el) { w.el.classList.add('vpcur'); marked = w.el; }
    if ('mediaSession' in navigator && window.MediaMetadata) {
      try {
        navigator.mediaSession.metadata = new MediaMetadata({
          title: w.w || ('Word ' + (i + 1)),
          artist: w.ar || '',
          album: 'Sparkles English · Lesson ' + data.lesson + ' vocabulary'
        });
      } catch (e) {}
    }
  }

  function setPlaying(on) {
    playing = on;
    btnPlay.classList.toggle('on', on);
    btnPlay.setAttribute('aria-label', on ? 'Pause' : 'Play');
    if ('mediaSession' in navigator) { try { navigator.mediaSession.playbackState = on ? 'playing' : 'paused'; } catch (e) {} }
  }

  function goto(i, keep) {
    idx = Math.max(0, Math.min(n - 1, i));
    var au = ensure();
    seeking = true;
    try { au.currentTime = cues[idx].s + 0.02; } catch (e) {}
    setTimeout(function () { seeking = false; }, 60);
    paint(idx);
    if (keep) { au.play().catch(function () {}); }
    var el = (words[idx] || {}).el;
    if (el && el.getBoundingClientRect) {
      var r = el.getBoundingClientRect();
      if (r.top < 60 || r.bottom > window.innerHeight - 140) {
        try { el.scrollIntoView({ block: 'center', behavior: 'smooth' }); } catch (e) { el.scrollIntoView(); }
      }
    }
  }

  function tick() {
    if (!a) return;
    if (playing && a.currentTime >= cues[idx].t - 0.06) {
      if (idx < n - 1) goto(idx + 1, true);
      else { a.pause(); setPlaying(false); }
    }
    if (playing && navigator.mediaSession && navigator.mediaSession.setPositionState && isFinite(a.duration) && a.duration > 0) {
      try {
        navigator.mediaSession.setPositionState({
          duration: a.duration, playbackRate: rate, position: Math.min(a.currentTime, a.duration)
        });
      } catch (e) {}
    }
  }

  function toggle() {
    var au = ensure();
    if (playing) { au.pause(); setPlaying(false); return; }
    if (au.currentTime < cues[idx].s - 0.3 || au.currentTime > cues[idx].t - 0.1) {
      seeking = true;
      au.currentTime = cues[idx].s + 0.02;
      setTimeout(function () { seeking = false; }, 60);
    }
    au.play().then(function () { setPlaying(true); }).catch(function () { setPlaying(false); });
  }

  bar.addEventListener('click', function (e) {
    var b = e.target.closest('[data-vp]');
    if (!b) return;
    var act = b.getAttribute('data-vp');
    var au = ensure();
    if (act === 'play') { toggle(); }
    else if (act === 'next') { goto(idx + 1, playing); }
    else if (act === 'prev') {
      if (au.currentTime - cues[idx].s > 2.2) goto(idx, playing);
      else goto(idx - 1, playing);
    } else if (act === 'speed') {
      rate = RATES[(RATES.indexOf(rate) + 1) % RATES.length];
      btnSpd.innerHTML = String(rate).replace('0.', '.') + '&times;';
      if (a) a.playbackRate = rate;
      try { localStorage.setItem('vp_rate', String(rate)); } catch (e) {}
    }
  });

  /* tapping a word's own speaker button stops the player so the two never overlap */
  document.addEventListener('click', function (e) {
    if (e.target.closest && e.target.closest('.spk')) { if (a && playing) { a.pause(); setPlaying(false); } }
  }, true);

  btnSpd.innerHTML = String(rate).replace('0.', '.') + '&times;';
  paint(0);

  if ('mediaSession' in navigator) {
    try {
      navigator.mediaSession.setActionHandler('play', toggle);
      navigator.mediaSession.setActionHandler('pause', function () { if (a) { a.pause(); setPlaying(false); } });
      navigator.mediaSession.setActionHandler('previoustrack', function () { goto(idx - 1, playing); });
      navigator.mediaSession.setActionHandler('nexttrack', function () { goto(idx + 1, playing); });
    } catch (e) {}
  }

  window.__vp = { goto: goto, toggle: toggle, state: function () { return { idx: idx, playing: playing, t: a ? a.currentTime : 0, rate: rate, n: n }; } };
})();
