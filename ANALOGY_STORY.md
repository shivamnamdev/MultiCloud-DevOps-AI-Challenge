# One story for the whole Multi-Cloud DevOps course

Every session in this course is taught as part of one story: you run a hotel company, **Atithi Hotels**, that does not own its buildings. It books halls from a landlord, an outside event team runs each hall, and Atithi puts on its event (the application) for guests. A head office designs the event's stalls and ships them to every hall.

- This file is the master story and the locked vocabulary. **Version 2, live from 2026-12-03** (piloted in Sessions 00 and 03; version 1 with buildings and trucks is in git history).
- [ANALOGY_SESSION_MAP.md](ANALOGY_SESSION_MAP.md) gives the story beat for each of the 34 numbered sessions (plus 05B, 16B and the optional 31B) in [SYLLABUS_BLUEPRINT.md](SYLLABUS_BLUEPRINT.md).

## Where the story is used (changed 2026-12-11, author's decision)

Technical lessons are **technical-first**: a real problem, then command, output and next step. No story scenes, no "Ab asli naam" decoder scenes, no analogy beside commands. Session 00 (the course map) keeps the story; elsewhere only the client's one-line ticket remains. Done so far: Sessions 03, 04, 05, 05B, 06, 07, 08, 09, 10, 11 and 12. The other sessions still use the older pattern until rewritten.

## The first rule: the story never changes how things really work

From the author, 2026-12-02: "Analogy shouldn't change the real idea or flow of how things actually work. Technicality should be maintained."

- Check the real sequence first (what happens, in what order, what is cached, what only watches). The story follows the real flow, never the other way round.
- **Story first, real names second, never mixed.** A story scene uses story words only. A separate "Ab asli naam" scene (or a separate key on a diagram) maps each story word to its real name. Teaching and lab scenes use real names only.
- If a comparison needs more than one sentence of explanation, drop it for that concept.

## The pictures

The whole course on one page, and the guest's journey that every session returns to. The editable sources are the `.svg` files next to the images, and `_lab_tools/diagrams/story_s00.py` redraws them.

![The Atithi Hotels story map: foundation, three zoom levels, roads, and the grand openings, with session numbers](social-content/course-product/SESSION-00_the-story-of-atithi-hotels/diagrams/story-map.png)

