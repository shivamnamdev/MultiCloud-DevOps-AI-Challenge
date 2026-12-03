import sys; sys.path.insert(0, "_lab_tools/diagrams")
from kit import Diagram
from captions_hi import HI
B = "social-content/course-product/"
def flow(d, y, items, x0=24, w=160, h=64, gap=28):
    xs = []
    for i, (t, s, c) in enumerate(items):
        x = x0 + i * (w + gap); xs.append(x); d.card(x, y, w, h, t, s, c)
    for i in range(len(items) - 1):
        d.arrow([(xs[i] + w, y + h/2), (xs[i+1], y + h/2)], "")
    return xs

def story_key(d, y, lines):
    """Separate key strip: story words -> real names, never mixed into the cards (version 2 story, 2026-12-03)."""
    d.zone(24, y, 1052, 30 + 24 * len(lines), "In the story (Atithi Hotels, version 2): story word -> real name", "orange", dashed=True)
    for k, t in enumerate(lines):
        d.note(44, y + 42 + 24 * k, t)

# ---------- S22
d = Diagram(1100, 730, "From Dockerfile to a small, safe, tagged image (Session 22)",
            "A Dockerfile builds an image. Keep it small, non-root and free of secrets, then tag it and push it to a registry.")
flow(d, 90, [("Dockerfile", "the build instructions", "gray"), ("Build", "cache order matters", "blue"),
             ("Image", "small, non-root", "green"), ("Scan", "Trivy, parts list", "orange"), ("Registry", "tags and a digest", "purple")], w=170, gap=45)
d.zone(24, 200, 520, 200, "Three images, three sizes", "green")
d.card(44, 240, 480, 44, "rooms:full  1.63 GB", "the full Python base", "red")
d.card(44, 296, 480, 44, "rooms:single  227 MB", "slim base, one stage", "orange")
d.card(44, 352, 480, 36, "rooms:slim  about 228 MB, uid 10001, cannot write /etc", "", "green")
d.zone(576, 200, 500, 200, "Safe habits we tested", "red")
d.note(596, 246, "A secret in a layer stays in the image history.")
d.note(596, 272, "A build secret kept out of the layers is not found.")
d.note(596, 306, "Health check fails on purpose: the container turns unhealthy.")
d.note(596, 332, "Wrong listening address: unreachable from outside the container.")
d.note(596, 366, "Exec form CMD lets the app receive the stop signal.")
d.zone(24, 430, 1052, 130, "Tags and the registry", "purple")
d.card(44, 470, 320, 64, "Git tag v1.0.0", "makes image tags 1.0.0 and sha-1234567", "purple")
d.card(394, 470, 320, 64, "Pull by digest", "a tag can move; a digest cannot", "orange")
d.card(744, 470, 312, 64, "Workflow on GitHub", "read it, check it, then run it", "blue")
story_key(d, 580, ["set-up sheet, base design -> Dockerfile, base image   ·   \"mat bhejo\" list -> .dockerignore   ·   workshop part, stall part -> multi-stage build   ·   worker without the master key -> non-root USER",
                   "edition label, revision number, content number -> version tag, Git SHA tag, digest   ·   supplier's catalogue -> registry   ·   parts list -> SBOM"])
d.note(24, 690, "Run on Docker Desktop on a Mac. Not run: the GitHub workflow, a working amd64 build, ECR, GHCR with a real token, image signing.", "#8a94a3")
d.save(B + "SESSION-22_dockerfile-and-registries/diagrams/dockerfile-image-registry.svg")

# ---------- S23
d = Diagram(1100, 770, "Inside Kubernetes: the architecture (Session 23)",
            "You declare the desired state. The control plane compares it with reality and keeps fixing the difference.")
