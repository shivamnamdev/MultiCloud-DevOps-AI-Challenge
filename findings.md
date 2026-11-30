# 🔍 FINDINGS.MD — MULTICLOUD DEVOPS AI CHALLENGE
### *Course Intelligence, Session Catalogs & Technical Concept Mappings*

---

## 📚 1. COURSE OVERVIEW & METADATA
- **Course Title:** MultiCloud DevOps with AI Challenge
- **Total Sessions:** 60 Comprehensive Technical Sessions (S00–S59)
- **Primary Source Format:** Markdown documentation, dated batch notes (`🚀 Day-N of <Topic> Batch-NN | <date>.md`), interview Q&A banks, real-world troubleshooting scenarios.
- **Repository Path:** `courses/MultiCloud-DevOps-AI-Challenge/`
- **Output Destination:** `courses/MultiCloud-DevOps-AI-Challenge/social-content/`

---

## 🗺️ 2. COMPLETE 60-SESSION CATALOG & CONTENT ANGLES

The course is organized into 14 core technical clusters:

| Cluster | Sessions Included | High-Impact Social & Educational Angles |
| :--- | :--- | :--- |
| **Foundations & AI** | Sessions 00–04 (DevOps intro, Cloud virtualization, AI prompt engineering, CoProgrammer) | "DevOps in 2026: Why Prompt Engineering Replaced Bash" |
| **Linux Mastery** | Sessions 05–09 (GCP setup, Linux administration, Permissions, Real-world scenarios) | "5 Linux Permission Mistakes that Got Engineers Fired" |
| **AWS Cloud Deep-Dive** | Sessions 10–21 (EC2, IAM, ELB, S3, RDS, VPC, CloudWatch, Service Integrations) | "How I Saved $10k on AWS VPC NAT Gateway" |
| **Git & CI/CD** | Sessions 22–29 (Git, GitHub, Jenkins Jobs, Pipelines, Master-Slave architecture) | "Jenkins vs GitHub Actions: Stop Using Jenkins Like It's 2015" |
| **Docker & Containers** | Sessions 30–32 (Docker intro, Dockerfile, Container lifecycle, Image optimization) | "Docker vs Virtual Machine: The Desi Society Analogy" |
| **Kubernetes & Cloud Orchestration** | Sessions 33–35 (K8s components, GKE cluster, Ecommerce microservices) | "Why K8s Pods CrashLoopBackOff (And How to Fix in 60s)" |
| **Monitoring & Observability** | Sessions 36–37 (Prometheus, Grafana Dashboards) | "Building a Production DevOps Dashboard in 10 Minutes" |
| **Infrastructure as Code** | Sessions 38–42 (Terraform AWS, Ansible Architecture, Playbooks, Roles) | "Terraform State File Leaks: How Hackers Stole AWS Keys" |
| **Scripting & Automation** | Sessions 43–44 (Bash Scripting, Python for DevOps) | "Stop Writing 100-Line Bash Scripts: Use Python Instead" |
| **Career & Resume** | Sessions 45–46 (ATS Resume, Student Choice Topics) | "The 1-Page ATS DevOps Resume that Landed a ₹24 LPA Offer" |
| **Azure DevOps** | Sessions 47 (Azure Fundamentals & Azure DevOps) | "AWS vs Azure: Which Cloud Pays More in 2026?" |
| **Advanced AI & Agents** | Sessions 48–49 (Advanced Prompts, Generative AI, AI Agents, Copilot) | "How AI Coding Agents Build Entire DevOps Pipelines" |
| **Capstone Projects** | Sessions 50–57 (CICD, GKE Microservices, Terraform IaC, DevSecOps, Azure, AI API, MLOps, AIOPS) | "8 Production DevOps Projects for Your Portfolio" |
| **MCP & Agent Systems** | Sessions 58–59 (Model Context Protocol, MCP Server build) | "Building Your First MCP Server for Cloud Operations" |

---

## 🧩 3. COURSE-SPECIFIC SKILL MAPPING MATRIX