![The guest's journey: DNS once, then roads, gate, marshal, door guard, stall, records office and warehouse; Book Now as a second request; the control room watches from the side](social-content/course-product/SESSION-00_the-story-of-atithi-hotels/diagrams/guest-journey.png)

## The structure in one picture

```
Landlord's city ............. Region
  A separate campus ........ Availability Zone (a data centre, its own power)
    A building ............. A server rack (the landlord's; you never see it)
      A floor .............. A physical server
        A hall or room ..... A VM (an EC2 instance)
          The event team ... The operating system (an outside company; Linux users and groups)
            The event ...... Our application / service
              A stall ...... A container
Lobbies, staircases, escalators, passages ... networking
```

## The story in one telling

You are starting a hotel company called **Atithi Hotels**, from "Atithi Devo Bhava": the guest comes first, exactly as the end user does in software.

1. **The old way (on-premise).** You build your own building: racks, floors, your own engineer to split floors into halls, generators and guards. It takes months and a lot of money before the first guest arrives.
2. **The landlords (cloud).** Three giant landlords (AWS, Azure, GCP) own campuses in every major city. You book a **hall** by the hour, by size and purpose, and release it when you are done. You never choose the building or the floor.
3. **Inside one hall (Linux).** An empty hall does nothing. Each hall comes with an **event team** from an outside event company: a control office, an instruction desk, one master almari of folders, ID cards, locks and logbooks. That team is the operating system, and different event companies are different distributions.
4. **The campus (AWS services).** Your halls are linked by your own private **passages** (a software network, not a place), with a road-facing gate, door guards, a marshal who sends guests to an open hall, a warehouse and a records office.
5. **Head office (Git, Jenkins).** Designers write the blueprints of the event's stalls. A vault keeps every revision, and an automated workshop turns each revision into a finished stall design and delivers it.
6. **Stalls and the coordinator (Docker, Kubernetes, monitoring).** Inside the event, each job runs in a **stall**: its own equipment and stock, plugged into the hall's power, following the event team's rules. An **expo coordinator** keeps the right number of stalls running across all halls, and a control room watches everything.
7. **Building from documents (Terraform, Ansible, scripting).** You stop booking and setting up by hand. A master plan books halls and passages, and a setup crew briefs every event team and sets up every hall the same way.
8. **More landlords and an assistant (Azure, AI).** You expand to a second and third landlord. The business is the same and only the names change. A very well-read assistant joins every team.
9. **Grand openings (projects).** You open complete events end to end, using everything above.

## The three zoom levels

Every topic in the course lives at exactly one level. This is what stops the analogies from clashing.

| Zoom level | What you see | Course topics |
|---|---|---|
| **1. Inside one hall** | The event team, its control office and desk, the master almari of folders, ID cards, locks, logbooks | Linux, Bash |
| **2. The landlord's campus** | Halls, passages, gates, door guards, marshal, warehouse, records office, the landlord's office | AWS, Azure, GCP, Terraform, Ansible |
| **3. Head office and the expo** | Blueprints, vault, workshop, stalls, expo coordinator, control room | Git, Jenkins, Docker, Kubernetes, Prometheus/Grafana, AI |

Public roads connect all three: the internet.

## Three groups of people, and the client

| Group | Who they are | Real idea |
|---|---|---|
| **Atithi's staff** | Your own team, working at the landlord's office to book, release and manage halls and stalls | Cloud identities: IAM users and roles, RBAC, service accounts, access keys |
| **The event team** | An outside company's people who run each hall while Atithi uses it | The operating system's accounts: Linux users, groups, permissions, `root` |
| **Guests** | People who attend the event | End users of the website or app |

- Guests never get any staff ID card. They arrive by road, are served and leave.
- The learner is Atithi's engineer. Inside a hall, the learner is a **duty manager** who follows the event team's rules (a `sudo` user), not a member of that company. `root` is the event team's manager with the master key.
- **Two kinds of key, kept apart:** an access key or role opens the landlord's office (the cloud API). The SSH key pair opens the hall's back door, which the event team's system recognises.
- Kubernetes RBAC decides who may instruct the expo coordinator. A service account is the identity badge a stall carries.
- **The client is none of these (added 2026-11-25).** Mrs. Mehta, the owner of Atithi Hotels, states what the business needs and receives the handover. She appears only in the client brief (Session 00) and in the one-line "Client asks" of a ticket. Tickets, "Done when" checks and handover notes are written in plain technical English with no story words. Details: `CLIENT_BRIEF_DRAFT.md`.

## Two rules of this world

1. **In this world, halls can be photocopied.** A set-up hall (its event team already briefed) can be cloned in minutes and released at no cost. This is the one "magic" rule behind cloud, containers and infrastructure as code. Real buildings do not copy themselves; software does, and it is worth saying aloud once.
2. **The landlord decides where your hall sits.** You choose the size and type of hall, never the floor or the building. Other companies' halls share your floor, separated by soundproof walls (multi-tenancy, the hypervisor).

## Locked vocabulary

| Word | Means | Never means |
|---|---|---|
| building | a server rack, the landlord's and usually invisible | a server |
| floor | a physical server | a disk, or a storey of your own |
| hall | a VM | a physical server |
| event team | the operating system and its accounts | Atithi's staff |
| event | our application or service | a one-off calendar occasion (use "festival season" for load, "one-time set-up" for a Job) |
| stall | a container | anything that moves |
| campus | an Availability Zone (a data centre) | your private network |
| passages | the private network and its links (VPC, subnets, routes) | a physical place |
| master almari, folder, kaagaz | `/`, a directory, a file | a hall or a room |
| landlord | the cloud provider | Atithi |
| blueprint | code | |
| guest | end user | |
| assistant | AI only | |
| concierge | Ingress only | |

Removed from version 1: **truck, food truck, courtyard, parking bay, truck depot, truck park**, building = server, tower = Availability Zone, wing = subnet, room = directory, main lobby = `/`. Words not to bring in: kiosk, appliance, plant, machine.

## The map, module by module

### Foundation (sessions 01–02)

| Concept | In the story |
|---|---|
| On-premise | Building your own building: racks, floors, and your own engineer to carve halls |
| Cloud provider | A landlord who rents ready **halls** by the hour; you never see the rack or the floor |
| Virtualization, hypervisor | The landlord's engineer splits one floor into soundproof halls; other companies' halls share the floor |
| IaaS | Book a bare hall: you choose the event team and bring the event |
| PaaS | A hall where the event team already runs a standard programme; you bring only your content |
| SaaS | Attend someone else's event |
| VM vs container (first look) | A whole hall with its own event team vs a stall inside a hall, using the hall's power |
| Dev vs Ops | Designers at head office vs the people running the events, blaming each other |
| DevOps | One team, with a conveyor from head office to the halls and guest feedback flowing back |
| AI co-programmer | A well-read assistant beside every designer and operator; fast, but its work is always reviewed |
| Prompt engineering | How to brief that assistant: role, context, task, format |

### Roads and doors: networking basics (used everywhere)

| Concept | In the story |
|---|---|
| Internet | Public roads |
| IP address | The address that reaches one hall |
| DNS | The directory that turns Atithi's name into an address; asked once, and the answer is remembered for a while (cache) |
| Routers, hops | Junctions on the way |
| Port | A numbered door of the hall (22 the back door, 80 the public door, 443 the secured public door) |
| SSH | The hall's own back door; the event team's system recognises your key |
| Firewall | The guard at a hall's door with a list of who may enter |
| NAT / masquerade | All outgoing letters carry one public address; the dispatch desk remembers who sent what (the same desk as the NAT gateway in the cloud sessions) |
| Port forwarding | The operator at the gate passing a caller on door 22 to the right hall inside |

### Linux: inside one hall (sessions 03–06, including 05B)

| Concept | In the story |
|---|---|
| Operating system | The event team: an outside company's team that runs the hall |
| Distribution (Ubuntu, Amazon Linux, Rocky) | Different event companies, each running events its own way |
| Kernel | The event team's core control office: power, lights, AC and storage; nobody touches the machinery directly; stalls share it |
| Shell, commands | The instruction desk, where you write instructions in the house language |
| root | The event team's manager with the master key |
| sudo user | **You**, the duty manager, allowed to borrow the master key with every use logged |
| System user (e.g. `apache`) | The event team's uniformed staff with one job, who never log in as people |
| `/etc/passwd`, `/etc/shadow` | The team's staff register, and the locked safe of key codes |
| Groups (primary, secondary) | Home department, plus extra department access cards |
| Password policy (`chage`) | ID card expiry and renewal rules |
| `/`, directories and files | The team's one master almari: folders inside folders, papers (kaagaz) at the end |
| Directory layout | Personal folders (`/home`), rulebook folder (`/etc`), logbook folder (`/var/log`), tools folder (`/usr/bin`), lost-and-found tray (`/tmp`), the manager's own folder (`/root`), switch panel (`/dev`), live status board (`/proc`) |
| Permissions `rwx` for user/group/others | Each lock has three rings (owner, department, everyone) and three rights (look, change, operate) |
| umask | The default lock setting on every new folder |
| SUID | A tool stamped with the owner's seal: whoever uses it acts with the owner's authority for that one job (changing your own key code) |
| SGID | Whatever is placed in a department folder belongs to the department |
| Sticky bit (`/tmp`) | The shared lost-and-found tray: anyone can leave things, only the owner can remove their own |
| Process, PID, parent/child | A work order in progress, its token number, a supervisor delegating |
| Zombie, orphan | A finished work order nobody collected; a work order taken over by the shift supervisor when its own supervisor left |
| SIGTERM, SIGKILL | A hand on the shoulder ("wrap up"); removed from the desk on the spot |
| Services, `systemd` | Always-on departments, and the shift supervisor who starts them in order |
| Boot process | The morning opening routine: power check, pick the playbook, the control office wakes, the supervisor opens departments |
| Logs, `logrotate` | Logbooks in the logbook folder, written by two clerks (rsyslog: plain notebooks; journald: a sealed binder read through `journalctl`), and archiving old registers weekly |
| Packages (`apt`, `dnf`/`yum`) | Each event company's own supply catalogue and procedure |
| CPU / RAM / swap | Workforce / work desks / a slower overflow room when desks are full |
| Disk, partition | Raw storage space, and the walls that divide it |
| File system (`ext4`, `xfs`) | The shelving system that makes an empty storeroom usable |
| Mount, `/etc/fstab` | Attaching a storeroom to a folder of the master almari; the "attach these every morning" list |
| LVM | A pooled storeroom divided with movable partitions you can resize |
| firewalld zones | The door guard's security levels, chosen by the road a visitor came by (interface or source); `block` says "sorry", `drop` stays silent; two diaries: today only (runtime) and permanent (applied on `--reload`) |
| SELinux | A second security layer: staff and folders both wear labelled badges, and the labels must match even if you hold the key |
| Apache `httpd` | The front-of-house service that serves visitors on door 80 |
| Bash script, cron | A written slip of instructions for the desk; a routine on a timetable |

### AWS: the landlord's campus (sessions 08–15)

| Concept | In the story |
|---|---|
| Region, Availability Zone | A city, and separate campuses in it with independent power |
| Edge location | A small pickup counter in many cities, so guests collect a brochure close to home |
| EC2 instance | A booked hall |
| Instance type | The hall's **size** (a meeting room for ten up to a ballroom) and **purpose** (general hall; many-working-teams hall for compute; long-tables hall for memory; storage hall) |
| AMI | A hall with its event company already briefed and set up, ready to photocopy |
| Key pair | The hall's door key, handed over when you book |
| User data, instance metadata (IMDSv2) | A slip handed to the event team at the hall's first opening; an info board inside the hall that answers only people inside, after a fresh token, and also holds the hall's duty badge |
| Stop / terminate, public IP | Closing the hall for now (its storeroom still paid, a new road address on reopening) / releasing the booking |
| Pricing models | Booking by the hour; a long commitment at lower rent; spare halls at a discount that the landlord can take back with two minutes' notice (Spot); a whole floor only for you (Dedicated Host = one physical server) |
| EBS, snapshot | An attachable storeroom that outlives the hall; a photograph of its contents |
| Instance store | A cupboard built into the hall's wall, emptied when the hall closes |
| Elastic IP | An engraved address plate Atithi owns and can move between halls; still charged when unused |
| Launch template, instance refresh | The booking recipe; swapping halls to a new version a few at a time |
| Auto Scaling | Booking extra identical halls in festival season and releasing them after |
| Load balancer, health checks | The marshal at the main gate who sends guests only to halls that answer "we are open" |
| IAM users, groups, policies | Atithi's staff at the *landlord's* office, and written permission letters |
| IAM role | A temporary duty badge that a person or a hall can wear |
| Root account, MFA | The owner who signed with the landlord; a second lock |
| S3 bucket, object | An endless off-site warehouse, and labelled boxes in it (you store things there, you do not live there) |
| S3 static website | A warehouse with a display window: brochures shown with no staff on duty |
| Storage classes, lifecycle, versioning | Cheaper godowns at the back of the same warehouse (the label stays, only the shelf changes); a recipe on the wall the supervisor runs daily; older copies kept under each box, and a "removed" tag instead of throwing it away |
| Block Public Access, bucket policy, presigned URL | A big safety switch above everything; a letter pinned on the warehouse door; a link that works for five minutes |
| CloudFront, OAC, TTL | Brochure stands in many cities that fetch a copy on the first request; the stands' special pass that the warehouse door accepts; each copy's expiry date |
| RDS | A records office run by the landlord's professionals: backups and standby copies handled for you |
| SQL vs NoSQL, transaction, constraints | A ruled ledger with fixed columns vs a cabinet of loose forms; both steps or none; rules printed at the top of each page |
| Endpoint, PITR, Multi-AZ, read replica | The office's name plate; nightly copies plus a logbook of every line, to rewind to any moment (restored as a new office); a standby ledger in another campus, written at the same moment; photocopies for reading, a few seconds behind |
| VPC, CIDR | Your private network of passages linking your halls **wherever they sit** (not a physical place), and the range of addresses allotted to it |
| Public / private subnet | A set of passages inside one campus that leads to the road-facing gate / one that leads only inside |
| Internet gateway, route table | The main gate of Atithi's passages, one for the whole network and every campus; direction boards in each set of passages |
| NAT gateway | The dispatch desk that lets back halls send couriers out while no outsider can come in |
| Security group / NACL | The guard at a hall's door (remembers who went out) / the guard at the entrance of a set of passages (checks both ways, numbered rules) |
| Peering, VPN | A skywalk between two private networks; a private tunnel from your old building |
| Gateway endpoint, bastion, Session Manager | A free private corridor from inside passages to the warehouse; a guarded gatehouse on road-facing passages; the landlord's escort service, with no door at all |
| CloudWatch, alarms | The landlord's meters and CCTV; an alarm that phones the manager |
| CloudWatch agent, Logs Insights, metric filter | Atithi's own meter box inside a hall that sends its readings to the landlord (not "meter reader": that is Prometheus, Session 26); searching all recordings at once; a counter that clicks on one word |
| Lambda | An on-call freelancer who appears when a bell rings, does one job and leaves; paid per job |
| Execution role vs resource policy, DLQ, EventBridge | The freelancer's duty badge vs the bell's list of who may ring it; the failed-jobs tray; the central bell desk with a timetable (in UTC) and "when this happens" rules |
| SNS / SQS | A public-address announcement / a token queue so no request is lost |

Linux users versus IAM users now make sense: one is the **event team** inside a hall, the other is **Atithi's staff** at the landlord's office, who can book or release halls.

### Git, GitHub, Jenkins: head office (sessions 16–20)

| Concept | In the story |
|---|---|
| Code | Blueprints of the event's stalls and services |
| Git, commit | The **revision book** (not "register": the staff register is `/etc/passwd`, Session 4); a dated, named revision with a short message |
| Commit hash, `user.name`/`user.email` | The revision number; the designer's name on the book's first page |
| Working directory, staging area, repository | Drawing table; approval tray; the revision book itself |
| Branch, merge, conflict | A draft (a clip on one page of the book, not a photocopy); joining it into the master; two designers moved the same wall |
| `git log`, `git diff`, `git blame`, `git show` | Turning the pages back; two revisions side by side; a finger on one line; holding up an old page |
| HEAD, `.git`, Git objects | The "you are here" pin; the book's back room; numbered bundles whose number comes from what is inside |
| Stash, detached HEAD, cherry-pick | The designer's own drawer; the archive reading room (look, do not draw); lifting one page from a draft into the master |
| Reset, revert | Removing your own unshared pages; a **correction entry** added at the end of the book, with no page torn out ("slip" is kept for a script) |
| Fork, tag, branch protection | An outside contractor's own copy of the vault; a release stamp; a lock on the master |
| GitHub / GitLab | The central vault at head office where all designers sync |
| Remote, `origin`, credentials | The book's link to the vault; the vault's short name; the designer's vault pass (SSH key or token) |
| Push, fetch (`origin/main`), pull, clone | Sending revisions in; bringing them to a side shelf; bringing and adding them to the book; a full copy for a new designer |
| Pull request | "Chief architect, please review before this goes into the master" |
| Build (Maven), artifact | Workshop tools that gather materials and fabricate the unit; the finished unit |
| Tests | Quality inspection |
| Jenkins | The workshop foreman running an automated conveyor |
| Controller, job, build number, Console Output | The foreman's office; a job card; the run's number; its logbook page |
| `jenkins` user, `JENKINS_HOME`, `secrets/` | The foreman as one of the event team's uniformed staff (one job, no login); the foreman's room; the key cabinet's master combination |
| Maven, `pom.xml`, fingerprint | The workshop tools; the materials list kept with the blueprint; the stamp on the shelf saying which run made the unit |
| Webhook | The vault rings the workshop bell when a new revision arrives |
| Pipeline, stages, Jenkinsfile | The conveyor, its stations, and the conveyor instructions kept with the blueprint |
| `parameters`, `options`, `parallel`, `input`, `post fixed` | A choice on the job card; the conveyor's rules; stations side by side; a gate that waits for one person's "yes" without holding a workbench; the "fixed now" note |
| Shared library, version tag | The workshop **standard manual** and its editions (not "binder": journald's sealed binder is Session 5) |
| Credentials, scope, masking | The foreman's key cabinet; who may open a drawer; a curtain over the exact words (not a lock) |
| Multibranch pipeline, status check | One conveyor per draft or review request; the conveyor's light on the chief architect's review page |
| Labels, executors, `stash` | The board on a workbench; how many orders it takes at once (its hands); a small potli passed between workbenches |
| Plugins | Attachments the foreman can add |
| Master / agent | The foreman assigns the work; workbenches do the heavy lifting |
| CI / CD | Every revision is fabricated and inspected at once / delivered and set up in the halls without anyone carrying it |

### Docker, Kubernetes, monitoring (sessions 21–26)

| Concept | In the story |
|---|---|
| Container | A **stall** inside the event: its own equipment and stock, plugged into the hall's power, following the event team's rules. Each stall works inside its own cordoned space, so one stall cannot see another's stock |
| VM vs container | A whole separate hall with its own event team vs a stall inside this hall, sharing the team's control office (the host kernel), so it is lighter and starts faster |
| Image | The stall's master design, from which identical stalls are set up |
| Dockerfile, multi-stage build, non-root user | The stall's set-up sheet; the workshop part stays behind, only the stall part ships; a worker without the master key |
| Registry (Docker Hub, ECR) | The supplier's catalogue of stall designs |
| Port mapping | The stall's serving window connected to a door of the hall |
| Volume, bind mount, tmpfs | A folder in the hall's master almari set aside for the stall's stock (it outlives the stall, not the hall); an existing almari folder opened into the stall; a corner of the work desk (memory only) |
| Docker daemon, layers, tag, digest | The hall's stall desk; the design's layers (parten); the edition label; the content number |
| Docker network, Compose | The stalls' intercom (by name on your own line); one hall's stall layout chart |
| Microservices | An expo of small stalls, each doing one job |
| Kubernetes | The **expo coordinator**: you state "always keep 5 coffee stalls running" and it makes reality match |
| Cluster, node | All halls under one expo coordinator; one hall that hosts stalls |
| API server, etcd, scheduler, controllers | The coordinator's reception, **master record** (not "ledger": the ledger is the SQL database, Session 13), allocation officer, and **floor checkers** who compare the record with reality (not "supervisors": the shift supervisor is systemd, Session 5) |
| Container runtime, kube-proxy, cloud-controller-manager | The hall's stall desk; the extension switchboard; the liaison who asks the landlord for doors and storerooms |
| ReplicaSet, DaemonSet, cordon / drain | A count order; a stall every hall must have; closing a hall's entrance and moving its stalls out one by one |
| kubelet | The coordinator's resident manager in each hall |
| Pod | A stall space holding one stall (or a tight pair) |
| Deployment, rolling update | A standing order; replacing stalls one at a time and rolling back if guests complain |
| Service | One permanent extension number that reaches whichever stalls are alive |
| Ingress | The concierge at the grand entrance who reads where the guest wants to go |
| Namespace | Separate sections of the expo for dev, staging and production |
| ConfigMap / Secret | Notice board / a **covered notice**: covered, not locked (base64 is encoding, not encryption); "sealed envelope" stays TLS (Session 11) |
| Taint / toleration, `nodeSelector` | A hall's entry condition and the pass for it; a stall asking for a hall with a given sticker |
| HPA, self-healing | More stalls when queues grow; a broken stall is swapped for an identical new one |
| Rescheduling | A stall is never carried to another hall; a fresh one is set up from the catalogue |
| Resource requests and limits | A stall's allotted table space and power |
| OOMKilled | The hall's control office (the kernel's OOM killer) shuts a stall that grabbed more table space than it was allotted |
| PV, PVC, StorageClass | A storeroom from the landlord; the stall's request form for one; the list of storeroom types |
| Ingress controller, NetworkPolicy, ServiceAccount / Role | The staff behind the concierge's desk; intercom rules (enforced only if the switchboard supports them); the stall's identity badge and the coordinator's permission list pinned to it |
| Helm | A franchise kit: one command sets up a full set of stalls from a settings form |
| GitOps, Argo CD | A **site warden** who lives at the expo and, every few minutes, compares the standing orders kept in the **config vault** (a Git repo of manifests) with what is really there, and fixes any difference (not "supervisor": the shift supervisor is systemd, Session 5). Rolling back means a correction entry in the config vault |
| Application, Sync / Health, `prune` / `selfHeal` | The warden's assignment card; two lights, "vault jaisa?" and "theek chal raha?"; two switches, "remove what the vault removed" and "undo hand changes" |
| Kustomize base / overlay, AppProject, ApplicationSet | Base orders and each section's page of changes; the warden's permit; a template clerk that writes many cards |
| GKE / EKS / AKS | The landlord runs the expo coordinator for you |
| Prometheus, exporters | The **meter reader** who walks to every meter every few seconds (not "inspector": tests and SAST are inspectors, Sessions 17 and 20); meters fitted beside things that cannot speak |
| ServiceMonitor, kube-state-metrics, blackbox probe | A note of which extensions to read (needs the kit's tag); the clerk who counts the coordinator's orders; a mystery guest from outside |
| Alertmanager, Watchdog, burn rate | The alarm desk that calls the right duty manager (you, on call); a bell that always rings, so silence means trouble; how fast the promise board's allowance is burning |
| Grafana | The wall of live screens in the control room |

### Terraform, Ansible, scripting (sessions 07, 27–29)

| Concept | In the story |
|---|---|
| Terraform | The master plan for the **halls and passages** (and the rest of the campus) written as a document; the landlord's **authorised builder** builds exactly what it says |
| `plan` / `apply` / `destroy` | "Show me what will change" / book and build it / release everything cleanly |
| State file | The **as-built map** of what actually exists (not "register": the staff register is `/etc/passwd`, Session 4; "record" is etcd) |
| Remote state, locking | The as-built map kept in the warehouse, with a lock so only one person builds at a time |
| Variables, locals, outputs, `count` / `for_each` | The plan's blanks to fill (with checks); its own short names; answers after building; copies by number / by name |
| `import`, `moved`, data source, `lifecycle` | Bringing a hall booked by hand into the plan; a "naam badla" note; "dekho, banao mat"; locks on items of the plan |
| Provider | The landlord's **authorised builder** (same plan language, a different builder per landlord; not "contractor": that is a fork, Session 16B) |
| Module | A **standard chapter** of the plan, with its own blanks, answers and edition stamps (not "design": a design is a container image) |
| Drift | Someone changed a hall by hand without updating the plan |
| Ansible | The setup crew that briefs the event team and sets up every hall the same way |
| Inventory, playbook, task, handler | The list of halls (in groups); the checklist; one step; a step that runs only if something changed |
| Control node, modules, facts | The crew's desk at head office; small written instructions the event team can read (Python on the host); what the crew learns about a hall on arrival |
| Role, Jinja2 template | A reusable **checklist pack** (not "binder": journald's sealed binder is Session 5); a blank form filled in differently for each hall |
| Ansible Vault, `no_log` | A **locked pouch** in the notes whose key never goes in the vault (not "vault": the vault is GitHub); "zor se mat padho" on a step |
| Agentless | The crew enters by the hall's back door (SSH), does the work and leaves; nobody stays behind |
| Idempotent | Running the checklist twice changes nothing the second time |
| Python, boto3 | A trained operations officer who can do what a slip cannot, and their phone line to the landlord's office |
| JSON, YAML | Filled-in forms the officer reads directly |
| Credentials, pagination | The office asks "who is calling?" before doing anything; long answers come back page by page |
| `DryRun`, waiter, tag | "If I did this, would it be allowed?" without doing it; "tell me when it is done"; a name slip on a hall |

How they sit together: Terraform books the halls and passages, Ansible sets up each hall, Jenkins delivers new stall designs, Kubernetes keeps the stalls running, Prometheus watches.

### Azure, AI and the projects (sessions 30–33)

| Concept | In the story |
|---|---|
| Azure, GCP | Other landlords: the same kinds of halls, different names |
| Azure DevOps (Boards, Repos, Pipelines, Test Plans, Artifacts) | A landlord's ready-made head office: planning wall, vault, conveyor, inspection, parts store |
| Tenant (Entra ID), subscription, resource group | The company's staff directory; an account with the landlord; one box per project (remove the box, remove everything in it) |
| Azure RBAC, managed identity, service principal | A permission card: what, where, who; a hall's own badge with no key; an app's staff ID with a password |
| Azure Policy, resource lock | The landlord's rules for every box; a "mat lautao" padlock |
| App Service, Application Gateway, private endpoint | A hall the landlord fully services (you bring only your content); the marshal who reads where a guest wants to go; a private doorway from the passages to a landlord service |
| Service connection, environment approval, variable group | The conveyor's connection badge (from a signed note); the production door that waits for a named "haan"; a key cabinet linked to the landlord's safe |
| AI agent | The assistant, now given tools and limited authority to act on its own |
| AI API (LLM API), tokens | An outside expert on the phone, billed for every word sent and every word received (Session 32) |
| Backend service, timeout, retry, `max_tokens`, cache, rate limit | Atithi's own desk in the middle (the guest's screen never phones the expert); a time limit per call; ring again only when busy or broken; a cap on the answer's length; answering from memory; number tickets with one shared roll |
| Prompt injection defence, PII scrubbing, fake client, circuit breaker | The guest's text kept between markers as data only; names and numbers crossed out before the call; a stand-in expert for practice; "baar baar fail to phone band" |
| MLOps, model, experiment tracking, model version, quality gate | A "smart recommendation" stall whose **trained brain** is packaged, shipped and re-trained like any stall; the training's record card; the brain's label; the brain's gate (brain ka darwaza) |
| Canary, shadow deployment, data drift | A new menu at a few tables first; a new brain that listens quietly and is only compared; the world changed since training |
| AIOps | **Night duty**: the assistant sits in the control room, reads the screens and logbooks, joins alarms with one cause onto one slip and gives first response; the duty manager (you) decides (Session 33) |
| Anomaly, confirmation window | "Is ghante ke liye ajeeb", said only after three readings in a row |
| Autonomy ladder, allow-list, dry run, approval, rate limit, audit log, kill switch | The assistant's four steps (watch, suggest, fix after "haan", small undoable fixes alone); the permission list; "pehle bolo kya karoge"; the duty manager's "haan"; once in thirty minutes per stall; the action logbook; the big red button |
| MCP server | A standard **service hatch** through which the assistant can safely use the hotel's tools |
| MCP host and client, tools, resources, prompts, stdio, HTTP | The assistant's app with its plug; the hatch's jobs, things to read and ready forms; a hatch in the same room; a hatch across the road that needs a login |
| Read-only MCP server, its service account and Role | A hatch with only looking windows; the hatch's own badge, which lets it look in one section and nothing more |
| Career pack, the 33 handover notes, evidence statuses | The **handover pack** Mrs. Mehta asks for at the end (Session 34); your shelf of handover cards ("kya bana" / "kya nahi hua"); five stamps (done at the landlord's, on your laptop, in front of a dummy landlord, only on paper, half done). The word "ledger" is never a story word here: the story's ledger is the SQL database (Session 13), and "evidence ledger" is only the real name of the file `ledger.csv` |
| Resume, ATS, job description | The pack's first page; the clerk at her office who counts words shared with the job notice |
| LinkedIn and portfolio, secrets, `portfolio_scan.py`, key rotation then history rewrite | The shop window and its name board; the locked back room; a walk round the window with a torch; change the lock first, then clean the window's old photos |
| Two-minute walk-through | Mrs. Mehta's "ek ticket samjhao, do minute mein" |
| GitHub Actions | A conveyor built into the vault itself |
| Hosted / self-hosted runner, action pinned to a SHA | A fresh workbench handed out by the vault / your own workbench; a borrowed tool called by its serial number |
| Cache, matrix, reusable workflow | A shelf of yesterday's materials keyed by the materials list; the same check on every combination; a shared conveyor sheet called by edition |
| Secrets, environment approval, script injection | The vault's key cabinet; the production door that waits for a named "yes"; a review-request title read as an order |
| OIDC to AWS | A fresh signed note from the vault shown at the landlord's badge desk (STS), which hands out a duty badge for a few minutes |
| DevSecOps (SonarQube, Trivy) | Inspection built into the conveyor: a key check, a blueprint inspector (SAST), a supplier recall list (SCA), an X-ray for finished stall designs (image scan) and a master-plan check (IaC scan); the designer's own desk check is the `pre-commit` hook |

## Hotel services: what each stall carries

The stall is the packaging. The **hotel service** is what it serves. Every microservice is named after a real hotel service, so "service" in software and "service" in a hotel mean the same thing to a learner. Use these in sessions 21–26 and 31–33.

**Naming rule:** say "the reservations stall", never "the reservations department". "Department" is already taken (Linux groups, systemd).

| Service in the course | Hotel service it carries |
|---|---|
| `bookings-service` | Reservations desk |
| `rooms-service` | Housekeeping and room status (the hotel's guest rooms, a business word, not a VM) |
| Orders service (food) | Restaurant and room service |
| Payments service | Billing and cashier |
| Background worker (emails, reports) | Laundry round and night audit |
| Frontend / website | The front-desk display and booking screen |

**How services behave** (use one only where the session already teaches the technical idea):

| Software idea | Real hotel moment |
|---|---|
| Queue (SQS, Kafka) | The kitchen order ticket on the kitchen rail: the guest orders, the kitchen cooks at its own pace, nothing is lost |
| Calling a service by name | Housekeeping dials the reservations extension, not a person (Kubernetes Service) |
| Idempotency, safe retry | Two clerks key in the same booking; the reservation number makes the second one change nothing |
| Cache | The availability board at the front desk; if stale, you get overbooking |
| Circuit breaker, timeout | Laundry is down, so the front desk stops promising same-day laundry instead of making every guest wait |
| Request tracing | One request card with one number passes through every service, so you can see where it stalled ("slip" is kept for a script) |
| Batch job, `cron`, backup | Night audit: closes the day's books at a fixed hour |
| Rate limit | A token system at a busy counter |

**How services are run and changed**

| Software idea | Real hotel moment |
|---|---|
| Rolling update | Replacing stalls one at a time while the event stays open |
| Blue/green | A second identical hall is set up, then guests are moved over at once |
| Canary | A new menu offered to a few tables first |
| Rollback | Back to the old menu |
| Autoscaling, HPA | Extra stalls in festival season |
| Resource requests and limits | A stall's allotted table space and power |
| OOMKilled | The hall's control office (the kernel's OOM killer) shuts a stall that took more table space than it was allotted |
| Readiness probe | A stall turns its "open" sign on only when its counter is ready |
| Liveness probe | The resident manager's regular knock: a stall that does not answer is restarted in its space |
| Alert, on-call, runbook | The duty manager's phone, and the written procedure beside it |
| Staging, tests | The test kitchen: the chef tastes before the menu goes live |
| Job (Kubernetes) | A one-time set-up |
| CronJob | The daily laundry round or night audit |
| DaemonSet | One guard at the entrance of every hall |
| StatefulSet | Stall 101 keeps its place and its records |
| Taints, node affinity | The cooking stalls only in the hall that has a kitchen |
| Security scan | The fire and hygiene inspection |
| Least privilege (IAM) | A staff badge opens only the doors that one job needs |

**Not used, on purpose:** "concierge" stays on Ingress, and "assistant" stays AI-only. No truck, kiosk or trolley for a container: the stall is the one word.

## The thread you can repeat in every session: one guest's visit, in the real order

The guest **opens** the website or app.

1. The phone asks the directory (DNS) for Atithi's address **once** and remembers the answer for a while (cache).
2. The request travels over public roads and junctions (internet, routers).
3. It reaches the main gate of Atithi's passages (internet gateway: one per network, serving every campus).
4. The marshal sends it to a hall that is open (load balancer with health checks).
5. The door guard checks the list and lets it in by door 443 (security group, port).
6. Inside the event, a stall serves the guest (the application in a container).
7. The stall reads and writes booking records in the records office (database) and fetches photos from the warehouse (object storage).
8. The reply travels back along the same path.

Then the guest taps **Book Now**. That is a **second request on the same path**: gate, marshal, door guard, stall. DNS is not asked again. The stall writes the booking to the records office and the guest sees "Booking Confirmed".

**The control room is a watcher, not a stop.** Monitoring sees the whole visit from the side; no request passes through it.

Each session can open with "where are we on this visit, and at which zoom level?"

## Where the story should stop

- Use it for *why a tool exists and where it sits*. Teach commands, YAML and CIDR arithmetic directly.
- Never let the story reorder or invent a step (the first rule above).
- If a comparison needs more than one sentence of explanation, drop it for that concept.

## Coverage check

Every one of the 34 numbered sessions, and 05B, 16B and 31B, has a home: 01–02 foundation, 03–06 zoom level 1, 07 the bridge from level 1 to level 2, 08–15 zoom level 2, 16–26 zoom level 3, 27–29 back to zoom level 2, 30 the second landlord, 31–33 grand openings and the assistant, 34 the handover pack (career).

No story term stands for two things: building = rack, floor = physical server, hall = VM, event team = OS, event = application, stall = container, passages = private network, blueprint = code, landlord = cloud provider, guest = end user, assistant = AI only.

## Settled choices

- The company is Atithi Hotels.
- Version 2 (2026-12-02, designed by the author while studying Session 00): hall = VM, event team = OS, stall = container, expo coordinator = Kubernetes. The author confirmed "stall" and "event".
- The learner stays the duty manager inside a hall.
- "Event team" is said in story scenes; teaching and lab scenes say "Linux" or "the OS".
- The master almari for `/` (folders and kaagaz) was chosen in the Session 03 pilot, because rooms are now VMs and lobbies are networking.
- Hotel services are named as stalls ("the billing stall"), never as "departments".
