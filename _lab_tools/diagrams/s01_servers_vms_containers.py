"""Session 01 diagram: own servers, VMs, containers, and the cloud.

Version 2 story (2026-12-03). Real names only on the diagram; story words sit in a
separate key strip at the bottom. Moved out of linux_s01_s07.py.
Run from the course root:  python3 _lab_tools/diagrams/s01_servers_vms_containers.py
"""
import sys; sys.path.insert(0, "_lab_tools/diagrams")
from kit import Diagram

OUT = "social-content/course-product/SESSION-01_cloud-and-devops-foundations/diagrams/servers-vms-containers.svg"

d = Diagram(1100, 760, "Rent, do not build: servers, VMs and containers (Session 1)",
            "Three ways to run software. The cloud is the third: you rent the machines by the hour.")
d.zone(24, 80, 330, 330, "Your own server room", "gray")
d.card(50, 120, 280, 64, "One physical server", "bought, installed, powered", "gray")
d.card(50, 220, 280, 64, "One application", "mostly idle: over-provisioned", "orange")
d.arrow([(190, 184), (190, 220)], "")
d.note(50, 330, "Months and money before the first user.")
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
d.zone(24, 440, 1052, 150, "The cloud: the provider's data centers, rented by the hour", "purple")
d.card(50, 480, 220, 64, "Region", "a city", "purple")
d.card(330, 480, 260, 64, "Availability Zones", "separate data centers, own power", "purple")
d.card(650, 480, 200, 64, "Your VM", "launched, then deleted", "blue")
d.card(890, 480, 160, 64, "Billing alert", "set it on day one", "red")
d.arrow([(270, 512), (330, 512)], ""); d.arrow([(590, 512), (650, 512)], ""); d.arrow([(850, 512), (890, 512)], "")

# Separate key: story words -> real names (never mixed into the cards above)
d.zone(24, 612, 1052, 92, "In the story (Atithi Hotels, version 2): story word -> real name", "orange", dashed=True)
d.note(44, 656, "own building -> own data center and racks   ·   floor -> physical server   ·   soundproof walls -> hypervisor   ·   hall -> VM   ·   event team -> the VM's OS")
d.note(44, 680, "stall -> container   ·   landlord -> cloud provider   ·   city -> region   ·   separate campus -> Availability Zone   ·   booking a hall -> launching a VM")

d.note(24, 740, "From Session 1 guide: A1 to A4 and B1 to B4. Timings are from our own run; yours will differ.", "#8a94a3")
d.save(OUT)
