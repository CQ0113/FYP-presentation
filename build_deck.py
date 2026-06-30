from pathlib import Path
import re

ROOT = Path("ppt")
SLIDES = ROOT / "slides"
SHARED = ROOT / "shared"

CSS = r"""
:root {
  --paper: #f7f3ec;
  --paper-2: #fffaf2;
  --ink: #15171b;
  --muted: #6d717a;
  --line: rgba(21, 23, 27, 0.16);
  --crimson: #a80718;
  --crimson-dark: #760612;
  --navy: #112033;
  --teal: #087f7a;
  --gold: #d8a326;
  --green: #2f7a43;
  --white: #fffdf8;
}

* { box-sizing: border-box; }
html, body { margin: 0; width: 1920px; height: 1080px; overflow: hidden; }
body {
  background: var(--paper);
  color: var(--ink);
  font-family: "Bricolage Grotesque", "Aptos", "Segoe UI", sans-serif;
  position: relative;
  -webkit-font-smoothing: antialiased;
}
body::before {
  content: "";
  position: absolute;
  inset: 0;
  pointer-events: none;
  background:
    linear-gradient(90deg, rgba(168,7,24,0.035) 1px, transparent 1px),
    linear-gradient(0deg, rgba(17,32,51,0.028) 1px, transparent 1px);
  background-size: 64px 64px;
  mask-image: linear-gradient(180deg, rgba(0,0,0,0.7), transparent 74%);
}
img { max-width: 100%; display: block; }
h1, h2, h3, p { margin: 0; text-wrap: balance; }
p { text-wrap: pretty; }
.slide {
  width: 1920px;
  height: 1080px;
  padding: 74px 92px 70px;
  position: relative;
  overflow: hidden;
}
.mast {
  position: absolute;
  top: 34px;
  left: 92px;
  right: 92px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  font-size: 18px;
  color: var(--muted);
  letter-spacing: 0.08em;
  text-transform: uppercase;
  z-index: 3;
}
.mast::after {
  content: "";
  position: absolute;
  left: 0;
  right: 0;
  bottom: -16px;
  height: 1px;
  background: var(--line);
}
.brand { display: flex; align-items: center; gap: 16px; color: var(--ink); font-weight: 800; }
.brand img { width: 54px; height: auto; }
.folio {
  position: absolute;
  left: 92px;
  right: 92px;
  bottom: 32px;
  display: flex;
  justify-content: space-between;
  color: var(--muted);
  font-size: 17px;
  z-index: 3;
}
.kicker {
  display: inline-flex;
  align-items: center;
  gap: 14px;
  color: var(--crimson);
  font-size: 22px;
  font-weight: 900;
  text-transform: uppercase;
  letter-spacing: 0.12em;
  margin-bottom: 24px;
}
.kicker::before { content: ""; width: 56px; height: 5px; background: var(--crimson); }
h1, .display {
  font-family: "Cormorant Garamond", Georgia, serif;
  font-weight: 700;
  line-height: 0.92;
  letter-spacing: 0;
}
h1 { font-size: 112px; }
h2 { font-size: 62px; line-height: 1.02; font-weight: 900; }
h3 { font-size: 34px; line-height: 1.14; font-weight: 850; }
.lead { font-size: 34px; line-height: 1.42; color: #373b44; max-width: 980px; }
.small { font-size: 22px; line-height: 1.48; color: var(--muted); }
.accent { color: var(--crimson); }
.teal { color: var(--teal); }
.gold { color: var(--gold); }
.mono { font-family: "JetBrains Mono", Consolas, monospace; }
.content { position: relative; z-index: 2; height: 100%; padding-top: 82px; }
.grid { display: grid; gap: 28px; }
.cols-2 { grid-template-columns: 1fr 1fr; }
.cols-3 { grid-template-columns: repeat(3, 1fr); }
.cols-4 { grid-template-columns: repeat(4, 1fr); }
.panel {
  border: 1px solid var(--line);
  background: rgba(255,253,248,0.72);
  padding: 30px;
  border-radius: 8px;
  box-shadow: 0 18px 50px rgba(17,32,51,0.06);
}
.dark {
  background: var(--navy);
  color: var(--white);
}
.dark::before { opacity: 0.18; }
.dark .mast, .dark .folio, .dark .small { color: rgba(255,253,248,0.68); }
.dark .lead { color: rgba(255,253,248,0.86); }
.dark .mast::after { background: rgba(255,253,248,0.18); }
.dark .brand { color: var(--white); }
.dark .panel {
  background: rgba(255,253,248,0.06);
  border-color: rgba(255,253,248,0.18);
  box-shadow: none;
}
.image-frame {
  border: 1px solid var(--line);
  background: var(--white);
  border-radius: 8px;
  padding: 14px;
  box-shadow: 0 22px 60px rgba(17,32,51,0.1);
  overflow: hidden;
  position: relative;
  cursor: zoom-in;
}
.image-frame img { width: 100%; height: 100%; object-fit: contain; border-radius: 4px; background: #fff; }
.image-frame::after {
  content: "+";
  position: absolute;
  top: 18px;
  right: 18px;
  width: 34px;
  height: 34px;
  display: grid;
  place-items: center;
  border-radius: 999px;
  background: rgba(17,32,51,0.72);
  color: var(--white);
  font-size: 24px;
  line-height: 1;
  opacity: 0;
  transform: scale(0.85);
  transition: opacity 180ms, transform 180ms;
  pointer-events: none;
}
.image-frame:hover::after {
  opacity: 1;
  transform: scale(1);
}
.report-shot img { object-fit: cover; object-position: top center; }
.photo img { object-fit: cover; }
.caption { margin-top: 12px; font-size: 17px; color: var(--muted); }
.metric { padding: 28px 30px; min-height: 190px; display: flex; flex-direction: column; justify-content: space-between; }
.metric .num { font-family: "Cormorant Garamond", Georgia, serif; font-size: 104px; line-height: 0.86; font-weight: 700; color: var(--crimson); }
.metric .label { font-size: 24px; line-height: 1.25; font-weight: 800; }
.bar { display: grid; grid-template-columns: 170px 1fr 80px; align-items: center; gap: 18px; margin: 18px 0; font-size: 24px; }
.track { height: 28px; border: 1px solid var(--line); background: rgba(255,255,255,0.6); }
.fill { height: 100%; background: var(--teal); }
.pill {
  display: inline-flex;
  align-items: center;
  min-height: 44px;
  padding: 8px 18px;
  border: 1px solid var(--line);
  border-radius: 999px;
  font-size: 20px;
  font-weight: 800;
  background: rgba(255,253,248,0.75);
}
.problem {
  min-height: 168px;
  display: grid;
  grid-template-columns: 58px 1fr;
  gap: 20px;
  align-items: start;
}
.problem .idx {
  width: 58px;
  height: 58px;
  display: grid;
  place-items: center;
  background: var(--crimson);
  color: var(--white);
  font-weight: 900;
  font-size: 26px;
}
.flow-step {
  position: relative;
  min-height: 140px;
  padding: 26px;
  border-top: 7px solid var(--teal);
}
.flow-step .n { font-family: "JetBrains Mono", monospace; color: var(--teal); font-size: 20px; font-weight: 900; }
table { width: 100%; border-collapse: collapse; font-size: 25px; line-height: 1.26; }
td, th { border-bottom: 1px solid var(--line); padding: 20px 16px; vertical-align: top; }
th { text-align: left; color: var(--crimson); font-size: 22px; text-transform: uppercase; letter-spacing: 0.08em; }
.system-map {
  display: grid;
  grid-template-columns: 1.1fr 1.4fr 1.1fr;
  gap: 28px;
  align-items: center;
}
.hub {
  min-height: 410px;
  display: grid;
  place-items: center;
  text-align: center;
  background: var(--crimson);
  color: var(--white);
}
.hub h2 { font-size: 78px; }
.ring { display: grid; gap: 18px; }
.ring .panel { min-height: 96px; }
.module-list { display: grid; grid-template-columns: repeat(2, 1fr); gap: 16px; font-size: 25px; }
.module-list div { padding: 18px 20px; background: rgba(255,253,248,0.72); border: 1px solid var(--line); }
.arch {
  display: grid;
  grid-template-columns: repeat(5, 1fr);
  gap: 18px;
  align-items: stretch;
}
.arch .layer { min-height: 520px; padding: 26px; display: flex; flex-direction: column; justify-content: space-between; }
.layer .tag { color: var(--crimson); font-weight: 900; text-transform: uppercase; letter-spacing: 0.08em; }
.package-grid {
  display: grid;
  grid-template-columns: 400px 1fr;
  gap: 28px;
  align-items: start;
}
.package-original {
  height: 600px;
  padding: 10px;
}
.package-original img {
  object-fit: contain;
}
.package-lens {
  height: 600px;
  padding: 18px;
  display: grid;
  grid-template-rows: 68px 1fr;
  gap: 12px;
}
.actor-flow {
  display: grid;
  grid-template-columns: 1.05fr 1.05fr 1.05fr 1.3fr;
  gap: 12px;
}
.actor-chip {
  border: 1px solid rgba(255,253,248,0.18);
  background: rgba(255,253,248,0.08);
  padding: 9px 12px;
  min-height: 62px;
  display: flex;
  flex-direction: column;
  justify-content: center;
}
.actor-chip b {
  font-size: 21px;
  line-height: 1.05;
}
.actor-chip span {
  margin-top: 4px;
  color: rgba(255,253,248,0.68);
  font-size: 15px;
  line-height: 1.1;
}
.package-stack {
  display: grid;
  gap: 8px;
}
.pkg-layer {
  min-height: 66px;
  border: 1px solid rgba(255,253,248,0.16);
  background: rgba(255,253,248,0.075);
  display: grid;
  grid-template-columns: 150px 1fr;
  gap: 16px;
  align-items: center;
  padding: 9px 14px;
  position: relative;
  overflow: hidden;
}
.pkg-layer::before {
  content: "";
  position: absolute;
  inset: 0 auto 0 0;
  width: 6px;
  background: var(--accent, var(--crimson));
}
.pkg-layer .tag {
  color: #f0b9bf;
  font-size: 15px;
  font-weight: 900;
  text-transform: uppercase;
  letter-spacing: 0.08em;
}
.pkg-layer h3 {
  margin: 0;
  font-size: 24px;
  line-height: 1.02;
}
.pkg-layer p {
  margin-top: 4px;
  color: rgba(255,253,248,0.73);
  font-size: 16px;
  line-height: 1.22;
}
.ui-grid {
  display: grid;
  grid-template-columns: 1.3fr 0.8fr 1.3fr;
  grid-template-rows: repeat(2, 300px);
  gap: 18px;
}
.ui-grid .image-frame { padding: 8px; }
.ui-grid img { object-fit: cover; object-position: top left; }
.quote {
  font-family: "Cormorant Garamond", Georgia, serif;
  font-size: 112px;
  line-height: 0.98;
  max-width: 1280px;
}
.refs p { font-size: 25px; line-height: 1.38; margin-bottom: 15px; }

.media-modal[hidden] { display: none !important; }
.media-modal {
  position: fixed;
  inset: 0;
  z-index: 50;
  display: grid;
  place-items: center;
  padding: 48px;
  background: rgba(9, 13, 20, 0.82);
  backdrop-filter: blur(14px) saturate(120%);
}
.media-modal__viewport {
  max-width: calc(100vw - 96px);
  max-height: calc(100vh - 96px);
  overflow: auto;
  border-radius: 10px;
  box-shadow: 0 36px 120px rgba(0,0,0,0.42);
  cursor: zoom-out;
}
.media-modal__viewport img {
  display: block;
  max-width: calc(100vw - 120px);
  height: auto;
  background: #fff;
}
.media-modal__close {
  position: fixed;
  top: 28px;
  right: 34px;
  width: 52px;
  height: 52px;
  border: 1px solid rgba(255,255,255,0.22);
  border-radius: 999px;
  background: rgba(255,255,255,0.1);
  color: #fff;
  font-size: 34px;
  line-height: 1;
  cursor: pointer;
}
.media-modal__close:hover { background: rgba(255,255,255,0.18); }

/* Component motion system */
.motion-item {
  opacity: 0;
  transform: translateY(26px) scale(0.985);
  filter: blur(10px);
  will-change: opacity, transform, filter;
}
body.motion-ready .motion-item {
  animation: component-rise 720ms cubic-bezier(.16, 1, .3, 1) both;
  animation-delay: calc(70ms + min(var(--motion-i), 12) * 58ms);
}
body.motion-ready .image-frame.motion-item {
  animation-name: image-rise;
}
body.motion-ready .quote.motion-item {
  animation-name: quote-reveal;
  animation-duration: 900ms;
}
.motion-item.motion-complete {
  animation: none !important;
  opacity: 1;
  transform: none;
  filter: none;
}
body.motion-ready .fill {
  transform: scaleX(1);
  transition: transform 920ms cubic-bezier(.16, 1, .3, 1);
  transition-delay: calc(280ms + var(--bar-i, 0) * 110ms);
}
.fill {
  transform: scaleX(0);
  transform-origin: left center;
}
.panel,
.image-frame {
  transition:
    transform 260ms cubic-bezier(.2,.7,.2,1),
    box-shadow 260ms cubic-bezier(.2,.7,.2,1),
    border-color 260ms cubic-bezier(.2,.7,.2,1);
}
.panel:hover {
  transform: translateY(-7px);
  border-color: rgba(168, 7, 24, 0.28);
  box-shadow: 0 26px 70px rgba(17,32,51,0.13);
}
.dark .panel:hover {
  border-color: rgba(255,253,248,0.32);
  box-shadow: 0 22px 60px rgba(0,0,0,0.22);
}
.image-frame:hover {
  transform: translateY(-7px) rotateX(var(--tilt-x, 0deg)) rotateY(var(--tilt-y, 0deg));
  border-color: rgba(168, 7, 24, 0.26);
  box-shadow: 0 30px 76px rgba(17,32,51,0.16);
}
.image-frame img {
  transition: transform 420ms cubic-bezier(.2,.7,.2,1);
}
.image-frame:hover img {
  transform: scale(1.018);
}

@keyframes component-rise {
  0% { opacity: 0; transform: translateY(26px) scale(0.985); filter: blur(10px); }
  100% { opacity: 1; transform: translateY(0) scale(1); filter: blur(0); }
}
@keyframes image-rise {
  0% { opacity: 0; transform: translateY(32px) scale(0.97); filter: blur(12px) saturate(.86); }
  100% { opacity: 1; transform: translateY(0) scale(1); filter: blur(0) saturate(1); }
}
@keyframes quote-reveal {
  0% { opacity: 0; transform: translateY(22px); filter: blur(12px); }
  100% { opacity: 1; transform: translateY(0); filter: blur(0); }
}

@media (prefers-reduced-motion: reduce) {
  .motion-item,
  body.motion-ready .motion-item,
  .fill,
  body.motion-ready .fill {
    animation: none !important;
    transition: none !important;
    opacity: 1 !important;
    transform: none !important;
    filter: none !important;
  }
}
"""

