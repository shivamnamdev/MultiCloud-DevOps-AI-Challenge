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

def scene(out, base, title, spots, tags, pills, here, ellipses=False, dim=True):
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H+HEAD}" font-family="Helvetica,Arial,sans-serif">',
         f'<rect width="{W}" height="{H+HEAD}" fill="#111827"/>',
         f'<g transform="translate(0,{HEAD})"><image href="{uri(base)}" width="{W}" height="{H}"/>']
    if base == "city-base.png":  # cover the garbled sign the art model drew on the gate
        o.append('<g transform="rotate(-25 354 707)"><rect x="282" y="688" width="146" height="40" rx="6" fill="#facc15" stroke="#111827" stroke-width="3"/>'
                 '<text x="355" y="716" font-size="26" font-weight="bold" fill="#111827" text-anchor="middle">ATITHI</text></g>')
    if not dim:
        spots = []
    holes = "".join(f'<ellipse cx="{a}" cy="{b}" rx="{c}" ry="{d}" fill="black"/>' if ellipses else
                    f'<rect x="{a}" y="{b}" width="{c}" height="{d}" rx="28" fill="black"/>' for a, b, c, d in spots)
    o.append(f'<mask id="m"><rect width="{W}" height="{H}" fill="white"/>{holes}</mask>'
             + (f'<rect width="{W}" height="{H}" fill="#0b1020" opacity="0.62" mask="url(#m)"/>' if dim else ''))
    if not ellipses:
        o += [f'<rect x="{a}" y="{b}" width="{c}" height="{d}" rx="28" fill="none" stroke="#facc15" stroke-width="6"/>' for a, b, c, d in spots]
    o += [tag(*t) for t in tags] + [pill(*p) for p in pills]
    o.append('</g>')
    o.append(f'<text x="40" y="70" font-size="40" font-weight="bold" fill="#fff">{e(title)}</text>')
    if here:  # inset: where this sits in the Atithi city
        o.append(f'<svg x="1730" y="6" width="176" height="100" viewBox="0 0 {W} {H}"><image href="{uri("city-base.png")}" width="{W}" height="{H}"/>'
                 f'<ellipse cx="{here[0]}" cy="{here[1]}" rx="{here[2]}" ry="{here[3]}" fill="none" stroke="#dc2626" stroke-width="40"/></svg>')
        o.append(f'<text x="1715" y="66" font-size="24" fill="#cbd5e1" text-anchor="end">City mein yahan</text>')
    o.append('</svg>')
    render(out, "".join(o))


def render(out, markup):
    with tempfile.TemporaryDirectory() as d:
        svg, png = Path(d) / "s.svg", Path(d) / "s.png"
        svg.write_text(markup)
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

# ---- Sessions 04, 05B, 06, 07 ----
SHELF2 = (1450, 105, 430, 400); MEET = (1525, 495, 350, 265)
SAFE = (635, 750, 335, 290); GUARD = (945, 740, 190, 310)
S4 = "SESSION-04_linux-users-permissions-ssh/diagrams/"
SB = "SESSION-05B_linux-storage-web-server-and-security/diagrams/"
S6 = "SESSION-06_bash-scripting/diagrams/"
S7 = "SESSION-07_python-for-devops/diagrams/"

def col(x, y, *texts):
    return [(x, y + 70 * i, t) for i, t in enumerate(texts)]

scene(S4 + "scene-ep1.jpg", "hall-base.png", "S04 · Ep 1: Users, groups aur sudo", [GUARD],
      [(1040, 740, "ID aur access", B)],
      col(1400, 790, "useradd · passwd", "id · usermod -aG", "chage · usermod -L", "sudo · visudo"), HALL)
scene(S4 + "scene-ep2.jpg", "hall-base.png", "S04 · Ep 2: File permissions", [SAFE],
      [(802, 750, "Permissions", B)],
      col(1260, 790, "ls -l : rwx", "chmod · chown", "umask", "SUID · SGID · sticky"), HALL)
scene(S4 + "scene-ep3.jpg", "hall-base.png", "S04 · Ep 3: SSH keys", [DOOR],
      [(1457, 765, "Bahar se login: port 22", R)],
      col(1450, 470, "ssh-keygen -t ed25519", "ssh-copy-id · ssh", "PasswordAuthentication no", "sshd -T"), HALL)
