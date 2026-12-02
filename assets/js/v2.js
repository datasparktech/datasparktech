// DataSpark Tech v2 interactions: scroll reveals and the hero word swap. No dependencies.
(function () {
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var els = document.querySelectorAll('.x-rv');
  if (reduce || !('IntersectionObserver' in window)) { els.forEach(function (e) { e.classList.add('in'); }); }
  else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } });
    }, { rootMargin: '0px 0px -8% 0px' });
    els.forEach(function (e, i) { e.style.transitionDelay = (e.dataset.d || 0) + 's'; io.observe(e); });
  }
  var sw = document.querySelector('[data-swap]');
  if (sw && !reduce) {
    var words = sw.dataset.swap.split('|'), i = 0;
    setInterval(function () {
      i = (i + 1) % words.length;
      sw.style.transition = 'opacity .25s, transform .25s'; sw.style.opacity = 0; sw.style.transform = 'translateY(10px)';
      setTimeout(function () { sw.textContent = words[i]; sw.style.opacity = 1; sw.style.transform = 'none'; }, 260);
    }, 2400);
  }
})();
