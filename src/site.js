/* RelicShift site script: product previews, the products index and the 3D story on the home page. No tracking. */
(function () {
  'use strict';
  var d = document, root = d.documentElement;

  var rmq = window.matchMedia('(prefers-reduced-motion: reduce)');

  /* ---------- Product previews: play each interface step by step while it is on screen ---------- */
  var pvs = [].slice.call(d.querySelectorAll('.pv[data-steps]'));
  function stepTo(pv, n) {
    pv.querySelectorAll('[data-s]').forEach(function (el) { el.classList.toggle('on', n >= +el.dataset.s); });
    pv.querySelectorAll('[data-k]').forEach(function (el) { el.classList.toggle('k', n >= +el.dataset.k); });
  }
  function Player(pv) {
    var max = +pv.dataset.steps, n = max, t = 0, live = false;
    function tick() { n = n >= max + 2 ? 0 : n + 1; stepTo(pv, Math.min(n, max)); t = setTimeout(tick, n === 0 ? 700 : 1050); }
    return {
      play: function () { if (live || rmq.matches) return; live = true; n = 0; stepTo(pv, 0); clearTimeout(t); t = setTimeout(tick, 600); },
      stop: function () { live = false; clearTimeout(t); stepTo(pv, max); }
    };
  }
  if (pvs.length && 'IntersectionObserver' in window) {
    var players = new Map();
    var vio = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        var p = players.get(e.target); if (!p) return;
        var shown = e.isIntersecting;
        if (shown) p.play(); else p.stop();
      });
    }, { threshold: 0.35 });
    pvs.forEach(function (pv) { players.set(pv, Player(pv)); vio.observe(pv); });
    var onRm = function () { if (rmq.matches) players.forEach(function (p) { p.stop(); }); };
    if (rmq.addEventListener) rmq.addEventListener('change', onRm);
    // A gentle tilt toward the pointer gives the screens depth on large screens.
    if (window.matchMedia('(hover: hover) and (pointer: fine)').matches) {
      d.querySelectorAll('.frame .vis, .p-hero .vis').forEach(function (v) {
        var pv = v.querySelector('.pv'); if (!pv) return;
        v.addEventListener('pointermove', function (e) {
          if (rmq.matches) return;
          var r = v.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - 0.5, y = (e.clientY - r.top) / r.height - 0.5;
          pv.style.setProperty('--ry', (x * 5).toFixed(2) + 'deg'); pv.style.setProperty('--rx', (-y * 4).toFixed(2) + 'deg');
        });
        v.addEventListener('pointerleave', function () { pv.style.setProperty('--ry', '0deg'); pv.style.setProperty('--rx', '0deg'); });
      });
    }
  }

  /* ---------- Products page: the index follows the product in view ---------- */
  var idx = [].slice.call(d.querySelectorAll('.index a'));
  if (idx.length && 'IntersectionObserver' in window) {
    var byId = {}; idx.forEach(function (a) { byId[a.getAttribute('href').slice(1)] = a; });
    var mark = function (id) {
      idx.forEach(function (a) { a.setAttribute('aria-current', String(a === byId[id])); });
      var a = byId[id]; if (a && a.parentNode.parentNode.scrollWidth > a.parentNode.parentNode.clientWidth) a.scrollIntoView({ block: 'nearest', inline: 'center' });
    };
    var fio = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) mark(e.target.id); }); }, { rootMargin: '-45% 0px -50% 0px' });
    d.querySelectorAll('.frame[id]').forEach(function (f) { fio.observe(f); });
  }

  /* ---------- Home: the story ---------- */
  var story = d.getElementById('story');
  if (!story) return;
  var chrome = d.querySelector('.chrome');
  if (chrome) {
    var chromeTone = function () { chrome.classList.toggle('dark', story.getBoundingClientRect().bottom > 70); };
    window.addEventListener('scroll', chromeTone, { passive: true }); chromeTone();
  }
  var CH = 8, LAST = CH - 1;
  var chs = [].slice.call(story.querySelectorAll('.ch'));
  var railBtns = [].slice.call(story.querySelectorAll('.rail button'));
  var nodesBox = story.querySelector('.nodes');
  var nodeBtns = [].slice.call(story.querySelectorAll('.node'));
  var panels = [].slice.call(story.querySelectorAll('.ex-p'));
  var count = story.querySelector('.ex-count');
  var snaps = [].slice.call(story.querySelectorAll('.snap'));
  var hint = story.querySelector('.hint');
  var S = { x: 0, sel: 0, onPick: null };
  var rm = rmq;
  var stop = null, on = false, ticking = false, lastCur = -1;

  function select(i) {
    i = (i + panels.length) % panels.length;
    if (i === S.sel && panels[i] && !panels[i].hidden) return;
    S.sel = i;
    panels.forEach(function (p, j) { p.hidden = j !== i; });
    nodeBtns.forEach(function (b, j) { b.setAttribute('aria-pressed', String(j === i)); });
    if (count) count.textContent = (i + 1) + ' / ' + panels.length;
  }
  S.onPick = select;
  S.onOpen = function (j) { var c = chs[j], a = c && (c.querySelector('.text-link') || c.querySelector('.btn')); if (a) location.href = a.href; };
  nodeBtns.forEach(function (b, j) {
    b.addEventListener('click', function () { select(j); });
    b.addEventListener('pointerenter', function (e) { if (e.pointerType === 'mouse') select(j); });
    b.addEventListener('focus', function () { select(j); });
  });
  var prev = story.querySelector('.ex-prev'), next = story.querySelector('.ex-next');
  if (prev) prev.addEventListener('click', function () { select(S.sel - 1); });
  if (next) next.addEventListener('click', function () { select(S.sel + 1); });

  function chapterOf(id) { if (!id) return -1; for (var i = 0; i < chs.length; i++) if (chs[i].id === id) return i; return -1; }
  function range() { return Math.max(1, story.offsetHeight - window.innerHeight); }
  function chapterTop(i) { return story.getBoundingClientRect().top + window.pageYOffset + range() * i / LAST; }
  function go(i) {
    if (!on) { var el = chs[i]; if (el) el.scrollIntoView({ behavior: rm.matches ? 'auto' : 'smooth' }); return; }
    window.scrollTo({ top: chapterTop(i), behavior: rm.matches ? 'auto' : 'smooth' });
  }
  railBtns.forEach(function (b) { b.addEventListener('click', function () { go(+b.dataset.ch); }); });

  function placeSnaps() { var r = range(); snaps.forEach(function (s, i) { s.style.top = (r * i / LAST) + 'px'; }); }

  function update() {
    ticking = false;
    var r = story.getBoundingClientRect(), p = Math.min(1, Math.max(0, -r.top / range()));
    var x = p * LAST; S.x = x;
    chs.forEach(function (c, i) {
      var dd = Math.abs(x - i), o = dd < 0.28 ? 1 : dd > 0.46 ? 0 : 1 - (dd - 0.28) / 0.18;
      var dir = x < i ? 1 : -1;
      c.style.opacity = o.toFixed(3);
      c.style.setProperty('--dy', ((1 - o) * dir * 48).toFixed(1) + 'px');
      var vis = o > 0.01;
      c.style.visibility = vis ? 'visible' : 'hidden';
      if (vis) c.removeAttribute('inert'); else c.setAttribute('inert', '');
    });
    var cur = Math.round(x);
    if (cur !== lastCur) {
      lastCur = cur;
      railBtns.forEach(function (b, i) { b.setAttribute('aria-current', String(i === cur)); });
    }
    if (nodesBox) {
      var show = Math.abs(x - 4) < 0.4;
      nodesBox.classList.toggle('on', show);
      if (show) nodesBox.removeAttribute('inert'); else nodesBox.setAttribute('inert', '');
    }
    if (hint) hint.style.opacity = x < 0.15 ? '1' : '0';
  }
  function onScroll() { if (!ticking) { ticking = true; requestAnimationFrame(update); } }
  function onResize() { placeSnaps(); onScroll(); }

  // Links to #how / #pack jump to their chapter of the film.
  function hashJump(e) {
    var a = e.target.closest && e.target.closest('a[href*="#"]');
    if (!a || !on) return;
    var id = a.getAttribute('href').split('#')[1], idx = chapterOf(id);
    var samePage = a.pathname === location.pathname || a.getAttribute('href').charAt(0) === '#';
    if (idx < 0 || !samePage) return;
    e.preventDefault(); go(idx);
    if (history.replaceState) history.replaceState(null, '', '#' + id);
  }


  /* Frosted glass: where the visitor moves or touches, the old web shows faintly, then mists over again. */
  function Frost(cv, src) {
    var ctx = cv.getContext('2d'), img = new Image(), mask = d.createElement('canvas'), m = mask.getContext('2d');
    var W = 1, H = 1, dpr = 1, raf = 0, pts = [], until = 0;
    img.src = src;
    function size() { var r = cv.getBoundingClientRect(); dpr = Math.min(window.devicePixelRatio || 1, 1.5); W = cv.width = Math.max(1, Math.round(r.width * dpr)); H = cv.height = Math.max(1, Math.round(r.height * dpr)); mask.width = W; mask.height = H; }
    function add(x, y) { var r = cv.getBoundingClientRect(); if (y < r.top || y > r.bottom) return; pts.push([(x - r.left) * dpr, (y - r.top) * dpr]); until = performance.now() + 2600; if (!raf) raf = requestAnimationFrame(draw); }
    function onMove(e) { add(e.clientX, e.clientY); }
    function onTouch(e) { var t = e.touches && e.touches[0]; if (t) add(t.clientX, t.clientY); }
    function draw(now) {
      raf = 0;
      m.globalCompositeOperation = 'destination-out'; m.fillStyle = 'rgba(0,0,0,0.04)'; m.fillRect(0, 0, W, H);
      m.globalCompositeOperation = 'source-over';
      var R = 170 * dpr;
      pts.forEach(function (p) { var g = m.createRadialGradient(p[0], p[1], 0, p[0], p[1], R); g.addColorStop(0, 'rgba(0,0,0,.16)'); g.addColorStop(1, 'rgba(0,0,0,0)'); m.fillStyle = g; m.fillRect(p[0] - R, p[1] - R, 2 * R, 2 * R); });
      pts = [];
      ctx.globalCompositeOperation = 'source-over'; ctx.clearRect(0, 0, W, H);
      if (img.complete && img.naturalWidth) {
        ctx.drawImage(mask, 0, 0);
        ctx.globalCompositeOperation = 'source-in';
        var sc = Math.max(W / img.naturalWidth, H / img.naturalHeight), iw = img.naturalWidth * sc, ih = img.naturalHeight * sc;
        ctx.drawImage(img, (W - iw) / 2, (H - ih) / 2, iw, ih);
        ctx.globalCompositeOperation = 'source-over';
      }
      if (now < until) raf = requestAnimationFrame(draw); else { m.clearRect(0, 0, W, H); ctx.clearRect(0, 0, W, H); }
    }
    size();
    window.addEventListener('resize', size);
    window.addEventListener('pointermove', onMove, { passive: true });
    window.addEventListener('pointerdown', onMove, { passive: true });
    window.addEventListener('touchmove', onTouch, { passive: true });
    return function () {
      cancelAnimationFrame(raf); window.removeEventListener('resize', size); window.removeEventListener('pointermove', onMove);
      window.removeEventListener('pointerdown', onMove); window.removeEventListener('touchmove', onTouch); ctx.clearRect(0, 0, W, H);
    };
  }
  var frostStop = null;
  function enable() {
    if (on) return;
    on = true;
    root.classList.add('cine');
    placeSnaps(); update();
    window.addEventListener('scroll', onScroll, { passive: true });
    window.addEventListener('resize', onResize);
    d.addEventListener('click', hashJump);
    var fc = story.querySelector('canvas.frost'), rel = story.getAttribute('data-relic');
    if (fc && rel) frostStop = Frost(fc, new URL(rel, location.href).href);
    var src = story.getAttribute('data-stage');
    import(new URL(src, location.href).href).then(function (m) {
      if (!on) return;
      stop = m.start({ canvas: story.querySelector('canvas.gl'), S: S, labels: nodeBtns, relics: (story.getAttribute('data-relics') || '').split('|').filter(Boolean).map(function (u) { return new URL(u, location.href).href; }), onFail: disable });
    }).catch(disable);
    var id = location.hash.slice(1), idx = chapterOf(id);
    if (idx >= 0) setTimeout(function () { window.scrollTo({ top: chapterTop(idx), behavior: 'auto' }); }, 60);
  }
  function disable() {
    on = false;
    if (stop) { try { stop(); } catch (e) {} stop = null; }
    if (frostStop) { frostStop(); frostStop = null; }
    root.classList.remove('cine');
    window.removeEventListener('scroll', onScroll);
    window.removeEventListener('resize', onResize);
    d.removeEventListener('click', hashJump);
    chs.forEach(function (c) { c.style.opacity = ''; c.style.visibility = ''; c.style.removeProperty('--dy'); c.removeAttribute('inert'); });
    if (nodesBox) nodesBox.removeAttribute('inert');
  }
  function suitable() {
    if (rm.matches) return false;
    var c = navigator.connection;
    if (c && (c.saveData || /(^|-)2g$/.test(c.effectiveType || ''))) return false;
    if (navigator.deviceMemory && navigator.deviceMemory < 2) return false;
    try { var t = d.createElement('canvas'); if (!(t.getContext('webgl2') || t.getContext('webgl'))) return false; } catch (e) { return false; }
    return true;
  }
  if (suitable()) enable();
  var onRM = function () { if (rm.matches) disable(); else if (suitable()) enable(); };
  if (rm.addEventListener) rm.addEventListener('change', onRM); else if (rm.addListener) rm.addListener(onRM);
})();
