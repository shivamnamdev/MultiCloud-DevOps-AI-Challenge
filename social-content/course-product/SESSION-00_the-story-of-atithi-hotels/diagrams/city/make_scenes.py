"""Builds the per-episode pictures: base art (ComfyUI, no text) + highlight + labels added here.
Run: python3 make_scenes.py   (needs Google Chrome; writes SESSION-*/diagrams/scene-epN.jpg)"""
import base64, subprocess, tempfile
from html import escape as e
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
W, H, HEAD = 1920, 1088, 112
uri = lambda n: "data:image/png;base64," + base64.b64encode((HERE / n).read_bytes()).decode()

# station rectangles on hall-base.png: x, y, w, h
SHELF = (45, 62, 410, 385); GAUGES = (590, 55, 560, 345); LOGS = (820, 215, 490, 190)
RECEPTION = (40, 425, 400, 300); GEARS = (525, 440, 465, 300); SWITCH = (1060, 425, 355, 305)
BENCH = (75, 755, 440, 300); LOCKERS = (630, 750, 485, 290); DOOR = (1210, 765, 495, 285)
LOGDESK = (1130, 200, 185, 205)

def tag(x, y, text, colour):
    w = len(text) * 17 + 36
    return (f'<rect x="{x-w/2}" y="{y-27}" width="{w}" height="54" rx="12" fill="#fff" stroke="{colour}" stroke-width="5"/>'
            f'<text x="{x}" y="{y+10}" font-size="30" font-weight="bold" fill="{colour}" text-anchor="middle">{e(text)}</text>')

def pill(x, y, text):
    w = len(text) * 15.7 + 36
    return (f'<rect x="{x-w/2}" y="{y-27}" width="{w}" height="54" rx="27" fill="#facc15" stroke="#111827" stroke-width="3"/>'
            f'<text x="{x}" y="{y+9}" font-size="26" font-weight="bold" font-family="Menlo,monospace" fill="#111827" text-anchor="middle">{e(text)}</text>')

def scene(out, base, title, spots, tags, pills, here, ellipses=False):
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H+HEAD}" font-family="Helvetica,Arial,sans-serif">',
         f'<rect width="{W}" height="{H+HEAD}" fill="#111827"/>',
         f'<g transform="translate(0,{HEAD})"><image href="{uri(base)}" width="{W}" height="{H}"/>']
    if base == "city-base.png":  # cover the garbled sign the art model drew on the gate
        o.append('<g transform="rotate(-25 354 707)"><rect x="282" y="688" width="146" height="40" rx="6" fill="#facc15" stroke="#111827" stroke-width="3"/>'
                 '<text x="355" y="716" font-size="26" font-weight="bold" fill="#111827" text-anchor="middle">ATITHI</text></g>')
    holes = "".join(f'<ellipse cx="{a}" cy="{b}" rx="{c}" ry="{d}" fill="black"/>' if ellipses else
                    f'<rect x="{a}" y="{b}" width="{c}" height="{d}" rx="28" fill="black"/>' for a, b, c, d in spots)
    o.append(f'<mask id="m"><rect width="{W}" height="{H}" fill="white"/>{holes}</mask>'
             f'<rect width="{W}" height="{H}" fill="#0b1020" opacity="0.62" mask="url(#m)"/>')
    if not ellipses:
        o += [f'<rect x="{a}" y="{b}" width="{c}" height="{d}" rx="28" fill="none" stroke="#facc15" stroke-width="6"/>' for a, b, c, d in spots]
    o += [tag(*t) for t in tags] + [pill(*p) for p in pills]
    o.append('</g>')
    o.append(f'<text x="40" y="70" font-size="40" font-weight="bold" fill="#fff">{e(title)}</text>')
    # inset: where this sits in the Atithi city
    o.append(f'<svg x="1730" y="6" width="176" height="100" viewBox="0 0 {W} {H}"><image href="{uri("city-base.png")}" width="{W}" height="{H}"/>'
             f'<ellipse cx="{here[0]}" cy="{here[1]}" rx="{here[2]}" ry="{here[3]}" fill="none" stroke="#dc2626" stroke-width="40"/></svg>')
    o.append(f'<text x="1715" y="66" font-size="24" fill="#cbd5e1" text-anchor="end">City mein yahan</text></svg>')
    with tempfile.TemporaryDirectory() as d:
        svg, png = Path(d) / "s.svg", Path(d) / "s.png"
        svg.write_text("".join(o))
        subprocess.run([CHROME, "--headless", "--disable-gpu", "--hide-scrollbars", f"--window-size={W},{H+HEAD}",
                        f"--screenshot={png}", svg.as_uri()], capture_output=True, check=True)
        dest = ROOT / out
        dest.parent.mkdir(exist_ok=True)
        subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", "85", str(png), "--out", str(dest)],
                       capture_output=True, check=True)
    print(out)

