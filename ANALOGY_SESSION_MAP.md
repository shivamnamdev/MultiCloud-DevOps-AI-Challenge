# Story beat for each session

This file applies the Atithi Hotels story in [ANALOGY_STORY.md](ANALOGY_STORY.md) (**version 2**, live from 2026-12-03) to the 34 numbered sessions (plus 05B, 16B and the optional 31B) in [SYLLABUS_BLUEPRINT.md](SYLLABUS_BLUEPRINT.md). Use the story words exactly as written there, so one word never stands for two things.

- **Zoom** says where the session sits: 1 = inside one hall, 2 = the landlord's campus, 3 = head office and the expo.
- **Story beat** is what happens in the company during that session. It is told in a story-only scene, followed by a separate "Ab asli naam" scene that maps each story word to its real name. Teaching and lab scenes use real names only.
- **New story words** are the terms the session introduces. Later sessions reuse them without re-explaining.
- **Hotel services:** in sessions 21-26 and 31-33, microservices are stalls that each serve a real hotel service (reservations, housekeeping, restaurant, billing, laundry). Use the tables in the "Hotel services" section of [ANALOGY_STORY.md](ANALOGY_STORY.md).
- **Roll-out status (version 2):** done in every session, 00 to 34, including 05B, 16B and 31B (scripts, guides, static diagrams, teleprompter text), finished 2026-12-03. Teleprompter videos rebuilt locally for 00 to 03 only. The animated clips for Sessions 11 and 14 (and the Session 00 journey clip) have v2 sources but have not been re-rendered.

## Foundation

| # | Session | Zoom | Story beat | New story words |
|---|---|---|---|---|
| 00 | the-story-of-atithi-hotels | All | The whole story told once before any tool is taught: one guest's visit in the real order (DNS once, Book Now as a second request, the control room watching from the side), the three zoom levels, and where every later session sits. No commands. | previews the main words; each is taught properly in its own session |
| 01 | cloud-and-devops-foundations | All | You start Atithi Hotels. Building your own building is slow, so you book halls from a landlord instead. The landlord's engineer splits one floor into soundproof halls. You choose between a bare hall, a hall with a standard programme, and attending someone else's event. A first look at a stall inside a hall. Designers and operators stop blaming each other and share a conveyor. | landlord, building (rack), floor (physical server), hall (VM), soundproof walls (hypervisor), stall (container, first look), staff, guest, head office, conveyor |
| 02 | ai-co-programmer-for-devops | 3 | A well-read assistant joins every team. You learn to brief it, to give it tools with limited authority, and to inspect its work before it reaches a guest. | assistant, brief |

## Inside one hall

| # | Session | Zoom | Story beat | New story words |
|---|---|---|---|---|
| 03 | linux-foundations | 1 | Your first hall is booked, and an outside event team arrives to run it. You meet its core control office and instruction desk, learn that event companies differ by catalogue, and open the team's one master almari of folders. | event team (OS), event companies (distributions), catalogue (package manager), control office (kernel), instruction desk (shell), manager with the master key (root), master almari (`/`), folders and kaagaz (directories and files), personal, rulebook and logbook folders |
| 04 | linux-users-permissions-ssh | 1 | The event team's people and locks: the staff register and the safe, departments, three-ring locks on folders, you as the duty manager borrowing the master key, and the hall's back door that opens to your personal key. | duty manager (sudo), home department and extra cards (primary and secondary groups), ID card expiry (password policy), three-ring lock, default lock (umask), lost-and-found tray (sticky bit), back door (SSH), supply catalogue (packages) |
| 05 | linux-sysadmin-and-troubleshooting | 1 | The duty manager's daily round, and then a bad day. You switch departments on and off, read the live status board, check storeroom space and the roads, and go through the logbooks in a fixed order. | always-on department (service), shift supervisor (systemd), work order (process), token number (PID), logbook folder, door guard (firewall) |
| 05B | linux-storage-web-server-and-security | 1 | The hall runs out of storage. You get a raw storeroom, divide it, shelve it, attach it to a folder of the master almari, and then pool storerooms with movable partitions. You open the front-of-house for guests, teach the door guard a new door, and meet the second guard who checks badges, not keys. Last, the dispatch desk that sends every letter out under one address. | raw storage (disk), walls (partition), shelving (file system), attaching a storeroom (mount), the morning attach list (`/etc/fstab`), movable partitions (LVM), front-of-house (Apache), security levels (firewalld zones), badges (SELinux), dispatch desk (masquerade), operator (port forwarding) |
| 06 | bash-scripting | 1 | You stop repeating instructions at the desk. You write a slip with conditions and repeats, and put routines on a timetable. | instruction slip (script), timetable (cron) |
| 07 | python-for-devops | 1 to 2 | A slip is no longer enough. A trained operations officer can phone the landlord's office and work across many halls at once. | operations officer (Python), phone line to the landlord's office (boto3) |