d.card(24, 100, 130, 64, "You", "kubectl", "gray")
d.zone(190, 80, 540, 190, "Control plane", "purple")
d.card(210, 120, 240, 56, "API server", "the only front door", "purple")
d.card(480, 120, 230, 56, "etcd", "the cluster's state store", "purple")
d.card(210, 196, 240, 56, "Scheduler", "picks a node", "purple")
d.card(480, 196, 230, 56, "Controllers", "match desired and actual", "purple")
d.arrow([(154, 132), (210, 148)], "")
d.zone(760, 80, 316, 190, "Worker node", "blue")
d.card(780, 120, 276, 56, "kubelet", "the agent on every node", "blue")
d.card(780, 196, 276, 56, "Pods", "the work", "green")
d.arrow([(730, 222), (780, 222)], "")
d.zone(24, 300, 520, 230, "What we measured on kind (3 nodes)", "orange")
d.note(44, 346, "Stop a worker: NotReady after about 50 s.")
d.note(44, 372, "Its pods are replaced after about 6 minutes (356 s).")
d.note(44, 398, "Stop the control plane: pods already running still answer 200.")
d.note(44, 424, "But nothing new can be scheduled or changed.")
d.note(44, 458, "Docker's --restart unless-stopped is not the same as this.")
d.zone(576, 300, 500, 230, "Planned maintenance", "green")
d.card(596, 340, 220, 56, "cordon", "no new pods here", "orange")
d.card(846, 340, 210, 56, "drain", "move the pods away", "green")
d.arrow([(816, 368), (846, 368)], "")
d.card(596, 420, 460, 70, "PodDisruptionBudget", "minAvailable 4 on 4 replicas: the drain waits and moves nothing", "red")
d.note(24, 570, "Pods have labels; a selector that matches nothing selects nothing. A local image must be loaded into the cluster. Do not rely on the latest tag.")
story_key(d, 600, ["expo coordinator -> Kubernetes   ·   coordinator's office -> control plane   ·   reception, master record -> API server, etcd   ·   allocation officer, floor checkers -> scheduler, controllers",
                   "a hall that hosts stalls -> node   ·   resident manager -> kubelet   ·   stall space -> pod   ·   entrance closed, stalls moved out -> cordon, drain   ·   \"at least N open\" -> PodDisruptionBudget"])
d.note(24, 730, "Run on kind (three nodes); GKE Autopilot also tested. Not tested: EKS, AKS, etcd backup, a three-control-plane cluster.", "#8a94a3")
d.save(B + "SESSION-23_kubernetes-architecture/diagrams/cluster-architecture.svg")

# ---------- S24
d = Diagram(1100, 790, "Five sick pods, a bad release, one name (Session 24)",
            "Learn to name why a pod is sick, then undo a bad release, then give the pods one stable name.")
d.zone(24, 80, 520, 330, "Five sick pods, five causes", "red")
rows = [("Image not found", "ErrImagePull, a tag that does not exist"), ("Crashes at start", "exit 1: read the logs"),
        ("OOMKilled", "exit 137: over its memory limit"), ("Pending", "Insufficient cpu: no node fits"), ("Command not found", "exit 127")]
for i, (t, s) in enumerate(rows):
    d.card(44, 118 + i * 58, 480, 50, t, s, "red")
d.zone(576, 80, 500, 330, "A bad release, undone", "orange")
d.card(596, 120, 460, 56, "Deployment", "keeps N pods of this image", "blue")
d.card(596, 200, 460, 56, "set image to a missing tag", "new pods cannot start", "red")
d.card(596, 280, 460, 56, "Old pods keep serving", "nothing is down", "green")
d.card(596, 355, 460, 44, "rollout undo", "the image is back to the old tag", "green")
d.arrow([(826, 176), (826, 200)], ""); d.arrow([(826, 256), (826, 280)], ""); d.arrow([(826, 336), (826, 355)], "")
d.zone(24, 440, 520, 170, "Two namespaces, one name", "blue")
d.card(44, 480, 220, 64, "Service", "a stable name", "blue")
d.card(294, 480, 230, 64, "Selector", "wrong label: reaches nothing", "red")
d.arrow([(264, 512), (294, 512)], "")
d.note(44, 580, "The name answers from any namespace.")
d.zone(576, 440, 500, 170, "On GKE Autopilot", "purple")
d.note(596, 490, "Autoscaler: 2 to 5 replicas in about 40 s under heavy load.")
d.note(596, 516, "Real cluster and load balancer bill: delete everything,")
d.note(596, 542, "then check no cluster, balancer or disk is left.")
story_key(d, 640, ["stall space's state board -> pod phase, STATUS   ·   diary -> Events   ·   count order, standing order -> ReplicaSet, Deployment   ·   back to the old design -> rollout undo",
                   "sections of the expo -> namespaces   ·   permanent extension number -> Service   ·   checker with the meter -> HPA   ·   landlord runs the coordinator -> GKE Autopilot"])