HALL = (1055, 640, 440, 340)
B, G, R, P = "#2563eb", "#059669", "#dc2626", "#7c3aed"
S3 = "SESSION-03_linux-foundations/diagrams/"
S5 = "SESSION-05_linux-sysadmin-and-troubleshooting/diagrams/"

scene(S3 + "scene-ep1.jpg", "hall-base.png", "S03 · Ep 1: Linux kyun? Pehli command", [RECEPTION],
      [(240, 440, "Shell: aapki desk", B)],
      [(650, 480, "whoami · hostname"), (700, 550, "cat /etc/os-release"), (610, 620, "uname -r"), (640, 690, "apt · man · --help")], HALL)
scene(S3 + "scene-ep2.jpg", "hall-base.png", "S03 · Ep 2: Filesystem, / se shuru", [SHELF],
      [(250, 62, "Filesystem", B)],
      [(660, 100, "pwd · cd · ls -l"), (660, 175, "/etc : config"), (660, 250, "/var/log : logs"), (660, 325, "/home : users"), (660, 400, "/tmp : temporary")], HALL)
scene(S3 + "scene-ep3.jpg", "hall-base.png", "S03 · Ep 3: Core commands", [BENCH],
      [(295, 755, "Workbench: files", B)],
      [(740, 790, "mkdir · touch"), (700, 865, "cp · mv"), (760, 940, "rm · wildcard"), (720, 1015, "find · which")], HALL)
scene(S3 + "scene-ep4.jpg", "hall-base.png", "S03 · Ep 4: Text tools aur pipe", [(820, 215, 495, 190)],
      [(1065, 215, "Log padhna", B)],
      [(760, 470, "head · tail"), (1070, 470, "grep -n · grep -c"), (870, 545, "sort | uniq -c | sort -nr"), (880, 620, "> file · 2> errors")], HALL)

scene(S5 + "scene-ep1.jpg", "hall-base.png", "S05 · Ep 1: Server ki sehat", [GAUGES, GEARS],
      [(870, 55, "CPU · Memory · Disk", G), (755, 440, "Processes", P)],
      [(745, 362, "uptime · top"), (1040, 362, "free -h · df -h"), (755, 760, "ps · kill")], HALL)
scene(S5 + "scene-ep2.jpg", "hall-base.png", "S05 · Ep 2: Services aur logs", [SWITCH, (1450, 105, 430, 400)],
      [(1238, 425, "Services", G), (1665, 105, "Logs", P)],
      [(1238, 755, "systemctl status · enable --now"), (1238, 825, "nginx -t · restart"), (1665, 530, "journalctl -u · /var/log"), (1665, 600, "logrotate")], HALL)
scene(S5 + "scene-ep3.jpg", "city-base.png", "S05 · Ep 3: Guest hall tak kyun nahi pahunchta?",
      [(190, 930, 150, 140), (400, 720, 230, 170), (700, 880, 230, 150), (995, 810, 150, 150)],
      [(215, 1048, "Directory: DNS", B), (230, 560, "Gate aur raasta", G), (1060, 700, "Door: firewall, port", R)],
      [(215, 800, "dig"), (620, 900, "ip route · ping"), (1180, 975, "ufw · ss -tulpn"), (560, 545, "curl")], HALL, ellipses=True)
scene(S5 + "scene-ep4.jpg", "hall-base.png", "S05 · Ep 4: Troubleshooting ke paanch kadam", [GAUGES, SWITCH, (1450, 105, 430, 400)],
      [(870, 55, "df -h · top", G), (1238, 425, "systemctl status", G), (1665, 105, "journalctl", G)],
      [(290, 500, "1. Symptom saaf likho"), (290, 570, "2. Kya badla?"), (290, 640, "3. Logs aur metrics"),
       (310, 710, "4. Ek badlaav, test"), (310, 780, "5. Verify, likho"),
       (1000, 860, "./healthcheck.sh ; echo $?"), (1000, 930, "0 = OK · 1 = FAIL")], HALL)
