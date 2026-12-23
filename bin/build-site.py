#!/usr/bin/env python3
"""Build site/deck/index.html from Plans/v1/presentation-en: one page, no dependencies but two web fonts.

Run from anywhere:  python3 bin/build-site.py
"""
import html
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "Plans/v1/presentation-en"
OUT = ROOT / "site/deck/index.html"

deck = json.loads((SRC / "deck.json").read_text(encoding="utf-8"))
css = (SRC / "deck.css").read_text(encoding="utf-8")
fonts = "".join(f'<link rel="stylesheet" href="{html.escape(f["href"])}">\n' for f in deck["faces"].values())
starts = {v["start"]: v["description"] for v in deck["sections"].values()}

parts = []
for n, sid in enumerate(deck["order"], 1):
    text = (SRC / "slides" / f"{sid}.html").read_text(encoding="utf-8").strip()
    note = re.search(r"<aside>(.*?)</aside>", text, re.S)
    text = re.sub(r"<aside>.*?</aside>\s*", "", text, flags=re.S)
    text = text.replace(f'<section id="{sid}"', "<section", 1)
    if sid in starts:
        parts.append(f'<p class="part">{html.escape(starts[sid])}</p>')
    parts.append(
        f'<figure class="slide" id="{sid}">\n<div class="frame">{text}</div>\n'
        f'<figcaption><a class="num" href="#{sid}">{n}</a><span>{note.group(1) if note else ""}</span></figcaption>\n</figure>'
    )