MOTION_JS = r"""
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
"""

SLIDE_META = [
    ("01-title.html", "01 Title"),
    ("02-statistic-hook.html", "02 Statistic Hook"),
    ("03-current-system.html", "03 Current PsyCare"),
    ("04-problem-statement.html", "04 Problem Statement"),
    ("05-aim-objectives.html", "05 Aim and Objectives"),
    ("06-solution-overview.html", "06 Solution Overview"),
    ("07-problem-solution-map.html", "07 Problem to Solution"),
    ("08-system-scope.html", "08 System Scope"),
    ("09-workflow-redesign.html", "09 Workflow Redesign"),
    ("10-methodology.html", "10 Methodology"),
    ("11-requirement-analysis.html", "11 Requirement Analysis"),
    ("12-use-case-specification.html", "12 Use Case Specification"),
    ("13-system-architecture.html", "13 Package Diagram"),
    ("14-sequence-activity.html", "14 Sequence and Activity"),
    ("15-database-design.html", "15 Database Design"),
    ("16-ui-screens.html", "16 Important UI Screens"),
    ("17-security-privacy.html", "17 Security and Privacy"),
    ("18-ui-showcase.html", "18 UI Showcase"),
    ("19-expected-impact.html", "19 Expected Impact"),
    ("20-conclusion.html", "20 Conclusion"),
    ("21-references.html", "21 References"),
]


