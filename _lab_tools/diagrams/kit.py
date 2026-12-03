"""Tiny SVG kit so every course diagram has the same look. Pure Python, no deps.
Usage: d = Diagram(w, h, title); d.zone(...); d.card(...); d.arrow(...); d.save(path)
"""
import html, subprocess, os, shutil

PAL = {  # fill, stroke, text accent
    "blue":   ("#eaf2ff", "#3b6fd4", "#1f4aa8"),
    "green":  ("#e7f6ee", "#2f9e6a", "#14704a"),
    "orange": ("#fff3e0", "#e08a1e", "#a35d00"),
    "purple": ("#f1ebff", "#7a56d1", "#4d2fa0"),
    "red":    ("#ffeceb", "#d9534f", "#a52a27"),
    "gray":   ("#f4f6f8", "#8a94a3", "#4a5463"),
    "white":  ("#ffffff", "#c9d1dc", "#2b3340"),
}
esc = html.escape

class Diagram:
    def __init__(self, w, h, title, subtitle=""):
        self.w, self.h = w, h
        self.parts, self.arrows = [], []
        self.title, self.subtitle = title, subtitle
        self.cur = 0
        self.captions = {}

    def step(self, n, caption=""):
        """Everything drawn after this call appears at step n of the animated clip."""
        self.cur = n
        if caption:
            self.captions[n] = caption

    def _g(self, inner, cls="el"):
        return f'<g class="{cls}" data-step="{self.cur}">{inner}</g>'

    def zone(self, x, y, w, h, label, color="gray", dashed=False, tag=""):
        f, s, t = PAL[color]
        da = ' stroke-dasharray="7 5"' if dashed else ""
        inner = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{f}" fill-opacity="0.55" stroke="{s}" stroke-width="1.6"{da}/>'
        inner += f'<text x="{x+14}" y="{y+22}" class="zl" fill="{t}">{esc(label)}</text>'
        if tag:
            inner += f'<text x="{x+w-14}" y="{y+22}" class="zt" text-anchor="end" fill="{t}">{esc(tag)}</text>'
        self.parts.append(self._g(inner, "el zone"))

    def card(self, x, y, w, h, title, sub="", color="white", mono=False):
        f, s, t = PAL[color]
        inner = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#fff" stroke="{s}" stroke-width="1.8"/>'
        inner += f'<rect x="{x}" y="{y}" width="6" height="{h}" rx="3" fill="{s}"/>'
        cls = "tm" if mono else "ct"
        ty = y + (h/2 - 4 if sub else h/2 + 5)
        inner += f'<text x="{x+18}" y="{ty}" class="{cls}" fill="#1b2230">{esc(title)}</text>'
        if sub:
            inner += f'<text x="{x+18}" y="{y+h/2+14}" class="cs" fill="#5b6574">{esc(sub)}</text>'
        self.parts.append(self._g(inner, "el card"))
        return (x, y, w, h)

    def arrow(self, pts, label="", color="#3a4658", dashed=False, lx=None, ly=None):
        """pts: list of (x,y) polyline points; arrowhead at the end."""
        d = " ".join(("M" if i == 0 else "L") + f"{x},{y}" for i, (x, y) in enumerate(pts))
        da = ' stroke-dasharray="6 4"' if dashed else ""
        inner = f'<path class="fp" d="{d}" fill="none" stroke="{color}" stroke-width="2"{da} marker-end="url(#ah-{color[1:]})"/>'
        if label:
            if lx is None:
                a, b = pts[len(pts)//2 - 1], pts[len(pts)//2]
                lx, ly = (a[0]+b[0])/2, (a[1]+b[1])/2
            wlab = 7.0*len(label)+14
            inner += f'<rect x="{lx-wlab/2}" y="{ly-11}" width="{wlab}" height="21" rx="10" fill="#fff" stroke="{color}" stroke-width="1.2"/>'
            inner += f'<text x="{lx}" y="{ly+4}" class="al" text-anchor="middle" fill="{color}">{esc(label)}</text>'
        self.arrows.append(f'<g class="el arrow" data-step="{self.cur}" data-color="{color}">{inner}</g>')
        self._colors = getattr(self, "_colors", set()) | {color}

    def svg(self):
        cols = getattr(self, "_colors", {"#3a4658"})
        markers = "".join(f'<marker id="ah-{c[1:]}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{c}"/></marker>' for c in cols)
        style = ("text{font-family:-apple-system,'Segoe UI',Helvetica,Arial,sans-serif}"
                 ".ti{font-size:22px;font-weight:700}.su{font-size:13px}.zl{font-size:12px;font-weight:700;letter-spacing:.06em;text-transform:uppercase}"
                 ".zt{font-size:12px;font-family:ui-monospace,Menlo,monospace}.ct{font-size:15px;font-weight:600}.cs{font-size:12px}"
                 ".tm{font-size:14px;font-weight:600;font-family:ui-monospace,Menlo,monospace}.al{font-size:12px;font-weight:600;font-family:ui-monospace,Menlo,monospace}.nt{font-size:12.5px}")
        head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" role="img" aria-label="{esc(self.title)}">'
                f'<title>{esc(self.title)}</title><defs>{markers}<pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1" fill="#d6dce5"/></pattern></defs>'
                f'<style>{style}</style><rect width="100%" height="100%" fill="#fbfcfe"/><rect width="100%" height="100%" fill="url(#dots)"/>'
                f'<text x="24" y="36" class="ti" fill="#1b2230">{esc(self.title)}</text>'
                f'<text x="24" y="56" class="su" fill="#5b6574">{esc(self.subtitle)}</text>')
        return head + "".join(self.parts) + "".join(self.arrows) + "</svg>"

    def note(self, x, y, text, color="#5b6574", keep=False):
        """keep=True: animated with its step in a clip. Default: footer text, hidden in clips."""
        if keep:
            self.parts.append(self._g(f'<text x="{x}" y="{y}" fill="{color}" style="font-size:13px">{esc(text)}</text>', "el nk"))
        else:
            self.parts.append(f'<text class="note" x="{x}" y="{y}" fill="{color}" style="font-size:12.5px">{esc(text)}</text>')

    def save(self, path, png=True):
        with open(path, "w") as f:
            f.write(self.svg())
        if png:
            chrome = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
            if os.path.exists(chrome):
                out = path[:-4] + ".png"
                subprocess.run([chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                                f"--window-size={self.w},{self.h}", f"--screenshot={out}",
                                "file://" + os.path.abspath(path)], capture_output=True, timeout=60)


    def movie(self, outdir, step_dur=3.6, crop_h=None, caption_h=120, captions=None):
        """Write a HyperFrames index.html (1920x1080): the same drawing, revealed step by step."""
        crop_h = crop_h or self.h
        steps = sorted({int(g) for g in self.captions} | {0})
        svg = self.svg().replace(f'viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}"',
                                 f'viewBox="0 0 {self.w} {crop_h}" width="{self.w}" height="{crop_h}" id="dia"')
        scale = min(1920 / self.w, (1080 - caption_h) / crop_h)
        W, H = self.w * scale, crop_h * scale
        left = (1920 - W) / 2
        n = len(steps)
        total = 1.2 + n * step_dur + 2.0
        src = captions if captions is not None else self.captions
        caps = "".join(f'<div class="cap" id="cap{k}">{esc(src.get(k, ""))}</div>' for k in steps)
        html_doc = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="UTF-8"/><meta name="viewport" content="width=1920, height=1080"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1920px;height:1080px;overflow:hidden;background:#fbfcfe}}
