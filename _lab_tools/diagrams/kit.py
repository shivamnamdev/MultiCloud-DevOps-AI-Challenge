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

    def zone(self, x, y, w, h, label, color="gray", dashed=False, tag=""):
        f, s, t = PAL[color]
        da = ' stroke-dasharray="7 5"' if dashed else ""
        self.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{f}" fill-opacity="0.55" stroke="{s}" stroke-width="1.6"{da}/>')
        self.parts.append(f'<text x="{x+14}" y="{y+22}" class="zl" fill="{t}">{esc(label)}</text>')
        if tag:
            self.parts.append(f'<text x="{x+w-14}" y="{y+22}" class="zt" text-anchor="end" fill="{t}">{esc(tag)}</text>')

    def card(self, x, y, w, h, title, sub="", color="white", mono=False):
        f, s, t = PAL[color]
        self.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#fff" stroke="{s}" stroke-width="1.8"/>')
        self.parts.append(f'<rect x="{x}" y="{y}" width="6" height="{h}" rx="3" fill="{s}"/>')
        cls = "tm" if mono else "ct"
        ty = y + (h/2 - 4 if sub else h/2 + 5)
        self.parts.append(f'<text x="{x+18}" y="{ty}" class="{cls}" fill="#1b2230">{esc(title)}</text>')
        if sub:
            self.parts.append(f'<text x="{x+18}" y="{y+h/2+14}" class="cs" fill="#5b6574">{esc(sub)}</text>')
        return (x, y, w, h)

    def arrow(self, pts, label="", color="#3a4658", dashed=False, lx=None, ly=None):
        """pts: list of (x,y) polyline points; arrowhead at the end."""
        d = " ".join(("M" if i == 0 else "L") + f"{x},{y}" for i, (x, y) in enumerate(pts))
        da = ' stroke-dasharray="6 4"' if dashed else ""
        self.arrows.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="2"{da} marker-end="url(#ah-{color[1:]})"/>')
        if label:
            if lx is None:
                a, b = pts[len(pts)//2 - 1], pts[len(pts)//2]
                lx, ly = (a[0]+b[0])/2, (a[1]+b[1])/2
            wlab = 7.0*len(label)+14
            self.arrows.append(f'<rect x="{lx-wlab/2}" y="{ly-11}" width="{wlab}" height="21" rx="10" fill="#fff" stroke="{color}" stroke-width="1.2"/>')
            self.arrows.append(f'<text x="{lx}" y="{ly+4}" class="al" text-anchor="middle" fill="{color}">{esc(label)}</text>')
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

    def note(self, x, y, text, color="#5b6574"):
        self.parts.append(f'<text x="{x}" y="{y}" class="nt" fill="{color}">{esc(text)}</text>')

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
