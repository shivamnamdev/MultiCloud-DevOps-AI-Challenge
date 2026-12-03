import sys; sys.path.insert(0, "_lab_tools/diagrams")
from kit import Diagram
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

# ---------- S16
d = Diagram(1100, 720, "Git's three places (Session 16)",
            "Your files move through three places on the way into the repository. Every command here is a step between two of them.")
d.card(24, 100, 280, 64, "Working folder", "files you edit", "gray")
d.card(410, 100, 280, 64, "Staging area", "what the next commit takes", "orange")
d.card(796, 100, 280, 64, "Repository (.git)", "every commit, with author and date", "green")
d.arrow([(304, 132), (410, 132)], "git add")
d.arrow([(690, 132), (796, 132)], "git commit")
d.zone(24, 210, 520, 170, "Undo moves", "blue")
d.note(44, 256, "Take a file out of the tray:   git restore --staged file")
d.note(44, 282, "Throw away edits in the folder:   git restore file")
d.note(44, 308, "Both were tested; the second cannot be undone.")
d.zone(576, 210, 500, 170, "Keep things out", "orange")
d.note(596, 256, ".gitignore: .env, node_modules/, *.log")
d.note(596, 282, "Committed before you ignored it? Ignoring does nothing.")
d.note(596, 308, "git rm --cached stops tracking, but the old secret")
d.note(596, 334, "is still in history: treat a real secret as leaked.")
d.zone(24, 410, 1052, 150, "Branches, merges and conflicts", "purple")
d.card(44, 450, 220, 64, "Branch", "a pointer, not a copy", "purple")
d.card(310, 450, 220, 64, "Merge", "fast-forward or a merge commit", "green")
d.card(576, 450, 250, 64, "Conflict", "CONFLICT in style.css, status UU", "red")
d.card(856, 450, 200, 64, "Inside .git", "objects, refs (Part D)", "gray")
d.arrow([(264, 482), (310, 482)], ""); d.arrow([(530, 482), (576, 482)], "")
story_key(d, 590, ["blueprint -> code   ·   revision book -> Git repository   ·   drawing table -> working directory   ·   approval tray -> staging area   ·   revision -> commit",
                   "draft, master -> branch, main   ·   \"you are here\" pin -> HEAD   ·   two designers moved the same wall -> merge conflict   ·   the book's back room -> .git"])
d.note(24, 695, "Run for real on macOS (Git 2.54) with an automated self-check of 39 checks. Not tested: Windows Git Bash, rebase, the editor screens.", "#8a94a3")
d.save(B + "SESSION-16_git-and-github/diagrams/three-places.svg")

# ---------- S16B
d = Diagram(1100, 750, "Working in a team on GitHub (Session 16B)",
            "Work on a branch, open a pull request, keep main protected. When you must undo, pick the move for where you are.")
flow(d, 90, [("Branch", "off main", "blue"), ("Commit", "small steps", "green"), ("Push", "to your branch", "orange"),
             ("Pull request", "review, checks", "purple"), ("Merge", "into main", "green")], w=170, gap=45)
d.zone(24, 200, 330, 200, "main is protected", "red")
d.note(44, 248, "Direct push to main is refused:")
d.note(44, 272, "GH006 Protected branch update failed.")
d.note(44, 296, "Changes must go through a pull request.")
d.note(44, 330, "Out of date? Update the branch, then merge.")
d.zone(385, 200, 330, 200, "Before you push", "blue")
d.note(405, 248, "reset --soft: keep the work staged")
d.note(405, 272, "reset (mixed): keep the files")
d.note(405, 296, "reset --hard: file and commit gone")
d.note(405, 330, "Mistake? git reflog, reset --hard HASH.")
d.zone(746, 200, 330, 200, "After you push", "orange")
d.note(766, 248, "Never reset: use git revert.")
d.note(766, 272, "A merge needs revert -m 1.")
d.note(766, 306, "--force-with-lease is safer than --force,")
d.note(766, 330, "but we found a catch (guide D3).")
d.zone(24, 430, 1052, 130, "Day-to-day tools", "purple")
d.card(44, 470, 240, 64, "stash", "park unfinished work", "purple")
d.card(310, 470, 240, 64, "detached HEAD", "visit an old revision", "gray")
d.card(576, 470, 240, 64, "cherry-pick", "take one commit", "green")
d.card(842, 470, 214, 64, "fork + upstream", "the outside contributor", "orange")
story_key(d, 580, ["vault -> GitHub   ·   chief architect's review -> pull request   ·   lock on the master -> branch protection   ·   designer's drawer -> stash   ·   archive reading room -> detached HEAD",
                   "lifting one page -> cherry-pick   ·   removing own unshared pages -> reset   ·   correction entry -> revert   ·   outside contractor's own copy -> fork   ·   release stamp -> tag"])