#root{{position:relative;width:1920px;height:1080px;overflow:hidden;background:#fbfcfe}}
#stage{{position:absolute;left:{left:.1f}px;top:0;width:{W:.1f}px;height:{H:.1f}px}}
#stage svg{{width:100%;height:100%}}
.note{{display:none}}
#bar{{position:absolute;left:0;right:0;bottom:0;height:{caption_h}px;background:#1b2230}}
.cap{{position:absolute;left:96px;right:96px;top:0;height:{caption_h}px;display:flex;align-items:center;color:#fff;
  font:600 34px/1.25 -apple-system,'Segoe UI',Helvetica,Arial,sans-serif;opacity:0}}
.dot{{filter:drop-shadow(0 0 4px rgba(0,0,0,.35))}}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{total:.1f}" data-width="1920" data-height="1080">
  <div id="stage" class="clip" data-start="0" data-duration="{total:.1f}" data-track-index="1">{svg}</div>
  <div id="bar" class="clip" data-start="0" data-duration="{total:.1f}" data-track-index="2">{caps}</div>
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
const STEP = {step_dur}, T0 = 1.2, steps = {steps}, CROP = {crop_h};
const svg = document.getElementById("dia");
svg.querySelectorAll(".el").forEach(el => gsap.set(el, {{ opacity: 0 }}));
steps.forEach((k, i) => {{
  const t = T0 + i * STEP - (i === 0 ? 1.0 : 0);
  // Elements that start below the crop line (e.g. the story key strip) stay hidden in the clip.
  const els = [...svg.querySelectorAll('.el[data-step="' + k + '"]')].filter(el => el.getBBox().y < CROP);
  els.forEach((el, j) => {{
    const at = t + 0.1 + j * 0.22;
    tl.fromTo(el, {{ opacity: 0 }}, {{ opacity: 1, duration: 0.45, ease: "power2.out" }}, at);
    if (el.classList.contains("card")) tl.fromTo(el, {{ y: 10 }}, {{ y: 0, duration: 0.45, ease: "power2.out" }}, at);
    if (el.classList.contains("arrow")) {{
      const p = el.querySelector(".fp"), len = p.getTotalLength(), col = el.dataset.color;
      const dot = document.createElementNS("http://www.w3.org/2000/svg", "circle");
      dot.setAttribute("r", 6); dot.setAttribute("fill", col); dot.setAttribute("class", "dot"); dot.setAttribute("opacity", 0);
      svg.appendChild(dot);
      const o = {{ v: 0 }};
      const place = () => {{ const q = p.getPointAtLength(o.v * len); dot.setAttribute("cx", q.x); dot.setAttribute("cy", q.y); }};
      for (let r = 0; r < 2; r++) {{
        const s0 = at + 0.5 + r * 1.1;
        tl.set(dot, {{ attr: {{ opacity: 1 }} }}, s0);
        tl.fromTo(o, {{ v: 0 }}, {{ v: 1, duration: 1.0, ease: "power1.inOut", onUpdate: place }}, s0);
        tl.set(dot, {{ attr: {{ opacity: 0 }} }}, s0 + 1.0);
      }}
    }}
  }});
  tl.to("#cap" + k, {{ opacity: 1, duration: 0.35 }}, t + 0.05);
  if (i < steps.length - 1) tl.to("#cap" + k, {{ opacity: 0, duration: 0.25 }}, t + STEP - 0.3);
}});
window.__timelines = window.__timelines || {{}};
window.__timelines["main"] = tl;
</script>
</body>
</html>
"""
        os.makedirs(outdir, exist_ok=True)
        with open(os.path.join(outdir, "index.html"), "w") as f:
            f.write(html_doc)
        return total
