import sys; sys.path.insert(0, "_lab_tools/diagrams")
from kit import Diagram
B = "social-content/course-product/"

def flow(d, y, items, x0=24, w=160, h=64, gap=28, labels=None):
    """items: (title, sub, color); arrows between neighbours."""
    xs = []
    for i, (t, s, c) in enumerate(items):
        x = x0 + i * (w + gap); xs.append(x)
        d.card(x, y, w, h, t, s, c)
    for i in range(len(items) - 1):
        lab = labels[i] if labels else ""
        d.arrow([(xs[i] + w, y + h/2), (xs[i+1], y + h/2)], lab)
    return xs

# ---------- S01
# Moved to s01_servers_vms_containers.py (version 2 story, 2026-12-03).

# ---------- S02
d = Diagram(1100, 420, "A safe loop for AI help (Session 2)",
            "The assistant is fast and sometimes wrong. Every answer goes through the same checks before it touches a real system.")
flow(d, 110, [("1 Brief it", "role, context, task, format", "blue"), ("2 Grade it", "made-up flags? no answer?", "orange"),
              ("3 Dry-run", "see what it would do", "orange"), ("4 Review", "read the risky script", "purple"),
              ("5 Small step", "then the test", "green")], w=170, gap=45)
d.card(24, 250, 410, 64, "6 Real pull request", "a human reviews the change, then it merges", "green")
d.arrow([(879, 174), (879, 212), (229, 212), (229, 250)], "")
d.card(500, 250, 270, 64, "Wrong or unsure?", "go back to the brief", "red")
d.arrow([(500, 282), (434, 282)], "")
d.zone(800, 232, 276, 100, "Never paste", "red", dashed=True)
d.note(814, 285, "secrets, keys, customer data")
d.note(24, 372, "Tested in the guide: a made-up flag, the 137 exit code on a limit, a dry run, a risky script step by step, and the safe workflow as a real PR.")
d.note(24, 394, "Prompt injection (D2) is shown as a shape, not run against a real agent.", "#8a94a3")
d.save(B + "SESSION-02_ai-co-programmer-for-devops/diagrams/safe-ai-loop.svg")

# ---------- S03
# Moved to s03_filesystem_map.py (version 2 story pilot, 2026-12-03).

# ---------- S04
# Moved to s04_users_permissions_ssh.py (version 2 story, 2026-12-03).

def story_key(d, y, lines):
    """Separate key strip: story words -> real names, never mixed into the cards (version 2 story)."""
    d.zone(24, y, 1052, 30 + 24 * len(lines), "In the story (Atithi Hotels, version 2): story word -> real name", "orange", dashed=True)
    for k, t in enumerate(lines):
        d.note(44, y + 42 + 24 * k, t)

# ---------- S05
d = Diagram(1100, 640, "When the server is slow or the site is down (Session 5)",
            "Use the same five steps every time, then reach for the right tool for the layer you are looking at.")
flow(d, 90, [("1 Symptom", "write it down", "red"), ("2 What changed?", "ask first", "orange"), ("3 Read the logs", "they name the line", "blue"),
             ("4 Test ONE idea", "one change only", "purple"), ("5 Verify", "and write it down", "green")], w=170, gap=45)
d.zone(24, 200, 1052, 270, "Which layer? Then which tool", "gray")
d.card(50, 240, 320, 80, "CPU, memory, processes", "top  free  ps  kill (PID, PPID, STAT)", "blue")
d.card(390, 240, 320, 80, "Services and logs", "systemctl status  journalctl  nginx -t", "green")
d.card(730, 240, 320, 80, "The network", "ip a  ss -tlnp  ufw", "purple")
d.card(50, 350, 320, 80, "Zombie or orphan?", "two kinds of kill: TERM then KILL", "orange")
d.card(390, 350, 320, 80, "Example: restart fails", "one line in nginx.conf; nginx -t says which", "orange")
d.card(730, 350, 320, 80, "Static IP file", "checked, not applied (C2)", "orange")
story_key(d, 490, ["workforce, work desks, overflow room -> CPU, RAM, swap   ·   work order, token number -> process, PID   ·   shift supervisor -> systemd (PID 1)",
                   "always-on department -> service   ·   logbook folder -> /var/log   ·   directory -> DNS   ·   door guard -> firewall   ·   numbered door -> port"])
d.note(24, 622, "Health-check script in D1. A real VM was not used for this session, so timings and exact output will differ.", "#8a94a3")
d.save(B + "SESSION-05_linux-sysadmin-and-troubleshooting/diagrams/troubleshooting-method.svg")

# ---------- S05B
d = Diagram(1100, 720, "From raw disk to a usable mount: the storage stack (Session 5B)",
            "Each layer hides the one below. LVM lets you resize without moving data.")
xs = flow(d, 100, [("Disk", "raw, empty", "gray"), ("Partition", "type 8e for LVM", "blue"),
                   ("PV", "physical volume", "purple"), ("VG", "volume group: the pool", "purple")], w=225, gap=50)