## The landlord's campus

| # | Session | Zoom | Story beat | New story words |
|---|---|---|---|---|
| 08 | aws-ec2-basics | 2 | You meet the landlord AWS, its cities and campuses. You open an account, book a hall by size and purpose, choose its event company and receive the door key. | owner who signed (root), second lock (MFA), city (region), campus (availability zone), pickup counters (edge locations), set-up hall to photocopy (AMI), hall size and purpose (instance type), door key (key pair), door guard (security group) |
| 09 | aws-iam | 2 | Atithi's staff at the landlord's office decide who may book or release halls. You write permission letters, hand out duty badges, and lock the owner's account away behind a second lock. | Atithi's staff at the landlord's office (IAM users), department (group), permission letter (policy), duty badge (role), second lock (MFA) |
| 10 | aws-ec2-storage-and-scaling | 2 | You add attachable storerooms and photograph their contents, take a permanent address, photocopy a set-up hall, and book extra halls in festival season. | storeroom (EBS), photograph (snapshot), permanent address (Elastic IP), set-up hall to photocopy (AMI), festival season (scaling) |
| 11 | aws-load-balancing | 2 | A marshal at the main gate sends guests only to halls that answer "we are open", and guest conversations travel in sealed envelopes. | marshal (load balancer), sealed envelope (TLS) |
| 12 | aws-s3 | 2 | The endless warehouse: labelled boxes, older copies kept, old boxes moved to a cheaper godown, a display window for brochures, and brochure stands in every city. | warehouse (bucket), box (object), display window (static site), brochure stand (CloudFront) |
| 13 | aws-rds | 2 | The landlord runs your records office. A ruled ledger with fixed columns sits beside folders of loose forms, with nightly copies, a standby ledger in another campus and photocopies for reading. | records office (RDS), ruled ledger (SQL), loose forms (NoSQL), standby ledger (Multi-AZ) |
| 14 | aws-vpc-networking | 2 | You design your private network of passages: its address range, passages that lead to the road-facing gate and passages that lead only inside, the main gate, direction boards, a dispatch desk, two kinds of guard, a gatehouse for staff and a skywalk to another network. | passages (VPC), a set of passages (subnet), main gate (internet gateway), direction boards (route table), dispatch desk (NAT), gatehouse (bastion), skywalk (peering) |
| 15 | aws-monitoring-and-serverless | 2 | The landlord's meters and CCTV, an alarm that phones the manager, a public-address system, and a freelancer who arrives when a bell rings. | meters (metrics), alarm, public-address system (SNS), freelancer (Lambda) |

## Head office and the expo