scene(S4 + "scene-ep4.jpg", "hall-base.png", "S04 · Ep 4: Packages aur boot", [BENCH, SWITCH],
      [(295, 755, "Packages", G), (1238, 425, "Boot aur services", P)],
      [(720, 850, "apt update · install"), (720, 920, "dnf install"), (1238, 765, "firmware → GRUB → kernel"), (1238, 835, "systemd · get-default")], HALL)

scene(SB + "scene-ep1.jpg", "hall-base.png", "S05B · Ep 1: Nayi disk se mount tak", [SHELF],
      [(250, 62, "Disk aur filesystem", B)],
      col(720, 100, "lsblk · blkid", "fdisk · partprobe", "mkfs.ext4 · mount", "/etc/fstab · mount -a", "mkswap · swapon"), HALL)
scene(SB + "scene-ep2.jpg", "hall-base.png", "S05B · Ep 2: LVM, bina downtime jagah", [SHELF, SHELF2],
      [(250, 62, "Disk jodo", G), (1665, 105, "Volume badhao", P)],
      col(870, 100, "pvcreate · vgcreate", "lvcreate", "lvextend -r", "vgextend", "XFS shrink nahi hota"), HALL)
scene(SB + "scene-ep3.jpg", "hall-base.png", "S05B · Ep 3: Apache aur firewalld", [MEET, DOOR],
      [(1700, 495, "Web server: httpd", G), (1457, 765, "Darwaza: firewalld", R)],
      [(1230, 540, "dnf install httpd"), (1230, 610, "error_log · configtest"), (870, 850, "firewall-cmd --list-all"), (870, 920, "--permanent + --reload")], HALL)
scene(SB + "scene-ep4.jpg", "hall-base.png", "S05B · Ep 4: SELinux aur NAT", [LOCKERS, DOOR],
      [(892, 750, "Labels: SELinux", B), (1457, 765, "Andar-bahar: NAT", R)],
      [(660, 480, "getenforce · ls -Z"), (660, 550, "ausearch -m AVC"), (660, 620, "semanage · restorecon"), (1450, 540, "--add-masquerade"), (1450, 610, "--add-forward-port")], HALL)

scene(S6 + "scene-ep1.jpg", "hall-base.png", "S06 · Ep 1: Pehli script", [RECEPTION],
      [(240, 425, "Shell: ab script", B)],
      col(720, 460, "#!/usr/bin/env bash", "chmod u+x · ./info.sh", "$1 · $@ · $(date)", "> · >> · 2>&1 · |"), HALL)
scene(S6 + "scene-ep2.jpg", "hall-base.png", "S06 · Ep 2: Faisle aur loops", [GEARS],
      [(757, 440, "Dohrao aur faisla", P)],
      col(1230, 470, "if [ -f file ] · case", "-gt vs ==", "for · while read -r", "&& · ||"), HALL)
scene(S6 + "scene-ep3.jpg", "hall-base.png", "S06 · Ep 3: Safe script", [GAUGES],
      [(870, 55, "Health check", G)],
      col(870, 470, "set -euo pipefail", "trap · exit code", "local · main \"$@\"", "bash -x · shellcheck"), HALL)
scene(S6 + "scene-ep4.jpg", "hall-base.png", "S06 · Ep 4: cron aur backup", [GAUGES, SHELF2],
      [(870, 55, "Tay time: cron", G), (1665, 105, "Backup", P)],
      [(870, 470, "crontab -e · 0 2 * * *"), (870, 540, "flock -n"), (1620, 560, "tar -czf · tar -tzf"), (1620, 630, "find -mtime +7")], HALL)

scene(S7 + "scene-ep1.jpg", "hall-base.png", "S07 · Ep 1: Bash se Python tak", [RECEPTION],
      [(240, 425, "Python ki desk", B)],
      col(720, 460, "python3 -m venv .venv", "pip install", "requirements.txt", "raise SystemExit"), HALL)
scene(S7 + "scene-ep2.jpg", "hall-base.png", "S07 · Ep 2: JSON, YAML aur API", [SHELF, MEET],
      [(250, 62, "Files: pathlib", G), (1700, 495, "API se baat", P)],
      [(720, 140, "json.load · yaml.safe_load"), (720, 210, "Path.glob · with open"), (1200, 790, "requests.get(timeout=5)"), (1200, 860, "raise_for_status()")], HALL)
