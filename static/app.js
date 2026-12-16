// Perspective 动效
(function () {
  // 滚动显现
  const io = new IntersectionObserver((es) => {
    es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
  }, { threshold: 0.12, rootMargin: '0px 0px -6% 0px' });
  document.querySelectorAll('.reveal').forEach(el => io.observe(el));

  // 头部：下滚隐藏、上滚出现；离开顶部加分隔线
  const hdr = document.getElementById('hdr');
  let lastY = window.scrollY;
  window.addEventListener('scroll', () => {
    const y = window.scrollY;
    hdr.classList.toggle('bordered', y > 8);
    if (y > 140 && y > lastY + 4) hdr.classList.add('hidden');
    else if (y < lastY - 4 || y < 140) hdr.classList.remove('hidden');
    lastY = y;
  }, { passive: true });

  // 菜单
  const btn = document.getElementById('menuBtn');
  const ov = document.getElementById('menuOverlay');
  function toggleMenu(force) {
    const open = force !== undefined ? force : !ov.classList.contains('open');
    ov.classList.toggle('open', open);
    ov.toggleAttribute('inert', !open);
    btn.setAttribute('aria-expanded', String(open));
    document.body.style.overflow = open ? 'hidden' : '';
    btn.parentElement.parentElement.classList.toggle('menu-open', open);
  }
  ov.setAttribute('inert', '');
  btn.setAttribute('aria-expanded', 'false');
  btn.addEventListener('click', () => toggleMenu());
  ov.querySelectorAll('a').forEach(a => a.addEventListener('click', () => toggleMenu(false)));
  window.addEventListener('keydown', e => { if (e.key === 'Escape') toggleMenu(false); });

  // 平滑锚点
  document.querySelectorAll('a[href^="/#"], a[href^="#"]').forEach(a => {
    a.addEventListener('click', e => {
      const id = a.getAttribute('href').split('#')[1];
      if (!id) return;
      const el = document.getElementById(id);
      if (el) { e.preventDefault(); el.scrollIntoView({ behavior: 'smooth' }); }
    });
  });
})();