def chrome(num, title, body, dark=False):
    cls = "slide dark" if dark else "slide"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=1920,height=1080">
<title>{title}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@400;600;700;800&family=Cormorant+Garamond:wght@600;700&family=JetBrains+Mono:wght@500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../shared/tokens.css">
<script src="../shared/motion.js" defer></script>
</head>
<body>
<main class="{cls}">
  <div class="mast"><div class="brand"><img src="../assets/thesis/utm-logo.png" alt="UTM logo"><span>PsyCare 2.0</span></div><div>FYP Presentation</div></div>
  <div class="content">
{body}
  </div>
  <div class="folio"><span>{title}</span><span>{num:02d} / 21</span></div>
</main>
</body>
</html>
"""


slides = [
chrome(1, "Title", r"""
    <div style="display:grid; grid-template-columns: 1.08fr .92fr; gap:54px; align-items:center; height:850px;">
      <div>
        <p class="kicker">Final Year Project</p>
        <h1 style="font-size:108px;">PsyCare 2.0</h1>
        <p class="lead" style="margin-top:28px; max-width:1060px;">Enhancing UTM mental health services through <b>AI-assisted triage</b>, moderated peer support, and data-driven monitoring.</p>
        <div class="grid cols-2" style="margin-top:48px; max-width:1000px;">
          <div class="panel"><p class="small">Student</p><h3>Chu Cheng Qing</h3><p class="small mono">A23CS0218</p></div>
          <div class="panel"><p class="small">Supervisor</p><h3>Pn. Lizawati Mi Yusuff</h3><p class="small">Faculty of Computing, UTM</p></div>
        </div>
      </div>
      <div class="image-frame photo" style="height:650px; transform: rotate(1.2deg);">
        <img src="../assets/thesis/cover-call.png" alt="PsyCare 2.0 online presentation cover">
      </div>
    </div>