d.note(24, 750, "Parts A to C ran on kind. Part D ran twice on live GKE Autopilot (us-central1, then asia-south1).", "#8a94a3")
d.save(B + "SESSION-24_kubernetes-workloads-on-gke/diagrams/sick-pods-releases.svg")

# ---------- S27
d = Diagram(1100, 730, "Infrastructure as code: Terraform (Session 27)",
            "Write what you want. Terraform shows the plan, builds it, remembers what it built, and notices drift.")
flow(d, 90, [("Code", "HCL files", "gray"), ("plan", "10 to add", "blue"), ("apply", "about 26 s", "green"),
             ("State", "what Terraform built", "purple"), ("plan again", "No changes", "green")], w=170, gap=45)
d.zone(24, 200, 520, 200, "Guards and drift", "orange")
d.note(44, 246, "Size rule: m5.24xlarge is refused (t3.micro, small, medium).")
d.note(44, 272, "Drift: a tag changed by hand shows as a difference;")
d.note(44, 298, "one apply puts it back.")
d.note(44, 332, "Bad input is stopped at plan time, before anything is built.")
d.zone(576, 200, 500, 200, "Renames and destroy", "purple")
d.note(596, 246, "Rename a resource: a moved block, 0 changes, same instance.")
d.note(596, 272, "Without it the plan says 1 to add, 1 to destroy.")
d.note(596, 306, "destroy removes things in dependency order.")
d.note(596, 332, "Protect the state: it is the truth Terraform trusts.")
d.zone(24, 430, 1052, 110, "Where to practise", "blue")
d.card(44, 466, 480, 56, "Part A: no cloud", "the whole workflow on your laptop", "green")
d.card(550, 466, 506, 56, "Parts B to D: a VPC on AWS", "10 resources, SSH to the public IP works", "orange")
story_key(d, 570, ["master plan -> Terraform code   ·   authorised builder -> provider   ·   \"pehle dikhao\", banwao, sab lautao -> plan, apply, destroy   ·   as-built map -> state",
                   "hand change -> drift   ·   \"naam badla\" note -> moved block   ·   passages, set of passages, main gate, door guard, hall -> VPC, subnet, internet gateway, security group, instance"])
d.note(24, 680, "Part A and the commands ran in Docker (Terraform 1.17.2). Parts B to D ran on real AWS in ap-south-1 (apply about 26 s).", "#8a94a3")
d.save(B + "SESSION-27_terraform-foundations/diagrams/terraform-workflow.svg")

# ---------- S28
d = Diagram(1100, 750, "Terraform at team size: remote state, modules, a check (Session 28)",
            "Keep the state in a locked S3 bucket, build from one module, and scan the code before anyone applies.")
d.zone(24, 80, 520, 240, "Remote state in S3", "blue")
d.card(44, 120, 220, 64, "S3 bucket", "state, with versions", "orange")
d.card(294, 120, 230, 64, "Lock", "second apply: 412", "red")
d.arrow([(264, 152), (294, 152)], "")
d.note(44, 220, "Two applies at once: PreconditionFailed with Lock Info.")
d.note(44, 246, "Old versions of the state are kept as a backup.")
d.note(44, 280, "The bucket is made once, by hand. In us-east-1 a location constraint is refused.")
d.zone(576, 80, 500, 240, "One module, two environments", "purple")
d.card(596, 120, 210, 64, "Module", "inputs, resources, outputs", "purple")
d.card(846, 120, 210, 64, "dev and prod", "same code, new values", "green")
d.arrow([(806, 152), (846, 152)], "")
d.note(596, 220, "A bad range (10.20.0.0) or name (banana): Invalid value.")
d.note(596, 246, "Rename inside the module: 6 to add and 6 to destroy, unless a moved block gives 0.")
d.note(596, 280, "envs/dev plan: 29 to add.")
d.zone(24, 350, 1052, 160, "The check in a pull request", "green")
d.card(44, 390, 320, 64, "trivy config", "scans the Terraform text", "green")
d.card(394, 390, 320, 64, "Bad folder", "exits 1: blocked", "red")
d.card(744, 390, 312, 64, "Good folder", "exits 0: passes", "green")
d.note(44, 482, "Real apply: the load balancer served a page from a private instance; no password in the state.")
story_key(d, 540, ["as-built map in the warehouse, its lock -> remote state in S3, state locking   ·   standard chapter of the plan -> module   ·   plan's X-ray -> IaC scan (trivy config)",
                   "marshal, festival-season halls, records office -> ALB, Auto Scaling Group, RDS   ·   read badge, build badge -> tf-plan and tf-apply roles (OIDC)"])