scene(S7 + "scene-ep3.jpg", "city-base.png", "S07 · Ep 3: boto3, Python se AWS", [(190, 270, 200, 170), (1055, 640, 440, 320)],
      [(330, 120, "Aapki script", P), (1055, 400, "AWS: EC2 instances", B)],
      [(520, 430, "boto3.client(\"ec2\")"), (1230, 840, "paginate · tags"), (1230, 910, "DryRun · waiter")], HALL, ellipses=True)
scene(S7 + "scene-ep4.jpg", "hall-base.png", "S07 · Ep 4: Bharosemand automation", [GAUGES, SHELF2],
      [(870, 55, "Report tool", G), (1665, 105, "Logs", P)],
      [(870, 470, "argparse · sys.exit"), (870, 540, "subprocess.run([...])"), (870, 610, "pytest"), (1620, 560, "logging"), (1620, 630, "try/except · retry")], HALL)

# ---- Session 08: one campus = one Availability Zone ----
S8 = "SESSION-08_aws-ec2-basics/diagrams/"
LEFT = (150, 390, 440, 330); RIGHT = (800, 635, 480, 335); GATE = (380, 705, 330, 265)

scene(S8 + "scene-ep1.jpg", "campus-base.png", "S08 · Ep 1: Account pehle surakshit karo", [GATE, LEFT],
      [(545, 970, "Account ka gate", R), (370, 390, "Andar ka sab: aapka", B)],
      [(900, 450, "root par MFA"), (900, 520, "root keys kabhi nahi"), (900, 590, "budget alert 80%"), (1500, 640, "AWS: hardware, bijli")], HALL)
scene(S8 + "scene-ep3.jpg", "campus-base.png", "S08 · Ep 3: Pehla EC2 instance", [LEFT],
      [(370, 390, "EC2 instance", B)],
      [(880, 420, "AMI · t3.micro"), (880, 490, "key pair · chmod 400"), (880, 560, "SG: 22 My IP, 80 sab"), (880, 630, "ssh -i key.pem ubuntu@IP")], HALL)
scene(S8 + "scene-ep4.jpg", "campus-base.png", "S08 · Ep 4: User data, metadata aur safai", [LEFT, RIGHT],
      [(370, 390, "user data se setup", G), (1040, 635, "wahi script, naya instance", G)],
      [(880, 400, "user data: sirf pehla boot"), (880, 470, "cloud-init-output.log"), (1500, 700, "IMDSv2: pehle token"), (1500, 770, "stop ≠ terminate"), (1500, 840, "bacha hua check karo")], HALL)

o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H+HEAD}" font-family="Helvetica,Arial,sans-serif">',
     f'<rect width="{W}" height="{H+HEAD}" fill="#fff"/><rect width="{W}" height="{HEAD}" fill="#111827"/>',
     '<text x="40" y="70" font-size="40" font-weight="bold" fill="#fff">S08 · Ep 2: Region aur Availability Zone</text>',
     f'<rect x="20" y="230" width="1880" height="640" rx="36" fill="#eef2ff" stroke="{B}" stroke-width="6"/>',
     tag(960, 230, "Region ap-south-1 (Mumbai) = ek sheher", B)]
for i, zone in enumerate("abc"):
    x = 45 + i * 620
    o.append(f'<rect x="{x}" y="360" width="590" height="350" rx="20" fill="#fff"/><image href="{uri("campus-base.png")}" x="{x+5}" y="368" width="580" height="329"/>')
    if zone == "a":
        o.append(f'<rect x="{x}" y="360" width="590" height="350" rx="20" fill="#0b1020" opacity="0.62"/>' + tag(x + 295, 535, "AZ down", R))
    o.append(tag(x + 295, 360, "AZ ap-south-1" + zone, R if zone == "a" else G))
o += [pill(650, 790, "app do AZ mein: chalti rahe"), pill(1330, 790, "har Region alag: selector dekho"),
      pill(960, 960, "Edge locations: CloudFront, user ke paas"),
      f'<text x="960" y="1060" font-size="34" fill="#111827" text-anchor="middle">Region chuno: latency · kanoon · daam</text></svg>']