"""),
chrome(2, "Statistic Hook", r"""
    <p class="kicker">Why this matters</p>
    <h1 style="font-size:82px; max-width:1180px;">Mental health support cannot stay passive.</h1>
    <div class="grid cols-4" style="margin-top:44px;">
      <div class="panel metric"><p class="num">4.6%</p><p class="label">Adults in Malaysia with depressive symptoms</p></div>
      <div class="panel metric"><p class="num">1M</p><p class="label">People aged 16+ reported with depression</p></div>
      <div class="panel metric"><p class="num">2x</p><p class="label">Depression cases doubled from 2019 to 2023</p></div>
      <div class="panel metric"><p class="num">6/10</p><p class="label">Youth aged 15-30 reported mild to severe depressive symptoms</p></div>
    </div>
    <div class="grid cols-2" style="margin-top:34px; align-items:start;">
      <div class="panel">
        <h3>Depression prevalence by young age group</h3>
        <div style="margin-top:24px;">
          <div class="bar"><span>Age 16-19</span><div class="track"><div class="fill" style="width:79%;"></div></div><b>7.9%</b></div>
          <div class="bar"><span>Age 20-29</span><div class="track"><div class="fill" style="width:76%; background:var(--gold);"></div></div><b>7.6%</b></div>
          <div class="bar"><span>Adults total</span><div class="track"><div class="fill" style="width:46%; background:var(--crimson);"></div></div><b>4.6%</b></div>
        </div>
      </div>
      <div class="panel">
        <h3>Presentation argument</h3>
        <p class="lead" style="font-size:33px; margin-top:18px;">A counselling platform should help identify risk early, maintain continuity, and support students while they wait for human counselling.</p>
        <p class="small" style="margin-top:20px;">Sources: NHMS 2023; MyMHI'23; Bernama; The Star.</p>
      </div>
    </div>
""", dark=True),
chrome(3, "Current PsyCare System", r"""
    <p class="kicker">Existing context</p>
    <h1 style="font-size:82px;">PsyCare already exists. The gap is what happens after data is recorded.</h1>
    <div class="grid cols-2" style="margin-top:40px;">
      <div class="image-frame photo" style="height:490px;"><img src="../assets/thesis/current-psycare-counselling.png" alt="Current PsyCare counselling dashboard"></div>
      <div class="image-frame photo" style="height:490px;"><img src="../assets/thesis/current-psycare-psychometric.png" alt="Current PsyCare psychometric dashboard"></div>
    </div>
    <div class="grid cols-4" style="margin-top:28px;">
      <div class="panel"><h3>User management</h3></div>
      <div class="panel"><h3>Appointment booking</h3></div>
      <div class="panel"><h3>Declaration submission</h3></div>
      <div class="panel"><h3>Self-assessment</h3></div>
    </div>
"""),
chrome(4, "Problem Statement", r"""
    <p class="kicker">Five workflow gaps</p>
    <h1 style="font-size:82px;">The problem is not the absence of PsyCare. It is the lack of proactive continuity.</h1>
    <div class="grid cols-3" style="margin-top:42px;">
      <div class="panel problem"><p class="idx">1</p><div><h3>Limited appointment continuity</h3><p class="small">Follow-up and new appointments are not clearly separated.</p></div></div>
      <div class="panel problem"><p class="idx">2</p><div><h3>No integrated online counselling</h3><p class="small">External tools force manual link creation and sharing.</p></div></div>
      <div class="panel problem"><p class="idx">3</p><div><h3>Manual risk identification</h3><p class="small">Assessments are stored, but not automatically prioritized.</p></div></div>
      <div class="panel problem"><p class="idx">4</p><div><h3>Passive support between sessions</h3><p class="small">Clients receive little structured support while waiting.</p></div></div>
      <div class="panel problem"><p class="idx">5</p><div><h3>Manual administrative workload</h3><p class="small">Attendance, slots, declarations, and schedule changes remain heavy.</p></div></div>
      <div class="panel" style="background:var(--crimson); color:var(--white); display:flex; flex-direction:column; justify-content:center;"><h2>Support gap</h2><p class="small" style="color:rgba(255,255,255,.78); margin-top:16px;">The riskiest period is often the waiting period.</p></div>
    </div>