d.note(24, 650, "Ran on real AWS (ap-south-1, Terraform 1.17.2 in Docker). Not run: the CI workflow on GitHub, OIDC, the Trivy action (the CLI ran).", "#8a94a3")
d.save(B + "SESSION-28_terraform-on-aws/diagrams/state-modules-check.svg")

# ---------- S29
d = Diagram(1100, 770, "Configuration management: Ansible (Session 29)",
            "One control node, an inventory of servers, and a playbook that changes only what is wrong.")
d.card(24, 110, 190, 64, "Control node", "ansible, your files", "purple")
d.card(250, 110, 190, 64, "Inventory", "groups of servers", "blue")
d.arrow([(214, 142), (250, 142)], "")
d.zone(480, 80, 596, 150, "Three servers, over SSH, no agent", "green")
d.card(500, 120, 170, 64, "web1", "ping: pong", "green")
d.card(690, 120, 170, 64, "web2", "ping: pong", "green")
d.card(880, 120, 176, 64, "db1", "ping: pong", "green")
d.arrow([(440, 142), (500, 152)], "SSH")
d.zone(24, 260, 520, 190, "A playbook, run safely", "blue")
d.note(44, 306, "Ad-hoc twice: first CHANGED, then changed: false.")
d.note(44, 332, "--check --diff previews the change first.")
d.note(44, 358, "A second playbook run: changed=0 on both.")
d.note(44, 392, "Break nginx on one server: that one shows changed=3.")
d.zone(576, 260, 500, 190, "Role, template, Vault", "purple")
d.note(596, 306, "A role is a reusable package of tasks.")
d.note(596, 332, "A Jinja2 template is filled from variables (change the port).")
d.note(596, 358, "Vault encrypts a password: $ANSIBLE_VAULT;1.1;AES256.")
d.note(596, 392, "Vault does not hide a secret you print yourself.")
d.zone(24, 480, 1052, 110, "Mistakes we made on purpose", "red")
d.note(44, 526, "Connect before trusting the host key. Stop nginx by hand. Use a wrong package name. Each shows a clear message.")
story_key(d, 610, ["setup crew, crew desk -> Ansible, control node   ·   back door and key -> SSH   ·   list of halls -> inventory   ·   checklist, steps -> playbook, tasks   ·   \"badla ho to hi\" step -> handler",
                   "checklist pack -> role   ·   blank form -> Jinja2 template   ·   locked pouch -> Ansible Vault   ·   \"zor se mat padho\" -> no_log"])
d.note(24, 730, "All parts ran in Docker (Ubuntu 24.04 containers with systemd, ansible-core 2.21.6). Not run: real cloud VMs, a real firewall.", "#8a94a3")
d.save(B + "SESSION-29_ansible/diagrams/ansible-fleet.svg")

# ---------- S30
d = Diagram(1100, 770, "The same ideas on a second cloud: Azure (Session 30)",
            "Different names, same shapes. Real Azure account, everything deleted the same day.")
d.zone(24, 80, 520, 220, "Guardrails and a private storage account", "blue")
d.card(44, 120, 220, 64, "Resource group", "the folder for a project", "blue")
d.card(294, 120, 230, 64, "Lock", "delete refused: ScopeLocked", "red")
d.arrow([(264, 152), (294, 152)], "")
d.note(44, 220, "Policy: require an owner tag. Untagged: RequestDisallowedByPolicy.")
d.note(44, 246, "Storage account: Standard_LRS, public blob access off, TLS 1.2.")
d.note(44, 272, "Old resources are untouched by a new policy.")
d.zone(576, 80, 500, 220, "Terraform on Azure", "purple")
d.note(596, 126, "plan: 2 to add. apply: storage account took 1 min 22 s.")
d.note(596, 152, "A tag changed by hand shows as drift, as on AWS.")
d.note(596, 186, "The script's role command fails: the guide has the fix.")
d.note(596, 212, "The script's az acr build fails on free accounts: fix given.")
d.zone(24, 330, 1052, 130, "Registry and cluster", "green")
d.card(44, 370, 220, 64, "ACR", "image registry", "orange")
d.card(294, 370, 220, 64, "AKS", "ready in 5 min 20 s", "green")
d.card(544, 370, 240, 64, "Load balancer", "rooms-service answers", "purple")
d.arrow([(264, 402), (294, 402)], ""); d.arrow([(514, 402), (544, 402)], "")
d.card(814, 370, 242, 64, "Delete the group", "about 6 min, MC_ group too", "red")
d.zone(24, 490, 1052, 110, "Azure DevOps", "orange")
d.note(44, 536, "Pipeline with a self-hosted agent, a first-run permission prompt, an approval on prod, and a branch policy on pull requests.")
story_key(d, 620, ["second landlord -> Azure   ·   project box -> resource group   ·   company staff directory -> Entra ID   ·   keyless hall badge -> managed identity   ·   \"mat lautao\" padlock -> resource lock",
                   "landlord-run coordinator, its catalogue -> AKS, ACR   ·   ready-made head office: planning wall, vault, conveyor, parts store -> Azure DevOps: Boards, Repos, Pipelines, Artifacts"])
