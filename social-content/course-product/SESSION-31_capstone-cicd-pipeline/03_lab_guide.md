# Session 31 lab guide: the capstone CI/CD pipeline

Companion to `02_script.md`. The script tells the story; this guide is the hands-on sheet to keep next to your terminal and browser. Commands and outputs below come from a real end-to-end run (Jenkins 2.580 LTS, Docker 27.5, Trivy 0.76.2, Python 3.12 image, a private registry, and a separate "app server" reached over SSH). Your hashes, IDs and timings will differ.

| | |
|---|---|
| **Time** | Part A 30 min, Part B 40 min, Part C 60 min, Part D 60 min |
| **Cost** | **Docker practice: free** (it needs about 3 GB of free memory and a few GB of disk). For the real version: two small cloud VM (Jenkins and the app), a GitHub account (free), and a package registry (GHCR is free for public images). Stop or delete the servers when you finish. |
| **Skill check** | You finished Sessions 16B (pull requests), 17 to 19 (Jenkins, multibranch, credentials), 21 and 22 (Docker, Dockerfile) and 26 (health and metrics). |

Starter files are in `lab_files/` next to this guide:

```
lab_files/
  atithi-rooms/   the service and pipeline: app.py, tests/, pytest.ini, Dockerfile, .dockerignore, .gitignore,
                  .github/CODEOWNERS, Jenkinsfile, Jenkinsfile.deploy, deploy/deploy.sh
  docker/         a practice stack: compose.yml, Dockerfile.jenkins, Dockerfile.app, app-start.sh, plugins.txt, jenkins.yaml
```

## Ticket ATITHI-031: change reaches production safely, and a bad one rolls back

**Client asks (Mrs. Mehta):** "Naya feature jaldi aaye, par site tootay nahi."

**Constraints:** the practice stack in `lab_files/docker` (or your own Jenkins and app server); `main` is protected; credentials only inside the Push stage; nothing secret in the repository; tear everything down at the end.

**Deliver:** a pipeline where a pull request is built and tested, merging to `main` builds, scans, pushes and deploys the new version, and a deliberately broken release is rolled back by itself.

**Done when:**

| Check | How | Expected |
|---|---|---|
| Review rule holds | open a pull request on the protected `main` | merge is blocked until the review and the required check are met (we saw `BLOCKED` / `REVIEW_REQUIRED`) |
| Status shows on the PR | Jenkins with the GitHub Branch Source plugin | checks `continuous-integration/jenkins/pr-merge` (PR) and `.../branch`; a failing test shows `error`, a fixed one turns the PR `CLEAN` |
| Change reaches the app | change `/rooms`, PR, review, merge | `curl http://APP_IP:8081/rooms` shows the new data |
| Wrong credential stops the push | break the registry credential | Test, Build and Scan pass, **Push fails** (`401`) |
| Bad release rolls back | a release that crashes at start | health loop fails, the old version answers again, the stage is red |

The handover note is at the end of Part D, before the final checklist.

## The picture

![Diagram: a pull request through test, build, scan, push and deploy with a health loop and rollback, and what stops a change](diagrams/capstone-pipeline.png)

The whole pipeline from pull request to production, and what stops a bad change. The editable source is `diagrams/capstone-pipeline.svg` (open it in a browser).

---

## Before you start

**Option 1: Docker (free, self-contained).** The practice stack has four containers, none of which touch your own Docker: **jenkins** (the CI server, with Docker CLI, Trivy and Python), **builder** (a separate Docker engine where images are built and scanned), **registry** (the registry, protected by a user and password, standing in for GHCR), and **app** (the app server: its own Docker engine and an SSH door).

```bash
cp -R lab_files/atithi-rooms ~/atithi-rooms
cd ~/atithi-rooms && git init -b main && git add . && git commit -m "atithi-rooms: first service"
cd /path/to/lab_files/docker
mkdir -p keys auth
ssh-keygen -t ed25519 -N "" -f keys/app_key                                   # the key Jenkins uses to reach the app server
docker run --rm --entrypoint htpasswd httpd:2 -Bbn atithi practice-pass > auth/htpasswd   # the registry's user and password
ATITHI_REPO=~/atithi-rooms docker compose up -d --build
```