d.note(24, 692, "Run for real on GitHub: free personal account, public repo, SSH, gh, Git 2.54. A real fork from a second account was tested in Part E.", "#8a94a3")
d.note(24, 714, "Not tested: required approvals, CODEOWNERS, merge queue, squash and rebase buttons, GitLab, Bitbucket, signed commits, the browser screens.", "#8a94a3")
d.save(B + "SESSION-16B_github-and-team-workflows/diagrams/team-workflow.svg")

# ---------- S17
d = Diagram(1100, 690, "Jenkins: the first jobs and the first pipeline (Session 17)",
            "A job runs steps and shows a log. The same steps, written as a Jenkinsfile, live in the repository.")
flow(d, 100, [("Jenkins", "2.580.2 LTS in Docker", "purple"), ("Job", "parameter, shell step", "blue"),
              ("Build", "red or green", "orange"), ("Console log", "read from the bottom", "green")], w=230, gap=44)
d.zone(24, 210, 520, 200, "Read a red build", "red")
d.note(44, 256, "Start at the bottom: Finished: FAILURE.")
d.note(44, 282, "The line just above it names the step: exit 1.")
d.note(44, 308, "Read upward to the first error.")
d.note(44, 342, "A wrong test expectation fails the build on purpose.")
d.zone(576, 210, 500, 200, "From job to Jenkinsfile", "green")
d.card(596, 250, 220, 64, "Freestyle job", "settings in the screen", "blue")
d.card(846, 250, 210, 64, "Jenkinsfile", "stages, in the repo", "green")
d.arrow([(816, 282), (846, 282)], "")
d.note(596, 356, "Why in the repo: versioned and reviewed with the code.")
d.note(596, 380, "Clean up the jobs you made.")
d.card(24, 440, 520, 64, "Permission wall", "a job that may not do something fails loudly", "orange")
story_key(d, 530, ["workshop and foreman -> Jenkins   ·   foreman's office -> controller   ·   workbench -> agent   ·   job card -> job   ·   fabricate, inspect -> build, test   ·   finished unit -> artifact",
                   "workshop tools, materials list -> Maven, pom.xml   ·   conveyor, stations -> pipeline, stages   ·   conveyor instructions kept with the blueprint -> Jenkinsfile in the repo"])
d.note(24, 640, "Parts B to D ran on Jenkins 2.580.2 LTS in Docker. Jobs were made through the Jenkins command line with the", "#8a94a3")
d.note(24, 660, "settings the browser forms would save; the web pages were not clicked through.", "#8a94a3")
d.save(B + "SESSION-17_jenkins-foundations/diagrams/jenkins-first-pipeline.svg")

# ---------- S18
d = Diagram(1100, 730, "A smarter pipeline: approval, trigger, messages, shared library (Session 18)",
            "The pipeline pauses for a human without holding an executor, starts by itself, and shares one library.")
d.zone(24, 80, 640, 200, "The pipeline", "blue")
flow(d, 130, [("Build, test", "stages", "green"), ("Approval", "input inside timeout, no agent", "orange"), ("Deploy", "when ENV is staging", "purple")], x0=44, w=180, gap=28, h=80)
d.note(44, 250, "ENV = dev skips Approval and Deploy. staging pauses with 0 busy executors.")
d.zone(24, 310, 640, 170, "A trigger, not a button", "purple")
d.card(44, 350, 180, 64, "Git push", "a new commit", "gray")
d.card(252, 350, 180, 64, "Jenkins", "polls when notified", "purple")
d.card(460, 350, 180, 64, "Build", "runs the pipeline", "green")
d.arrow([(224, 382), (252, 382)], ""); d.arrow([(432, 382), (460, 382)], "")
d.note(44, 450, "A normal Jenkins answers 401 without a token. Our practice setup skipped it.")
d.zone(696, 80, 380, 400, "Tell me when it breaks", "red")
d.note(716, 130, "Failure: send a message.")
d.note(716, 156, "Recovery: send another when it is fixed.")
d.note(716, 190, "Linter check: validate the Jenkinsfile")
d.note(716, 214, "before you push (a typo in stages).")
d.card(716, 260, 340, 64, "Shared library ci-lib", "pinned: @v1.0, @v1.1", "orange")
d.note(716, 350, "@v1.0 keeps the old message format.")
d.note(716, 376, "@v1.1 shows the new one.")
d.note(716, 402, "@v9.9 fails: that version does not exist.")
story_key(d, 500, ["workshop bell -> webhook (here the Git plugin's notifyCommit)   ·   \"yes\" gate -> input   ·   stations side by side -> parallel   ·   \"fixed now\" note -> post fixed",
                   "attachments -> plugins   ·   announcement board, duty badge -> SNS topic, IAM role   ·   workshop standard manual and its editions -> shared library, version tags"])