### Domain Skills (Technical Accuracy & Architecture)
- **Docker / Containers:** `docker-expert`, `docker-compose`, `container-security-hardening`
- **Kubernetes:** `kubernetes-*`, `gcp-gke`, `cloud-k8s`
- **Cloud Providers:** `aws-skills`, `aws-ec2`, `aws-s3`, `aws-vpc`, `azure-devops`, `gcp-compute`
- **Terraform / IaC:** `terraform-*`, `cloudformation`
- **CI/CD:** `ci-cd-and-automation`, `cicd-automation-workflow-automate`, `github-actions-*`
- **Linux & Shell:** `bash-pro`, `bash-scripting`, `bash-linux`
- **AI & MCP:** `ai-agents-architect`, `ai-coding-agent-guardrails`, `agent-orchestration-*`

### Pedagogical & Creator Skills (Retention & Engagement)
- **Pedagogical Explanation:** `explain-like-socrates` (simplifies complex technical abstractions)
- **Conversion & Hook Writing:** `copywriting`, `copywriting-psychologist`
- **Emotional Storytelling:** `emotional-arc-designer`
- **Click-Through Rate Optimization:** `ctr-predictor`, `ai-competitor-title-rewriter`
- **Visuals & Storyboard:** `ai-storyboard-generator`, `article-illustrations`
- **Repurposing & Distribution:** `agent-reels`, `dev-to-hashnode`, `developer-newsletter`


---

## 🔎 Analysis pass (2026-11-13): source material vs. a Python-style course
- **Source:** fork of CloudDevOpsHub's course repo (mentor Vikas Ratnawat; `git log` shows merges from upstream `CloudDevOpsHub:main`). No LICENSE file. README/session files carry CloudDevOpsHub branding, pricing/salary claims, success stories, live timings and Batch-44/45 dates.
- **Size:** 60 session entries (S00-S59, S41 and S59 are single files), ~770,000 words of Markdown (~296 files). Per session typically: `README.md` (overview + tasks), `Interview-QnA.md`, `Scenarios.md`, and one or more AI-generated summaries of live-class transcripts (`🚀 Day-N of <Topic> Batch-NN | <date>.md`, ~10-16k words each). Plus `Mock-Interview/`, `FREE Workshop's/`, a Kafka note, and a `learning-app/` (own tooling) built from this content.
- **Python-course comparison:** Python = 17 sessions, ~47k spoken words, 74 episodes (4 per session, Hinglish faceless script + 02a teleprompter). The DevOps source is ~16x larger and is *notes about a live class*, not scripts: conversational asides, batch logistics, student Q&A, sales lines.
- **Already generated here (earlier work):** `LESSON-00` course-product, `HERO-000`, `HERO-030`, `HUB-015` (9-atomic packages).
- **Rights gate (open):** the notes are a third party's paid-course material. Topics (Docker, K8s, Terraform...) are not owned by anyone, but the notes' wording, examples, analogies, structure, branding, success stories and income/salary claims are. Resolution pending author's answer (own written scripts using notes only as a topic map vs. licensed/permitted adaptation).

---

## 🔄 Upstream pull delta (2026-11-13): HEAD 517e01a → 0e5b66f (25 commits)
Compared with what the 33-session syllabus was built from:
- **10 source files changed, +3,660 lines**: 8 added, 1 modified (Git & GitHub Day-2, 1 line), 1 renamed (Docker Day-1 Batch-44 file, content unchanged). Everything new is **Batch-45 class-note summaries** (Oct 28 – Nov 12, 2026), ~30k words.
- **New topic folder:** `Session-27- GITLAB/` (GitLab as a DevSecOps platform, `.gitlab-ci.yml`, runners, GitLab Pages deploy). **Not in the 33-session syllabus** (we cover GitHub Actions + Azure DevOps). Note: there are now two "Session-27" folders (`Session-27-Jenkins-Plugins` and `Session-27- GITLAB`).
- **Jenkins (S24-S28):** Day-3 to Day-7 added. New angles not in scripts: install via WAR/MSI on Windows, Pipeline Syntax Generator, JDK vs JRE and compile vs build, JAR/WAR/EAR/TAR, cron poll syntax, role-based access, offline-node recovery, multi-VM master-slave homework, Spring Boot e-commerce project build.
- **Docker (S30-S31):** Batch-45 Day-1 and Day-2 added. Day-2 is the richest practical source (54 code fences / ~51 command lines: install, pull Ubuntu/CentOS/Alpine, size comparison, interactive/detached run, port mapping, volumes, NGINX personalised page, 20 interview Q&A).
- **Noise to ignore (not course content):** job-opportunity announcements with salary figures, batch logistics/dates, promotional demos. Never carry into scripts.
- Local untracked work (scripts, ads, audits) is unaffected; the pull changed only upstream files.

