import sys; sys.path.insert(0, "_lab_tools/diagrams")
from kit import Diagram
from captions_hi import HI
OUT = "social-content/course-product/SESSION-00_the-story-of-atithi-hotels/diagrams/"

# ---------- the guest's journey (v2 story, 2026-12-02: real request order)
d = Diagram(1100, 700, "One guest's visit, in the real order (Atithi Hotels)",
            "Opening the site: DNS once, then the road to a stall. Book Now: a second request on the same path. The control room only watches.")
stops = [
 ("1  Directory", "DNS, asked once, then cached (5, 12)", "gray", "Stop 1, the directory. The phone asks DNS for the address once and remembers it for a while. That is caching."),
 ("2  Roads, junctions", "internet, routers (5, 14)", "gray", "Stop 2. The request travels over public roads and junctions: the internet, and routers at every junction."),
 ("3  Main gate", "internet gateway (14)", "blue", "Stop 3. The main gate of Atithi's passages: the internet gateway, one for the whole network, where the public road meets it."),
 ("4  Marshal", "load balancer (11)", "blue", "Stop 4. The marshal sends the request to a hall that is open and healthy. That is the load balancer."),
 ("5  Door guard", "security group, port 443 (10, 14)", "blue", "Stop 5. The door guard lets it in through the one open door: a security group, and port 443."),
 ("6  Stall, in the event", "app in a container, on a VM (8, 21-25)", "green", "Stop 6. Inside the hall the event is on, and a stall serves the guest: our app, in a container, on a VM."),
 ("7  Records, warehouse", "database, object storage (12, 13)", "orange", "Stop 7. The stall fetches data from the records office and the warehouse: database and object storage. The reply goes back the same way."),
]
d.step(0, "A guest opens Atithi Hotels on the phone. The request follows a real order, and Book Now comes later.")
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
        d.arrow([(px + W/2, py + H), (px + W/2, 220), (x + W/2, 220), (x + W/2, y)], "")
d.step(8, "Then the guest taps Book Now: a second request on the same path. DNS is not asked again. The booking is written to the database.")
d.card(24, 400, 235, 64, "Book Now", "a second request, later", "red")
d.arrow([(259, 432), (329, 432)], "", color="#d9534f", dashed=True)
d.note(340, 426, "Same path: roads, gate, marshal, guard, stall, records office.", keep=True)
d.note(340, 450, "The directory is not asked again. The stall writes the booking; the guest sees Booking Confirmed.", keep=True)
d.step(9, "The control room watches the whole visit from the side. Monitoring is not a stop: no request passes through it.")
x8 = 24 + 3 * (W + 38)
d.zone(x8, 252, W, 92, "8  Control room", "purple", dashed=True)
d.note(x8 + 14, 294, "monitoring (15, 26)", keep=True)
d.note(x8 + 14, 318, "watches from the side; not a stop", keep=True)
d.step(10, "Traffic 100 times higher and the site slow? Start with monitoring, then the load balancer, then servers and containers, then the database.")
d.card(24, 495, 520, 64, "The question this answers", "traffic is 100 times higher and the site is slow: where do you look?", "red")
d.note(570, 520, "Start with monitoring's screens, then the load balancer,", keep=True)
d.note(570, 544, "then the servers and containers, then the database.", keep=True)
d.zone(24, 580, 1052, 84, "Colour key", "gray")
d.note(44, 624, "grey: the road  ·  blue: the landlord's campus  ·  green: a stall in our event  ·  orange: where data lives  ·  purple, dashed: watches only  ·  red: Book Now")
d.note(24, 688, "Session 31 walks this whole visit once, end to end. Session numbers are from ANALOGY_SESSION_MAP.md.", "#8a94a3")
d.save(OUT + "guest-journey.svg")
if "--movie" in sys.argv:
    print("journey", d.movie(OUT + "clip-journey", step_dur=3.6, crop_h=580))
    print("journey hi", d.movie(OUT + "clip-journey-hi", step_dur=4.0, crop_h=580, captions=HI["journey"]))

# ---------- the story map (v2 story, 2026-12-02)
d = Diagram(1100, 800, "One story for the whole course: Atithi Hotels",
            "Atithi books halls in the landlord's buildings, an outside event team runs each hall, and guests come to Atithi's event.")
d.card(24, 80, 1052, 56, "Foundation (Sessions 1, 2)", "build your own building or book a hall by the hour; what DevOps is; an AI helper whose answers you always check", "gray")
d.zone(24, 160, 340, 270, "Zoom 1: inside one hall", "blue")
d.note(44, 206, "The event team: desk, ID cards, locks, logbooks")
d.card(44, 222, 300, 44, "Linux, Bash", "Sessions 3 to 6, 5B", "blue")
d.card(44, 276, 300, 44, "Python for DevOps", "Session 7, the bridge to the campus", "blue")
d.note(44, 350, "The event team is the operating system;")
d.note(44, 374, "different event companies are distributions.")
d.zone(380, 160, 340, 270, "Zoom 2: the landlord's campus", "green")
d.note(400, 206, "Halls, private passages, gates, a warehouse")
d.card(400, 222, 300, 44, "AWS", "Sessions 8 to 15", "green")
d.card(400, 276, 300, 44, "Terraform, Ansible", "Sessions 27 to 29", "green")
d.card(400, 330, 300, 44, "Azure, the second landlord", "Session 30", "green")
d.zone(736, 160, 340, 270, "Zoom 3: head office", "purple")
d.note(756, 206, "Blueprints, a workshop, stalls, a coordinator")
d.card(756, 222, 300, 44, "Git, GitHub, Jenkins", "Sessions 16 to 20", "purple")
d.card(756, 276, 300, 44, "Docker, Kubernetes", "Sessions 21 to 25", "purple")
d.card(756, 330, 300, 44, "Prometheus, Grafana", "Session 26", "purple")
d.card(756, 384, 300, 36, "GitOps (31B, optional)", "", "purple")
d.card(24, 450, 1052, 50, "Roads connect all three: the internet", "Sessions 5 and 14", "gray")
d.card(24, 515, 1052, 56, "Grand openings, and the assistant (Sessions 31 to 33)", "a full pipeline end to end, AI apps and MLOps, then AI on night duty", "red")
d.card(24, 580, 1052, 50, "The handover pack (Session 34)", "your handover notes become an evidence ledger, a resume a reader can check, a clean portfolio", "orange")
d.zone(24, 650, 1052, 124, "Words that always mean one thing", "orange")
d.note(44, 696, "building = server rack  ·  floor = physical server  ·  hall = VM  ·  event team = operating system  ·  event = our application  ·  stall = container")
d.note(44, 720, "landlord = cloud provider  ·  passages = VPC (a software network, not a place)  ·  blueprint = code  ·  expo coordinator = Kubernetes")
d.note(44, 744, "Atithi's staff = cloud identities (IAM)  ·  the event team's members = Linux users  ·  guest = end user  ·  Mrs. Mehta = the client")
d.save(OUT + "story-map.svg")