d.note(24, 610, "Practice shortcuts (never on a real server): no setup wizard, a folder path as the repository URL, notifyCommit without a token.", "#a52a27")
d.note(24, 650, "Ran on Jenkins 2.580.2 LTS in Docker with a local AWS emulator. Jobs were made through the command line; the browser pages and the", "#8a94a3")
d.note(24, 670, "approval button were not clicked (we used the same URL the button calls).", "#8a94a3")
d.save(B + "SESSION-18_jenkins-pipelines-and-plugins/diagrams/pipeline-webhook-library.svg")

# ---------- S19
d = Diagram(1100, 750, "Many branches, safe credentials, and a backup you restore (Session 19)",
            "Jenkins that survives: a pipeline per branch, secrets handled with care, a backup proven by restoring it.")
d.zone(24, 80, 520, 220, "One pipeline per branch", "blue")
d.card(44, 120, 220, 64, "Multibranch Pipeline", "scans the repository", "blue")
d.card(294, 120, 230, 64, "A job per branch", "delete a branch: job goes", "green")
d.arrow([(264, 152), (294, 152)], "")
d.note(44, 220, "Pull requests and fork warnings: GitHub only, not tested.")
d.zone(576, 80, 500, 220, "Credentials", "red")
d.note(596, 126, "A secret is masked when printed exactly:")
d.note(596, 152, "plain and base64 show ****.")
d.note(596, 178, "Reversed or spaced text is readable.")
d.note(596, 212, "An administrator can still see everything.")
d.note(596, 246, "Controller executors set to 0: builds wait for an agent.")
d.zone(24, 330, 520, 220, "Backup and the restore test", "green")
d.card(44, 370, 230, 64, "Backup", "about 190 MB, mostly plugins", "green")
d.card(304, 370, 220, 64, "Restore test", "into a fresh Jenkins", "purple")
d.arrow([(274, 402), (304, 402)], "")
d.note(44, 470, "Inside: secrets/master.key, credentials.xml, jobs/.")
d.note(44, 496, "A backup without secrets/ cannot read the credentials.")
d.zone(576, 330, 500, 220, "An agent over SSH", "purple")
d.card(596, 370, 200, 64, "Credential", "the agent's SSH key", "orange")
d.card(826, 370, 230, 64, "Agent node", "a container over SSH", "purple")
d.arrow([(796, 402), (826, 402)], "")
d.note(596, 470, "The build runs on the node, not on the controller.")
story_key(d, 570, ["one conveyor per draft -> multibranch pipeline   ·   key cabinet, its curtain -> credentials, masking   ·   foreman's room -> JENKINS_HOME   ·   master combination -> secrets/",
                   "packed box in the warehouse -> tar backup in S3   ·   second hall -> restore test   ·   workbench, its board -> agent, label   ·   back passages -> private subnet"])
d.note(24, 680, "Ran on Jenkins 2.580.2 LTS in Docker with a local S3 emulator and a container as the agent. Jobs, credentials and the", "#8a94a3")
d.note(24, 700, "node were made through the command line; the browser pages were not clicked through.", "#8a94a3")
d.save(B + "SESSION-19_jenkins-advanced-and-distributed/diagrams/branches-secrets-backup.svg")

# ---------- S20
d = Diagram(1100, 770, "CI inside GitHub: GitHub Actions (Session 20)",
            "The workflow runs on GitHub's machines. Gate it, secure it, and deploy without a stored key.")
flow(d, 90, [("Push or PR", "starts the workflow", "gray"), ("Test (matrix)", "cache hit on 2nd run", "blue"),
             ("Required check", "main will not merge red", "red"), ("Approval", "environment reviewers", "orange"),
             ("Deploy", "waits, then runs", "green")], w=170, gap=45)
