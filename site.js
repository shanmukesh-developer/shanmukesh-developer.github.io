// ZenWe website motion layer (18 Dec 2026). Plain JavaScript, no libraries.
// Everything here is an extra: the page reads fully without it, and people who ask for less motion get none.
(() => {
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const finePointer = matchMedia('(hover: hover) and (pointer: fine)').matches;
  const root = document.documentElement;

  // 1. Headlines come up word by word, each word rising out of its own mask.
  function splitWords(el) {
    let i = 0;
    const walk = node => {
      [...node.childNodes].forEach(n => {
        if (n.nodeType === 3) {
          const parts = n.textContent.split(/(\s+)/);
          const frag = document.createDocumentFragment();
          parts.forEach(p => {
            if (!p) return;
            if (/^\s+$/.test(p)) { frag.append(' '); return; }
            const w = document.createElement('span'); w.className = 'w';
            const inner = document.createElement('span'); inner.textContent = p; inner.style.setProperty('--i', i++);
            w.append(inner); frag.append(w);
          });
          n.replaceWith(frag);
        } else if (n.nodeType === 1) walk(n);
      });
    };
    walk(el);
    el.classList.add('split');
  }
  if (!still) document.querySelectorAll('h1:not(.jh), main h2:not(.jh)').forEach(splitWords);

  // 1b. Opening: the intro curtain plays once per visit, then the hero comes alive.
  const intro = document.querySelector('.intro.show');
  if (intro) {
    try { sessionStorage.setItem('zwIntro', '1'); } catch (e) {}
    setTimeout(() => intro.remove(), 2600);
  }
  const table = document.querySelector('.hero .table, .hero .stage');
  const chips = table ? [...table.querySelectorAll('.orbit li')] : [];
  if (table && chips.length && !still) {
    const t0 = performance.now();
    const spin = now => {
      const w = table.clientWidth, h = table.clientHeight, t = (now - t0) / 1000;
      chips.forEach((li, k) => {
        const a = t * 0.22 + k * (Math.PI * 2 / chips.length);
        const o = table.querySelector('.orbit').dataset, rx = innerWidth < 700 ? (+o.rxs || 0.36) : (+o.rx || 0.5), x = w / 2 + Math.cos(a) * w * rx, y = h * (+o.cy || 0.56) + Math.sin(a) * h * (+o.ry || 0.34);
        const front = Math.sin(a), s = 0.82 + (front + 1) * 0.12;
        li.style.transform = `translate(${x}px, ${y}px) translate(-50%, -50%) scale(${s.toFixed(3)})`;
        li.style.zIndex = front > 0 ? 3 : 1;
        li.style.opacity = (0.7 + (front + 1) * 0.15).toFixed(2);
      });
      requestAnimationFrame(spin);
    };
    requestAnimationFrame(spin);
  }
  if (table && finePointer && !still) {
    const hero = document.querySelector('.hero');
    hero.addEventListener('pointermove', e => {
      const r = hero.getBoundingClientRect();
      table.style.setProperty('--mx', ((e.clientX - r.left) / r.width - .5).toFixed(3));
      table.style.setProperty('--my', ((e.clientY - r.top) / r.height - .5).toFixed(3));
    });
    hero.addEventListener('pointerleave', () => { table.style.setProperty('--mx', 0); table.style.setProperty('--my', 0); });
  }

  // 1e. Founder page: projects slide sideways while the page scrolls down.
  const hs = document.querySelector('.hscroll');
  if (hs && !still && innerWidth > 1000) {
    const track = hs.querySelector('.htrack'), bar = hs.querySelector('.hbar i'), count = hs.querySelector('.hcount b'), tiles = [...track.children];
    hs.classList.add('on');
    const size = () => { hs.style.height = (track.scrollWidth - track.parentElement.clientWidth + innerHeight + 160) + 'px'; move(); };
    const move = () => {
      const r = hs.getBoundingClientRect(), p = Math.min(1, Math.max(0, -r.top / (hs.offsetHeight - innerHeight)));
      track.style.transform = `translateX(${(-p * (track.scrollWidth - track.parentElement.clientWidth + parseFloat(getComputedStyle(track.parentElement).paddingRight) * 2)).toFixed(1)}px)`;
      bar.style.transform = `scaleX(${p.toFixed(3)})`;
      const k = Math.min(tiles.length, 1 + Math.floor(p * tiles.length * .999));
      count.textContent = String(k).padStart(2, '0');
      tiles.forEach(t => { const b = t.getBoundingClientRect(); const c = (b.left + b.width / 2) / innerWidth - .5; t.style.setProperty('--c', c.toFixed(3)); });
    };
    addEventListener('scroll', () => requestAnimationFrame(move), { passive: true });
    addEventListener('resize', size);
    addEventListener('load', size);
    size();
  }

  // 1f. Portfolio page: name letters rise, live IST clock, case reveals, hover previews.
  const pfName = document.querySelector('.pf-name');
  if (pfName) {
    let i = 0;
    pfName.querySelectorAll('.l1, .l2').forEach(line => {
      line.innerHTML = [...line.textContent].map(ch => `<span class="c" style="--i:${i++}">${ch}</span>`).join('');
    });
    setTimeout(() => pfName.classList.add('in'), still ? 0 : 120);
    const clock = document.querySelector('.pf-clock');
    const tick = () => { clock.textContent = new Date().toLocaleTimeString('en-IN', { timeZone: 'Asia/Kolkata', hour: '2-digit', minute: '2-digit', second: '2-digit', hour12: true }) + ' IST'; };
    tick(); setInterval(tick, 1000);
    const io2 = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io2.unobserve(e.target); } }), { threshold: .2 });
    document.querySelectorAll('.pf-case, .pf-statement, .pf-stats, .pf-hello').forEach(el => { if (!el.classList.contains('pf-case')) el.classList.add('rise'); io2.observe(el); });
    const shots = [...document.querySelectorAll('.pf-shot')];
    if (shots.length && !still) {
      const grow = () => shots.forEach(sh => { const r = sh.getBoundingClientRect(); const v = Math.min(1, Math.max(0, (innerHeight - r.top) / (innerHeight * .85))); sh.style.setProperty('--p', v.toFixed(3)); });
      addEventListener('scroll', () => requestAnimationFrame(grow), { passive: true }); grow();
    }
    const prev = document.querySelector('.pf-preview');
    if (prev && finePointer && !still) {
      let x = 0, y = 0, cx = 0, cy = 0, on = false;
      document.querySelectorAll('.pf-rows li > *').forEach(row => {
        row.addEventListener('pointerenter', () => { prev.src = row.dataset.img; prev.classList.add('on'); on = true; });
        row.addEventListener('pointerleave', () => { prev.classList.remove('on'); on = false; });
      });
      addEventListener('pointermove', e => { x = e.clientX; y = e.clientY; });
      const follow = () => { cx += (x - cx) * .14; cy += (y - cy) * .14; prev.style.transform = `translate(${cx + 30}px, ${cy - 160}px) rotate(${((x - cx) * .05).toFixed(2)}deg)`; requestAnimationFrame(follow); };
      follow();
    }
  }

  // 1g. Editorial founder page: lines rise, list hover card follows the pointer.
  const p2 = document.querySelector('.pf2');
  if (p2) {
    const big = p2.querySelector('.p2-big');
    if (big) setTimeout(() => big.classList.add('in'), still ? 0 : 150);
    const io3 = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io3.unobserve(e.target); } }), { threshold: .15 });
    p2.querySelectorAll('.p2-r').forEach(el => io3.observe(el));
    const card = p2.querySelector('.p2-card');
    if (card && finePointer && !still) {
      const ci = card.querySelector('img'), cb = card.querySelector('b'), cs = card.querySelector('span');
      let x = 0, y = 0, cx = 0, cy = 0;
      p2.querySelectorAll('.p2-list li > *').forEach(row => {
        row.addEventListener('pointerenter', () => { ci.src = row.dataset.img; cb.textContent = row.dataset.t; cs.textContent = row.dataset.d; card.classList.add('on'); });
        row.addEventListener('pointerleave', () => card.classList.remove('on'));
      });
      addEventListener('pointermove', e => { x = e.clientX; y = e.clientY; });
      const follow = () => { cx += (x - cx) * .16; cy += (y - cy) * .16; card.style.transform = `translate(${(cx - 150).toFixed(1)}px, ${(cy - 70).toFixed(1)}px)`; requestAnimationFrame(follow); };
      follow();
    }
  }

  // 1h. Gallery room: scrolling walks sideways past the framed work.
  const room = document.querySelector('.p2-room');
  if (room && !still) {
    const track = room.querySelector('.room-track'), sign = room.querySelector('.room-sign'), arts = [...track.children];
    const k = room.querySelector('.rn-k'), n = room.querySelector('.rn-n'), t = room.querySelector('.rn-t'), bar = room.querySelector('.rn-bar i');
    n.textContent = String(arts.length).padStart(2, '0');
    let dist = 0;
    const size = () => { dist = track.scrollWidth - innerWidth; walk(); };
    const prog = () => Math.min(1, Math.max(0, -room.getBoundingClientRect().top / (room.offsetHeight - innerHeight)));
    const walk = () => {
      const p = prog(), x = -p * dist;
      track.style.transform = `translateX(${x.toFixed(1)}px)`;
      sign.style.transform = `translateX(${(x * 0.9).toFixed(1)}px)`;
      bar.style.transform = `scaleX(${p.toFixed(3)})`;
      room.classList.toggle('moved', p > .02);
      let best = 0, bd = 1e9;
      arts.forEach((a, i) => { const r = a.getBoundingClientRect(), d = Math.abs(r.left + r.width / 2 - innerWidth / 2); if (d < bd) { bd = d; best = i; } });
      k.textContent = String(best + 1).padStart(2, '0'); t.textContent = arts[best].dataset.t;
    };
    const go = dir => {
      const cur = parseInt(k.textContent, 10) - 1, i = Math.min(arts.length - 1, Math.max(0, cur + dir));
      const a = arts[i], centre = a.offsetLeft + a.offsetWidth / 2 - innerWidth / 2, p = Math.min(1, Math.max(0, centre / dist));
      scrollTo({ top: room.offsetTop + p * (room.offsetHeight - innerHeight), behavior: 'smooth' });
    };
    room.querySelector('.prev').addEventListener('click', () => go(-1));
    room.querySelector('.next').addEventListener('click', () => go(1));
    addEventListener('scroll', () => requestAnimationFrame(walk), { passive: true });
    addEventListener('resize', size); addEventListener('load', size); size();
  }

  // 1c. Order cards stack: as the next card slides over, the one below sinks back and dims.
  const cards = [...document.querySelectorAll('.stack .card')];
  if (cards.length && !still) {
    const stackUp = () => {
      cards.forEach((c, i) => {
        const next = cards[i + 1];
        let k = 0;
        if (next) {
          const top = c.getBoundingClientRect().top, nTop = next.getBoundingClientRect().top, h = c.offsetHeight;
          k = Math.min(1, Math.max(0, 1 - (nTop - top) / h));
        }
        c.style.setProperty('--k', k.toFixed(3));
      });
    };
    addEventListener('scroll', () => requestAnimationFrame(stackUp), { passive: true });
    addEventListener('resize', stackUp);
    stackUp();
  }

  // 1d. App tour: scrolling turns the phone and slides the next app screen up inside it.
  const tour = document.querySelector('.tour');
  if (tour && !still) {
    const shots = [...tour.querySelectorAll('.tscreen img')], lis = [...tour.querySelectorAll('.tsteps li')],
      words = [...tour.querySelectorAll('.tword span')], device = tour.querySelector('.tdevice');
    const clamp = v => Math.min(1, Math.max(0, v));
    let mx = 0, my = 0;
    const play = () => {
      const r = tour.getBoundingClientRect(), p = clamp(-r.top / (tour.offsetHeight - innerHeight)), t = p * 3.4;
      const s = shots.map((_, k) => k === 0 ? 1 : clamp((t - (k - 1) - .2) / .8));
      let step = 0; s.forEach((v, k) => { if (v >= .5) step = k; });
      shots.forEach((img, k) => { img.style.setProperty('--s', s[k].toFixed(3)); img.style.setProperty('--d', (s[k + 1] || 0).toFixed(3)); });
      lis.forEach((li, k) => { li.classList.toggle('on', k === step); li.style.setProperty('--f', (k < step || (k === 3 && step === 3) ? 1 : k === step ? clamp(t - k) : 0).toFixed(3)); });
      words.forEach((w, k) => w.classList.toggle('on', k === step));
      tour.dataset.step = step;
      device.style.setProperty('--ry', (Math.sin(p * Math.PI * 2) * -14 + mx * 12).toFixed(2));
      device.style.setProperty('--rx', (4 - my * 8).toFixed(2));
    };
    addEventListener('scroll', () => requestAnimationFrame(play), { passive: true });
    addEventListener('resize', play);
    if (finePointer) tour.addEventListener('pointermove', e => { mx = e.clientX / innerWidth - .5; my = e.clientY / innerHeight - .5; requestAnimationFrame(play); });
    play();
  }

  // 2. Things fade and rise into place as they scroll in.
  const io = new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
  }), { threshold: .15, rootMargin: '0px 0px -6% 0px' });
  document.querySelectorAll('.rise, main h2.split, figure, .phone').forEach(el => io.observe(el));
  setTimeout(() => document.querySelectorAll('h1.split').forEach(h => h.classList.add('in')), root.classList.contains('intro-on') ? 1500 : 60);

  // 2b. Founders: cards come in one by one, a gold ring draws round each photo, a dot orbits it,
  // the card tilts toward the pointer and the photo drifts against the scroll for depth.
  const fcards = [...document.querySelectorAll('.tcard, .co-card')];
  const routes = [...document.querySelectorAll('.team-grid, .co-grid')];
  if (still) { fcards.concat(routes).forEach(el => el.classList.add('in')); }
  else if (fcards.length) {
    const fio = new IntersectionObserver(es => es.forEach(e => {
      if (e.isIntersecting) { e.target.classList.add('in'); fio.unobserve(e.target); }
    }), { threshold: .25 });
    fcards.concat(routes).forEach(el => fio.observe(el));
    if (finePointer) fcards.forEach(c => {
      c.addEventListener('pointermove', e => {
        const r = c.getBoundingClientRect();
        c.style.setProperty('--tx', ((e.clientX - r.left) / r.width - .5).toFixed(3));
        c.style.setProperty('--ty', ((e.clientY - r.top) / r.height - .5).toFixed(3));
      });
      c.addEventListener('pointerleave', () => { c.style.setProperty('--tx', 0); c.style.setProperty('--ty', 0); });
    });
    let ticking = false;
    const drift = () => {
      ticking = false;
      fcards.forEach(c => {
        const r = c.getBoundingClientRect();
        if (r.bottom < 0 || r.top > innerHeight) return;
        const p = (r.top + r.height / 2) / innerHeight - .5;
        c.style.setProperty('--py', Math.max(-.6, Math.min(.6, p)).toFixed(3));
      });
    };
    addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(drift); } }, { passive: true });
    drift();
  }

  // 3. Menu for phones: full screen, big words.
  const burger = document.querySelector('.burger'), menu = document.getElementById('menu');
  if (burger && menu) {
    const set = open => {
      burger.setAttribute('aria-expanded', open); menu.hidden = false;
      document.body.classList.toggle('menu-open', open);
      if (!open) setTimeout(() => { if (!document.body.classList.contains('menu-open')) menu.hidden = true; }, 500);
    };
    burger.addEventListener('click', () => set(burger.getAttribute('aria-expanded') !== 'true'));
    menu.addEventListener('click', e => { if (e.target.closest('a')) set(false); });
    addEventListener('keydown', e => { if (e.key === 'Escape') set(false); });
  }

  // 4. Scroll: progress bar, hero depth, the phones fanning out, the bar darkening.
  const bar = document.querySelector('.bar'), progress = document.querySelector('.progress');
  const hero = document.querySelector('.hero'), fan = document.querySelector('.screens');
  let ticking = false;
  function onScroll() {
    ticking = false;
    const y = scrollY, h = innerHeight;
    const max = root.scrollHeight - h;
    if (progress) progress.style.transform = `scaleX(${max > 0 ? y / max : 0})`;
    if (bar) bar.classList.toggle('scrolled', y > 30);
    if (still) return;
    if (hero) {
      const p = Math.min(1, y / hero.offsetHeight);
      hero.style.setProperty('--p', p.toFixed(3));
    }
    if (fan) {
      const r = fan.getBoundingClientRect();
      const p = Math.max(0, Math.min(1, (h - r.top) / (h * .9)));
      fan.style.setProperty('--fan', p.toFixed(3));
    }
  }
  addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, { passive: true });
  addEventListener('resize', onScroll);
  onScroll();

  // 5. The delivery ride: scrolling through "How it works" draws the road and drives the scooter
  //    from the kitchen to the hostel gate. Each step lights up as the scooter passes it.
  const how = document.querySelector('.how'), map = how && how.querySelector('.map');
  if (map && !still) {
    how.classList.add('ride');
    const svg = map.querySelector('.route'), paths = svg.querySelectorAll('path'), done = svg.querySelector('.done');
    const scooter = map.querySelector('.scooter'), stops = [...map.querySelectorAll('.steps li')];
    const startPin = map.querySelector('.place.start'), endPin = map.querySelector('.place.end');
    const call = map.querySelector('.call');
    stops.forEach(li => li.classList.remove('rise'));
    // a numbered pin on the road at every stop
    const pins = stops.map((li, k) => { const s = document.createElement('span'); s.className = 'pin-stop'; s.textContent = k + 1; s.setAttribute('aria-hidden', 'true'); map.append(s); return s; });
    const SHAPES = {
      wide: ['0 0 1200 460', 'M70 380 C 260 380, 300 130, 470 150 S 690 390, 860 330 S 1030 100, 1130 90'],
      tall: ['0 0 150 760', 'M75 30 C 132 110, 18 200, 75 290 S 132 470, 75 560 S 18 690, 75 730'],
    };
    let mode = '', len = 0, last = -1;
    const pt = f => {
      const q = done.getPointAtLength(Math.max(0, Math.min(1, f)) * len);
      const s = new DOMPoint(q.x, q.y).matrixTransform(svg.getScreenCTM()), r = map.getBoundingClientRect();
      return { x: s.x - r.left, y: s.y - r.top };
    };
    const put = (el, f) => { const q = pt(f); el.style.left = q.x + 'px'; el.style.top = q.y + 'px'; return q; };
    function layout() {
      const m = map.clientWidth < 700 ? 'tall' : 'wide';
      if (m !== mode) {
        mode = m; how.dataset.mode = m;
        svg.setAttribute('viewBox', SHAPES[m][0]);
        svg.setAttribute('preserveAspectRatio', m === 'tall' ? 'xMinYMid meet' : 'xMidYMid meet');
        paths.forEach(path => path.setAttribute('d', SHAPES[m][1]));
        len = done.getTotalLength(); done.style.strokeDasharray = len;
      }
      how.classList.toggle('short', m === 'wide' && innerHeight < 860);
      put(startPin, 0); put(endPin, 1); put(call, 1);
      const w = map.clientWidth, h = map.clientHeight;
      // in tall mode the road keeps a lane of its own on the left; the cards line up beside it
      const lane = svg.getBoundingClientRect().left - map.getBoundingClientRect().left + svg.viewBox.baseVal.width * svg.getScreenCTM().a;
      stops.forEach((li, k) => {
        const q = put(li, +li.dataset.at);
        put(pins[k], +li.dataset.at);
        if (m === 'tall') {
          li.dataset.side = 'lane';
          li.style.left = (lane + 18) + 'px';
          li.style.width = Math.max(160, w - lane - 18) + 'px';
          li.style.setProperty('--reach', (lane + 18 - q.x) + 'px');
        } else {
          li.style.width = '';
          li.dataset.side = k === 0 ? 'up' : 'down';
        }
      });
      last = -1; ride();
    }
    function ride() {
      const r = how.getBoundingClientRect();
      const p = Math.max(0, Math.min(1, -r.top / (r.height - innerHeight)));
      if (Math.abs(p - last) < .0005) return;
      last = p;
      done.style.strokeDashoffset = len * (1 - p);
      const a = pt(p), b = p > .99 ? a : pt(p + .004), a0 = p > .99 ? pt(p - .004) : a;
      const dx = b.x - a0.x, dy = b.y - a0.y, back = dx < -.01;
      let ang = Math.atan2(dy, dx) * 180 / Math.PI;
      if (back) ang += 180;
      ang = mode === 'tall' ? 0 : Math.max(-28, Math.min(28, ((ang + 540) % 360) - 180));
      scooter.style.transform = `translate(${a.x}px, ${a.y}px) rotate(${ang}deg) scaleX(${back ? -1 : 1}) translate(-50%, -94%)`;
      stops.forEach((li, k) => { const on = p >= +li.dataset.at - .03; li.classList.toggle('lit', on); pins[k].classList.toggle('lit', on); });
      let now = 0; stops.forEach((li, k) => { if (li.classList.contains('lit')) now = k; }); stops.forEach((li, k) => li.classList.toggle('now', k === now));
      how.classList.toggle('moving', p > .02);
      how.classList.toggle('arrived', p > .97);
    }
    addEventListener('scroll', () => requestAnimationFrame(ride), { passive: true });
    new ResizeObserver(layout).observe(map);
    layout();
  }

  if (still || !finePointer) return;

  // 6. Desktop only: a soft yellow cursor that grows over things you can open, and buttons that lean towards it.
  const cur = document.querySelector('.cursor'), label = cur && cur.querySelector('span');
  if (cur) {
    root.classList.add('has-cursor');
    let x = innerWidth / 2, y = innerHeight / 2, cx = x, cy = y, shown = false;
    addEventListener('pointermove', e => {
      x = e.clientX; y = e.clientY;
      if (!shown) { shown = true; cx = x; cy = y; cur.classList.add('on'); }
      const t = e.target.closest('figure, .tile, .phone, a, button');
      cur.classList.toggle('big', !!(t && t.matches('figure, .tile, .phone')));
      cur.classList.toggle('link', !!(t && t.matches('a, button') && !t.matches('.tile')));
      if (label) label.textContent = t ? (t.matches('.phone') ? 'Get app' : t.matches('figure') ? 'Order' : t.matches('.tile') ? (t.tagName === 'A' ? 'Open' : 'Soon') : '') : '';
    }, { passive: true });
    document.addEventListener('pointerleave', () => { cur.classList.remove('on'); shown = false; });
    addEventListener('scroll', () => cur.classList.remove('big', 'link'), { passive: true });
    (function loop() {
      cx += (x - cx) * .2; cy += (y - cy) * .2;
      cur.style.transform = `translate3d(${cx}px, ${cy}px, 0)`;
      requestAnimationFrame(loop);
    })();
  }
  document.querySelectorAll('.btn, .pill, .ghost').forEach(b => {
    b.addEventListener('pointermove', e => {
      const r = b.getBoundingClientRect();
      b.style.translate = `${(e.clientX - r.left - r.width / 2) * .22}px ${(e.clientY - r.top - r.height / 2) * .3}px`;
    });
    b.addEventListener('pointerleave', () => { b.style.translate = ''; });
  });
  // Photo cards tilt a little towards the pointer.
  document.querySelectorAll('figure, .tile').forEach(c => {
    c.addEventListener('pointermove', e => {
      const r = c.getBoundingClientRect();
      c.style.setProperty('--rx', ((e.clientY - r.top) / r.height - .5) * -5 + 'deg');
      c.style.setProperty('--ry', ((e.clientX - r.left) / r.width - .5) * 5 + 'deg');
    });
    c.addEventListener('pointerleave', () => { c.style.removeProperty('--rx'); c.style.removeProperty('--ry'); });
  });
})();