| # | Session | Zoom | Story beat | New story words |
|---|---|---|---|---|
| 16 | git-and-github (Part A) | 3 | Head office opens. The owner asks for a change to the booking website and a week later wants last week's version back. Designers start a revision book, learn to read it, work on drafts, and sort out the day two of them moved the same wall. Then they open the book's back room. | blueprint (code), drawing table (working directory), approval tray (staging area), revision book (Git repository), revision (commit), draft (branch), master (main), "you are here" pin (HEAD), back room (`.git`) |
| 16B | github-and-team-workflows (Part B) | 3 | One laptop is too fragile, so head office builds a vault. Nothing enters the master without the chief architect's review. Designers learn to park half-done work, visit old revisions, lift a single page, and correct mistakes without tearing pages out. An outside contractor contributes from their own copy. | vault (GitHub), review (pull request), lock on the master (branch protection), drawer (stash), archive reading room (detached HEAD), lifting one page (cherry-pick), correction entry (revert), contractor's copy (fork), release stamp (tag) |
| 17 | jenkins-foundations | 3 | You hire the workshop foreman. Every new revision is fabricated and inspected at once, and you write the first conveyor instructions. | foreman (Jenkins), foreman's office (controller), workbench (agent), attachment (plugin), job card (job), fabricate (build), inspect (test), finished unit (artifact), workshop tools and materials list (Maven, `pom.xml`), conveyor, station, conveyor instructions (pipeline, stage, Jenkinsfile) |
| 18 | jenkins-pipelines-and-plugins | 3 | The vault rings the workshop bell; stations run side by side, some only for the master, one waits for a person's "yes"; attachments, the announcement board and the blueprint inspector's gate; a workshop standard manual with editions. | workshop bell (webhook), "yes" gate (`input`), blueprint inspector and gate (SonarQube, quality gate), standard manual and edition (shared library, version tag) |
| 19 | jenkins-advanced-and-distributed | 3 | Each draft gets its own conveyor. The foreman keeps a locked key cabinet and a backup of workshop records, and workbenches do the heavy lifting. | one conveyor per draft (multibranch), light on the review (status check), key cabinet (credentials), curtain (masking), foreman's room (`JENKINS_HOME`), cabinet's master combination (`secrets/`), workbench, its board and hands (agent, label, executors), small potli (`stash`) |
| 20 | github-actions-and-devsecops | 3 | A conveyor is built into the vault itself. Inspection moves inside the conveyor: a blueprint inspector and an X-ray for finished stall designs, so a faulty design never reaches the catalogue. | conveyor inside the vault (GitHub Actions), fresh workbench from the vault (hosted runner), shelf of yesterday's materials (cache), vault's key cabinet (secrets), fresh signed note and badge desk (OIDC, STS), blueprint inspector (SAST), supplier recall list (SCA), stall design X-ray (Trivy) |
| 21 | docker-fundamentals | 3 | A whole hall or a stall? You fetch a stall design from the supplier's catalogue, set up a stall inside a hall, plug it into the hall's power, connect its serving window to a door of the hall, and keep its stock in a folder of the hall's almari. | stall (container), stall design (image), stall desk (Docker daemon), serving window (published port), stock-folder in the almari (volume), intercom (network), supplier's catalogue (registry) |
| 22 | dockerfile-and-registries | 3 | You write the stall's set-up sheet, reuse common sheets, label each edition, ship only the finished stall and not the workshop, and list designs in the supplier's catalogue. | set-up sheet (Dockerfile), edition label (tag), supplier's catalogue (registry) |
| 23 | kubernetes-architecture | 3 | There are too many stalls to manage by hand. The expo coordinator takes over: its reception, master record, allocation officer and floor checkers, plus a resident manager in every hall. | expo coordinator (Kubernetes), master record (etcd), floor checkers (controllers), resident manager (kubelet), stall space (pod) |
| 24 | kubernetes-workloads-on-gke | 3 | You issue standing orders, give each stall a stall space, give each service a permanent extension number, divide the expo into sections, and add stalls when queues grow. The landlord GCP runs the coordinator for you. | standing order (Deployment), count order (ReplicaSet), sections (namespaces), extension number (Service), meter checker (HPA) |
| 25 | microservices-on-kubernetes | 3 | You run an expo: many small stalls, each doing one job, that call each other by extension, with a concierge at the grand entrance, notice boards and covered notices, a storeroom for the records stall and intercom rules. | expo of stalls (microservices), notice board and covered notice (ConfigMap, Secret), storeroom and request form (PV, PVC), concierge (Ingress), intercom rules (NetworkPolicy) |
| 26 | prometheus-and-grafana | 3 | The control room opens: a meter reader reading every meter, an alarm desk, and a wall of live screens, all installed from one franchise kit. | meter reader (Prometheus), alarm desk (Alertmanager), wall of screens (Grafana), franchise kit (Helm) |

## Building from documents