"""),
chrome(5, "Project Aim and Objectives", r"""
    <p class="kicker">Project direction</p>
    <div class="panel" style="padding:42px 48px; background:var(--navy); color:var(--white);">
      <p class="small" style="color:rgba(255,255,255,.65); text-transform:uppercase; letter-spacing:.12em;">Aim</p>
      <h2 style="font-size:58px; margin-top:10px;">Create an intelligent and proactive web-based mental health support system for UTM counselling services.</h2>
    </div>
    <div class="grid cols-4" style="margin-top:38px;">
      <div class="panel"><p class="pill">01 Analyse</p><p class="lead" style="font-size:30px; margin-top:24px;">Current PsyCare workflows and administrative, monitoring, and usability issues.</p></div>
      <div class="panel"><p class="pill">02 Design</p><p class="lead" style="font-size:30px; margin-top:24px;">Full-stack architecture using React, Laravel, Supabase, Daily.co, and n8n.</p></div>
      <div class="panel"><p class="pill">03 Develop</p><p class="lead" style="font-size:30px; margin-top:24px;">Routing, chatbot, tracker, risk stratification, moderation, slots, consent, attendance.</p></div>
      <div class="panel"><p class="pill">04 Evaluate</p><p class="lead" style="font-size:30px; margin-top:24px;">Component, functional, security, and user acceptance testing.</p></div>
    </div>
""", dark=True),
chrome(6, "Proposed Solution Overview", r"""
    <p class="kicker">System picture</p>
    <h1 style="font-size:78px;">PsyCare 2.0 turns a record-keeping platform into an active support ecosystem.</h1>
    <div class="system-map" style="margin-top:42px;">
      <div class="ring">
        <div class="panel"><h3>Client</h3><p class="small">Appointment, chatbot, emotion tracker, psychometric test, resources, forum.</p></div>
        <div class="panel"><h3>Administrator</h3><p class="small">Slots, resource library, forum moderation, declarations, records.</p></div>
      </div>
      <div class="panel hub"><div><h2>AI supports.<br>Humans decide.</h2><p style="font-size:28px; margin-top:24px;">Triage and monitoring assist counsellors without replacing professional judgement.</p></div></div>
      <div class="ring">
        <div class="panel"><h3>Counsellor</h3><p class="small">Risk dashboard, client context, appointments, attendance, intervention follow-up.</p></div>
        <div class="panel"><h3>Platform services</h3><p class="small">Daily.co WebRTC, Gemini, n8n, Supabase PostgreSQL, Laravel API.</p></div>
      </div>
    </div>
"""),
chrome(7, "Problem-to-Solution Mapping", r"""
    <p class="kicker">Direct mapping</p>
    <h1 style="font-size:76px;">Every feature is attached to a real workflow limitation.</h1>
    <div class="panel" style="margin-top:36px; padding:24px 34px;">
      <table>
        <thead><tr><th>Current limitation</th><th>PsyCare 2.0 improvement</th></tr></thead>
        <tbody>
          <tr><td>Unclear follow-up booking</td><td>Smart follow-up routing based on previous counsellor</td></tr>
          <tr><td>External online session tools</td><td>Integrated Daily.co WebRTC session link</td></tr>
          <tr><td>Manual assessment review</td><td>Automated risk stratification and triage dashboard</td></tr>
          <tr><td>No support while waiting</td><td>AI chatbot and daily emotion tracker</td></tr>
          <tr><td>Manual attendance</td><td>QR attendance and webhook-based online attendance</td></tr>
          <tr><td>Unsafe peer sharing risk</td><td>AI-assisted forum moderation</td></tr>
        </tbody>
      </table>
    </div>
"""),
chrome(8, "Scope of the System", r"""
    <p class="kicker">Boundary and users</p>
    <h1 style="font-size:82px;">Three roles, one coordinated counselling-support workflow.</h1>
    <div class="grid cols-3" style="margin-top:44px;">
      <div class="panel"><h2>Client</h2><p class="lead" style="font-size:31px; margin-top:26px;">Books sessions, receives interim AI support, logs emotions, completes psychometric assessments, accesses resources and peer support.</p></div>
      <div class="panel"><h2>Counsellor</h2><p class="lead" style="font-size:31px; margin-top:26px;">Reviews risk results, sees counselling context, monitors attendance and follow-up continuity.</p></div>
      <div class="panel"><h2>Administrator</h2><p class="lead" style="font-size:31px; margin-top:26px;">Manages slots, declarations, resource library, forum moderation, and operational records.</p></div>
    </div>
    <div class="module-list" style="margin-top:34px;">
      <div>Appointment and telemedicine engine</div><div>AI-assisted triage and chatbot</div><div>Assessment, consent, and monitoring infrastructure</div><div>Security, privacy, and role-based controls</div>
    </div>
""", dark=True),
chrome(9, "Current Workflow vs Proposed Workflow", r"""
    <p class="kicker">Workflow redesign</p>
    <h1 style="font-size:72px;">From manual booking and external links to routed, monitored, integrated sessions.</h1>
    <div class="grid cols-2" style="margin-top:34px; align-items:stretch;">
      <div class="panel">
        <h3>To-be client navigation flow</h3>
        <div class="image-frame" style="height:520px; margin-top:18px;"><img src="../assets/thesis/client-nav-flow.png" alt="Proposed client navigation flow"></div>
      </div>
      <div class="panel">
        <h3>Transformation points</h3>
        <div class="grid" style="margin-top:24px; gap:18px;">
          <div class="flow-step panel"><p class="n">01</p><h3>Follow-up routing</h3><p class="small">System distinguishes new request vs continuation.</p></div>
          <div class="flow-step panel"><p class="n">02</p><h3>Online session generation</h3><p class="small">Meeting flow is created inside the platform instead of external manual handling.</p></div>
          <div class="flow-step panel"><p class="n">03</p><h3>Waiting-period support</h3><p class="small">Chatbot and emotion logs produce context before counsellor review.</p></div>
        </div>
      </div>
    </div>
