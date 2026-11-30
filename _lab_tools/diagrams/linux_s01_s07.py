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
d = Diagram(1100, 640, "Rent, do not build: servers, VMs and containers (Session 1)",
            "Three ways to run software. The cloud is the third: you rent the machines by the hour.")
d.zone(24, 80, 330, 330, "Your own server room", "gray")
d.card(50, 120, 280, 64, "One physical server", "bought, installed, powered", "gray")
d.card(50, 220, 280, 64, "One application", "mostly idle: over-provisioned", "orange")
d.arrow([(190, 184), (190, 220)], "")
d.note(50, 330, "Months and money before the first guest.")
d.zone(385, 80, 330, 330, "Virtual machines", "blue")
d.card(410, 120, 280, 56, "Physical server", "", "gray")
d.card(410, 200, 280, 56, "Hypervisor", "divides one machine into many", "blue")
d.card(410, 280, 130, 64, "VM 1", "own full OS", "blue")
d.card(560, 280, 130, 64, "VM 2", "own full OS", "blue")
d.arrow([(550, 176), (550, 200)], ""); d.arrow([(475, 256), (475, 280)], ""); d.arrow([(625, 256), (625, 280)], "")
d.note(410, 372, "Boot: tens of seconds to minutes.")
d.zone(746, 80, 330, 330, "Containers", "green")
d.card(770, 120, 280, 56, "Host kernel", "one kernel, shared", "gray")
d.card(770, 200, 280, 56, "Container engine (Docker)", "", "green")
d.card(770, 280, 130, 64, "Container A", "app + libs", "green")
d.card(920, 280, 130, 64, "Container B", "app + libs", "green")
d.arrow([(910, 176), (910, 200)], ""); d.arrow([(835, 256), (835, 280)], ""); d.arrow([(985, 256), (985, 280)], "")
d.note(770, 372, "Start: 0.14 to 0.18 s on our Mac (measured).")
d.zone(24, 440, 1052, 150, "The cloud: somebody else's buildings, rented by the hour", "purple")
d.card(50, 480, 220, 64, "Region", "a city", "purple")
d.card(330, 480, 260, 64, "Availability Zones", "separate towers, own power", "purple")
d.card(650, 480, 200, 64, "Your VM", "rented, returned", "blue")
d.card(890, 480, 160, 64, "Billing alert", "set it on day one", "red")
d.arrow([(270, 512), (330, 512)], ""); d.arrow([(590, 512), (650, 512)], ""); d.arrow([(850, 512), (890, 512)], "")
d.note(24, 620, "From Session 1 guide: A1 to A4 and B1 to B4. Timings are from our own run; yours will differ.", "#8a94a3")
d.save(B + "SESSION-01_cloud-and-devops-foundations/diagrams/servers-vms-containers.svg")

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
d = Diagram(1100, 560, "The floor plan of one Linux building (Session 3)",
            "You reach the shell over SSH, then everything lives under one root, /. Learn where things are before you change them.")
d.card(24, 90, 170, 64, "Your laptop", "terminal", "gray")
d.card(250, 90, 190, 64, "Linux VM", "shell: bash", "blue")
d.arrow([(194, 122), (250, 122)], "ssh")
d.zone(24, 190, 1052, 330, "/  the root of the building", "blue")
rows = [("/etc", "settings, the admin office"), ("/home", "staff rooms, one per user"), ("/root", "the manager's room"), ("/var/log", "the logbooks"),
        ("/tmp", "lost and found"), ("/bin  /sbin  /usr", "the tools"), ("/dev  /proc", "live views of the machine"), ("/opt  /srv  /mnt", "extras, served files, mounts")]
