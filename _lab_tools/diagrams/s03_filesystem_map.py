"""Session 03 diagram: reaching a Linux VM, and the filesystem under /.

Version 2 story (pilot, 2026-12-03). The diagram itself uses real names only;
the story words sit in a separate key strip at the bottom, so the two never mix.
Run from the course root:  python3 _lab_tools/diagrams/s03_filesystem_map.py
"""
import sys; sys.path.insert(0, "_lab_tools/diagrams")
from kit import Diagram

OUT = "social-content/course-product/SESSION-03_linux-foundations/diagrams/filesystem-map.svg"

d = Diagram(1100, 700, "Inside one Linux VM: shell, kernel and the filesystem (Session 3)",
            "You reach the shell over SSH. The shell passes commands to the kernel. Everything on disk lives under one root, /.")

# Row 1: how you get in, and who does the work
d.card(24, 96, 170, 64, "Your laptop", "terminal", "gray")
d.card(250, 96, 190, 64, "Shell (bash)", "reads your command", "blue")
d.card(496, 96, 190, 64, "Kernel", "CPU, memory, disk, processes", "purple")
d.card(742, 96, 190, 64, "Hardware", "the VM's virtual devices", "gray")
d.arrow([(194, 128), (250, 128)], "ssh")
d.arrow([(440, 128), (496, 128)], "")
d.arrow([(686, 128), (742, 128)], "")
d.note(250, 186, "One distribution = this kernel + tools + a package manager (Ubuntu: apt; RHEL, Rocky: dnf).")

# Row 2: the filesystem tree
d.zone(24, 210, 1052, 330, "/   the root directory: one tree, no drive letters", "blue")
rows = [("/etc", "configuration files"), ("/home", "one directory per user"),
        ("/var/log", "log files"), ("/usr/bin  (/bin)", "programs; /bin -> usr/bin"),
        ("/tmp", "temporary files"), ("/root", "root user's home, not /"),
        ("/dev  /proc", "devices; live kernel info"), ("/opt  /srv  /mnt  /boot", "extras, served data, mounts, boot")]
for i, (t, s) in enumerate(rows):
    x = 50 + (i % 4) * 255; y = 258 + (i // 4) * 120
    d.card(x, y, 235, 70, t, s, "green" if i < 4 else "gray", mono=True)
d.note(50, 512, "Something broken? Read /var/log.  A setting to change? /etc.  Check it yourself: ls -l /  and  ls -la ~")

# Separate key: story words -> real names (never mixed into the cards above)
d.zone(24, 562, 1052, 92, "In the story (Atithi Hotels, version 2): story word -> real name", "orange", dashed=True)
d.note(44, 606, "hall -> VM   ·   event team -> Linux (the OS)   ·   event companies -> distributions   ·   core control office -> kernel   ·   instruction desk -> shell")
d.note(44, 630, "master almari -> /   ·   folders, kaagaz -> directories, files   ·   rulebook -> /etc   ·   logbook -> /var/log   ·   manager's folder -> /root")

d.note(24, 685, "Listings in the guide are from Ubuntu 24.04 in a container; your VM may differ in small ways. cp and mv overwrite without asking (C2).", "#8a94a3")
d.save(OUT)
