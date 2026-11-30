import sys; sys.path.insert(0, "_lab_tools/diagrams")
from kit import Diagram
OUT = "social-content/course-product/SESSION-00_the-story-of-atithi-hotels/diagrams/"

# ---------- the guest's journey
d = Diagram(1100, 620, "One guest, eight stops: the journey (Atithi Hotels)",
            "A guest taps Book Now and two seconds later sees Booking Confirmed. Every tool in the course sits on this road.")
stops = [
 ("1  Directory", "DNS (Sessions 5, 12)", "gray"), ("2  Roads, junctions", "internet, routers (5, 14)", "gray"),
 ("3  Campus main gate", "internet gateway (14)", "blue"), ("4  Marshal", "load balancer (11)", "blue"),
 ("5  Door guard", "security group, port 443 (5, 10, 14)", "blue"), ("6  Service truck", "the app in a container (21 to 25)", "green"),
 ("7  Records and warehouse", "database, object storage (12, 13)", "orange"), ("8  Control room", "monitoring (15, 26)", "purple"),
]
W, H = 235, 70
for i, (t, s, c) in enumerate(stops):
    row, col = divmod(i, 4)
    x = 24 + col * (W + 38); y = 110 + row * 150
    d.card(x, y, W, H, t, s, c)
    if col < 3:
        d.arrow([(x + W, y + H/2), (x + W + 38, y + H/2)], "")
d.arrow([(24 + 3*(W+38) + W/2, 110 + H), (24 + 3*(W+38) + W/2, 215), (24 + W/2, 215), (24 + W/2, 260)], "")
d.card(24, 370, 520, 64, "The question this answers", "traffic is 100 times higher and the site is slow: where do you look?", "red")
d.note(570, 395, "Start at the control room's screens, then the marshal,")
d.note(570, 419, "then the buildings, the trucks, and the records office.")
d.zone(24, 470, 1052, 100, "Colour key", "gray")
d.note(44, 516, "grey: the road  ·  blue: the campus (the landlord's buildings)  ·  green: a service truck")
d.note(44, 542, "orange: where data lives  ·  purple: the control room")
d.note(24, 600, "Session 31 walks this whole journey once, end to end. Session numbers are from ANALOGY_SESSION_MAP.md.", "#8a94a3")
d.save(OUT + "guest-journey.svg")

# ---------- the story map
d = Diagram(1100, 700, "One story for the whole course: Atithi Hotels",
            "You are building a hotel company. You rent buildings, design services at head office, and ship them to every building.")
d.card(24, 80, 1052, 56, "Foundation (Sessions 1, 2)", "why rent instead of build, what DevOps is, and an AI helper whose answers you always check", "gray")
d.zone(24, 160, 340, 270, "Zoom 1: inside one building", "blue")
d.note(44, 206, "Staff, rooms, locks, logbooks, a gate")
d.card(44, 222, 300, 44, "Linux, Bash", "Sessions 3 to 6, 5B", "blue")
d.card(44, 276, 300, 44, "Python for DevOps", "Session 7, the bridge to the campus", "blue")
d.note(44, 350, "A user, a permission and a service")
d.note(44, 374, "are all things inside one building.")
d.zone(380, 160, 340, 270, "Zoom 2: the rented campus", "green")
d.note(400, 206, "Buildings, wings, gates, a warehouse")
d.card(400, 222, 300, 44, "AWS", "Sessions 8 to 15", "green")
d.card(400, 276, 300, 44, "Terraform, Ansible", "Sessions 27 to 29", "green")
d.card(400, 330, 300, 44, "Azure, the second landlord", "Session 30", "green")
d.zone(736, 160, 340, 270, "Zoom 3: head office", "purple")
d.note(756, 206, "Blueprints, a workshop, trucks, a control room")
d.card(756, 222, 300, 44, "Git, GitHub, Jenkins", "Sessions 16 to 20", "purple")
d.card(756, 276, 300, 44, "Docker, Kubernetes", "Sessions 21 to 25", "purple")
d.card(756, 330, 300, 44, "Prometheus, Grafana", "Session 26", "purple")
d.card(756, 384, 300, 36, "GitOps (31B, optional)", "", "purple")
d.card(24, 450, 1052, 50, "Roads connect all three: the internet", "Sessions 5 and 14", "gray")
d.card(24, 515, 1052, 56, "Grand openings, and the assistant (Sessions 31 to 33)", "a full pipeline end to end, AI apps and MLOps, then AI on night duty", "red")
d.zone(24, 590, 1052, 80, "Words that always mean one thing", "orange")
d.note(44, 636, "building = server  ·  truck = container  ·  blueprint = code  ·  landlord = cloud provider  ·  staff = system users  ·  guest = end user")
d.note(44, 658, "Staff are not guests. A furnished building can be photocopied in minutes. Mrs. Mehta is the client: she asks, and receives the handover.")
d.save(OUT + "story-map.svg")
