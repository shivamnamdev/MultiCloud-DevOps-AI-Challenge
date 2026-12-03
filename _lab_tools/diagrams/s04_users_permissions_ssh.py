"""Session 04 diagram: users and groups, permissions, and key-only SSH.

Version 2 story (Linux module roll-out, 2026-12-03). The diagram itself uses real
names only; the story words sit in a separate key strip at the bottom.
Run from the course root:  python3 _lab_tools/diagrams/s04_users_permissions_ssh.py
"""
import sys; sys.path.insert(0, "_lab_tools/diagrams")
from kit import Diagram

OUT = "social-content/course-product/SESSION-04_linux-users-permissions-ssh/diagrams/users-permissions-ssh.svg"

d = Diagram(1100, 730, "Users, permissions and SSH keys (Session 4)",
            "Who you are (user and groups), what you may do to a file (permissions), and how you get in (SSH key).")

# Left: users and permissions
d.zone(24, 80, 520, 470, "Users, groups and permissions", "blue")
d.card(50, 120, 220, 64, "user asha", "/etc/passwd, chage policy", "blue")
d.card(300, 120, 220, 64, "groups", "-aG adds, -G replaces", "purple")
d.arrow([(270, 152), (300, 152)], "")
d.card(50, 230, 470, 64, "Every file: user  group  others", "each with r w x  (r=4 w=2 x=1)", "green")
d.arrow([(160, 184), (160, 230)], ""); d.arrow([(410, 184), (410, 230)], "")
d.card(50, 330, 150, 80, "SUID", "runs as the owner", "orange")
d.card(215, 330, 150, 80, "SGID", "new files join the group", "orange")
d.card(380, 330, 140, 80, "sticky bit", "only owner deletes", "orange")
d.arrow([(285, 294), (285, 330)], "")
d.card(50, 440, 470, 64, "sudo", "root's power when needed, every use logged", "red")

# Right: SSH
d.zone(576, 80, 500, 470, "Key-only SSH login", "purple")
d.card(600, 130, 210, 80, "Your laptop", "id_ed25519 (600)", "gray")
d.card(850, 130, 200, 80, "Server: sshd", "port 22", "purple")
d.arrow([(810, 170), (850, 170)], "key", lx=830, ly=170)
d.card(850, 270, 200, 80, "~/.ssh", "keys 600, folder 700", "green")
d.arrow([(950, 210), (950, 270)], "checks")
d.card(600, 270, 210, 80, "Wrong modes?", "SSH refuses the key (C3)", "red")
d.card(600, 400, 450, 100, "A locked password does not lock the key", "usermod -L still allows key login. To stop a person: also remove their key.", "orange")

# Separate key: story words -> real names (never mixed into the cards above)
d.zone(24, 572, 1052, 104, "In the story (Atithi Hotels, version 2): story word -> real name", "orange", dashed=True)
d.note(44, 614, "event team's people -> users   ·   manager with the master key -> root   ·   duty manager (you) -> sudo user   ·   register, locked safe -> /etc/passwd, /etc/shadow")
d.note(44, 638, "home department, extra cards -> primary, secondary groups   ·   three-ring lock -> permissions   ·   default lock -> umask   ·   lost-and-found tray -> sticky bit")
d.note(44, 662, "hall's back door, number 22 -> SSH, port 22   ·   keypad -> password login   ·   the lock you can copy -> public key   ·   the key in your pocket -> private key")

d.note(24, 712, "Tested on Ubuntu 24.04 with localhost as the server. Switch passwords off only after a key login works, and check the real setting (C4).", "#8a94a3")
d.save(OUT)