page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(deck["title"])}</title>
<meta name="description" content="tasktrail in {len(deck["order"])} slides: how people and AI agents run tasks together.">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
{fonts}<style>
html {{ scroll-behavior: smooth; scroll-padding-top: 76px; }}
body {{ margin: 0; background: #10154f; color: #F7F8FC; font-family: 'Golos Text', Arial, sans-serif; }}
.bar {{ position: sticky; top: 0; z-index: 5; display: flex; align-items: center; gap: 20px; padding: 14px 24px;
  background: rgba(16, 21, 79, .92); backdrop-filter: blur(8px); border-bottom: 1px solid rgba(224, 231, 255, .16); }}
.bar a {{ color: #F7F8FC; text-decoration: none; }}
.bar .home {{ font-weight: 800; font-size: 20px; letter-spacing: -.02em; }}
.bar .where {{ margin-left: auto; color: #C9D3FB; font-size: 15px; font-variant-numeric: tabular-nums; }}
.bar button {{ font: inherit; font-size: 15px; font-weight: 600; color: #1B1F3B; background: #FDB322; border: 0; border-radius: 999px;
  padding: 8px 18px; cursor: pointer; }}
.bar button:focus-visible, .bar a:focus-visible, .num:focus-visible {{ outline: 3px solid #F7F8FC; outline-offset: 3px; }}
main {{ max-width: 1280px; margin: 0 auto; padding: 32px 24px 96px; }}
.part {{ margin: 56px 0 20px; color: #C9D3FB; font-size: 17px; font-weight: 600; }}
.part:first-child {{ margin-top: 8px; }}
.slide {{ margin: 0 0 40px; }}
.frame {{ position: relative; aspect-ratio: 16 / 9; overflow: hidden; border-radius: 14px; background: #F7F8FC;
  box-shadow: 0 18px 50px rgba(0, 0, 0, .35); }}
.frame > section {{ position: absolute; left: 0; top: 0; width: 1920px; height: 1080px; box-sizing: border-box; overflow: hidden;
  transform-origin: 0 0; transform: scale(var(--k, .5)); }}
figcaption {{ display: flex; gap: 14px; align-items: baseline; margin-top: 14px; color: #C9D3FB; font-size: 17px; line-height: 1.5; }}
.num {{ flex: none; min-width: 2em; color: #FDB322; font-weight: 700; text-decoration: none; font-variant-numeric: tabular-nums; }}
x-connector {{ position: absolute; left: 0; top: 0; width: 0; height: 0; display: block; }}
x-connector svg {{ position: absolute; left: 0; top: 0; overflow: visible; }}
.end {{ margin-top: 72px; padding-top: 32px; border-top: 1px solid rgba(224, 231, 255, .16); color: #C9D3FB; font-size: 17px; }}
.end a {{ color: #FDB322; }}

/* one slide at a time */
body.show {{ overflow: hidden; }}
body.show .bar, body.show .part, body.show .end, body.show figcaption {{ display: none; }}
body.show main {{ max-width: none; padding: 0; height: 100vh; display: grid; place-items: center; background: #000; }}
body.show .slide {{ display: none; margin: 0; }}
body.show .slide.on {{ display: block; width: min(100vw, 177.78vh); }}
body.show .frame {{ border-radius: 0; box-shadow: none; }}
@media (max-width: 640px) {{ .bar {{ gap: 12px; padding: 12px 16px; }} main {{ padding: 20px 12px 64px; }} .frame {{ border-radius: 8px; }}
  figcaption {{ font-size: 15px; }} .bar .where {{ display: none; }} }}
@media (prefers-reduced-motion: reduce) {{ html {{ scroll-behavior: auto; }} }}

/* the deck's own styles */
{css}</style>
</head>
<body>
<header class="bar">
  <a class="home" href="/">tasktrail</a>
  <span class="where" id="where" aria-live="polite"></span>
  <button id="play" type="button" title="One slide at a time. Arrows to move, Esc to leave.">Present</button>
</header>
<main>
{chr(10).join(parts)}
<p class="end">That is the whole idea. <a href="/">Back to tasktrail.dev</a> · <a href="https://github.com/parf/tasktrail">Source on GitHub</a></p>
</main>
<script>
// A straight line between two points of its positioned parent, with optional arrow heads.
customElements.define('x-connector', class extends HTMLElement {{
  connectedCallback() {{
    const n = k => parseFloat(this.getAttribute(k)) || 0;
    const x1 = n('x1'), y1 = n('y1'), x2 = n('x2'), y2 = n('y2');
    const w = parseFloat(this.style.borderWidth) || 4, head = this.getAttribute('head') || 'end';
    const len = Math.hypot(x2 - x1, y2 - y1) || 1, ux = (x2 - x1) / len, uy = (y2 - y1) / len;
    const L = w * 4.5, H = w * 2.2;
    const tip = (x, y, dx, dy) => `<polygon points="${{x}},${{y}} ${{x - dx * L - dy * H}},${{y - dy * L + dx * H}} ${{x - dx * L + dy * H}},${{y - dy * L - dx * H}}"/>`;
    const a = head === 'both' ? L * .8 : 0, b = head === 'none' ? 0 : L * .8;
    this.innerHTML = `<svg width="1" height="1" fill="currentColor" aria-hidden="true">
      <line x1="${{x1 + ux * a}}" y1="${{y1 + uy * a}}" x2="${{x2 - ux * b}}" y2="${{y2 - uy * b}}" stroke="currentColor" stroke-width="${{w}}" stroke-linecap="${{head === 'none' ? 'square' : 'butt'}}"/>
      ${{head !== 'none' ? tip(x2, y2, ux, uy) : ''}}${{head === 'both' ? tip(x1, y1, -ux, -uy) : ''}}</svg>`;
  }}
}});

const slides = [...document.querySelectorAll('.slide')], where = document.getElementById('where');
const fit = new ResizeObserver(es => es.forEach(e => e.target.style.setProperty('--k', e.contentRect.width / 1920)));
slides.forEach(s => fit.observe(s.querySelector('.frame')));

let at = 0;
const mark = i => {{ at = i; where.textContent = `${{i + 1}} of ${{slides.length}}`; slides.forEach((s, j) => s.classList.toggle('on', j === i)); }};
const seen = new IntersectionObserver(es => es.forEach(e => {{ if (e.isIntersecting && !document.body.classList.contains('show')) mark(slides.indexOf(e.target)); }}), {{ rootMargin: '-45% 0px -45% 0px' }});
slides.forEach(s => seen.observe(s));
const go = i => {{
  i = Math.max(0, Math.min(slides.length - 1, i)); mark(i);
  if (document.body.classList.contains('show')) history.replaceState(null, '', '#' + slides[i].id);
  else slides[i].scrollIntoView({{ block: 'center' }});
}};
const show = on => {{
  document.body.classList.toggle('show', on);
  if (on) document.documentElement.requestFullscreen?.().catch(() => {{}});
  else {{ if (document.fullscreenElement) document.exitFullscreen(); slides[at].scrollIntoView({{ block: 'center' }}); }}
}};
document.getElementById('play').onclick = () => show(true);
document.addEventListener('fullscreenchange', () => {{ if (!document.fullscreenElement && document.body.classList.contains('show')) show(false); }});
document.addEventListener('keydown', e => {{
  if (e.metaKey || e.ctrlKey || e.altKey) return;
  const k = e.key;
  if (k === 'ArrowRight' || k === 'PageDown' || (k === ' ' && document.body.classList.contains('show'))) {{ e.preventDefault(); go(at + 1); }}
  else if (k === 'ArrowLeft' || k === 'PageUp') {{ e.preventDefault(); go(at - 1); }}
  else if (k === 'Escape') show(false);
  else if (k === 'f') show(!document.body.classList.contains('show'));
}});
document.querySelector('main').addEventListener('click', e => {{ if (document.body.classList.contains('show')) go(at + (e.clientX < innerWidth / 3 ? -1 : 1)); }});
const first = slides.findIndex(s => '#' + s.id === location.hash);
mark(first < 0 ? 0 : first);
</script>
</body>
</html>
"""
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(page, encoding="utf-8")
print(f"{OUT.relative_to(ROOT)}: {len(deck['order'])} slides, {len(page) // 1024} kB")