render(S8 + "scene-ep2.jpg", "".join(o))

# ---- Session 09: the landlord's office = the AWS account (IAM) ----
S9 = "SESSION-09_aws-iam/diagrams/"
DESKS = (95, 225, 625, 360); KEYS = (105, 620, 475, 410); COUNTER = (660, 405, 460, 395)
BOARD = (1130, 40, 690, 575); LOG = (1140, 650, 600, 400)

scene(S9 + "scene-ep1.jpg", "account-base.png", "S09 · Ep 1: User, Group, Policy", [DESKS, BOARD],
      [(405, 170, "IAM users, ek group", B), (1475, 75, "Policy group par", G)],
      [(925, 100, "kaun ho: authentication"), (925, 170, "kya kar sakte ho?"), (925, 240, "(authorization)"),
       (860, 880, "simulator: allowed"), (860, 950, "ya implicitDeny")], None)
scene(S9 + "scene-ep2.jpg", "account-base.png", "S09 · Ep 2: Policy ka JSON", [BOARD],
      [(1475, 75, "Policy: JSON document", B)],
      [(925, 100, "Effect · Action"), (925, 170, "Resource · Condition"), (925, 270, "default: Deny"), (925, 340, "Deny sabse upar"),
       (1475, 650, "bucket ARN aur /* alag")], None)
scene(S9 + "scene-ep3.jpg", "account-base.png", "S09 · Ep 3: Roles aur temporary credentials", [COUNTER],
      [(890, 410, "STS: temporary pass", G)],
      [(925, 100, "trust policy: kaun"), (925, 170, "permissions: kya"), (860, 880, "ASIA key + expiry"), (860, 950, "server par key nahi")], None)
scene(S9 + "scene-ep4.jpg", "account-base.png", "S09 · Ep 4: Access keys aur leak", [KEYS, LOG],
      [(340, 625, "Access keys", R), (1440, 655, "CloudTrail: kya hua", P)],
      [(860, 860, "pehle Inactive"), (860, 930, "phir jaanch, delete"), (925, 100, "credential report"), (925, 170, "key code mein nahi")], None)

# ---- Session 10: disks, snapshots, images, scaling ----
S10 = "SESSION-10_aws-ec2-storage-and-scaling/diagrams/"
DISK = (55, 230, 545, 360); PHOTO = (625, 150, 305, 325); ARCHIVE = (1005, 35, 775, 570)
PLATE = (400, 615, 160, 250); THREE = (855, 550, 890, 495)

scene(S10 + "scene-ep1.jpg", "storage-base.png", "S10 · Ep 1: Instance type aur EBS", [DISK],
      [(180, 235, "EC2 instance", B), (440, 300, "EBS volume", G)],
      [(730, 640, "volume: usi AZ mein"), (730, 710, "blkid khaali, tab mkfs"), (730, 780, "fstab mein nofail"), (270, 950, "instance store: stop par gaya")], HALL)
scene(S10 + "scene-ep2.jpg", "storage-base.png", "S10 · Ep 2: Snapshot aur Elastic IP", [PHOTO, ARCHIVE, PLATE],
      [(775, 155, "snapshot lo", G), (1390, 60, "Snapshots: incremental", P), (480, 620, "Elastic IP", B)],
      [(775, 520, "restore karke jaancho"), (270, 950, "public IP badal sakta hai"), (270, 1020, "khaali IP bhi paisa")], HALL)
scene(S10 + "scene-ep3.jpg", "storage-base.png", "S10 · Ep 3: Custom AMI", [DISK, THREE],
      [(240, 235, "set-up instance", B), (1300, 560, "usi AMI se naye instance", G)],
      [(730, 530, "pehle safai, phir image"), (730, 640, "hostname image mein"), (730, 710, "jam jaata hai"), (270, 950, "deregister, phir"), (270, 1020, "snapshot delete")], HALL)
scene(S10 + "scene-ep4.jpg", "storage-base.png", "S10 · Ep 4: Launch Template aur ASG", [THREE],
      [(1300, 560, "Auto Scaling Group", G)],
      [(660, 560, "min 1 · max 2"), (660, 630, "CPU target 40%"), (660, 700, "mara to naya"), (660, 770, "do AZs mein"), (270, 950, "safai: group zero,"), (270, 1020, "phir delete")], HALL)