| # | Session | Zoom | Story beat | New story words |
|---|---|---|---|---|
| 27 | terraform-foundations | 2 | You stop booking by hand. You write the master plan for halls and passages, preview the changes, let the landlord's authorised builder build, and keep the as-built map. | master plan (Terraform code), authorised builder (provider), as-built map (state), hand change (drift) |
| 28 | terraform-on-aws | 2 | The whole network of passages from session 14 is built from one plan, using standard chapters of the plan and an as-built map kept in the warehouse with a lock, so two people never build at once. | standard chapter (module), map in the warehouse and its lock (remote state, locking), plan's conveyor (Terraform pipeline) |
| 29 | ansible | 2 | The setup crew arrives with a list of halls, checklists, reusable checklist packs and blank forms. It enters by the hall's back door, briefs the event team, does the work and leaves. Terraform books, Ansible sets up. | setup crew (Ansible), list of halls (inventory), checklist (playbook), checklist pack (role), blank form (Jinja2 template), locked pouch (Ansible Vault) |

## More landlords and grand openings

| # | Session | Zoom | Story beat | New story words |
|---|---|---|---|---|
| 30 | azure-and-azure-devops | 2 and 3 | You sign with a second landlord. A translation table shows the same halls under new names, and this landlord offers a ready-made head office: planning wall, vault, conveyor and parts store. | second landlord (Azure), project box (resource group), keyless hall badge (managed identity), "mat lautao" padlock (resource lock), planning wall (Boards), parts store (Artifacts) |
| 31 | capstone-cicd-pipeline | All | The first grand opening. A revision enters the vault, the bell rings, the foreman fabricates and inspects, a stall design is made, a stall is set up in a hall, and a guest is served, in the real order of the visit. | none new for the tools (every word is reused); deploy slip (`deploy.sh`), owners list (`CODEOWNERS`) |
| 31B | gitops-with-argo-cd (optional) | 3 | Instead of a foreman pushing every new stall out, a site warden lives at the expo, compares the standing orders kept in the config vault with what is really there every few minutes, and fixes any difference. Rolling back means putting back an older page in the vault. | site warden (Argo CD), config vault (the config repo), two lights (Sync, Health), warden's permit (AppProject) |
| 32 | ai-apps-and-mlops-on-cloud | 3 | One stall phones an outside expert, billed per word, through Atithi's own desk in the middle. Another runs a trained brain that passes the brain's gate, reaches a few tables first and is watched as the world changes. | outside expert and per-word bill (LLM API, tokens), desk in the middle (backend service), number tickets (rate limit), nakli expert (fake client), trained brain (model), record card (experiment tracking), brain ka darwaza (quality gate), a few tables first (canary), shadow brain, the world changed (drift) |
| 33 | aiops-and-mcp-servers | 3 | The assistant takes night duty in the control room: it joins alarms onto one slip, notices what is strange for the hour and climbs four steps only as far as you allow, behind a big red button. You fit a service hatch with only looking windows, and its own badge lets it look in one section. The whole story is decoded at the close. | night duty (AIOps), four steps (autonomy ladder), action logbook (audit log), big red button (kill switch), service hatch (MCP server), jobs, things to read, ready forms (tools, resources, prompts), the hatch's own badge (service account and Role) |
| 34 | career-resume-portfolio-and-interviews | All | The hotel is built and running. Mrs. Mehta asks for one handover pack that a new engineer can read and trust. Your own handover cards become the pack: stamped evidence, a first page a reader can check, a shop window (profile and portfolio) with nothing secret behind it, and a two-minute walk-through of one ticket. | handover pack (the career pack), shelf of handover cards (the 33 handover notes), five stamps (evidence statuses), dummy landlord (emulator), the pack's first page and the word-list clerk (resume, ATS), shop window and locked back room (LinkedIn and portfolio, secrets), torch walk (`portfolio_scan.py`), "ek ticket samjhao" (two-minute walk-through). "Evidence ledger" is the real file name only, never a story word |

## The guest's visit, by session

The stops of the guest's visit in the story file (real order) are each taught in one place:

| Stop | Taught in |
|---|---|
| The directory, asked once and remembered (DNS, cache) | 05 (roads), 12 (brochure stands) |
| Roads and junctions | 05, 14 |
| Main gate of the passages | 14 |
| Marshal | 11 |
| Door guard and numbered doors | 05, 10, 14 |
| A stall serves the guest | 21 to 25 |
| Records office and warehouse | 12, 13 |
| Book Now: a second request on the same path, no DNS | 00, 31 |
| Control room (watches from the side, not a stop) | 15, 26 |

Session 31 walks the whole visit once, end to end.