d.note(24, 730, "Run for real on a new Azure free account (Central India). Not tested: Key Vault, managed identities, Monitor, VMs, VNets, SQL, App Service, Bicep.", "#8a94a3")
d.save(B + "SESSION-30_azure-and-azure-devops/diagrams/azure-translation.svg")

# ---------- S31
d = Diagram(1100, 750, "The capstone: one pipeline from pull request to production (Session 31)",
            "A change must be reviewed and tested, then built, scanned, pushed and deployed. A failure at any gate stops it.")
flow(d, 90, [("Pull request", "reviewed", "blue"), ("Test", "must pass", "green"), ("Build", "the image", "green"),
             ("Scan", "bad base image fails", "orange"), ("Push", "needs the credential", "purple")], w=170, gap=45)
d.card(24, 210, 330, 64, "Deploy", "new version, then a health loop", "green")
d.arrow([(949, 154), (949, 190), (189, 190), (189, 210)], "")
d.card(384, 210, 330, 64, "Healthy?", "yes: done. No: roll back", "red")
d.arrow([(354, 242), (384, 242)], "")
d.zone(24, 310, 520, 200, "What stops a change", "red")
d.note(44, 356, "main is protected: BLOCKED / REVIEW_REQUIRED until reviewed.")
d.note(44, 382, "A failing test: the check shows error.")
d.note(44, 408, "Wrong registry password: Test, Build, Scan pass, Push fails (401).")
d.note(44, 434, "A release that crashes at start: the old version answers again.")
d.zone(576, 310, 500, 200, "How it shows on GitHub", "blue")
d.note(596, 356, "continuous-integration/jenkins/pr-merge on the PR.")
d.note(596, 382, "continuous-integration/jenkins/branch on the branch.")
d.note(596, 416, "A fixed test turns the PR CLEAN.")
d.note(596, 442, "Two branches scanned at once the first time: a known trap.")
d.note(24, 560, "Result: change /rooms, open a PR, get a review, merge, and the app shows the new data.")
story_key(d, 600, ["grand opening -> capstone   ·   review request, chief architect, green light, lock on the master, bell -> pull request, reviewer, required check, branch protection, webhook",
                   "foreman's conveyor -> Jenkins pipeline   ·   X-ray, supplier's catalogue -> Trivy, registry   ·   deploy slip, knock at the open sign -> deploy.sh, /health loop   ·   slip's swap -> rollback"])
d.note(24, 710, "Ran in the Docker practice stack: Jenkins 2.580.2 LTS, a private registry with a password (not GHCR), a Docker-in-Docker build machine. GitHub parts used a temporary public repo.", "#8a94a3")
d.save(B + "SESSION-31_capstone-cicd-pipeline/diagrams/capstone-pipeline.svg")

# ---------- S31B
d = Diagram(1100, 750, "Git is the truth: GitOps with Argo CD (Session 31B)",
            "The cluster follows Git. Change Git and the cluster changes; change the cluster by hand and Argo CD puts it back.")