# ---- Session 11: the marshal at the gate = load balancer ----
S11 = "SESSION-11_aws-load-balancing/diagrams/"

scene(S11 + "scene-ep1.jpg", "campus-base.png", "S11 · Ep 1: Load balancer kyun", [GATE, LEFT, RIGHT],
      [(545, 970, "Load balancer", R), (370, 390, "instance A", B), (1040, 635, "instance B", B)],
      [(900, 420, "ek DNS naam"), (900, 490, "requests baantna"), (900, 560, "health check")], HALL)
scene(S11 + "scene-ep2.jpg", "campus-base.png", "S11 · Ep 2: ALB vs NLB", [GATE, LEFT, RIGHT],
      [(545, 970, "ALB: path padhta hai", R), (370, 390, "/api/*", B), (1040, 635, "/photos/*", P)],
      [(900, 420, "ALB: layer 7, HTTP"), (900, 490, "NLB: layer 4, TCP/UDP"), (900, 560, "NLB: static IP"), (1500, 760, "pehla match jeetta hai")], HALL)
scene(S11 + "scene-ep3.jpg", "campus-base.png", "S11 · Ep 3: Target group aur health check", [GATE, LEFT, RIGHT],
      [(545, 970, "443: ACM certificate", P), (370, 390, "healthy", G), (1040, 635, "unhealthy", R)],
      [(900, 420, "har 30 second jaanch"), (900, 490, "5 pass: healthy"), (900, 560, "2 fail: unhealthy"), (1500, 760, "Route 53: alias → ALB")], HALL)
scene(S11 + "scene-ep4.jpg", "campus-base.png", "S11 · Ep 4: ALB + ASG aur debugging", [GATE, LEFT, RIGHT],
      [(545, 970, "SG: andar sirf ALB se", R), (370, 390, "nginx band: 502", R), (1040, 635, "ASG ka naya instance", G)],
      [(900, 420, "502: jawab nahi mila"), (900, 490, "503: koi target nahi"), (900, 560, "504: der ho gayi"), (1500, 760, "health check type: ELB")], HALL)

# ---- Session 12: S3 and CloudFront (reuses the storage base) ----
S12 = "SESSION-12_aws-s3/diagrams/"

scene(S12 + "scene-ep1.jpg", "storage-base.png", "S12 · Ep 1: S3: bucket, object, key", [DISK, PHOTO],
      [(300, 235, "S3 bucket", B), (775, 155, "object: data + metadata", G)],
      [(730, 640, "key: rooms/101/front.jpg"), (730, 710, "folder nahi, prefix"), (730, 780, "poora object replace"), (270, 950, "sync --delete se pehle"), (270, 1020, "--dryrun")], HALL)
scene(S12 + "scene-ep2.jpg", "storage-base.png", "S12 · Ep 2: Classes, lifecycle, versioning", [DISK, ARCHIVE],
      [(300, 235, "Standard: roz ka data", B), (1390, 60, "Glacier: sasta, dheema", P)],
      [(730, 640, "30 din: Standard-IA"), (730, 710, "delete = delete marker"), (730, 780, "marker hata: file wapas"), (270, 950, "purane versions bhi"), (270, 1020, "expire karo")], HALL)
scene(S12 + "scene-ep3.jpg", "storage-base.png", "S12 · Ep 3: Access control", [DISK, PLATE],
      [(300, 235, "private bucket: 403", R), (480, 620, "presigned URL", G)],
      [(790, 640, "Block Public Access: on"), (790, 710, "Deny hamesha jeetta hai"), (790, 780, "http par: AccessDenied"), (270, 950, "link expire:"), (270, 1020, "Request has expired")], HALL)
scene(S12 + "scene-ep4.jpg", "storage-base.png", "S12 · Ep 4: Static site aur CloudFront", [DISK, THREE],
      [(300, 235, "private S3 origin", B), (1300, 560, "CloudFront edge locations", G)],
      [(730, 640, "OAC: sirf CloudFront"), (730, 710, "missing page: 403"), (730, 780, "naya page: invalidation"), (270, 950, "ACM: us-east-1"), (270, 1020, "safai: disable, phir delete")], HALL)