The first build downloads several images and takes a few minutes. Open `http://localhost:8080` and log in as **admin** / **practice** (lab only). Port busy? Put `JENKINS_PORT=18080` in front (Jenkins' own address follows it, so the Jenkins command-line client works on that port too). The app, when deployed, answers on `http://localhost:8081`.

Practice shortcuts (never on a real server): no setup wizard, a folder path works as a repository URL, the registry has no HTTPS, `docker` runs as root, and the SSH door accepts a known key and `accept-new` host keys.

Remove everything at the end: `docker compose down -v` from `lab_files/docker`, then delete the `keys/` and `auth/` folders (the first holds a private key).

**Option 2: the real thing**, as in the script: your Jenkins and an app server from Sessions 17 to 19, GitHub, and `ghcr.io`. Use the same files with `REGISTRY = 'ghcr.io/YOUR_ORG'` and `docker login ghcr.io`. We tested Option 1 in full; the Jenkins push to GHCR was also tested for real (see "Real GitHub results").

---

## Part A: the repo and its rules (Episode 1)

**Goal:** a repository where nothing reaches `main` without a pull request, a review and a green check.

This part is done in GitHub's web pages, so we could not run it here. The steps follow the script:

1. Create a GitHub repository `atithi-rooms` and push the starter files.
2. **Settings, Branches, Add rule** for `main`: require a pull request before merging, require **1 approval**, require status checks to pass (you add the Jenkins check in Part C), and do not allow force pushes. Do not let your own admin account bypass the rules, or write down why it must.
3. Look at `.gitignore` (it keeps `__pycache__/`, `.venv/` and `.env` out of Git) and `.github/CODEOWNERS` (replace `@YOUR_GITHUB_USER` with your own login: now changes to `Jenkinsfile` and `deploy/` need your review).
4. Test the rule: make a branch, add a line to `README.md`, push it, open a pull request. The **Merge** button must stay disabled until a review (and, later, the Jenkins check) is in.

Then try to push straight to `main`: Git must refuse.

### Check yourself

- [ ] A direct push to `main` was refused.
- [ ] A pull request could not be merged without a review.
- [ ] You can say who owns `Jenkinsfile` and `deploy/`.

---

## Part B: the service and its image (Episode 2)

**Goal:** a small web service with tests, a safe Dockerfile, and a build you can reproduce on any machine. Do this part on your laptop first, as the script says ("local first, then the pipeline").

### B1. Look at the service

`app.py` has two routes: `/rooms` (a list of rooms) and `/health` (a light check that does **not** touch a database, so a database problem does not make the whole fleet look sick). `tests/test_app.py` calls both through Flask's test client. `requirements.txt` lists `flask`, `gunicorn`, `prometheus-client`, `pytest`.

### B2. Run the tests

```bash
cd ~/atithi-rooms
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
pytest -q
```

Expected: `2 passed`.

### Deliberate break: tests that cannot find the app

Our first attempt, without `pytest.ini`, failed:

```
    from app import app
E   ModuleNotFoundError: No module named 'app'
ERROR tests/test_app.py
```

pytest does not put the repository's top folder on the import path when the tests live in `tests/`. The starter files include the fix, a two-line `pytest.ini`:

```ini
[pytest]
pythonpath = .
```

### B3. Build and run the container

```bash
docker build -t rooms-local:test .
docker run -d --name rooms-local -p 15000:5000 rooms-local:test
curl -s -o /dev/null -w "%{http_code}\n" http://localhost:15000/rooms     # 200
curl -s -o /dev/null -w "%{http_code}\n" http://localhost:15000/health    # 200
curl -s -o /dev/null -w "%{http_code}\n" http://localhost:15000/nothing   # 404
curl -s http://localhost:15000/rooms
```

Expected: `200`, `200`, `404`, then `[{"free":4,"id":1,"type":"deluxe"},{"free":1,"id":2,"type":"suite"}]`. The third `curl` proves a wrong address gives a clean 404, not a crash.

### B4. Check the image is safe

```bash
docker exec rooms-local sh -c 'id; ls -a /app'
```

Expected: `uid=10001(app)`: the service does **not** run as root; `/app` holds only `app.py`. Prove the `.dockerignore` works: create a file `.env` with `SECRET=should-not-be-in-image` in the repo, build again and run `ls -a /app`. The `.env` file must **not** be there (delete it afterwards, and never commit it). After 30 seconds:

```bash
docker inspect -f '{{.State.Health.Status}}' rooms-local      # healthy
```

### B5. Reproduce on a clean copy

`git clone` your repo into a new folder and run `docker build .` there. It must build with nothing from your laptop. If it does not, a file did not get committed: fix it now, it is cheap.

### Cleanup

```bash
docker rm -f rooms-local && docker image rm rooms-local:test
```

### Check yourself

- [ ] 2 tests passed after adding `pytest.ini`.
- [ ] `/rooms` and `/health` gave 200, and a wrong path gave 404.
- [ ] The container runs as `app`, has no `.env`, and reports `healthy`.
- [ ] A fresh clone builds the same image.

---

## Part C: the pipeline with its gates (Episode 3)

**Goal:** every pull request is tested, built and scanned; only `main` pushes an image to the registry, tagged with the commit id.

### C1. Read the Jenkinsfile

Four stages: **Test**, **Build image**, **Scan**, and **Push** (with `when { branch 'main' }`). The tag is the first 7 characters of the commit id. Credentials open only inside the Push stage. For the practice registry the registry is `registry:5000/atithi`; for GHCR use `ghcr.io/YOUR_ORG` and `docker login ghcr.io`.

### C2. Credentials and the project

In Jenkins, **Credentials, Add**:

- kind **Username with password**, ID **`ghcr`**, username `atithi`, password `practice-pass` (for real GHCR: your GitHub username and a **classic** token with `write:packages`; GitHub ticks `repo` automatically with it, so keep the token for this one job and give it an expiry date),
- kind **SSH Username with private key**, ID **`app-server-key`**, username `ubuntu`, key: the contents of `keys/app_key` (used in Part D).

Then **New Item**, `rooms-multi`, **Multibranch Pipeline**, branch source **Git**, repository `/repos/atithi-rooms` (practice) or your GitHub URL (Option 2), script path `Jenkinsfile`. Make a second branch so you can compare:

```bash
cd ~/atithi-rooms
git checkout -b feature/first-service && echo "# practice" >> README.md && git add -A && git commit -m "feature: readme" && git checkout main
```

Scan the repository. Expected: two branch jobs, `main` and `feature/first-service`.

### C3. What the first run looks like

Expected on `main`: **Test, Build image, Scan, Push** all `SUCCESS` (our run took under a minute). On `feature/first-service`: Test, Build image and Scan succeed and the log says `Stage "Push" skipped due to when conditional`. A pull request must never push a container.

Check the registry:

```bash
docker compose exec jenkins sh -c 'curl -s -u atithi:practice-pass http://registry:5000/v2/atithi/rooms-service/tags/list'
```

Expected: `{"name":"atithi/rooms-service","tags":["4e0e175"]}`: one tag, equal to the first 7 characters of `main`'s commit id (`git rev-parse --short=7 main`).

### Deliberate break 0: two branches scan at once, the first time

In our first run both branches built together and the feature branch's **Scan** crashed with a Go runtime error (`fatal error: fault`, `signal SIGBUS`). Trivy downloads its vulnerability database on first use, and two scans were sharing that one cache while it was being written. It is not a security finding. **Build the failed branch again** and it passes. To avoid it, let one build finish first, or run `trivy image --download-db-only` once on the build machine.

### Drill 1: break a test

On the feature branch, change `assert len(r.get_json()) >= 1` to `>= 5` in `tests/test_app.py`, commit, and scan the repository again. Expected in the log:

```
>       assert len(r.get_json()) >= 5
E       AssertionError: assert 2 >= 5
FAILED tests/test_app.py::test_rooms_returns_list - AssertionError: assert 2 >= 5
1 failed, 1 passed
```

`Test` is red and no later stage runs: no image is built. Revert the commit (`git revert --no-edit HEAD`).

### Drill 2: an old base image

Change the last stage of the `Dockerfile` to `FROM python:3.12.0-slim-bookworm` and delete the `apt-get update && apt-get upgrade -y ...` line. Commit and rebuild. Expected: **Test and Build image pass, Scan fails.** Trivy reports `debian 12.2` with about **90** fixable HIGH or CRITICAL findings, and the build stops there. Nothing after Scan runs, so this container never reaches the registry. Find where the reason is written: the **Report Summary** table in the Scan log. Restore the original `Dockerfile`.

Why the real Dockerfile passes: `python:3.12-slim` is current, and its `apt-get upgrade -y` line picks up fixes that have already been released. `--ignore-unfixed` skips only findings for which no fix exists yet (our first scan of an unpatched `python:3.12-slim` found 48, of which one was fixable). Add a short, dated ignore list only with a written reason.

### Drill 3: the wrong registry password

Edit the `ghcr` credential and set a wrong password. Commit a small change on `main` (for example a line in `README.md`), scan the repository. Expected: Test, Build image and Scan succeed and **Push fails**:

```
Error response from daemon: login attempt to http://registry:5000/v2/ failed with status: 401 Unauthorized
```

Fix the credential and **Build Now**: Push succeeds and the registry lists a second tag, the new commit id. Note a small oddity in the log: Jenkins masks the username too, so `registry:5000/atithi/rooms-service` appears as `registry:5000/****/rooms-service`. Anything that equals a credential value is hidden, including common words used as usernames.

### The webhook and the required check (GitHub; tested on a temporary public repository, 2026-11-24)

Add the webhook (`/github-webhook/`, Session 18), and then in branch protection mark the Jenkins check as **required**. A pull request now needs the review and a green pipeline. Keep the fork trust setting at the strict choice (Session 19).

### Check yourself

- [ ] `main` pushed one image tagged with the commit id; the feature branch pushed none.
- [ ] You triggered each drill and found the reason in the right log place.
- [ ] You can say why a "Synced"-looking Push of a bad image is not yet a release (Part D shows it).

---

## Part D: deliver, check, roll back (Episode 4)

**Goal:** the new image reaches the app server, is checked, and rolls back by itself if it is sick.

### D1. The deploy script and the Deploy stage

`deploy/deploy.sh` (run on the app server): remember the current container's image, pull the new one, replace the container, then check `/health` up to 20 times, 3 seconds apart. If it never answers, it logs `FAILED`, removes the new container, restarts the previous one, and exits with an error so the Jenkins stage turns red. `Jenkinsfile.deploy` is the same pipeline plus a **Deploy** stage, `when { branch 'main' }`, that sends the script over SSH:

```groovy
sshagent(['app-server-key']) {
  sh 'ssh -o StrictHostKeyChecking=accept-new ubuntu@app "bash -s" -- "$IMAGE:$TAG" < deploy/deploy.sh'
}
```

`accept-new` trusts the server's host key the first time: a build cannot answer a "continue connecting?" question. Copy it over `Jenkinsfile`, add the `deploy/` folder, commit on `main`, and scan the repository.

### Deliberate break: the app server cannot pull

Expected on the first deploy: everything up to Push is green and **Deploy fails**:

```
Error response from daemon: Head "http://registry:5000/v2/atithi/rooms-service/manifests/<tag>": no basic auth credentials
ERROR: script returned exit code 1
```

Jenkins pushed with a password; the app server has none. Log in **once** on the app server (a real server pulling from GHCR needs the same, unless the package is public):

```bash
docker compose exec jenkins ssh -i /keys/app_key ubuntu@app \
  'echo practice-pass | docker login registry:5000 -u atithi --password-stdin'
```

Expected: `Login Succeeded`. **Build Now** again.

### D2. The first deploy

Expected: all five stages green. On the app server:

```bash
docker compose exec jenkins ssh -i /keys/app_key ubuntu@app 'cat /var/log/atithi-deploys.log'
```

```
2026-11-18T07:47:23+00:00 deployed registry:5000/atithi/rooms-service:5d1341b (was none)
```

From your laptop: `curl http://localhost:8081/rooms` returns the two rooms, and `/health` returns `200`.

### D3. An upgrade

Add a third room to `ROOMS` in `app.py`:

```python
{"id": 3, "type": "family", "free": 2}
```

Commit it on `main` (in real life: a pull request, a review, a merge) and scan the repository. Expected: five green stages, a new log line `deployed ...:eb987f3 (was ...:5d1341b)`, and `curl http://localhost:8081/rooms` now lists the `family` room. The old tag stays in the registry.

### D4. A release that looks fine and is not

Make a release that every earlier gate accepts. In `app.py` add, near the top:

```python
import json
EXTRA = json.load(open("rooms.json"))      # read at start-up
```

and create `rooms.json` containing `{"extra": []}`. Commit both on `main`. This is the classic "works on my machine": the file is in the repository, so the **tests pass**; but the Dockerfile copies only `app.py`, so it is not in the **image**. Scan the repository.

Expected:

```
Test SUCCESS, Build image SUCCESS, Scan SUCCESS, Push SUCCESS, Deploy FAILED
```

Every earlier gate was green; only the real health check in the app server caught it. Look at the deploy log on the app server:

```
... deployed registry:5000/atithi/rooms-service:eb987f3 (was ...)
... FAILED registry:5000/atithi/rooms-service:d368f0c, rolling back to registry:5000/atithi/rooms-service:eb987f3
```

and the site never went down:

```bash
curl -s http://localhost:8081/rooms        # still lists the family room
```

(Right after a rollback, `docker ps` can show `(health: starting)` for a few seconds on the old container: give it a moment, as the script says.) Three things to notice:

1. The bad image is **already in the registry** (Push happened before Deploy). A pushed image is not a released image.
2. The site stayed up, because the script restored the previous container.
3. The Jenkins log says the deploy failed, but **not why**, because the script removes the failed container. Add one line before `docker rm -f "$NAME"` in the failure path of `deploy/deploy.sh`:

```bash
docker logs --tail 20 "$NAME" || true
```

Commit it and build again. The Deploy stage log now ends with the cause:

```
    EXTRA = json.load(open("rooms.json"))
FileNotFoundError: [Errno 2] No such file or directory: 'rooms.json'
```

(The build still fails, correctly: the bad release is still on `main`. Notice the log also shows a second `FAILED` line for the new commit, with the same rollback.)

### D5. Fix with `git revert`

```bash
git revert --no-edit <the bad commit id>
```

Commit stays in history, as Session 16B taught. Scan the repository. Expected: all five green and a log line `deployed ...:<new id> (was ...:eb987f3)`, with the family room still served. The rollback layers are: the script (seconds), re-deploying an older tag by hand (minutes), and `git revert` so the history is honest. A database change cannot be undone by swapping containers, so keep database changes small and backward compatible.

### Staging and approval (described, not run)

The script describes staging first, a smoke test, an `input` approval with a timeout (with `agent none` so no machine is held, Session 18), then production. In our lab there is one app server, so we did not run it. It is the same script with a different address.

### Cleanup and review (do not skip)

- **Docker:** `docker compose down -v` from `lab_files/docker`, `docker image rm docker-jenkins docker-app`, and delete `keys/` and `auth/`.
- **Real setup:** stop or terminate the two servers; revoke the registry token; delete the `ghcr` and `app-server-key` credentials in Jenkins and the key from the app server's `authorized_keys`; delete test images from the registry; check for leftover volumes, public IPs and security group rules; keep a budget alert.
- **Blameless review:** write four lines: what happened (a release passed every gate but crashed in the image), what the checks caught (the health check and the rollback), what they missed (a file not copied into the image), and one change for next time (a Test or Build step that runs the container and checks `/health` before Push).

### Check yourself

- [ ] The first deploy log said `(was none)`; the upgrade said `(was <old tag>)`.
- [ ] The broken release failed at Deploy, the old container came back, and `/rooms` kept answering.
- [ ] You read the cause (`FileNotFoundError`) in the Jenkins log after adding the `docker logs` line.
- [ ] A `git revert` brought a green, deployed fix.
- [ ] Everything is cleaned up.

---

### Handover note for ATITHI-031

```
Ticket:        ATITHI-031 Safe delivery pipeline
Built:         repo with branch protection and CODEOWNERS; Jenkins pipeline Test, Build image, Scan, Push, Deploy; health check and automatic rollback
How it runs:   PR is built and tested; merge to main builds, scans (Trivy), pushes and deploys over SSH
Where to look: PR checks (continuous-integration/jenkins/pr-merge), Jenkins build log, app at http://APP_IP:8081
Cost running:  two small servers and a registry; stop or delete them after the lab (our practice stack on a laptop: free)
Undo:          stop or destroy both servers, revoke the registry token, remove the SSH key from the key store, delete test images, check volumes, public IPs, security groups
Known gaps:    practice registry instead of GHCR in the main run (a Jenkins push to GHCR was tested separately on 7 December 2026), one app server, no signed images, PR builds from forks must not get secrets (default trust setting protects the Jenkinsfile, not the tests)
Next ticket:   ATITHI-032 AI apps and MLOps (Session 32)
```

## Final checklist for Session 31

- [ ] Part A: protected `main`, `CODEOWNERS`, a pull request that cannot merge without review
- [ ] Part B: tests pass (with `pytest.ini`), a non-root, healthy image, a clean clone builds
- [ ] Part C: a multibranch pipeline; `main` pushed a tagged image, a branch did not; three drills read in the logs
- [ ] Part D: first deploy, an upgrade, a broken release rolled back automatically, a `git revert` fix
- [ ] Practice stack, keys and password file removed (or the servers stopped and tokens revoked)

## If something goes wrong

| Symptom | Likely cause | What to do |
|---|---|---|
| `ModuleNotFoundError: No module named 'app'` | No `pytest.ini` | Add `[pytest]` and `pythonpath = .` |
| Scan crashes with `fatal error: fault` / `SIGBUS` on the first run | Two scans writing Trivy's database cache | Build again; or download the database once first |
| Scan fails with many findings | Old or unpatched base image | Use a current base image and keep `apt-get upgrade -y`; read the Report Summary |
| Push fails with `401 Unauthorized` | Wrong or expired registry credential | Fix the `ghcr` credential |
| `docker login ghcr.io` fails with `denied: denied` | Wrong, expired or revoked GHCR token (GHCR says `denied`, not `401`) | Make a new classic token with `write:packages` and update the `ghcr` credential |
| Build image fails with `lookup builder ... no such host` | The `builder` container stopped; after a restart its log shows `failed to start containerd: timeout` | `docker compose up -d --force-recreate builder`, wait about 30 seconds, build again |
| Deploy fails with `no basic auth credentials` | The app server is not logged in to the registry | `docker login` once on the app server |
| Deploy fails with `Host key verification failed` | First SSH connection, strict checking | Use `-o StrictHostKeyChecking=accept-new` or add the key to `known_hosts` |
| Deploy fails at health check, cause unknown | The script removed the failed container | Add `docker logs --tail 20 "$NAME" \|\| true` before the removal |
| The site is down after a deploy | No previous container to roll back to (first deploy) | Fix and redeploy; keep the previous tag available |
| Jenkins hides part of a log line as `****` | The text equals a credential value | Expected; use a unique username |

## Real GitHub results (temporary public repository, deleted afterwards)

- **The webhook:** `/github-webhook/` works once the GitHub plugin is installed; a push started the build in about 11 seconds (details in the Session 18 guide, "Real webhook results").
- **CODEOWNERS + branch protection** (`require_code_owner_reviews: true`, 1 approving review, required status check `jenkins/hook-build`, `strict: true`, `enforce_admins: false`): a pull request showed `mergeStateStatus BLOCKED`, `reviewDecision REVIEW_REQUIRED`.
  - **Approving your own pull request is refused:** `Review Can not approve your own pull request`. A one-person team therefore cannot get past a required review; use a second account, or the admin override.
  - `gh pr merge` without override: `the base branch policy prohibits the merge`.
  - A passing status named exactly like the required check (we posted it through the API as stand-in for Jenkins) turned the check green, but the PR stayed `BLOCKED` until the review rule was met. Both rules apply at once.
  - **Admin override:** `gh pr merge --admin` merged it (the owner is allowed because `enforce_admins` was `false`). With the same setting, an owner can even **push straight to `main`**; GitHub only prints `Required status check ... is expected` and lets it through. Turn on **Do not allow bypassing** (`enforce_admins: true`) for a real protection.
- The check name must match **exactly** what Jenkins reports. A wrong name leaves the PR waiting forever. **Real names (tested 25 November 2026):** with the **GitHub Branch Source** plugin, Jenkins reports `continuous-integration/jenkins/branch` for a branch build and `continuous-integration/jenkins/pr-merge` for a pull request build (the `jenkins/hook-build` name above was our stand-in).
- **Jenkins posting the real status back, tested for real (25 November 2026, temporary private repo, practice Jenkins on the laptop, all deleted).**
  - **Setup:** plugin `github-branch-source`, a multibranch job with a GitHub source, and a credential (kind username with password) holding a **fine-grained token** limited to that one repository: **Commit statuses: read and write, Contents: read, Metadata: read, Pull requests: read**. Without **Pull requests: read** the scan fails with `Resource not accessible by personal access token` (403 on `/pulls`), even if you only want branches, because the default branch setting "only branches that are not also PRs" lists the PRs. Choosing "all branches" avoids the call. No webhook was needed for the status itself (a "Scan now" found the commits); the webhook only makes it fast.
  - **What GitHub showed:** a passing build gave `pending` ("This commit is being built") and then `success` ("This commit looks good"). A failing test gave `pending` and then **`error`** ("This commit cannot be built"), not `failure`. On a pull request, the checks list showed `continuous-integration/jenkins/pr-merge` and the merge state was `UNSTABLE` while it failed. After a fix commit was pushed to the PR branch and Jenkins rescanned, the check turned `SUCCESS` and the merge state `CLEAN`.
  - The status link points to Jenkins (`http://localhost:8099/...` here), so a person outside your network cannot open it; use a reachable Jenkins address in real life.
  - **`githubNotify` step (tested, 27 November 2026):** the step is **not** in `github-branch-source`. It comes from a separate plugin, `pipeline-githubnotify-step`; without it the build fails with `No such DSL method 'githubNotify'`. With the plugin, a stage that posts `PENDING` before the tests and `post { success { ... } failure { ... } }` blocks that post `SUCCESS` or `FAILURE` produced our own status next to Jenkins' own: `atithi/rooms-tests` went `pending` then `success` ("tests passed") on a good branch, and `pending` then `failure` ("tests failed") on a branch with a deliberately broken test. The step needs `credentialsId`, `account`, `repo` and `sha` (we used `env.GIT_COMMIT`). The token needs **Commit statuses: write**.
  - **Not tested:** GitHub Checks (the richer annotations plugin, which needs a GitHub App), a required-check rule using these names on a free private repository (branch protection needs a public repository or a paid plan).
- **Fork pull requests and fork trust, tested for real (25 November 2026).** A **public** temporary repo, a **second GitHub account** that forked it (a true outsider, no write access; GitHub labelled the author `FIRST_TIME_CONTRIBUTOR`), a throwaway Jenkins with the `github-branch-source` plugin, and a **dummy** secret credential. The outsider's pull request replaced the `Jenkinsfile` with one that prints the dummy secret reversed (`echo "$S" | rev`, the classic way around log masking).
  - **Default policy (Contributors):** the scan log said `Checking pull request #1 (not from a trusted source)`, and the build log said `Loading trusted files from base branch main ... rather than <fork commit>` and `'Jenkinsfile' has been modified in an untrusted revision`. Jenkins ran **our** Jenkinsfile, so the Evil stage never ran and the secret never printed.
  - **Policy Everyone (the risky setting):** the same pull request ran the **fork's** Jenkinsfile. The log showed `MARKER: this is the FORK Jenkinsfile, it ran!` and `0000-terces-laer-a-ton`, the dummy secret reversed. Masking only hides the exact text, so a reversed or encoded secret passes.
  - **Careful:** even with Contributors, the pull request's **code and tests are still checked out and run** (only the Jenkinsfile comes from the base branch), so a malicious `conftest.py` or test file can still run on your agent. Keep secrets away from PR builds (no credentials in the PR stages), run PR builds on throwaway agents, and never choose Everyone for a public repository.
  - **Malicious `conftest.py` (tested, 26 November 2026, pytest in `python:3.12-slim`, dummy secret):** a `conftest.py` added by a pull request runs before any test, and the tests still pass (`2 passed`). With no secret in the environment it found nothing. With `GHCR_TOKEN` set in the environment it wrote the token, reversed, to a file (`4321-nekot-ymmud`), so Jenkins log masking would not have caught it. (pytest hides what `conftest.py` prints, so the demo wrote to a file; a real attacker would send it over the network.) Our `Jenkinsfile` already avoids this: the `Test` stage has no credentials, and only the `Push` stage uses `withCredentials`. Keep it that way, and never set a registry token in a pipeline-level `environment { }` block.
  - **`Nobody` and `Collaborators` policies (tested, 27 November 2026, same fork pull request from a second account that has no rights on the repo):** both behaved exactly like `Contributors`. The scan said `not from a trusted source`, the build loaded the Jenkinsfile from the base branch (`Loading trusted files from base branch main ... rather than <fork commit>`), the fork's `Evil` stage never ran, and the pull request's tests still ran (`2 passed`). **Surprise:** `Nobody` does **not** skip the pull request; it only means no fork is ever trusted, so it is still built from the base Jenkinsfile. Only `Everyone` ran the fork's Jenkinsfile again (`0000-terces-laer-a-ton`). The three safe policies differ only for people who **do** have rights on the repository; we did not test that case (it needs the second account to accept a collaborator invitation).
  - **Not tested:** how `Contributors` and `Collaborators` treat a real collaborator's fork.
- **Jenkins push to GHCR, tested for real (7 December 2026, practice stack, all deleted afterwards).** A **classic** token with `write:packages` (GitHub ticked `repo` with it) stored as the `ghcr` credential (username = GitHub username). The Jenkinsfile used `REGISTRY = 'ghcr.io/YOUR_USER'` and `echo "$P" | docker login ghcr.io -u "$U" --password-stdin`. The `main` build ran Test, Build image, Scan and Push: `Login Succeeded`, then `<tag>: digest: sha256:... size: 2202`.
  - The new package `atithi-rooms-service` was **private** and not linked to any repository (GitHub's API showed `visibility: private`, `repository: null`); the tag was the 7-character commit id.
  - The log showed `docker login ghcr.io -u **** --password-stdin`: Jenkins masks the username too, because it is part of the credential. The token never appeared.
  - Docker printed `WARNING! Your password will be stored unencrypted in /var/jenkins_home/.docker/config.json`. Anyone who can read Jenkins' home can read the token; add `docker logout ghcr.io` at the end of the Push stage on a real server.
  - A wrong token gave `Error response from daemon: Get "https://ghcr.io/v2/": denied: denied`.
  - Deleting the package needs the `delete:packages` scope (`gh auth refresh -s delete:packages`, then `gh api -X DELETE /user/packages/container/NAME`).

## What we did not test

Part B and the whole pipeline ran in the Docker practice stack (Jenkins 2.580.2 LTS, a private registry with a password instead of GHCR, a Docker-in-Docker build machine and app server). The jobs and credentials were created through the Jenkins command line with the settings the browser forms would save; we did not click through the web pages. We did not run in this stack: GitHub's fork trust and Jenkins posting the real status (branch protection, `CODEOWNERS`, reviews, the bell and a required check were tested on a temporary repo), GHCR and its tokens (a Jenkins push to GHCR was tested separately, see above), real cloud VM and security groups, the staging, smoke test and approval stages, Prometheus and Grafana on the deployed app, rolling or blue-green deploys, or HTTPS. The practice app server runs its Docker engine inside a container, which is not how a real server works.