"""),
chrome(10, "Methodology", r"""
    <p class="kicker">Development approach</p>
    <h1 style="font-size:82px;">Agile fits a modular platform that must be refined by workflow evidence.</h1>
    <div class="grid cols-2" style="margin-top:40px;">
      <div class="image-frame" style="height:520px;"><img src="../assets/thesis/agile-plan.png" alt="Agile development plan from thesis"></div>
      <div class="grid" style="gap:18px;">
        <div class="panel"><h3>Requirement gathering</h3><p class="small">Analyse current PsyCare processes and role needs.</p></div>
        <div class="panel"><h3>Sprint planning and system design</h3><p class="small">Prioritise modules and design architecture, diagrams, and database.</p></div>
        <div class="panel"><h3>Implementation and testing</h3><p class="small">Build components, validate functions, review security, and run UAT.</p></div>
        <div class="panel"><h3>Deployment and maintenance</h3><p class="small">Prepare the system for iterative improvement.</p></div>
      </div>
    </div>
"""),
chrome(11, "Requirement Analysis", r"""
    <p class="kicker">Functional coverage</p>
    <h1 style="font-size:78px;">The use case model proves role-based coverage across the platform.</h1>
    <div class="grid cols-2" style="margin-top:36px; grid-template-columns: 1.35fr .65fr;">
      <div class="image-frame" style="height:650px;"><img src="../assets/thesis/use-case-overview.jpg" alt="PsyCare 2.0 use case diagram"></div>
      <div class="panel">
        <h3>Major modules</h3>
        <div class="module-list" style="grid-template-columns:1fr; margin-top:22px; font-size:24px;">
          <div>User management</div><div>Appointment and scheduling</div><div>Telemedicine and attendance</div><div>Declaration and consent</div><div>Chatbot and tracking</div><div>Resource library and forum</div><div>Psychometric self-assessment</div>
        </div>
      </div>
    </div>
"""),
chrome(12, "Use Case Specification", r"""
    <p class="kicker">Report evidence</p>
    <h1 style="font-size:74px;">Use Case Specification: AS01 Book Appointment</h1>
    <div class="grid cols-2" style="margin-top:34px; grid-template-columns:1.18fr .82fr; align-items:stretch;">
      <div class="image-frame report-shot" style="height:650px;">
        <img src="../assets/thesis/as01-use-case-report-1.png" alt="Report screenshot of Table D.2 use case specification for AS01 Book Appointment">
      </div>
      <div class="grid" style="gap:22px;">
        <div class="panel">
          <h3>What this proves</h3>
          <p class="lead" style="font-size:30px; margin-top:18px;">The requirement is documented as a proper user story with acceptance criteria, preconditions, normal flow, alternative flows, and exception handling.</p>
          <p class="small" style="margin-top:18px;">Source: Report Cheng Qing v3.docx, Appendix D, Table D.2.</p>
        </div>
        <div class="image-frame report-shot" style="height:300px;">
          <img src="../assets/thesis/as01-use-case-report-2.png" alt="Continuation screenshot of AS01 alternative and exception flows from the report">
        </div>
      </div>
    </div>
"""),
chrome(13, "Package Diagram", r"""
    <p class="kicker">Architecture evidence</p>
    <h1 style="font-size:54px; max-width:1520px;">Figure 4.10 turns the architecture into a package flow: users to React views, Laravel modules, Supabase persistence, and external AI services.</h1>
    <div class="package-grid" style="margin-top:24px;">
      <div>
        <div class="image-frame package-original">
          <img src="../assets/thesis/package-diagram.png" data-modal-width="980px" alt="Figure 4.10 Package Diagram for PsyCare 2.0">
        </div>
        <p class="caption" style="color:rgba(255,253,248,0.66);">Figure 4.10 Package Diagram for PsyCare 2.0</p>
      </div>
      <div class="panel package-lens">
        <div class="actor-flow">
          <div class="actor-chip"><b>Client</b><span>Appointment, support, self-service</span></div>
          <div class="actor-chip"><b>Admin</b><span>Scheduling and moderation</span></div>
          <div class="actor-chip"><b>Counsellor</b><span>Triage and session context</span></div>
          <div class="actor-chip"><b>Web browser</b><span>Role portals open the system</span></div>
        </div>
        <div class="package-stack">
          <div class="pkg-layer" style="--accent:#e44d5e;"><div class="tag">View layer</div><div><h3>Inertia React Views</h3><p>Client, admin, and counsellor portal screens render the user-facing workflows.</p></div></div>
          <div class="pkg-layer" style="--accent:#ffb25f;"><div class="tag">Routing layer</div><div><h3>Laravel Routes + Inertia</h3><p>Requests are submitted through web routes and returned as page props or responses.</p></div></div>
          <div class="pkg-layer" style="--accent:#72d2bd;"><div class="tag">Application layer</div><div><h3>Controllers and Feature Modules</h3><p>User management, appointments, telemedicine, declaration, chatbot, tracking, resources, forum, and assessments.</p></div></div>
          <div class="pkg-layer" style="--accent:#83a9ff;"><div class="tag">Service layer</div><div><h3>Application Services and Adapters</h3><p>Meeting links, CSV import, notifications, AI counsellor service, forum safety review, QR and file storage.</p></div></div>
          <div class="pkg-layer" style="--accent:#c79bff;"><div class="tag">Model layer</div><div><h3>Domain Models and Business Records</h3><p>Identity, appointment, attendance, declaration, tracking, resource, forum, and psychometric records.</p></div></div>
          <div class="pkg-layer" style="--accent:#f2d27c;"><div class="tag">Data and external</div><div><h3>Supabase + platform services</h3><p>PostgreSQL persistence connects with storage, email delivery, online meeting, and AI/NLP screening services.</p></div></div>
        </div>
      </div>
    </div>