---

## 🏨 Course-wide analogy (2026-11-14)
- **One story, three zoom levels.** Every topic sits at exactly one level, which is what stops analogies from clashing. Source of truth: `ANALOGY_STORY.md`; per-session beats: `ANALOGY_SESSION_MAP.md`.
- **Locked vocabulary:** building = server, truck = container (food truck that plugs into the building's power and water), blueprint = code, landlord = cloud provider, staff = Linux/IAM users, guest = end user, assistant = AI only (Python is the "operations officer", so the two never collide).
- **Limit:** the story explains why a tool exists and where it sits. Commands, YAML and CIDR arithmetic are taught directly.
- **Existing scripts:** the 33 scripts already use scattered one-off comparisons (kitchen in 4 files, warehouse in 2, restaurant/factory/apartment in 1 each; SESSION-14 already says "gated campus"). None uses a hotel. These need replacing when the story is woven in.
- **Settled 2026-11-14:** company name is Atithi Hotels; a container is a truck (truck design = image, fit-out sheet = Dockerfile, depot = registry, serving window = port, parking bay = Pod, truck park = microservices). Jenkins agent is a workbench, so "bay" means only a Pod.

---

## 🧭 Git cohort material (2026-11-14)
- **Source:** `courses/Github-Live-Cohort-Transcript`, the author's own teaching. Transcripts are auto-captioned Hinglish in Devanagari; chapter notes are `.docx` (convert with `textutil -convert txt`).
- **Gap:** SESSION-16 has four episodes. The cohort also covers reading history, switching with uncommitted work, `.git` internals beyond objects, stash, detached HEAD, cherry-pick, reset modes, forks, a five-role team run and professional habits. Four episodes cannot hold it; see `GIT_NOTES_INTEGRATION_MAP.md` section 3.
- **Privacy:** transcripts and notes name real learners. Use roles only in scripts.
- **Accuracy:** four statements in the source must not be carried over as written (restore vs rebase, revert leaving no commit, `git switch` only rewriting `HEAD`, working area "not shared" between branches). Listed in section 7 of the map.
- **Voice:** the chapter notes are drafted lesson plans; the class transcripts hold the author's own scenarios and spoken comparisons (kitchen, two rivers, fridge, time machine) and should set the voice.

---

## 🗺️ Source course lesson-path sheet (read 2026-11-16)
- A view-only Google Sheet ("Online Multi Cloud with AWS + DEVOPS with AI", tabs Batch-45 and Batch-44). The author is not the owner and the owner has disabled copy and download, so no copy is kept; topic-level notes only.
- It is the same 58-day, 10-module path our 33 sessions were condensed from. No new module.
- **Batch-45 changes vs Batch-44:** days 27-28 are GitLab instead of Jenkins plugins / advanced jobs; day 32 is Docker's AI assistant (Gordon), with Dockerfile folded into day 31; day 20 adds cost optimisation and a budget alarm; a ninth project (MCP server on Kubernetes with kagent) and an Argo CD project are listed.
- **Not in our scripts (checked by search):** Argo CD / GitOps, Docker Gordon, kagent, Splunk, Kafka, Bedrock, scripted Jenkins pipelines. GitLab is named once (16B, as an alternative to GitHub). Route 53 appears only in session 12.
- **Order difference:** the source teaches Bash and Python after Ansible (days 43-44); ours teaches them right after Linux (sessions 06-07).
- **Not to carry:** salary lines, job-board items, batch dates, reel links, mock-interview schedule, resume session.

## 🔄 Upstream pull delta (2026-11-27): merge 15cfafb (5 upstream commits, 24 to 26 Nov)
- **4 files added, +2,335 lines, all Batch-45 Kubernetes class notes** by the trainers: Session-34 `Day-3 ... 23rd Nov` (5,183 words, GKE walkthrough, namespaces, Deployments, Services, StatefulSet/PV/PVC, Jenkins on Kubernetes, 20 Q&A + 20 scenarios), Session-35 `Day-3.1 ... with_Interview_QA1` (byte-for-byte identical to the Day-3 file: a rename and duplicate, ignore one), Session-35 `Day-5 ... 25th Nov` (7,345 words: HPA, requests/limits, Metrics Server, cordon/drain, upgrades, troubleshooting, sidecar, Secrets in production, 20 scenarios) and Session-35 `Day-6 ... 26th Nov` (4,787 words: Secrets/ConfigMaps, Ingress, rollouts, three deployment strategies, debugging, Prometheus/Grafana and the L1/L2/L3 ownership model, 20 Q&A).
- Read: all headings and the sections on node maintenance, upgrades, Secrets in production, the Jenkins demo, strategies and debugging. **Not read line by line:** the 20+20+20 Q&A/scenario blocks (keyword-level only).
- **Not covered in our Sessions 23 to 26 scripts or lab guides (searched, zero or near-zero hits):** (1) `cordon`/`drain`/`uncordon` and PodDisruptionBudget; (2) taints and tolerations (a `Pending` pod caused by an untolerated taint), `nodeSelector`/affinity; (3) HPA scale-down **stabilization window** and flapping (HPA itself is in S24); (4) cluster upgrades: control plane first, then nodes one by one, GKE release channels / surge; (5) Secrets in production: encryption at rest with KMS and External Secrets Operator (S25 has base64 only); (6) the **sidecar** pattern (one passing mention); (7) blue-green and canary as named strategies (2 mentions, no lab); (8) Jenkins running on Kubernetes (`kubectl run`, `exec` to read the initial admin password); (9) the L1/L2/L3 ownership model around monitoring.
- **Already covered by us (no gap):** Namespaces, Deployments and rollouts/rollback, Services, Ingress, PV/PVC and StatefulSet (S25), ConfigMap/Secret, probes, HPA basics, `describe`/`logs --previous`/`exec`, `ImagePullBackOff`/`CrashLoopBackOff`/`OOMKilled`.
- **Statements not to carry over as written:** `drain ... --force` is shown as routine (it deletes pods that no controller owns); "DaemonSets cannot be evicted" (drain skips them by design, hence `--ignore-daemonsets`); Day-6 mixes taints and tolerations with draining (cordon/drain is a different mechanism); a `Pending` pod from lack of capacity is fixed by **requests**/capacity, not "resource limits"; the CrashLoopBackOff example (limit 300 MB, needs 500 MB) is an OOMKilled case; a canary of "10%, 20%, 30%" on a plain Service only works through the replica ratio, real percentages need a mesh or Gateway weights; slow starts should use a `startupProbe` (the "up to 500 seconds" probe delay is a workaround); Kubernetes version numbers 1.35 to 1.38 and "1.37 is latest" are unverified; the Jenkins pod has no volume, so its data is lost with the pod; the "bash vs /bin/bash" remark is noise.
- **Noise to ignore:** batch dates, homework and action-item lists, open questions, job and salary lines.

## 🧪 Kind tests, 27 November 2026 (items a to e of STATUS_RESUME_HERE item 6)
Local kind cluster, Kubernetes v1.37.0, 1 control plane + 3 workers. Fixtures in `social-content/course-product/_lab_tools/k8s-extras/`. Cluster deleted afterwards.
- **a) cordon / drain / PDB.** `cordon` gives `Ready,SchedulingDisabled`; running pods stay. `drain` with no flags fails: `cannot delete DaemonSet-managed Pods (use --ignore-daemonsets to ignore)` (kindnet, kube-proxy). With `--ignore-daemonsets` the two Deployment pods were evicted and recreated on other nodes. A bare pod (no controller) blocks drain: `cannot delete Pods that declare no controller (use --force to override)`; **with `--force` it was deleted for good and never came back** (the upstream notes show `--force` as routine). A pod with an `emptyDir` blocks drain: `cannot delete Pods with local storage (use --delete-emptydir-data to override)`; under a Deployment it was evicted and recreated with an empty volume. **PDB:** with 4 replicas and `minAvailable: 3` the drain went through one eviction at a time; with `minAvailable: 4` (0 allowed disruptions) the drain **hung until `--timeout` and left the node cordoned**, pods untouched. **`uncordon` did not move pods back**: 6 pods stayed on one node, new pods (scale to 8) went to the empty nodes.
- **b) taints, tolerations, nodeSelector.** All workers tainted `dedicated=db:NoSchedule`: a plain pod stayed `Pending` with `0/4 nodes are available: 4 node(s) had untolerated taint(s)` (the 4th is the control plane's own taint); a pod with a matching toleration ran; removing the taints let the Pending pod schedule by itself. `NoSchedule` left an already-running pod alone; **`NoExecute` evicted it** (and, with no controller, it was gone). `nodeSelector: {disk: ssd}` with no such label: `Pending`, `3 node(s) didn't match Pod's node affinity/selector`; labelling one node fixed it at once. So cordon/drain is "stop scheduling and move pods away", a taint is a rule on the node that pods must tolerate; the upstream Day-6 note mixes them.
- **c) HPA.** metrics-server needs `--kubelet-insecure-tls` on kind. Target 50% CPU, min 1, max 6, two busy-loop pods. **Scale-up:** desired replicas 3 after 15 s, 4 after about 45 s, 6 after about 100 s (the HPA scale-up policy plus pod start). **Scale-down, default behavior:** load stopped at 16:22:43, CPU 1% by 16:23:29, but desired replicas stayed at 6 until **16:27:58 (about 5 minutes later, the default 300 s stabilization window)**, then 6 to 3 and 3 to 1 within 30 s. **With `behavior.scaleDown.stabilizationWindowSeconds: 30`:** load stopped 16:31:49, first drop at 16:32:29 (about 40 s), 1 replica by 16:32:55. Not tested: a bursty load to show flapping.
- **d) blue-green and canary on a plain Service.** Blue-green by changing the Service selector (`color: blue` to `color: green`): all 40 requests moved to green; switching back moved all back (once, a check made right after the patch still showed green, so wait a few seconds and check before declaring a rollback done). Canary by replica ratio with the selector on `app` only: 1 green of 10 pods gave 17 of 200 requests (8.5%); 1 of 3 pods gave 32 of 90 (36%). **A plain Service can only split by pod count**, so 5% needs 1 of 20 pods. Not tested: weights through the Gateway API or a service mesh.
- **e) sidecar.** Classic two-container pod: the app writes to a file on a shared `emptyDir`, `kubectl logs -c app` is empty, `kubectl logs -c log-shipper` shows the lines. **Native sidecar** (an init container with `restartPolicy: Always`, on by default in v1.37) ran the same way and is listed under `initContainerStatuses`. **In a Job** the difference matters: with a classic sidecar the Job stayed `Running 0/1` and the pod `1/2 NotReady` for 45 s after the work container had finished; with a native sidecar the Job showed `Complete 1/1`.
- **Cost:** none (local Docker). Tools downloaded to the scratch area only: kind v0.33.0 (sha256 verified), metrics-server manifest v0.9.1.


