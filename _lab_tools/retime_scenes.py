#!/usr/bin/env python3
"""Re-time the scene headers of every course script from its spoken words.

Rule (agreed 2026-11-30): scene length = spoken words / 125 words per minute (the measured pace of the
guide voice), plus 25 percent for visuals and pauses, plus 120 seconds of screen time for a lab scene.
Rounded to 5 seconds, minimum 20 seconds. Each episode starts at 00:00 and its scenes run back to back.

Usage:  retime_scenes.py [--apply] [SESSION_DIR ...]     (no --apply = report only)
"""
import glob, os, re, sys

WPM, PAD, LAB_SECONDS, STEP, MIN_S = 125.0, 1.25, 120, 5, 20
HDR = re.compile(r"^### \[(\d+):(\d+) – (\d+):(\d+)\] Scene (\d+): (.*)$")

def mmss(t):
    return f"{t // 60:02d}:{t % 60:02d}"

def retime(path, apply):
    lines = open(path).read().split("\n")
    out, scenes, cur = list(lines), [], None
    ep = 0
    for i, line in enumerate(lines):
        if line.startswith("# 📺 EPISODE"):
            ep += 1; cur = None
        m = HDR.match(line)
        if m:
            cur = {"i": i, "ep": ep, "n": int(m[5]), "title": m[6], "old": (int(m[1]) * 60 + int(m[2]), int(m[3]) * 60 + int(m[4])), "words": 0}
            scenes.append(cur); continue
        if cur is not None:
            if line.startswith("---") or line.startswith("# "):
                cur = None; continue
            if line.startswith("**[VISUAL") or line.startswith("**(Voiceover)") or line.startswith("###") or not line.strip():
                continue
            cur["words"] += len(line.split())
    t = {}
    old_total = new_total = 0
    for s in scenes:
        narr = s["words"] / WPM * 60
        dur = narr * PAD + (LAB_SECONDS if "lab" in s["title"].lower() else 0)
        dur = max(MIN_S, int(round(dur / STEP)) * STEP)
        start = t.get(s["ep"], 0); t[s["ep"]] = start + dur
        s["new"] = (start, start + dur)
        if apply:
            out[s["i"]] = f"### [{mmss(start)} – {mmss(start + dur)}] Scene {s['n']}: {s['title']}"
    old_eps = {}
    for s in scenes: old_eps[s["ep"]] = max(old_eps.get(s["ep"], 0), s["old"][1])
    if apply:
        open(path, "w").write("\n".join(out))
    return sum(old_eps.values()), sum(t.values()), scenes

def main(argv):
    apply = "--apply" in argv
    dirs = [a for a in argv if not a.startswith("--")]
    paths = [os.path.join(d, "02_script.md") for d in dirs] if dirs else sorted(glob.glob("social-content/course-product/SESSION-*/02_script.md"))
    to, tn, n = 0, 0, 0
    for p in paths:
        o, nw, sc = retime(p, apply)
        to += o; tn += nw; n += 4
        print(f"{os.path.basename(os.path.dirname(p))[:44]:44s} old {o/60:5.1f} min   new {nw/60:5.1f} min   ({len(sc)} scenes)")
    print(f"\nTOTAL old {to/3600:.1f} h   new {tn/3600:.1f} h   scripts {len(paths)}   {'APPLIED' if apply else 'dry run'}")

if __name__ == "__main__":
    main(sys.argv[1:])
