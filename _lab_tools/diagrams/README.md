# Course diagrams and clips

Our own drawings, made with `kit.py` (pure Python, no packages). One script per group of sessions; each script redraws its SVG and PNG (the PNG needs Google Chrome installed).

| Script | Draws |
|---|---|
| `story_s00.py` | the story map and the guest's journey (Session 0) |
| `linux_s01_s07.py` | Sessions 1 to 7 |
| `aws_s08_s15.py` | Sessions 8 to 15 |
| `git_ci_s16_s21.py` | Sessions 16 to 21 |
| `s25_atithi_on_k8s.py`, `s26_monitoring_stack.py` | Sessions 25 and 26 |
| `k8s_iac_s22_s33.py` | Sessions 22 to 24, 27 to 33 |
| `career_s34.py` | Session 34 |

Run from the course repo root: `python3 _lab_tools/diagrams/<script>.py`.

## Animated clips

Add `d.step(n, "caption")` before the elements that should appear at step n (step 0 is the intro), keep any note you want shown with `keep=True`, then run the script with `--movie`. It writes a HyperFrames project next to the diagram (`diagrams/clip-<name>/index.html`). Render it (1080p, silent, about 30 s):

```bash
cd <session>/diagrams/clip-<name>
npx hyperframes@0.9.19 check --json
npx hyperframes@0.9.19 render -o ../<name>-flow.mp4
```

`crop_h` sets how much of the drawing the clip shows. Anything that starts below that line (for example the version 2 story key strip) stays hidden in the clip and appears only in the static SVG and PNG. Keep every `keep=True` note short enough to stay inside the frame; `hyperframes check` reports a `text_box_overflow` error otherwise.

Hinglish captions (Roman script, English technical terms, like the course scripts) live in `captions_hi.py`; the same `--movie` run also writes a `clip-<name>-hi` project, rendered to `<name>-flow-hi.mp4`.

Clips so far: Session 0 (the guest's journey), 11 (load balancer failover), 14 (the VPC), 26 (monitoring stack), 31B (GitOps) and 34 (evidence to career pack). The `.mp4` files are git-ignored (see the repo's rule on large media); only the SVG, PNG, scripts and clip projects are committed.

Rules: draw only what the guide actually ran, say what was not tested in the footer, and never copy images from other sites.