""", dark=True),
chrome(14, "Sequence Diagram", r"""
    <p class="kicker">Dynamic behaviour</p>
    <h1 style="font-size:72px;">AS01 shows how booking connects UI, controller, data models, database, and meeting-link service.</h1>
    <div class="grid cols-2" style="margin-top:34px; grid-template-columns:1.1fr .9fr;">
      <div class="image-frame" style="height:640px;"><img src="../assets/thesis/sequence-appointment.jpg" alt="AS01 appointment sequence diagram"></div>
      <div class="panel">
        <h3>Key flow to explain</h3>
        <div class="grid" style="gap:18px; margin-top:24px;">
          <div class="flow-step panel"><p class="n">Client</p><p class="lead" style="font-size:30px;">Opens smart appointment form and selects booking type.</p></div>
          <div class="flow-step panel"><p class="n">System</p><p class="lead" style="font-size:30px;">Loads profile, available slots, validates request, creates appointment and declaration.</p></div>
          <div class="flow-step panel"><p class="n">Online</p><p class="lead" style="font-size:30px;">If online, meeting link is generated and stored for the session.</p></div>
        </div>
      </div>
    </div>
"""),
chrome(15, "Database Design", r"""
    <p class="kicker">Data structure</p>
    <h1 style="font-size:72px;">Database design supports traceability from client activity to counsellor review.</h1>
    <div class="grid cols-2" style="margin-top:34px; grid-template-columns:1.25fr .75fr;">
      <div class="image-frame" style="height:640px;"><img src="../assets/thesis/erd-core.png" alt="Core ERD diagram"></div>
      <div class="panel">
        <h3>Key entities</h3>
        <div class="module-list" style="grid-template-columns:1fr 1fr; margin-top:22px; font-size:23px;">
          <div>users</div><div>appointments</div><div>counsellor_slots</div><div>attendance_records</div><div>psychometric_submissions</div><div>risk_flags</div><div>emotion_logs</div><div>chatbot_sessions</div><div>forum_posts</div><div>resource_library_items</div>
        </div>
        <p class="lead" style="font-size:30px; margin-top:28px;">The schema links operational records with mental-health monitoring signals while preserving role boundaries.</p>
      </div>
    </div>
"""),
chrome(16, "Important UI Screens", r"""
    <p class="kicker">Implementation evidence</p>
    <h1 style="font-size:70px;">Role-based screens show that the proposed workflows are being translated into usable interfaces.</h1>
    <div class="ui-grid" style="margin-top:34px;">
      <div class="image-frame"><img src="../assets/thesis/ui-smart-appointment.png" alt="Smart appointment UI"></div>
      <div class="image-frame"><img src="../assets/thesis/ui-chatbot.png" alt="AI counsellor chatbot UI"></div>
      <div class="image-frame"><img src="../assets/thesis/ui-triage-dashboard.png" alt="Counsellor triage dashboard"></div>
      <div class="image-frame"><img src="../assets/thesis/ui-slot-manager.png" alt="Slot manager UI"></div>
      <div class="image-frame"><img src="../assets/thesis/ui-forum-moderation.png" alt="Forum moderation UI"></div>
      <div class="image-frame"><img src="../assets/thesis/ui-learning-materials.png" alt="Learning material management UI"></div>
    </div>
"""),
chrome(17, "Security, Privacy, and Non-Functional Requirements", r"""
    <p class="kicker">Sensitive data controls</p>
    <h1 style="font-size:76px;">Mental health data requires disciplined access, validation, and human oversight.</h1>
    <div class="grid cols-3" style="margin-top:42px;">
      <div class="panel"><h3>Security and privacy</h3><p class="small" style="margin-top:16px;">Role-based access control, secure authentication, HTTPS, database validation, secure QR attendance tokens.</p></div>
      <div class="panel"><h3>Reliability and integrity</h3><p class="small" style="margin-top:16px;">Transaction rollback for bulk schedule upload, validated state changes, consistent attendance records.</p></div>
      <div class="panel"><h3>AI governance</h3><p class="small" style="margin-top:16px;">AI supports triage, moderation, and monitoring. It does not diagnose and does not replace counsellor decision-making.</p></div>
      <div class="panel"><h3>Usability</h3><p class="small" style="margin-top:16px;">Clear role dashboards, guided appointment routing, bilingual support, reduced manual switching.</p></div>
      <div class="panel"><h3>Performance</h3><p class="small" style="margin-top:16px;">Efficient API flows, dashboard filtering, and practical workload reduction for staff.</p></div>
      <div class="panel"><h3>Maintainability</h3><p class="small" style="margin-top:16px;">Modular React and Laravel structure supports future sprint improvements.</p></div>
    </div>
