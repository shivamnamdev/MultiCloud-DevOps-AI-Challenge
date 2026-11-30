import sys; sys.path.insert(0, "_lab_tools/diagrams")
from kit import Diagram
from captions_hi import HI
OUT = "social-content/course-product/SESSION-00_the-story-of-atithi-hotels/diagrams/"

# ---------- the guest's journey
d = Diagram(1100, 620, "One guest, eight stops: the journey (Atithi Hotels)",
            "A guest taps Book Now and two seconds later sees Booking Confirmed. Every tool in the course sits on this road.")
stops = [
 ("1  Directory", "DNS (Sessions 5, 12)", "gray", "Stop 1, the directory. The guest looks up Atithi Hotels and gets an address. That is DNS."),
 ("2  Roads, junctions", "internet, routers (5, 14)", "gray", "Stop 2. The guest drives over public roads and junctions: the internet, and routers at every junction."),
 ("3  Campus main gate", "internet gateway (14)", "blue", "Stop 3. The campus main gate: the internet gateway, where the public road meets our campus."),
 ("4  Marshal", "load balancer (11)", "blue", "Stop 4. The marshal at the gate sends the guest to a building that is open and free. That is the load balancer."),
 ("5  Door guard", "security group, port 443 (5, 10, 14)", "blue", "Stop 5. The door guard checks the list and lets the guest in by door 443: a security group and a port."),
 ("6  Service truck", "the app in a container (21 to 25)", "green", "Stop 6. A service truck serves the guest: our application, running inside a container."),
 ("7  Records and warehouse", "database, object storage (12, 13)", "orange", "Stop 7. The truck fetches the booking from the records office, and the photos from the warehouse."),
 ("8  Control room", "monitoring (15, 26)", "purple", "Stop 8. The control room watches the whole visit on its screens. That is monitoring."),
]
d.step(0, "A guest taps Book Now. Two seconds later: Booking Confirmed. Those two seconds have eight stops.")
W, H = 235, 70
pos = []
for i, (t, s, c, cap) in enumerate(stops):
    row, col = divmod(i, 4)
    x = 24 + col * (W + 38); y = 110 + row * 150
    pos.append((x, y))
    d.step(i + 1, cap)
    d.card(x, y, W, H, t, s, c)
    if i > 0 and col > 0:
        px, py = pos[i - 1]
        d.arrow([(px + W, py + H/2), (x, y + H/2)], "")
    if i == 4:
        px, py = pos[3]
        d.arrow([(px + W/2, py + H), (px + W/2, 215), (x + W/2, 215), (x + W/2, y)], "")
d.step(9, "So when traffic is a hundred times higher and the site is slow, start at the control room, then the marshal, then buildings, trucks, records.")
d.card(24, 370, 520, 64, "The question this answers", "traffic is 100 times higher and the site is slow: where do you look?", "red")
d.note(570, 395, "Start at the control room's screens, then the marshal,", keep=True)
d.note(570, 419, "then the buildings, the trucks, and the records office.", keep=True)
d.zone(24, 470, 1052, 100, "Colour key", "gray")
d.note(44, 516, "grey: the road  ·  blue: the campus (the landlord's buildings)  ·  green: a service truck")
d.note(44, 542, "orange: where data lives  ·  purple: the control room")
d.note(24, 600, "Session 31 walks this whole journey once, end to end. Session numbers are from ANALOGY_SESSION_MAP.md.", "#8a94a3")
d.save(OUT + "guest-journey.svg")
if "--movie" in sys.argv:
    print("journey", d.movie(OUT + "clip-journey", step_dur=3.4, crop_h=460))
    print("journey hi", d.movie(OUT + "clip-journey-hi", step_dur=3.8, crop_h=460, captions=HI["journey"]))

# ---------- the story map
d = Diagram(1100, 760, "One story for the whole course: Atithi Hotels",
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
d.card(24, 580, 1052, 50, "The handover pack (Session 34)", "your handover notes become an evidence ledger, a resume a reader can check, a clean portfolio", "orange")
d.zone(24, 650, 1052, 80, "Words that always mean one thing", "orange")
d.note(44, 696, "building = server  ·  truck = container  ·  blueprint = code  ·  landlord = cloud provider  ·  staff = system users  ·  guest = end user")
d.note(44, 718, "Staff are not guests. A furnished building can be photocopied in minutes. Mrs. Mehta is the client: she asks, and receives the handover.")
d.save(OUT + "story-map.svg")