d.card(24, 260, 225, 64, "LV", "logical volume", "purple")
d.card(299, 260, 225, 64, "Filesystem", "ext4 or xfs", "green")
d.card(574, 260, 225, 64, "Mount", "attach to a directory", "green")
d.card(849, 260, 227, 64, "/etc/fstab", "mounted at every boot", "orange")
d.arrow([(1051, 164), (1051, 214), (136, 214), (136, 260)], "")
d.arrow([(249, 292), (299, 292)], ""); d.arrow([(524, 292), (574, 292)], ""); d.arrow([(799, 292), (849, 292)], "")
d.zone(24, 380, 700, 170, "Resize rules we tested", "orange")
d.note(44, 430, "Grow: lvextend -r grows the filesystem too. Without -r only the LV grows.")
d.note(44, 456, "Shrink: ext4 only. XFS cannot shrink.")
d.note(44, 482, "Remove in order: unmount, LV, VG, PV.")
d.note(44, 508, "Test /etc/fstab before you reboot.")
d.card(760, 400, 316, 64, "Swap", "slower memory on disk, used when RAM is full", "red")
story_key(d, 570, ["raw storeroom -> disk   ·   walls -> partitions   ·   shelving -> file system   ·   joining it to a folder of the almari -> mount   ·   morning list -> /etc/fstab",
                   "pooled storeroom, its tiles, a section with movable partitions -> VG, extents, LV   ·   shelving that only grows -> XFS   ·   overflow room -> swap"])
d.note(24, 702, "Practice disks were loop devices in a container; the real Rocky 9.9 VM results are in D1b and D1c of the guide.", "#8a94a3")
d.save(B + "SESSION-05B_linux-storage-web-server-and-security/diagrams/storage-stack.svg")

# ---------- S06
d = Diagram(1100, 620, "A script that runs on its own (Session 6)",
            "A script is a file of commands. Make it safe, then let cron run it so nobody has to remember.")
flow(d, 100, [("cron", "runs it on schedule", "purple"), ("flock", "no second copy at once", "orange"),
              ("backup.sh", "set flags, trap, functions", "blue"), ("tar.gz", "in /tmp/backups", "green")], w=225, gap=50)
d.card(24, 230, 330, 80, "Safe script", "three flags and trap; quote your variables", "blue")
d.card(385, 230, 330, 80, "Decisions", "case, loops, && and ||, [[ ]]", "blue")
d.card(746, 230, 330, 80, "The ssh trap", "ssh inside while read eats stdin", "red")
d.zone(24, 350, 1052, 130, "Four cron traps we saw", "orange")
d.note(44, 396, "1  The shell is /bin/sh, not bash, and the working folder is your home.   2  A relative path (./data.txt) is not found.")
d.note(44, 424, "3  An unescaped % cuts the command short: write \\%F.   4  Output you do not redirect is lost when no mail is installed.")
d.note(44, 452, "Test the crontab first, then remove it: crontab -r.")
story_key(d, 500, ["instruction desk -> shell (bash)   ·   written slip -> script   ·   \"agar ye ho to\", \"har ek ke liye dohrao\" -> if/case, for/while   ·   timetable on the wall -> cron",
                   "dated box, opened once to check -> tar.gz, tar -tzf   ·   a separate storeroom -> another disk or cloud storage"])
d.note(24, 602, "Backup and cron were run for real in the guide (D1 to D3); the improved health check is C4.", "#8a94a3")
d.save(B + "SESSION-06_bash-scripting/diagrams/script-and-cron.svg")

# ---------- S07
d = Diagram(1100, 640, "The same routine work, in Python (Session 7)",
            "Where a Bash script stops being enough: a virtual environment, libraries, a report, retries, and a test.")
flow(d, 100, [("venv", "own library set", "gray"), ("requests", "HTTP health checks", "blue"),
              ("boto3", "talks to AWS", "purple"), ("report", "JSON or YAML", "green")], w=225, gap=50)
d.card(24, 230, 250, 80, "Reliable automation", "retry, logging, options", "blue")
d.card(290, 230, 250, 80, "pytest", "a test for your own tool", "green")
d.card(560, 230, 330, 80, "moto", "a fake AWS on your laptop, so no cost", "orange")
d.arrow([(725, 230), (725, 164)], "boto3 calls", color="#a35d00", dashed=True, lx=725, ly=197)
d.zone(24, 350, 1052, 100, "Two errors a beginner meets with boto3 (C2)", "red")
d.note(44, 396, "No region: NoRegionError. Region but no keys: NoCredentialsError. Environment variables win over the credentials file (we saw it).")
d.note(44, 424, "The third source, an instance role, was not tested.")
story_key(d, 470, ["operations officer -> Python   ·   filled-in forms -> JSON, YAML   ·   landlord's portal, phone line -> AWS console, AWS API   ·   the officer's phone -> boto3",
                   "\"kaun bol raha hai?\" -> credentials   ·   answer in pages -> pagination   ·   \"chalega?\" -> DryRun   ·   \"ho jaaye to batana\" -> waiter   ·   name slip on a hall -> tag"])
d.note(24, 622, "Run against moto only. Real AWS calls were not made in this session's lab.", "#8a94a3")
d.save(B + "SESSION-07_python-for-devops/diagrams/python-automation-and-tests.svg")