"""),
chrome(18, "UI Showcase", r"""
    <p class="kicker">Interface showcase</p>
    <h1 style="font-size:76px;">Instead of a live demo, the presentation showcases the implemented UI by role.</h1>
    <div class="grid cols-3" style="margin-top:38px; grid-template-columns:1.05fr 1.15fr 1.05fr;">
      <div class="panel" style="padding:18px;">
        <h3 style="margin:8px 10px 16px;">Client support surface</h3>
        <div class="image-frame" style="height:235px; padding:8px;"><img src="../assets/thesis/ui-smart-appointment.png" alt="Client smart appointment page"></div>
        <div class="image-frame" style="height:215px; padding:8px; margin-top:16px;"><img src="../assets/thesis/ui-chatbot.png" alt="AI counsellor chatbot page"></div>
      </div>
      <div class="panel" style="padding:18px;">
        <h3 style="margin:8px 10px 16px;">Counsellor triage surface</h3>
        <div class="image-frame" style="height:468px; padding:8px;"><img src="../assets/thesis/ui-triage-dashboard.png" alt="Counsellor psychometric triage dashboard"></div>
      </div>
      <div class="panel" style="padding:18px;">
        <h3 style="margin:8px 10px 16px;">Administration surface</h3>
        <div class="image-frame" style="height:145px; padding:8px;"><img src="../assets/thesis/ui-slot-manager.png" alt="Admin slot manager page"></div>
        <div class="image-frame" style="height:145px; padding:8px; margin-top:16px;"><img src="../assets/thesis/ui-forum-moderation.png" alt="Admin forum moderation page"></div>
        <div class="image-frame" style="height:145px; padding:8px; margin-top:16px;"><img src="../assets/thesis/ui-learning-materials.png" alt="Admin learning material management page"></div>
      </div>
    </div>
""", dark=True),
chrome(19, "Expected Impact", r"""
    <p class="kicker">Why it is useful</p>
    <h1 style="font-size:78px;">PsyCare 2.0 improves continuity, visibility, and workload distribution.</h1>
    <div class="grid cols-4" style="margin-top:44px;">
      <div class="panel"><h2>Client</h2><p class="lead" style="font-size:31px; margin-top:20px;">More continuous support before, during, and after counselling sessions.</p></div>
      <div class="panel"><h2>Counsellor</h2><p class="lead" style="font-size:31px; margin-top:20px;">Earlier awareness of high-risk clients and better context before intervention.</p></div>
      <div class="panel"><h2>Admin</h2><p class="lead" style="font-size:31px; margin-top:20px;">Reduced repetitive scheduling, attendance, moderation, and resource tasks.</p></div>
      <div class="panel"><h2>UTM</h2><p class="lead" style="font-size:31px; margin-top:20px;">A stronger digital counselling support infrastructure for student wellbeing.</p></div>
    </div>
    <div class="panel" style="margin-top:40px;"><p class="lead" style="max-width:1500px;">The system makes urgent signals easier to notice while preserving counsellor authority in final decisions.</p></div>
"""),
chrome(20, "Conclusion", r"""
    <div style="height:850px; display:flex; flex-direction:column; justify-content:center;">
      <p class="kicker">Final message</p>
      <p class="quote">PsyCare 2.0 does not replace counsellors. It gives them better information, faster workflows, and earlier risk awareness.</p>
      <div class="grid cols-3" style="margin-top:56px;">
        <div class="panel"><h3>AI-assisted triage</h3><p class="small">Risk signals are surfaced earlier.</p></div>
        <div class="panel"><h3>Continuous support</h3><p class="small">Clients are not left unsupported between appointments.</p></div>
        <div class="panel"><h3>Data-driven monitoring</h3><p class="small">Counsellors can review context, not just isolated records.</p></div>
      </div>
    </div>
""", dark=True),
chrome(21, "References", r"""
    <p class="kicker">References</p>
    <h1 style="font-size:76px;">Sources used in the presentation</h1>
    <div class="panel refs" style="margin-top:40px; padding:40px 50px;">
      <p>1. Institute for Public Health, Ministry of Health Malaysia. (2024). <i>National Health and Morbidity Survey 2023: Key Findings</i>.</p>
      <p>2. Institute for Public Health, Ministry of Health Malaysia. (2024). <i>NHMS 2023 Fact Sheet: Non-Communicable Diseases and Healthcare Demand</i>.</p>
      <p>3. Institute for Youth Research Malaysia and UNICEF Malaysia. (2024). <i>Malaysian Youth Mental Health Index 2023</i>.</p>
      <p>4. Bernama. (2024). <i>Mental Health Index of Malaysian Youth at Moderate Level</i>.</p>
      <p>5. The Star. (2024). <i>Survey: Majority of Malaysian youth have got the blues</i>.</p>
      <p>6. Chu Cheng Qing. (2026). <i>PsyCare 2.0: Enhancing UTM Mental Health Services Through AI-Assisted Triage, Moderated Peer Support, and Data-Driven Monitoring</i>.</p>
    </div>
    <p class="small" style="margin-top:28px;">Thesis figures and UI screenshots are extracted from <i>Report Cheng Qing v3.docx</i>.</p>
"""),
]


def write():
    SLIDES.mkdir(parents=True, exist_ok=True)
    SHARED.mkdir(parents=True, exist_ok=True)
    (SHARED / "tokens.css").write_text(CSS, encoding="utf-8")
    (SHARED / "motion.js").write_text(MOTION_JS, encoding="utf-8")
    valid_slide_files = {filename for filename, _label in SLIDE_META}
    for old_slide in SLIDES.glob("*.html"):
        if old_slide.name not in valid_slide_files:
            old_slide.unlink()
    for (filename, _label), html in zip(SLIDE_META, slides):
        (SLIDES / filename).write_text(html, encoding="utf-8")

    index = (ROOT / "index.html").read_text(encoding="utf-8")
    manifest = "  window.DECK_MANIFEST = [\n" + ",\n".join(
        f'    {{ file: "slides/{filename}", label: "{label}" }}' for filename, label in SLIDE_META
    ) + "\n  ];"
    index = re.sub(r"  window\.DECK_MANIFEST = \[[\s\S]*?\n  \];", manifest, index, count=1)
    index = index.replace("window.DECK_OVERVIEW = 'grid';  // 取消注释可固定概览模式", "window.DECK_OVERVIEW = 'grid';")
    (ROOT / "index.html").write_text(index, encoding="utf-8")


if __name__ == "__main__":
    write()
    print(f"Wrote {len(slides)} slides to {SLIDES}")
