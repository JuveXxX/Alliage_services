(() => {
  const root = document.getElementById("hero");
  if (!root) return;
  const slides = [...root.querySelectorAll("[data-slide]")];
  const dots = [...root.querySelectorAll("[data-dot]")];
  if (slides.length < 2) return;

  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const DELAY = 6000;
  let index = 0;
  let timer = null;

  function show(i) {
    index = (i + slides.length) % slides.length;
    slides.forEach((s, n) => {
      const on = n === index;
      s.dataset.active = String(on);
      s.setAttribute("aria-hidden", String(!on));
      s.inert = !on; // pas de focus clavier sur une diapositive masquée
    });
    dots.forEach((d, n) => { d.dataset.active = String(n === index); });
  }

  const stop = () => { clearInterval(timer); timer = null; };
  const start = () => {
    if (!reduceMotion && !timer) timer = setInterval(() => show(index + 1), DELAY);
  };
  const restart = () => { stop(); if (!root.matches(":hover")) start(); };

  root.querySelector("[data-next]")?.addEventListener("click", () => { show(index + 1); restart(); });
  root.querySelector("[data-prev]")?.addEventListener("click", () => { show(index - 1); restart(); });
  dots.forEach((d, n) => d.addEventListener("click", () => { show(n); restart(); }));

  root.addEventListener("mouseenter", stop);
  root.addEventListener("mouseleave", start);
  root.addEventListener("focusin", stop);
  root.addEventListener("focusout", start);
  document.addEventListener("visibilitychange", () => (document.hidden ? stop() : start()));

  // Glisser au doigt sur mobile
  let x0 = null;
  root.addEventListener("touchstart", (e) => { x0 = e.touches[0].clientX; }, { passive: true });
  root.addEventListener("touchend", (e) => {
    if (x0 === null) return;
    const dx = e.changedTouches[0].clientX - x0;
    if (Math.abs(dx) > 50) { show(index + (dx < 0 ? 1 : -1)); restart(); }
    x0 = null;
  });

  show(0);
  start();
})();