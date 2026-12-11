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

  var SVG = {
    play: "<svg viewBox=\"0 0 24 24\" aria-hidden=\"true\" focusable=\"false\" fill=\"currentColor\"><path d=\"M19.376 12.4161L8.77735 19.4818C8.54759 19.635 8.23715 19.5729 8.08397 19.3432C8.02922 19.261 8 19.1645 8 19.0658V4.93433C8 4.65818 8.22386 4.43433 8.5 4.43433C8.59871 4.43433 8.69522 4.46355 8.77735 4.5183L19.376 11.584C19.6057 11.7372 19.6678 12.0477 19.5146 12.2774C19.478 12.3323 19.4309 12.3795 19.376 12.4161Z\"/></svg>",
    pause: "<svg viewBox=\"0 0 24 24\" aria-hidden=\"true\" focusable=\"false\" fill=\"currentColor\"><path d=\"M6 5H8V19H6V5ZM16 5H18V19H16V5Z\"/></svg>",
    prev: "<svg viewBox=\"0 0 24 24\" aria-hidden=\"true\" focusable=\"false\" fill=\"currentColor\"><path d=\"M8 11.3333L18.2227 4.51823C18.4524 4.36506 18.7628 4.42714 18.916 4.65691C18.9708 4.73904 19 4.83555 19 4.93426V19.0657C19 19.3419 18.7761 19.5657 18.5 19.5657C18.4013 19.5657 18.3048 19.5365 18.2227 19.4818L8 12.6667V19C8 19.5523 7.55228 20 7 20C6.44772 20 6 19.5523 6 19V5C6 4.44772 6.44772 4 7 4C7.55228 4 8 4.44772 8 5V11.3333Z\"/></svg>",
    next: "<svg viewBox=\"0 0 24 24\" aria-hidden=\"true\" focusable=\"false\" fill=\"currentColor\"><path d=\"M16 12.6667L5.77735 19.4818C5.54759 19.6349 5.23715 19.5729 5.08397 19.3431C5.02922 19.261 5 19.1645 5 19.0657V4.93426C5 4.65812 5.22386 4.43426 5.5 4.43426C5.59871 4.43426 5.69522 4.46348 5.77735 4.51823L16 11.3333V5C16 4.44772 16.4477 4 17 4C17.5523 4 18 4.44772 18 5V19C18 19.5523 17.5523 20 17 20C16.4477 20 16 19.5523 16 19V12.6667Z\"/></svg>",
    rew: "<svg viewBox=\"0 0 24 24\" aria-hidden=\"true\" focusable=\"false\" fill=\"currentColor\"><path d=\"M12 13.3334L2.77735 19.4818C2.54759 19.635 2.23715 19.5729 2.08397 19.3432C2.02922 19.261 2 19.1645 2 19.0658V4.93433C2 4.65818 2.22386 4.43433 2.5 4.43433C2.59871 4.43433 2.69522 4.46355 2.77735 4.5183L12 10.6667V4.93433C12 4.65818 12.2239 4.43433 12.5 4.43433C12.5987 4.43433 12.6952 4.46355 12.7774 4.5183L23.376 11.584C23.6057 11.7372 23.6678 12.0477 23.5146 12.2774C23.478 12.3323 23.4309 12.3795 23.376 12.4161L12.7774 19.4818C12.5476 19.635 12.2372 19.5729 12.084 19.3432C12.0292 19.261 12 19.1645 12 19.0658V13.3334Z\"/></svg>",
    fwd: "<svg viewBox=\"0 0 24 24\" aria-hidden=\"true\" focusable=\"false\" fill=\"currentColor\"><path d=\"M20 13C20 15.2091 19.1046 17.2091 17.6569 18.6569L19.0711 20.0711C20.8807 18.2614 22 15.7614 22 13 22 7.47715 17.5228 3 12 3 6.47715 3 2 7.47715 2 13 2 15.7614 3.11929 18.2614 4.92893 20.0711L6.34315 18.6569C4.89543 17.2091 4 15.2091 4 13 4 8.58172 7.58172 5 12 5 16.4183 5 20 8.58172 20 13ZM15.293 8.29297 10.5 12.5 12.5 14.5 16.7072 9.70718 15.293 8.29297Z\"/></svg>",
    spk: "<svg viewBox=\"0 0 24 24\" aria-hidden=\"true\" focusable=\"false\" fill=\"currentColor\"><path d=\"M6.60282 10.0001L10 7.22056V16.7796L6.60282 14.0001H3V10.0001H6.60282ZM2 16.0001H5.88889L11.1834 20.3319C11.2727 20.405 11.3846 20.4449 11.5 20.4449C11.7761 20.4449 12 20.2211 12 19.9449V4.05519C12 3.93977 11.9601 3.8279 11.887 3.73857C11.7121 3.52485 11.3971 3.49335 11.1834 3.66821L5.88889 8.00007H2C1.44772 8.00007 1 8.44778 1 9.00007V15.0001C1 15.5524 1.44772 16.0001 2 16.0001ZM23 12C23 15.292 21.5539 18.2463 19.2622 20.2622L17.8445 18.8444C19.7758 17.1937 21 14.7398 21 12C21 9.26016 19.7758 6.80629 17.8445 5.15557L19.2622 3.73779C21.5539 5.75368 23 8.70795 23 12ZM18 12C18 10.0883 17.106 8.38548 15.7133 7.28673L14.2842 8.71584C15.3213 9.43855 16 10.64 16 12C16 13.36 15.3213 14.5614 14.2842 15.2841L15.7133 16.7132C17.106 15.6145 18 13.9116 18 12Z\"/></svg>",
    mute: "<svg viewBox=\"0 0 24 24\" aria-hidden=\"true\" focusable=\"false\" fill=\"currentColor\"><path d=\"M10 7.22056L6.60282 10.0001H3V14.0001H6.60282L10 16.7796V7.22056ZM5.88889 16.0001H2C1.44772 16.0001 1 15.5524 1 15.0001V9.00007C1 8.44778 1.44772 8.00007 2 8.00007H5.88889L11.1834 3.66821C11.3971 3.49335 11.7121 3.52485 11.887 3.73857C11.9601 3.8279 12 3.93977 12 4.05519V19.9449C12 20.2211 11.7761 20.4449 11.5 20.4449C11.3846 20.4449 11.2727 20.405 11.1834 20.3319L5.88889 16.0001ZM20.4142 12.0001L23.9497 15.5356L22.5355 16.9498L19 13.4143L15.4645 16.9498L14.0503 15.5356L17.5858 12.0001L14.0503 8.46454L15.4645 7.05032L19 10.5859L22.5355 7.05032L23.9497 8.46454L20.4142 12.0001Z\"/></svg>",
    down: "<svg viewBox=\"0 0 24 24\" aria-hidden=\"true\" focusable=\"false\" fill=\"currentColor\"><path d=\"M3 19H21V21H3V19ZM13 13.1716L19.0711 7.1005L20.4853 8.51472L12 17L3.51472 8.51472L4.92893 7.1005L11 13.1716V2H13V13.1716Z\"/></svg>",
    share: "<svg viewBox=\"0 0 24 24\" aria-hidden=\"true\" focusable=\"false\" fill=\"currentColor\"><path d=\"M13 14H11C7.54202 14 4.53953 15.9502 3.03239 18.8107C3.01093 18.5433 3 18.2729 3 18C3 12.4772 7.47715 8 13 8V2.5L23.5 11L13 19.5V14ZM11 12H15V15.3078L20.3214 11L15 6.69224V10H13C10.5795 10 8.41011 11.0749 6.94312 12.7735C8.20873 12.2714 9.58041 12 11 12Z\"/></svg>"
  };

  var css = document.createElement('style');
  css.textContent =
    '.vp{position:fixed;left:0;right:0;bottom:var(--foot-h,58px);z-index:45;background:#0B0B0B;border-top:1px solid #2B2B2B;' +
    'padding:6px 12px calc(6px + env(safe-area-inset-bottom,0px));-webkit-tap-highlight-color:transparent}' +
    '.vp .vpi{max-width:min(96vw,1560px);margin:0 auto}' +
    '.vp .vpr{display:flex;align-items:flex-start;gap:8px;margin-bottom:5px;min-height:30px}' +
    '.vp .vpw{font-family:var(--disp,system-ui);font-size:13px;line-height:1.2;font-weight:600;color:#EDEDED;flex:1 1 auto;min-width:0;overflow-wrap:anywhere}' +
    '.vp .vpa{font-family:var(--ar,system-ui);font-size:12.5px;line-height:1.6;color:#9A9A9A;direction:rtl;flex:0 1 auto;max-width:46%;white-space:normal;overflow:hidden;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;text-align:right;padding:1px 0 2px}' +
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
    '.vp svg{width:15px;height:15px;display:block}' +
    '.vp .vpplay svg{width:19px;height:19px}' +
    '.spk svg{width:14px;height:14px;display:block}' +
    '@media (max-width:640px){.spk svg{width:16px;height:16px}}' +
    '.vw .vtop .spk{margin-inline-start:14px}' +
    '.vw{padding-inline-start:9px}' +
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
        '<button type="button" data-vp="prev" aria-label="Previous word">' + SVG.prev + '</button>' +
        '<button class="vpplay" type="button" data-vp="play" aria-label="Play">' +
          '<span class="vptri">' + SVG.play + '</span><span class="vpause">' + SVG.pause + '</span>' +
        '</button>' +
        '<button type="button" data-vp="next" aria-label="Next word">' + SVG.next + '</button>' +
        '<button class="vpspd" type="button" data-vp="speed" aria-label="Speed">1&times;</button>' +
        '<a class="vpdl" href="' + SRC + '" download aria-label="Download this lesson as one MP3" title="Download MP3">' + SVG.down + '</a>' +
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
  Array.prototype.forEach.call(document.querySelectorAll('.spk'), function (b) { b.innerHTML = SVG.spk; });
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