d.step(0, "In GitOps, Git is the truth. The cluster follows it, and nobody pushes to the cluster by hand.")
d.step(1, "A Git repo holds the manifests: a base, plus a dev overlay and a prod overlay.")
d.card(24, 110, 260, 70, "Git repo", "base + dev and prod overlays", "purple")
d.step(2, "Argo CD watches Git and syncs the cluster to match it. The first sync is Synced and Healthy.")
d.card(344, 110, 200, 70, "Argo CD", "watches Git", "blue")
d.card(604, 110, 240, 70, "Cluster", "dev and prod namespaces", "green")
d.arrow([(344, 145), (284, 145)], "watch", lx=314, ly=145)
d.arrow([(544, 145), (604, 145)], "sync")
d.step(3, "Someone scales to 5 by hand. Argo CD sees OutOfSync, and with self-heal puts it back to the Git value in seconds.")
d.zone(24, 230, 520, 220, "Drift and self-heal", "orange")
d.note(44, 276, "Scale to 5 by hand: OutOfSync.", keep=True)
d.note(44, 302, "With selfHeal on: back to the Git value in seconds.", keep=True)
d.step(4, "One commit changes one environment: dev shows the new tag while prod keeps the old one.")
d.note(44, 336, "One commit changes one environment:", keep=True)
d.note(44, 362, "dev shows the new tag; prod keeps the old one.", keep=True)
d.step(5, "A bad release, a tag that does not exist: Synced but Progressing. One pod is in ImagePullBackOff, and the old pods still serve.")
d.zone(576, 230, 500, 220, "A bad release, and the way back", "red")
d.note(596, 276, "A tag that does not exist: Synced but Progressing,", keep=True)
d.note(596, 302, "one pod in ImagePullBackOff, old pods still serve.", keep=True)
d.step(6, "The way back is Git: git revert and push, and it is Healthy again in seconds. A manual rollback is refused while auto-sync is on.")
d.note(596, 336, "Fix: git revert and push; Healthy again in seconds.", keep=True)
d.note(596, 362, "argocd app rollback is refused while auto-sync is on.", keep=True)
d.step(7, "Guard rails: a project limits where an Application may deploy. One aimed at kube-system was refused.")
d.zone(24, 480, 1052, 90, "Guard rails", "purple")
d.note(44, 530, "A project limits where an Application may deploy: one aimed at kube-system was refused. One file can hold many Applications.", keep=True)
story_key(d, 600, ["site warden -> Argo CD   ·   config vault -> config repo   ·   \"vault jaisa?\" and \"theek chal raha?\" lights -> Sync Status, Health Status   ·   two switches -> prune, selfHeal",
                   "base orders, a section's page -> Kustomize base, overlay   ·   correction entry -> git revert   ·   the warden's permit -> AppProject   ·   template clerk -> ApplicationSet"])
d.note(24, 710, "Ran on a local kind cluster with an in-cluster Git server. Not run: a GitHub-hosted config repo, prune, webhooks, SSO. Blue-green and canary: plain Kubernetes only.", "#8a94a3")
d.save(B + "SESSION-31B_gitops-with-argo-cd/diagrams/gitops-argo.svg")
if "--movie" in sys.argv:
    print("s31b", d.movie(B + "SESSION-31B_gitops-with-argo-cd/diagrams/clip-gitops-argo", step_dur=3.8, crop_h=585))
    print("s31b hi", d.movie(B + "SESSION-31B_gitops-with-argo-cd/diagrams/clip-gitops-argo-hi", step_dur=4.4, crop_h=585, captions=HI["s31b"]))

# ---------- S32
d = Diagram(1100, 740, "An LLM API and a trained model, safely (Session 32)",
            "The LLM call is a risky dependency: handle failure and abuse. The model is checked, gated, released and watched.")