# ---- Session 00: the whole story (story word = real name) ----
S0 = "SESSION-00_the-story-of-atithi-hotels/diagrams/"
BOOKC = (95, 855, 190, 200); GATEC = (235, 610, 315, 275); HALLC = (645, 335, 830, 610)
TOWERC = (695, 25, 215, 400); WAREC = (1135, 125, 740, 530); OFFC = (65, 125, 590, 430)

scene(S0 + "scene-ep1.jpg", "city-base.png", "S00 · Ep 1: Ek guest ki yatra", [BOOKC, GATEC, HALLC, TOWERC, WAREC, OFFC],
      [(190, 855, "Directory = DNS", B), (390, 615, "Gate = internet gateway", B), (1060, 340, "Hall = VM, event = app", G),
       (805, 45, "Control room = monitoring", P), (1500, 130, "Warehouse = object storage", "#d97706"), (360, 130, "Records office = database", "#d97706")],
      [(1480, 1000, "ek guest, ek raasta"), (1480, 1060, "Marshal = load balancer"), (1000, 1060, "Book Now: DNS dobara nahi")], None, dim=False)

# Episode 2: two zoom levels side by side
o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H+HEAD}" font-family="Helvetica,Arial,sans-serif">',
     f'<rect width="{W}" height="{H+HEAD}" fill="#111827"/>',
     '<text x="40" y="70" font-size="40" font-weight="bold" fill="#fff">S00 · Ep 2: Ek hall aur kiraye ka campus</text>']
for i, (img, ttl, col, rows) in enumerate([
        ("hall-base.png", "Zoom 1: ek hall ke andar (Linux)", B,
         ["SSH + key: peechla darwaza", "shell: instruction desk", "ps, top: chalte kaam", "df -h: storeroom meter", "/var/log aur logrotate", "root, sudo: master key"]),
        ("campus-base.png", "Zoom 2: landlord ka campus (cloud)", G,
         ["Region, AZ: shehar, campus", "EC2, AMI, Auto Scaling", "Load balancer, RDS, S3", "VPC: public aur private", "IAM, CloudWatch, Lambda"])]):
    x = 15 + i * 950
    o.append(f'<rect x="{x}" y="{HEAD+75}" width="940" height="533" rx="22" fill="#fff"/>'
             f'<image href="{uri(img)}" x="{x+5}" y="{HEAD+80}" width="930" height="523"/>' + tag(x + 470, HEAD + 75, ttl, col))
    o += [pill(x + 470, HEAD + 685 + k * 68, r) for k, r in enumerate(rows)]
o.append('</svg>')
render(S0 + "scene-ep2.jpg", "".join(o))

VAULT = (225, 145, 270, 360); DESKSO = (0, 400, 700, 650); CONV = (570, 290, 920, 650)
INSP = (850, 670, 250, 300); VANO = (1215, 140, 690, 490)
scene(S0 + "scene-ep3.jpg", "office-base.png", "S00 · Ep 3: Head office: design se guest tak", [VAULT, DESKSO, CONV, INSP, VANO],
      [(360, 150, "Vault = Git, GitHub", P), (350, 405, "Designers: design = code", B), (1030, 295, "Conveyor = Jenkins pipeline", G),
       (975, 670, "Inspector = tests, DevSecOps", R), (1560, 145, "Van: stall design → halls", P)],
      [(1500, 720, "stall = container (Docker)"), (1500, 790, "coordinator = Kubernetes"), (1500, 860, "control room = Grafana"), (1500, 930, "Sessions 16 se 26")], None, dim=False)

scene(S0 + "scene-ep4.jpg", "campus-base.png", "S00 · Ep 4: Document se campus, aur Day 0", [LEFT, RIGHT, GATE],
      [(370, 390, "Ansible: hall tayaar", B), (1040, 635, "Ansible: har hall ek jaisa", B), (545, 970, "Terraform: campus", G)],
      [(900, 420, "Terraform: poora campus ek document"), (900, 490, "Azure: doosra landlord (S30)"), (900, 560, "AI assistant (S2, 32, 33)"),
       (1500, 760, "Grand opening: S31"), (1500, 830, "Day 0: accounts"), (1500, 900, "billing alert ON")], HALL)