## 🎫 Tickets and K8s guide placement (2026-11-28 to 29)
- **K8s items a to e placed** (after the 27 Nov kind tests): node maintenance in S23 (B3b), taints/tolerations/nodeSelector and the HPA window in S24, sidecar in S25 (guide only), blue-green and canary in S31B (optional). Scripts changed for S23 Ep2, S24 Ep1 and Ep4, S31B Ep3.
- **Analogy depth:** the Atithi story vocabulary runs through every session, but the real-client layer (Mrs. Mehta tickets) existed only in Session 0 and five pilots (8, 13, 22, 25, 31). It now covers Sessions 1 to 33. Technical sections stay plain; the story words live in the client's voice only.
- **Ticket rules we followed:** use only results the guide actually ran; write everything untested into the handover note's Known gaps; no "|" inside markdown table cells; a ticket box goes before the first "## " heading after the intro table, the handover note before the end marker, one script paragraph in the first lab scene. The insertion scripts assert that "ATITHI-" is not already present, so they cannot double-insert.
- **Facts found while writing tickets:** the S15 constraint is the basic role plus one narrow policy for stop-dev, not only the basic policy; S29's db group is only used to show Vault; S32's "no real LLM call" is by choice (account had no API credit; a subscription is not API credit); S33's tests did not use any AI assistant or host app.
- **Fixed 2026-11-30:** the Session 0 ticket card (Scene 4 of Episode 4, an on-screen card, not spoken text) now shows ATITHI-001 instead of ATITHI-008. Scene timestamps were also re-timed on 2026-11-30, see below.