d.zone(24, 80, 520, 250, "Calling the LLM API", "blue")
d.card(44, 120, 220, 64, "review-helper", "scrubs, limits, calls", "blue")
d.card(294, 120, 230, 64, "Provider", "tested with a fake one", "gray")
d.arrow([(264, 152), (294, 152)], "")
d.note(44, 216, "429 then 200: retries once. 400 and 401: no retry.")
d.note(44, 242, "Hijacked answer refused with 502.")
d.note(44, 268, "Limit with two copies: a shared Redis counter, 5 in total.")
d.note(44, 294, "Metrics carry only outcome and direction labels.")
d.zone(576, 80, 500, 250, "Training and the gate", "purple")
d.card(596, 120, 210, 64, "train.py", "the model", "purple")
d.card(846, 120, 210, 64, "Quality gate", "precision, recall", "orange")
d.arrow([(806, 152), (846, 152)], "")
d.note(596, 216, "Shuffled labels: precision 0.10, recall 0.02.")
d.note(596, 242, "AssertionError: model below the quality gate, exit 1.")
d.note(596, 268, "The same gate ran in a real GitHub pipeline.")
d.zone(24, 360, 1052, 170, "Serve, release, roll back, watch", "green")
d.card(44, 400, 230, 64, "Container on kind", "serves the model", "green")
d.card(304, 400, 230, 64, "Release", "new model, new image", "blue")
d.card(564, 400, 230, 64, "Bad tag", "old pods keep answering", "red")
d.card(824, 400, 232, 64, "rollout undo", "the old model is back", "green")
d.arrow([(274, 432), (304, 432)], ""); d.arrow([(534, 432), (564, 432)], ""); d.arrow([(794, 432), (824, 432)], "")
d.note(44, 500, "Drift: lead_days shift 0.06 (normal), then 0.97 (last-minute bookings): BrainInputDrift fires for lead_days only.")
d.note(24, 570, "Do the sums before the first real call: a call costs money. Part F lists what to do when you are ready for a real call.")
story_key(d, 600, ["outside expert -> LLM API   ·   per-word bill -> tokens   ·   desk in the middle -> your backend service   ·   number tickets -> rate limit   ·   nakli expert -> fake client   ·   \"phone band after failures\" -> circuit breaker",
                   "trained brain -> model   ·   record card, label -> experiment tracking, model version   ·   brain ka darwaza -> quality gate   ·   a few tables first -> canary   ·   shadow brain -> shadow model   ·   drift -> data drift"])
d.note(24, 700, "Ran on macOS with Docker and kind v0.33.0. No real model call: the account had no credit, so quality and injection resistance on a real model were not tested.", "#8a94a3")
d.save(B + "SESSION-32_ai-apps-and-mlops-on-cloud/diagrams/ai-service-and-model.svg")

# ---------- S33
d = Diagram(1100, 740, "AIOps and a read-only MCP server (Session 33)",
            "A detector finds the real incident, a guarded helper acts, and a read-only MCP server lets an AI host look without breaking things.")
flow(d, 90, [("Alerts", "twenty become one", "red"), ("Detector", "sustained jump only", "blue"),
             ("Safe restart", "guarded", "orange"), ("Log", "who, what, when", "gray")], w=230, gap=44)
d.zone(24, 200, 520, 220, "Guards on the restart", "orange")
d.note(44, 246, "One spike: no alarm. Sustained: an alarm.")
d.note(44, 272, "Calm: 0 hits. Errors at 40 percent: 4 hits.")
d.note(44, 298, "Dry run exits 2. Three refusals exit 3:")
d.note(44, 324, "not on the allow-list, restarted recently, kill switch.")
d.note(44, 358, "Each attempt is logged with who asked.")
d.zone(576, 200, 500, 220, "The MCP server (atithi-hatch)", "purple")
d.card(596, 240, 220, 64, "AI host", "MCP client inside", "gray")
d.card(846, 240, 210, 64, "MCP server", "3 read-only tools", "purple")
d.arrow([(816, 272), (846, 272)], "")
d.note(596, 340, "Cluster side: get pods and logs yes; delete, exec,")
d.note(596, 366, "secrets, deployments and kube-system no.")
d.note(596, 392, "Bad names and namespaces refused before kubectl runs.")
d.zone(24, 450, 1052, 110, "Layers, not walls", "red")
d.note(44, 496, "Redaction hides a secret in a log, but it is a layer, not a wall: keep the other layers too.")
d.note(44, 522, "Refusals come back as isError=True through the real protocol; tail is clamped to 1 to 200.")
story_key(d, 580, ["night duty -> AIOps   ·   assistant -> AI (an LLM in a host app)   ·   service hatch -> MCP server   ·   control room -> monitoring (Prometheus, Grafana)   ·   alarm desk -> Alertmanager",
                   "duty manager -> on-call engineer   ·   duty badge -> Kubernetes Role and service account   ·   ladder steps -> autonomy levels   ·   kill switch -> KILL file"])
d.note(24, 700, "Run on macOS with Docker, kind v0.33.0, Prometheus 3 and the official MCP Python SDK. Not tested: a real AI host using the server, the Inspector UI, HTTP transport.", "#8a94a3")
d.save(B + "SESSION-33_aiops-and-mcp-servers/diagrams/aiops-and-hatch.svg")
