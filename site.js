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
  if (!still) document.querySelectorAll('h1, main h2').forEach(splitWords);

  // 2. Things fade and rise into place as they scroll in.
  const io = new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
  }), { threshold: .15, rootMargin: '0px 0px -6% 0px' });
  document.querySelectorAll('.rise, main h2.split, figure, .phone').forEach(el => io.observe(el));
  setTimeout(() => document.querySelectorAll('h1.split').forEach(h => h.classList.add('in')), 60);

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

  if (still || !finePointer) return;

  // 5. Desktop only: a soft yellow cursor that grows over things you can open, and buttons that lean towards it.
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
