# Atithi Hotels story, version 2 (DRAFT for the author's approval)

Status: **draft, not applied.** `ANALOGY_STORY.md` (version 1) stays the live story until this is approved. Nothing in any script, guide, diagram, clip or teleprompter has been changed.

Why a version 2: while studying Session 00 on 2026-12-02 the author found that the story must never change how things really work (the author's rule: "analogy shouldn't change the real idea or flow of how things actually work"). Two things in version 1 broke that rule or sat badly with it: the guest "taps Book Now and then looks up DNS", and the container as a *truck* (it implies something that moves; containers are never moved). The author then redesigned the hotel as a stack that matches real data-centre hardware.

## The new structure in one picture

```
Landlord's city ............. Region
  A separate campus ........ Availability Zone (a data centre, its own power)
    A building ............. A server rack
      A floor .............. A physical server
        A hall or room ..... A VM (an EC2 instance)
          The event team ... The operating system (outside company; Linux users and groups)
            The event ...... Our application / service
              A stall ...... A container
Lobbies, staircases, escalators, passages ... networking
```

Plain reading: Atithi Hotels does not own the tower. It books **halls** by capacity and purpose, an **outside event company's team** comes with each hall and runs it, and the **event** Atithi puts on is what the **guest** attends. Inside the event, **stalls** do one job each.

## Three groups of people (replaces "Staff are not guests")

| Group | Who they are | Real idea |
|---|---|---|
| **Atithi's staff** | Your own team, working at the landlord's office to book, release and manage halls and stalls | Cloud identities: IAM users and roles, RBAC, service accounts, access keys |
| **The event company's team** | An outside company's people who run each hall while Atithi uses it | The operating system's accounts: Linux users, groups, permissions, `root` |
| **Guests** | People who attend the event | End users of the website or app |

Rules:
- Guests never get any staff ID card.
- The learner is Atithi's engineer. In a hall, the learner is a *duty manager* who answers to the event team's rules (a `sudo` user), not a member of that company.
- **Two kinds of key (kept apart):** an access key or role opens the landlord's office (the cloud API). The SSH key pair opens the hall's own door, which the event team's system recognises.
- Kubernetes RBAC decides who may instruct the **expo coordinator** (Kubernetes). A service account is the identity badge a stall carries.

## Locked vocabulary (replaces "Words that always mean one thing")

| Word | Means | Never means |
|---|---|---|
| building | a server rack, the landlord's and usually invisible | a server |
| floor | a physical server | a disk or a storey of your own |
| hall | a VM | a physical server |
| event team | the operating system and its accounts | Atithi's staff |
| event | our application or service | a one-off calendar occasion (use "peak season" or "festival season" for load, "one-time set-up" for a Job) |
| stall | a container | anything that moves |
| campus | an Availability Zone (a data centre) | your private network |
| passages | the private network and its links (VPC, subnets, routes) | a physical place |
| landlord | the cloud provider | Atithi |
| blueprint | code | |
| guest | end user | |
| assistant | AI only | |

Removed words: **truck, food truck, courtyard, parking bay, depot as "truck depot"** and the old "building = server". Words not to bring in: kiosk, appliance, plant, machine.

## The two rules that stay, and the magic rule restated

1. **In this world, halls can be photocopied.** A set-up hall (a hall with its event team already briefed) can be cloned in minutes and released at no cost. This is the one "magic" rule behind cloud, containers and infrastructure as code.
2. **The landlord decides where your hall sits.** You choose the size and type of hall, never the floor or building. Other companies' halls share your floor, separated by soundproof walls (multi-tenancy; the hypervisor).
3. **The client rule is unchanged.** Mrs. Mehta states what she needs and receives the handover. Tickets and handover notes stay in plain technical English with no story words.

## The corrected guest journey (replaces "one guest's journey")

The guest **opens** the website. The order matters, and it is the real order:

1. The guest opens the site or app. The phone asks the directory (DNS) for Atithi's address **once** and remembers the answer for a while.
2. The request travels over public roads and junctions (internet, routers).
3. It reaches the campus main gate (internet gateway).
4. The marshal sends it to a hall that is open (load balancer with health checks).
5. The door guard checks the list and lets it in by door 443 (security group, port).
6. Inside the event, a stall serves the guest (the application in a container).
7. The stall reads and writes booking records in the records office (database) and fetches photos from the warehouse (object storage).
8. The reply travels back along the same path.

Then the guest taps **Book Now**. That is a **second request on the same path**: gate, marshal, door guard, stall. DNS is not asked again. The stall writes the booking to the records office and the guest sees "Booking Confirmed".

**The control room is a watcher, not a stop.** Monitoring sees the whole visit from the side; no request passes through it.

## Before and after, row by row

Rows not listed here are unchanged (Git, Jenkins, Prometheus and the "how services behave" tables keep their meaning; only the word *truck* becomes *stall*).

### Foundation (Sessions 1, 2)

| Concept | Version 1 | Version 2 |
|---|---|---|
| On-premise | Buy land and construct your own hotel | Build your own building: racks, floors, and your own hypervisor to carve halls |
| Cloud provider | Landlord who rents ready buildings | Landlord who rents ready **halls** by the hour; you never see the rack |
| Hypervisor | A building engineer splits a tower into independent hotels | The landlord's engineer splits a floor into soundproof halls; other companies' halls share it |
| IaaS | Rent an empty building | Book a bare hall; you bring the event team's choice and the event |
| PaaS | Rent a fully serviced banquet hall | A hall where the event team already runs a standard programme; you bring only your content |
| SaaS | Just book a room | Attend someone else's event |

### Linux, inside one hall (Sessions 3 to 6, 5B)

Zoom level 1 is now "inside one hall, run by the event team".

| Concept | Version 1 | Version 2 |
|---|---|---|
| Kernel | Core management office of the building | The event team's core control office; stalls share it |
| root | General manager with the master key | The event team's manager with the master key |
| sudo user | Duty manager borrowing the master key | **You**, the duty manager, allowed to borrow it with every use logged |
| System user | Uniformed service staff with one job | The event team's uniformed staff with one job |
| Packages (`yum`, `apt`) | Approved vendor catalogue | Each event company has its own catalogue and procedure: `yum`/`dnf` on one, `apt` on another |
| Distribution (Ubuntu, Amazon Linux) | (not covered) | Different event companies, each running events its own way |
| Disk, partition | Raw floor space and walls | Raw storage space and the walls that divide it (the word *floor* is now taken) |
| LVM | Banquet halls with movable walls | A pooled storeroom divided with movable partitions you can resize |
| SSH | Private staff entrance with a personal key | The hall's own back door; the event team's system recognises your key |
| Filesystem `/` (Session 3 pilot) | Main lobby; rooms and cupboards | The event team's one **master almari**: folders inside folders, papers at the end (rooms are now VMs and lobbies are networking) |
| Key directories (Session 3 pilot) | Staff quarters, admin office, logbook room, tool room, lost-and-found | Personal folders (`/home`), rulebook folder (`/etc`), logbook folder (`/var/log`), tools folder (`/usr/bin`), lost-and-found tray (`/tmp`), the manager's own folder (`/root`), switch panel (`/dev`), live status board (`/proc`) |

### AWS, the landlord's campus (Sessions 8 to 15)

| Concept | Version 1 | Version 2 |
|---|---|---|
| Region, AZ | A city, separate towers with independent power | A city, and separate campuses in it with independent power |
| EC2 instance | A rented building | A booked hall |
| Instance type | The building's size | Two things: the **size** (a meeting room for ten up to a ballroom) and the **purpose** (general hall, many-working-teams hall for compute, long-tables hall for memory, storage hall) |
| AMI | A furnished model hotel to photocopy | A hall with its event company already briefed and set up, ready to photocopy |
| Key pair | The building key | The hall's door key |
| Auto Scaling | Open extra identical buildings in wedding season | Book extra identical halls in festival season and release them after |
| IAM | Atithi's staff at the landlord's office | Same, and now explicitly the first of the three groups |
| VPC | Your gated campus | Your private network of passages, linking your halls **wherever they sit** (it is not a physical place) |
| Subnet | A wing | A set of passages inside one campus; public ones lead to the road-facing gate, private ones do not |
| Security group | Guard at a building door | Guard at a hall's door |
| NACL | Guard at a wing entrance | Guard at the entrance of a set of passages |
| Peering, VPN | Skywalk between two campuses | Skywalk between two private networks; a private tunnel from your old hotel |

### Docker, Kubernetes, monitoring (Sessions 21 to 26)

| Concept | Version 1 | Version 2 |
|---|---|---|
| Container | A sealed service truck | A **stall** inside the event: its own equipment and stock, plugged into the hall's power, following the event team's rules |
| VM vs container | Separate building vs a truck borrowing the building | A whole separate hall with its own event team vs a stall inside this hall |
| Image | Master truck design | The stall's master design |
| Dockerfile | Truck's fit-out sheet | The stall's set-up sheet |
| Registry | Depot holding truck designs | The supplier's catalogue of stall designs |
| Port mapping | Truck's serving window to a building door | The stall's serving window connected to a door of the hall |
| Volume | Locker room of the building | The hall's storeroom: stalls are replaceable, stock must outlive them |
| Pod | Parking bay holding a truck | A stall space holding one stall (or a tight pair) |
| Node | A building and its courtyard | A hall that hosts stalls |
| Cluster | All buildings under one command | All halls under one expo coordinator |
| Kubernetes | Operations command: "always keep 5 coffee trucks" | The **expo coordinator**: "always keep 5 coffee stalls running" |
| Namespace | Separate wings for dev, staging, production | Separate sections of the expo for dev, staging and production |
| Self-healing | A broken truck is replaced | A broken stall is swapped for an identical new one |
| Rescheduling | A truck is never driven to another building | A stall is never carried to another hall; a fresh one is set up from the catalogue |
| Resource limits | A hall's fire-code maximum | A stall's allotted table space and power |
| OOMKilled | The fire marshal clears an overcrowded hall | The marshal shuts a stall that took more table space than it was allotted |
| DaemonSet | One guard at every building entrance | One guard at the entrance of every hall |
| StatefulSet | Room 101 keeps its number | Stall 101 keeps its place and its records |
| Taints, affinity | The spa on the ground floor only | The cooking stalls only in the hall that has a kitchen |
| Hotel services | the reservations truck, the billing truck | the reservations stall, the billing stall |
| Frontend | Lobby display and booking kiosk screen | Lobby display and booking screen (no *kiosk*) |

One sentence to add once for isolation: "each stall works inside its own cordoned space, so one stall cannot see another's stock".

### Terraform, Ansible

| Concept | Version 1 | Version 2 |
|---|---|---|
| Terraform | Campus master plan; contractor builds it | Master plan for the **halls and passages** (and the rest of the campus); a contractor builds exactly what it says |
| Ansible | Setup crew that furnishes every building | Setup crew that briefs the event team and furnishes every hall the same way |
| Agentless | The crew enters by the staff entrance and leaves | The crew enters by the hall's back door (SSH) and leaves |

## What this changes elsewhere (not done yet)

| Area | Effect |
|---|---|
| `ANALOGY_STORY.md` | Replace with this once approved |
| `ANALOGY_SESSION_MAP.md` | Rewrite the story beat for each session |
| Scripts, guides, teleprompters | Across the scripts, guides and teleprompter texts, the words *building*, *truck*, *campus* and *wing* appear in about 96, 43, 48 and 76 files (the scripts alone contain about 520 mentions of *truck*). "Building" is inflated because it is also an ordinary verb ("building a pipeline"), so each hit needs a human read |
| Diagrams and clips | Redraw the story map and guest journey and re-render the clips; the other diagrams with story words need a check |
| Uploaded videos | 177 uploaded UNLISTED teleprompter videos say *truck* and *building*; they would be redone after the pause on teleprompters ends |

## Proposed order of work

1. Author reviews this draft and corrects it.
2. Rewrite Session 00 in the new wording, with the corrected journey and the decoder scene (story first, real names in a separate scene).
3. Pilot one Linux session (Session 3) in the new wording and let the author judge it while studying.
4. Only then update `ANALOGY_STORY.md` and roll out in module order.

## Open points for the author

- Is "stall" a good word for people who may not have seen an expo? (Alternative: booth.)
- Should the Linux sessions say "event team" every time, or only when the point is about the OS being an outside company's software?
- Does the learner stay "the duty manager" inside a hall, or do you want a different role?
