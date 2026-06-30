
(function () {
  const revealSelector = [
    '.kicker',
    'h1',
    '.lead',
    '.quote',
    '.panel',
    '.image-frame',
    'table tr',
    '.bar',
    '.module-list > div'
  ].join(',');

  function prepareMotion() {
    const seen = new Set();
    const items = Array.from(document.querySelectorAll(revealSelector)).filter((el) => {
      if (el.closest('.mast') || el.closest('.folio')) return false;
      if (seen.has(el)) return false;
      seen.add(el);
      return true;
    });

    items.forEach((el, index) => {
      el.classList.add('motion-item');
      el.style.setProperty('--motion-i', index);
    });

    document.querySelectorAll('.fill').forEach((el, index) => {
      el.style.setProperty('--bar-i', index);
    });

    document.querySelectorAll('.image-frame').forEach((el) => {
      el.addEventListener('pointermove', (event) => {
        const rect = el.getBoundingClientRect();
        const px = (event.clientX - rect.left) / rect.width - 0.5;
        const py = (event.clientY - rect.top) / rect.height - 0.5;
        el.style.setProperty('--tilt-y', `${px * 1.8}deg`);
        el.style.setProperty('--tilt-x', `${py * -1.8}deg`);
      });
      el.addEventListener('pointerleave', () => {
        el.style.setProperty('--tilt-x', '0deg');
        el.style.setProperty('--tilt-y', '0deg');
      });
    });

    installLightbox();

    replayMotion();
  }

  function ensureLightbox() {
    let modal = document.querySelector('.media-modal');
    if (modal) return modal;
    modal = document.createElement('div');
    modal.className = 'media-modal';
    modal.hidden = true;
    modal.innerHTML = `
      <button class="media-modal__close" type="button" aria-label="Close expanded image">&times;</button>
      <div class="media-modal__viewport"><img alt=""></div>
    `;
    document.body.appendChild(modal);
    modal.addEventListener('click', (event) => {
      if (event.target === modal || event.target.classList.contains('media-modal__viewport')) closeLightbox();
    });
    modal.querySelector('.media-modal__close').addEventListener('click', closeLightbox);
    return modal;
  }

  function openLightbox(img) {
    const modal = ensureLightbox();
    const viewport = modal.querySelector('.media-modal__viewport');
    const modalImg = modal.querySelector('img');
    modalImg.removeAttribute('style');
    modalImg.src = img.currentSrc || img.src;
    modalImg.alt = img.alt || 'Expanded visual';
    if (img.dataset.modalWidth) {
      modalImg.style.width = img.dataset.modalWidth;
      modalImg.style.maxWidth = 'none';
    }
    modal.hidden = false;
    viewport.scrollTop = 0;
    viewport.scrollLeft = 0;
  }

  function closeLightbox() {
    const modal = document.querySelector('.media-modal');
    if (modal) modal.hidden = true;
  }

  function installLightbox() {
    if (document.body.dataset.lightboxReady) return;
    document.body.dataset.lightboxReady = 'true';
    document.addEventListener('click', (event) => {
      const img = event.target.closest('.image-frame img');
      if (!img) return;
      event.preventDefault();
      event.stopPropagation();
      openLightbox(img);
    });
    document.addEventListener('keydown', (event) => {
      if (event.key === 'Escape') {
        const modal = document.querySelector('.media-modal');
        if (modal && !modal.hidden) {
          event.preventDefault();
          event.stopPropagation();
          closeLightbox();
        }
      }
    });
  }

  function replayMotion() {
    window.clearTimeout(window.__motionCompleteTimer);
    document.querySelectorAll('.motion-complete').forEach((el) => el.classList.remove('motion-complete'));
    document.body.classList.remove('motion-ready');
    void document.body.offsetWidth;
    requestAnimationFrame(() => {
      document.body.classList.add('motion-ready');
      window.__motionCompleteTimer = window.setTimeout(() => {
        document.querySelectorAll('.motion-item').forEach((el) => el.classList.add('motion-complete'));
      }, 1450);
    });
  }

  window.__replayMotion = replayMotion;

  document.addEventListener('keydown', (event) => {
    if (event.key && event.key.toLowerCase() === 'r') replayMotion();
  });

  const ready = document.fonts && document.fonts.ready ? document.fonts.ready : Promise.resolve();
  ready.then(() => requestAnimationFrame(prepareMotion));
})();