d.zone(24, 200, 520, 210, "Key-free deploy: OIDC", "purple")
d.card(44, 240, 140, 64, "Workflow", "gets a token", "blue")
d.card(214, 240, 140, 64, "AWS role", "checks the sub", "orange")
d.card(384, 240, 140, 64, "Temp keys", "no stored key", "green")
d.arrow([(184, 272), (214, 272)], ""); d.arrow([(354, 272), (384, 272)], "")
d.note(44, 340, "The sub has owner and repo IDs, not names.")
d.note(44, 366, "The plain form failed on every retry.")
d.zone(576, 200, 500, 210, "Script injection", "red")
d.note(596, 250, "A pull request title becomes a command")
d.note(596, 276, "if you paste it into run: directly.")
d.note(596, 310, "Pass it through an environment variable.")
d.zone(24, 440, 1052, 130, "Security checks in the pipeline", "green")
d.card(44, 480, 330, 64, "Pre-commit hook", "refuses a secret, shows file and line", "green")
d.card(404, 480, 330, 64, "security job", "the gate that cannot be skipped", "red")
d.card(764, 480, 292, 64, "--no-verify", "skips the hook, not the job", "orange")
story_key(d, 590, ["conveyor inside the vault -> GitHub Actions   ·   fresh workbench from the vault -> hosted runner   ·   vault's key cabinet -> secrets   ·   production door -> environment",
                   "fresh signed note, badge desk -> OIDC token, AWS STS   ·   designer's desk check -> pre-commit hook   ·   blueprint inspector, stall-design X-ray -> SAST, image scan"])
d.note(24, 700, "Run for real on GitHub: a free account, a public practice repo, hosted runners, and a real AWS account for OIDC. Never print secrets in a public repo.", "#8a94a3")
d.note(24, 722, "Not tested: self-hosted runners, GitLab CI, reusable workflow in another repo, schedule, pull_request_target, CodeQL, SonarQube, OIDC by environment.", "#8a94a3")
d.save(B + "SESSION-20_github-actions-and-devsecops/diagrams/actions-gates-oidc.svg")

# ---------- S21
d = Diagram(1100, 790, "What a Docker container really is (Session 21)",
            "An image is a read-only template. A container is that template running as a process, with a disposable layer on top.")
flow(d, 90, [("Image", "layers, tag, digest", "purple"), ("docker run", "memory, restart, log limits", "blue"),
             ("Container", "a process; layer vanishes", "green")], w=300, gap=70)
d.zone(24, 200, 520, 220, "Read the exit", "red")
d.note(44, 246, "Exit 1: the program itself failed.")
d.note(44, 272, "Exit 137 with oom=true: it hit its memory cap.")
d.note(44, 298, "137 alone could be several things; OOMKilled says memory.")
d.note(44, 332, "docker stop took about 3 s for us (docs say 10 s).")
d.zone(576, 200, 500, 220, "Ports", "orange")
d.note(596, 246, "-p 8080:80 binds 0.0.0.0, all interfaces.")
d.note(596, 272, "Bind to 127.0.0.1 to keep it private.")
d.note(596, 306, "On Linux, Docker's firewall rules run before ufw.")
d.note(596, 332, "That bypass was not tested (no ufw on a Mac).")
d.zone(24, 450, 1052, 170, "Data and teamwork", "green")
d.card(44, 490, 240, 64, "Volume pgdata", "row 1 survives the container", "green")
d.card(314, 490, 230, 64, "Backup", "tgz about 4.6 MB, restored", "purple")
d.card(574, 490, 230, 64, "Network", "containers find each other by name", "blue")
d.card(834, 490, 222, 64, "Compose", "the same, from one file", "orange")
d.arrow([(284, 522), (314, 522)], "")
d.note(44, 590, "Bind mounts and tmpfs are in D5.")
story_key(d, 640, ["stall -> container   ·   stall design, its layers -> image, layers   ·   stall desk -> Docker daemon   ·   supplier's catalogue -> registry   ·   edition label, content number -> tag, digest",
                   "serving window joined to a hall door -> published port   ·   stock-folder in the almari -> volume   ·   intercom by name -> user-defined network   ·   layout chart -> Compose"])
d.note(24, 750, "Run on Docker Desktop 29.8.2 on a Mac. Not tested: install on Ubuntu, the ufw bypass, Docker's AI assistant, Compose on several machines.", "#8a94a3")
d.save(B + "SESSION-21_docker-fundamentals/diagrams/image-container-data.svg")