## 🧪 Jenkins on Kubernetes, kind test (2026-11-29, item h)
- Upstream demo (`kubectl run jenkins ...`, expose as LoadBalancer) is a bare pod: no owner, not recreated, data in the container disappears. The upstream scenario S2 answer (Deployment or StatefulSet with a PVC, or the Helm chart) is right; we confirmed the Deployment with PVC variant. Full numbers and files: S25 guide C6 and `_lab_tools/k8s-extras/jenkins/`.
- Lessons not in the upstream notes: use `strategy: Recreate` with a ReadWriteOnce home (default RollingUpdate overlapped two Jenkins pods for about 20 s); a local-path PV pins the pod to one node; set a memory request and limit (128Mi killed it, 570 MB at start-up, about 330 MB later).
- Tooling gotcha (Docker 29.8.2, kind 0.33.0): `kind load docker-image` fails with a missing digest for multi-platform images; import a single-platform `docker save` tar with `ctr` instead.
- Still untested for item h: Helm chart, the Kubernetes plugin (agent pod per build), GKE disks, a real LoadBalancer.

## 🧭 Upstream sessions 34 to 59 are already covered (2026-11-30)
- All upstream sessions 34 to 59 are mapped into our 33 sessions by `SYLLABUS_BLUEPRINT.md` (for example 34 to 24, 35 and 51 to 25, 36 and 37 to 26, 38 and 39 to 27 and 28, 40 to 42 to 29, 47 and 54 to 30, 50 to 31, 55 and 56 to 32, 57 and 59 to 33). The dropped items were S45 (ATS resume), S46 (students' choice), S58 (graduation), the Kafka note, Mock-Interview and the free workshops.
- S45 was rewritten as our own Session 34. Its source contained branding and salary claims, so only the idea of a career session was reused. Kafka, Splunk and the n8n tangents remain dropped; Kafka and Splunk are listed as `paper` in the Session 34 ledger so a student does not claim them.

## ⏱ Timestamps were about three times the narration (2026-11-30)
- The scene timestamps in the scripts were nominal slots from the first draft (about 290 words per episode). The scripts later grew to about 684 spoken words per episode, but the slots stayed, so the claimed "about 36 h" was about 2.8 times the real narration (about 13.2 h measured from 148 teleprompter timelines, about 125 words per minute).
- Re-timed on 2026-11-30 with narration + 25 percent + 2 minutes per lab scene (about 22 h core). The lab allowance is a placeholder: measure real screen time when the labs are recorded, then adjust `LAB_SECONDS` in `_lab_tools/retime_scenes.py` and re-run.
- The ad's "about 22 h" is still a plan figure: check it against the finished recordings before publishing.

## ☸️ GKE Standard results (2026-11-30)
- **Standard shows what Autopilot hides:** node-exporter and kubelet metrics work with no extra values file; GKE exposes no etcd, scheduler, controller-manager or kube-proxy targets, so the chart makes none.
- **Community dashboards age:** dashboard 11594 uses the old `container_name` label; half its queries return data on a current cluster. Fix labels in Explore before blaming Prometheus.
- **Public Grafana needs two changes at once:** a new admin password and `loadBalancerSourceRanges`, because the chart's default password is public knowledge.
- **A zonal disk follows a pod only inside its zone** (the move to the other node worked because both nodes are in the same zone); the detach wait is about 20 s.
- **A surge upgrade is not zero downtime for a one-replica app** (about 55 s per drain with `Recreate`). The API did not fail in our 5-second samples, although docs warn a zonal control plane can be unavailable during its upgrade.
- **Secret Manager add-on:** the mount is gated by the service account's IAM grant; rotation to a running pod is not automatic by default.
