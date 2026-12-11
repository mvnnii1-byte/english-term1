/* Vocabulary hands-free player — walks the lesson's word list:
   word, Arabic meaning, example sentence, then the next word.
   One audio file per lesson, driven by a cue map (start of word / meaning / example / end).
   Controls: play-pause, previous, next, speed. Lock-screen controls via Media Session. */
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
    var o = { s: c[0], t: c[3] };
    if (c[1] != null) o.a = c[1];
    if (c[2] != null) o.e = c[2];
    return o;
  });
  var words = cues.map(function (c, i) {
    var el = items[i];
    var w = el && el.querySelector('.w') ? el.querySelector('.w').textContent.trim() : '';
    var ar = el && el.querySelector('.armean .arv') ? el.querySelector('.armean .arv').textContent.trim() : '';
    return { w: w, ar: ar, el: el };
  });

  var BASE = (function () {
    var s = document.currentScript || document.querySelector('script[src*="vocabplayer.js"]');
    return s ? s.src.replace(/vocabplayer\.js.*$/, '') : '';
  })();
  var SRC = BASE + 'audio/vocab-l' + data.lesson + '.mp3';
  var RATES = [0.75, 1, 1.25, 1.5];
  var PLAY_SVG = '<svg class="i" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M8 5v14l11-7z"/></svg>', PAUSE_SVG = '<svg class="i" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M6 5h4v14H6zM14 5h4v14h-4z"/></svg>';

  var css = document.createElement('style');
  css.textContent =
    '.vp{position:fixed;left:0;right:0;bottom:var(--foot-h,58px);z-index:45;background:#141414;border-top:1px solid #414141;' +
    'padding:7px 12px calc(7px + env(safe-area-inset-bottom,0px));font-family:var(--mono,ui-monospace,monospace);' +
    '-webkit-tap-highlight-color:transparent}' +
    '.vp svg.i{width:1.15em;height:1.15em;fill:currentColor;vertical-align:-.18em}'
    + '.vp .vpi{max-width:min(96vw,1560px);margin:0 auto}' +
    '.vp .vpr{display:flex;align-items:baseline;gap:8px;margin-bottom:6px;min-height:18px}' +
    '.vp .vpw{font-family:var(--disp,system-ui);font-size:14px;font-weight:600;color:#EDEDED;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}' +
    '.vp .vpa{font-family:var(--ar,system-ui);font-size:13px;color:#9A9A9A;direction:rtl;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;flex:1;text-align:right}' +
    '.vp .vpn{font-size:10px;color:#7A7A7A;flex:none;font-variant-numeric:tabular-nums}' +
    '.vp .vpbar{height:2px;background:#2B2B2B;position:relative;overflow:hidden;margin-bottom:7px}' +
    '.vp .vpbar i{position:absolute;inset-inline-start:0;top:0;height:100%;background:#EDEDED;width:0}' +
    '.vp .vpb{display:flex;align-items:center;gap:8px}' +
    '.vp button{border:1px solid #414141;background:transparent;color:#EDEDED;cursor:pointer;padding:0;' +
    'display:grid;place-items:center;font-family:inherit;line-height:1;touch-action:manipulation}' +
    '.vp button:active{background:#EDEDED;color:#0A0A0A}' +
    '.vp .vpnav{width:44px;height:44px;font-size:13px}' +
    '.vp .vpplay{flex:1;height:44px;font-size:15px;letter-spacing:.06em;text-transform:uppercase;font-size:11px;gap:8px;grid-auto-flow:column}' +
    '.vp .vpplay span{font-size:15px}' +
    '.vp .vpspd{width:52px;height:44px;font-size:12px;font-variant-numeric:tabular-nums}' +
    '.vp .vpdl{width:44px;height:44px;border:1px solid #414141;color:#9A9A9A;display:grid;place-items:center;font-size:13px}' +
    '.vw.vpcur{box-shadow:inset 3px 0 0 #EDEDED}' +
    '.vw.vpcur .w{color:#fff}' +
    '@media (max-width:420px){.vp .vpspd{width:46px}}';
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
        '<button class="vpnav" type="button" data-vp="prev" aria-label="Previous word"><svg class="i" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M6 5h2v14H6zM20 5v14l-9-7z"/></svg></button>' +
        '<button class="vpplay" type="button" data-vp="play" aria-label="Play"><span><svg class="i" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M8 5v14l11-7z"/></svg></span><b>Play</b></button>' +
        '<button class="vpnav" type="button" data-vp="next" aria-label="Next word"><svg class="i" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M16 5h2v14h-2zM4 5l9 7-9 7z"/></svg></button>' +
        '<button class="vpspd" type="button" data-vp="speed" aria-label="Speed">1&times;</button>' +
        '<a class="vpdl" href="' + SRC + '" download aria-label="Download this lesson as one MP3" title="Download MP3"><svg class="i" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M11 4h2v9l3.5-3.5 1.4 1.4L12 18l-5.9-7.1 1.4-1.4L11 13z"/></svg></a>' +
      '</div>' +
    '</div>';
  document.body.appendChild(bar);
  document.body.style.paddingBottom = 'calc(var(--foot-h,58px) + 150px)';

  var elW = bar.querySelector('.vpw'), elA = bar.querySelector('.vpa'), elN = bar.querySelector('.vpn');
  var elBar = bar.querySelector('.vpbar i');
  var btnPlay = bar.querySelector('[data-vp="play"]'), btnSpd = bar.querySelector('[data-vp="speed"]');
  var rate = 1;
  try { var r0 = parseFloat(localStorage.getItem('vp_rate')); if (RATES.indexOf(r0) > -1) rate = r0; } catch (e) {}

  var a = null, idx = 0, playing = false, marked = null;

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

  var seeking = false;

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
        if (navigator.mediaSession.setPositionState && isFinite(a.duration) && a.duration > 0) {
          navigator.mediaSession.setPositionState({
            duration: a.duration, playbackRate: rate,
            position: Math.min(a.currentTime, a.duration)
          });
        }
      } catch (e) {}
    }
  }

  function setPlaying(on) {
    playing = on;
    btnPlay.querySelector('span').innerHTML = on ? PAUSE_SVG : PLAY_SVG;
    btnPlay.querySelector('b').textContent = on ? 'Pause' : 'Play';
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
    if (playing && isFinite(a.duration) && a.duration > 0 && navigator.mediaSession && navigator.mediaSession.setPositionState) {
      try {
        navigator.mediaSession.setPositionState({
          duration: a.duration, playbackRate: rate,
          position: Math.min(a.currentTime, a.duration)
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
      if ('mediaSession' in navigator) { try { navigator.mediaSession.setPlaybackRate && navigator.mediaSession.setPlaybackRate(rate); } catch (e) {} }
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