for i, (t, s) in enumerate(rows):
    x = 50 + (i % 4) * 255; y = 240 + (i // 4) * 120
    d.card(x, y, 235, 70, t, s, "green" if i < 4 else "gray", mono=True)
d.note(50, 490, "Check it yourself: ls -l /  and  ls -a ~.  Careful: cp and mv overwrite without asking (C2).")
d.note(24, 545, "Listings in the guide are from Ubuntu 24.04 in a container; your VM may differ in small ways.", "#8a94a3")
d.save(B + "SESSION-03_linux-foundations/diagrams/floor-plan.svg")

# ---------- S04
d = Diagram(1100, 620, "Staff, locks and the SSH gate (Session 4)",
            "Who you are (user and groups), what the lock allows (permissions), and how you get in (SSH key).")
d.zone(24, 80, 520, 470, "Staff and locks", "blue")
d.card(50, 120, 220, 64, "user asha", "ID card, password policy", "blue")
d.card(300, 120, 220, 64, "groups", "-aG adds, -G replaces", "purple")
d.arrow([(270, 152), (300, 152)], "")
d.card(50, 230, 470, 64, "A file has three rings", "owner  group  others, each r w x", "green", mono=False)
d.arrow([(160, 184), (160, 230)], ""); d.arrow([(410, 184), (410, 230)], "")
d.card(50, 330, 150, 80, "SUID", "runs as the owner", "orange")
d.card(215, 330, 150, 80, "SGID", "new files join the group", "orange")
d.card(380, 330, 140, 80, "sticky bit", "only owner removes", "orange")
d.arrow([(285, 294), (285, 330)], "")
d.card(50, 440, 470, 64, "sudo", "a borrowed master key, every use logged", "red")
d.zone(576, 80, 500, 470, "The SSH gate", "purple")
d.card(600, 130, 210, 80, "Your laptop", "id_ed25519 (600)", "gray")
d.card(850, 130, 200, 80, "Server: sshd", "port 22", "purple")
d.arrow([(810, 170), (850, 170)], "key", lx=830, ly=170)
d.card(850, 270, 200, 80, "~/.ssh", "keys 600, folder 700", "green")
d.arrow([(950, 210), (950, 270)], "checks")
d.card(600, 270, 210, 80, "Wrong modes?", "SSH refuses the key (C3)", "red")
d.card(600, 400, 450, 100, "A locked password does not lock the key", "usermod -L still allows key login. To stop a person: also remove their key.", "orange")
d.note(24, 580, "Tested on Ubuntu 24.04 with localhost as the server. Switch passwords off only after a key login works, and check the real setting (C4).")
d.save(B + "SESSION-04_linux-users-permissions-ssh/diagrams/staff-locks-ssh.svg")

# ---------- S05
d = Diagram(1100, 520, "When the building is slow or the site is down (Session 5)",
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
d.note(24, 500, "Health-check script in D1. A real VM was not used for this session, so timings and exact output will differ.", "#8a94a3")
d.save(B + "SESSION-05_linux-sysadmin-and-troubleshooting/diagrams/troubleshooting-method.svg")

# ---------- S05B
d = Diagram(1100, 600, "From raw disk to a usable shelf: the storage stack (Session 5B)",
            "Each layer hides the one below. LVM lets you resize without moving data.")
xs = flow(d, 100, [("Disk", "raw floor space", "gray"), ("Partition", "walls (type 8e for LVM)", "blue"),
                   ("PV", "physical volume", "purple"), ("VG", "volume group: the pool", "purple")], w=225, gap=50)
d.card(24, 260, 225, 64, "LV", "logical volume: the hall", "purple")
d.card(299, 260, 225, 64, "Filesystem", "ext4 or xfs: the shelving", "green")
d.card(574, 260, 225, 64, "Mount", "the door to the corridor", "green")
d.card(849, 260, 227, 64, "/etc/fstab", "doors to open every morning", "orange")
d.arrow([(1051, 164), (1051, 214), (136, 214), (136, 260)], "")
d.arrow([(249, 292), (299, 292)], ""); d.arrow([(524, 292), (574, 292)], ""); d.arrow([(799, 292), (849, 292)], "")
d.zone(24, 380, 700, 170, "Resize rules we tested", "orange")
d.note(44, 430, "Grow: lvextend -r grows the filesystem too. Without -r only the LV grows.")
d.note(44, 456, "Shrink: ext4 only. XFS cannot shrink.")
d.note(44, 482, "Remove in order: unmount, LV, VG, PV.")
d.note(44, 508, "Test /etc/fstab before you reboot.")
d.card(760, 400, 316, 64, "Swap", "the slower overflow room when RAM is full", "red")
d.note(24, 580, "Practice disks were loop devices in a container; the real Rocky 9.9 VM results are in D1b and D1c of the guide.", "#8a94a3")
d.save(B + "SESSION-05B_linux-storage-web-server-and-security/diagrams/storage-stack.svg")

# ---------- S06
d = Diagram(1100, 520, "A written slip that runs itself (Session 6)",
            "A script is a slip of instructions. Make it safe, then give it a timetable so nobody has to remember.")
flow(d, 100, [("cron", "the timetable", "purple"), ("flock", "no second copy at once", "orange"),
              ("backup.sh", "set flags, trap, functions", "blue"), ("tar.gz", "in /tmp/backups", "green")], w=225, gap=50)
d.card(24, 230, 330, 80, "Safe slip", "three flags and trap; quote your variables", "blue")
d.card(385, 230, 330, 80, "Decisions", "case, loops, && and ||, [[ ]]", "blue")
d.card(746, 230, 330, 80, "The ssh trap", "ssh inside while read eats stdin", "red")
d.zone(24, 350, 1052, 130, "Four cron traps we saw", "orange")
d.note(44, 396, "1  The shell is /bin/sh, not bash, and the working folder is your home.   2  A relative path (./data.txt) is not found.")
d.note(44, 424, "3  An unescaped % cuts the command short: write \\%F.   4  Output you do not redirect is lost when no mail is installed.")
d.note(44, 452, "Test the timetable first, then remove it: crontab -r.")
d.note(24, 500, "Backup and cron were run for real in the guide (D1 to D3); the improved health check is C4.", "#8a94a3")
d.save(B + "SESSION-06_bash-scripting/diagrams/script-and-timetable.svg")

# ---------- S07
d = Diagram(1100, 560, "The same routine work, in Python (Session 7)",
            "Where the Bash slip becomes an officer with tests: a virtual environment, libraries, a report, retries, and a check.")
flow(d, 100, [("venv", "own library set", "gray"), ("requests", "HTTP health checks", "blue"),
              ("boto3", "talks to AWS", "purple"), ("report", "JSON or YAML", "green")], w=225, gap=50)
d.card(24, 230, 250, 80, "Reliable automation", "retry, logging, options", "blue")
d.card(290, 230, 250, 80, "pytest", "a test for your own tool", "green")
d.card(560, 230, 330, 80, "moto", "a fake AWS on your laptop, so no cost", "orange")
d.arrow([(725, 230), (725, 164)], "boto3 calls", color="#a35d00", dashed=True, lx=725, ly=197)
d.zone(24, 350, 1052, 100, "Two errors a beginner meets with boto3 (C2)", "red")
d.note(44, 396, "No region: NoRegionError. Region but no keys: NoCredentialsError. Environment variables win over the credentials file (we saw it).")
d.note(44, 424, "The third source, an instance role, was not tested.")
d.note(24, 520, "Run against moto only. Real AWS calls were not made in this session's lab.", "#8a94a3")
d.save(B + "SESSION-07_python-for-devops/diagrams/officer-and-tests.svg")
