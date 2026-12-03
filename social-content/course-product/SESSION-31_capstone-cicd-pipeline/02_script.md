# ✍️ 02: SCRIPT — SESSION-31: Capstone — CI/CD Pipeline, Code to Production
### *DevOps with AI: Build, Ship, Fix — Original Hinglish Script (Faceless Production Edition)*
*Rules: 3s visual hook + promise + course story (Atithi Hotels) + hands-on lab in every episode + binge bridge. Topic map: `SYLLABUS_BLUEPRINT.md` (original wording). Story words: `ANALOGY_STORY.md` (version 2). Story scenes use story words only; real names come in a separate "Ab asli naam" scene; teaching and lab scenes use real names only. Teaching order for the team flow: the author's own Git cohort, day 16 (`GIT_NOTES_INTEGRATION_MAP.md`, section 6).*

## 🎯 Production Metadata
- **Script ID:** `DEVOPS-S31`
- **Story version:** v2 (2026-12-03). Capstone module roll-out.
- **Focus:** One end-to-end journey: a change made on a branch, a pull request with review and a required check, merge, the webhook, the Jenkins pipeline (test, image build, scan, registry push), a deploy to an app server, a health check, an automatic rollback, and monitoring. Definition of Done, design decisions, branch rules and `CODEOWNERS`, Terraform and Ansible for the infrastructure (optional), `rooms-service` with tests, `/health` and `/metrics`, Dockerfile recap, Jenkinsfile with multibranch and credentials, image tags from the Git SHA, a deploy script with health check and rollback, approval for production, a deploy marker, failure drills, cleanup, post-incident review
- **Builds on:** every earlier block: Session 04 (users, ownership), Session 05 (ports, `ufw`), Session 06 (Bash, exit codes), Session 09 (roles), Session 10 and 14 (instances, security groups, subnets), Session 16 and 16B (branch, pull request, branch protection, tags), Session 17 to 19 (Jenkins, Jenkinsfile, webhook, agents, credentials), Session 20 (scans), Session 21 and 22 (container, image, registry), Session 26 (Prometheus, `/metrics`), Session 27 to 29 (Terraform, Ansible)
- **Story position:** All three zoom levels. Pehli grand opening: ek revision vault mein aata hai, ghanti bajti hai, foreman jaanchta hai aur stall design banata hai, ek stall hall mein lagti hai, aur ek guest serve hota hai, guest ki visit ke asli kram mein.
- **Story words introduced:** grand opening (the capstone), maalikon ki list (`CODEOWNERS`), "kaam pura kab" ki soochi (Definition of Done), deploy ki slip (`deploy.sh`), deploy ka logbook (the deploy log), screens par deploy ki lakeer (deploy marker), bina dosh ki review (post-incident review). Baaki har shabd pichhle sessions se: vault, draft, chief architect ka review, master par taala, ghanti, foreman, conveyor, station, workbench, key cabinet, inspector, stall, stall design, set-up sheet, edition label, supplier ka catalogue, X-ray, hall, door guard, back door, master plan, setup crew, test kitchen, "haan" ka gate, control room, meter reader, screens ki deewar, alarm desk, sudhaar entry, records office.
- **Lab project:** Atithi's `rooms-service`, from first commit to a running container on an app server, with a deliberate broken release that is caught and rolled back.
- **Cost rule:** two small instances for a few hours (or two local VMs). Stop or destroy them after the lab, revoke the tokens, delete the registry images you no longer need, and check the console for leftovers.
- **Episodes:**
  - Episode 1: Capstone ka Plan: Journey, Faisle aur Team ke Niyam
  - Episode 2: Service aur Image: Tests, Health, Metrics aur Dockerfile
  - Episode 3: Jenkins Pipeline: Test, Image, Scan, Registry
  - Episode 4: Deploy, Health Check, Rollback aur Monitoring

---

# 📺 EPISODE 1: Capstone ka Plan

### [00:00 – 02:15] Scene 1: Pehli Grand Opening (sirf kahaani)
**[VISUAL: The pieces of every earlier session snap together: the event team in a hall, the passages, the vault, the foreman's workshop, a stall, the control room. A designer changes one line of the housekeeping blueprint; minutes later a guest's phone shows it. The guest's visit in its real order: the phone asks the directory once and remembers; roads and junctions; the main gate of Atithi's passages; the marshal sends the guest to an open hall; the door guard lets the guest in by door 443; a stall serves; the stall reads the records office and the warehouse; the reply travels back the same way. The control room watches from the side and is not a stop. Then the team's rules on the vault: every change on a draft, a review request, the chief architect's review, the conveyor's green light, the lock on the master, and only after joining the master does the bell ring. An owners list says who must review any change to the conveyor sheet. A "kaam pura kab" list on the wall. Two ways to get the halls: booked by hand, or booked from the master plan and set up by the crew. The foreman's key to the app hall's back door goes into the key cabinet.]**

**(Voiceover):**
Ab tak Atithi ne alag alag cheezein seekhi: hall ke andar event team, passages, vault, foreman ka workshop, stalls aur control room. Aaj pehli grand opening, sab ek saath. Ek designer housekeeping ke blueprint ki ek line badalta hai, aur kuch minute baad wo badlaav ek guest ke phone par. Beech mein koi haath se kuch nahi karta, aur kuch toota to guest tak pahunchne se pehle ruk jaata hai. Guest ki visit asli kram mein: phone directory se ek baar address poochta hai aur yaad rakhta hai; sadak aur junction; Atithi ke passages ka main gate; marshal khule hall mein bhejta hai; door guard darwaza 443 se andar aane deta hai; ek stall serve karti hai; stall records office aur warehouse se baat karti hai; aur jawab usi raaste wapas. Control room bagal se dekhta hai, wo raaste ka padaav nahi. Phir team ke niyam. Har badlaav ek draft par, ek review request, chief architect ka review, conveyor ki hari batti, master par taala, aur master mein milne ke baad hi ghanti. Ek maalikon ki list batati hai ki conveyor ki sheet ko kaun review karega. Deewar par "kaam pura kab" ki soochi. Halls ya to haath se book, ya master plan se book aur setup crew se set up. Aur app hall ke back door ki chaabi foreman ki key cabinet mein. Ab asli naam.

### [02:15 – 02:50] Scene 2: Ab Asli Naam: Capstone, Journey, Team Flow
**[VISUAL: A decoder card: the grand opening → the capstone, an end-to-end CI/CD pipeline; the guest's visit → DNS (cached), internet, internet gateway, load balancer, security group and port 443, the app in a container, the database and object storage, the response; the control room watching → monitoring (not in the request path); draft, review request, chief architect, green light, lock on the master, bell → branch, pull request, reviewer, required status check, branch protection, webhook; owners list → `CODEOWNERS`; "kaam pura kab" → Definition of Done; master plan and setup crew → Terraform and Ansible; the back-door key in the key cabinet → an SSH key stored as a Jenkins credential.]**

**(Voiceover):**
Grand opening hai capstone: code se production tak poori CI/CD pipeline. Guest ki visit hai DNS, internet, internet gateway, load balancer, security group, container, database aur storage, aur wapas response; monitoring bagal se dekhti hai. Team ke niyam hain branch, pull request, review, required check, branch protection aur webhook. Maalikon ki list hai `CODEOWNERS`, aur "kaam pura kab" hai Definition of Done.

### [02:50 – 03:45] Scene 3: Ab Tak Ke Tukde, Ab Poori Kahani
**[VISUAL: A montage of earlier sessions as puzzle pieces: Linux, Git and GitHub, Jenkins, Docker, AWS, Prometheus. They snap together into one flow from a developer's laptop to a guest's phone.]**

**(Voiceover):**
Ab tak humne alag alag cheezein seekhi: Linux, AWS, Git aur GitHub, Jenkins, Docker, aur monitoring. Aaj sab ek saath. Ek developer ek line badalta hai, aur kuch minute baad wo badlaav ek asli server par, ek asli container mein, ek asli user ko dikh raha hota hai. Beech mein koi haath se kuch nahi karta, aur agar kuch toota to user tak pahunchne se pehle ruk jaata hai. Ye Build, Ship, Fix ki poori kahani hai. Is session ka ek naya niyam: naya kuch seekhna nahi, jo seekha hai wahi jodna hai.

### [03:45 – 04:50] Scene 4: Request ka Raasta
**[VISUAL: The request path lit one step at a time: DNS lookup (cached), internet, internet gateway, load balancer, security group and port 443, the app container, the database and object storage, the response back. Monitoring drawn beside the path, not on it. Beside each step, the session number where it was taught.]**

**(Voiceover):**
Ek request ka raasta. Browser DNS se address leta hai, ek baar, aur cache karta hai. Request internet ke routers se guzarti hai. VPC ke internet gateway tak pahunchti hai. Load balancer use ek healthy target par bhejta hai. Security group port 443 allow karta hai. Ek container app chalata hai. App database aur S3 se baat karti hai. Aur response usi raaste wapas jaata hai. Monitoring ye sab bagal se dekhti hai, raaste mein nahi hoti. Aaj hum ek container banate hain, use deploy karte hain, aur dekhte hain ki app wala hissa sach mein kaam karta hai. Network ka hissa Session 14 ka hi rahega.

### [04:50 – 06:05] Scene 5: Pehle Team ka Niyam, Phir Webhook
**[VISUAL: A flow: branch `feature/room-count` → commits → push → pull request → review → required check from Jenkins → merge to main → the GitHub webhook fires. A crossed-out arrow: "push straight to main". A `CODEOWNERS` file naming the pipeline folder owner.]**

**(Voiceover):**
Sabse pehli galti jo hum capstone mein rokte hain: seedha `main` par push. Session 16B ki branch protection yaad hai. Isliye capstone ka pehla kadam code nahi, team ka niyam hai. Har badlaav ek branch par, jaise `feature/room-count`. GitHub par push, aur ek pull request. Reviewer dekhta hai. Jenkins ka required check, yaani test aur scan, hara hona chahiye. Tabhi `main` mein merge. Aur sirf merge hone par webhook bajega, aur naya version deploy hoga. Branch protection mein ye teen niyam rakho: review zaroori, check zaroori, seedha push band. Ek `CODEOWNERS` file mein likho ki `Jenkinsfile` aur `deploy/` ka maalik kaun hai, taaki pipeline ke niyam bina us maalik ke review ke na badlein. Isse pipeline ki apni suraksha banti hai.

### [06:05 – 07:25] Scene 6: Design ke Faisle aur Definition of Done
**[VISUAL: A decision table. Registry: GHCR or ECR. Deploy target: one app server with Docker. Image tag: first seven characters of the Git SHA. Secrets: Jenkins credentials. Rollback: previous image tag. Approval: only before production. A "Definition of Done" checklist.]**

**(Voiceover):**
Ab faisle likh lo, kyunki jo likha nahi, wo beech mein badalta hai. Registry: GHCR ya ECR. Deploy target: ek app server, jahan Docker chal raha hai, kyunki hum simple rakhte hain. Image tag: Git SHA ke pehle saat akshar, taaki har container se ek exact commit milaya ja sake. Secrets: Jenkins credentials mein, kisi file mein nahi. Rollback: pichhla image tag. Aur Definition of Done: `main` mein merge se production tak sab automatic, test fail ho to image banti hi nahi, scan fail ho to registry mein nahi jaati, health check fail ho to purana container wapas, aur har deploy ka record. Ye likhe hone se project ke beech mein bhatakna nahi padta, aur interview mein isse achha jawab nahi: "mera success criteria ye tha, aur ye maine kaise saabit kiya".

### [07:25 – 08:40] Scene 7: Infra: Terraform aur Ansible se
**[VISUAL: Two paths. Path A (quick): two Ubuntu VMs, `jenkins` and `app`, with a security-group checklist. Path B (bonus): a Terraform plan creating the two instances and the security groups, then an Ansible playbook installing Docker on both and Java plus Jenkins on one. Diagram: `jenkins-sg` allows 8080 only from the author's IP; `app-sg` allows 22 only from `jenkins-sg` and 8081 from the author's IP.]**

**(Voiceover):**
Infra ke do raaste hain. Seedha raasta: do chhote Ubuntu servers, `jenkins` aur `app`, haath se. Bonus raasta: Session 27 aur 28 ka Terraform instances aur security groups banaye, aur Session 29 ka Ansible dono mein Docker lagaye, aur ek mein Java aur Jenkins. Jo bhi raasta lo, niyam wahi. Jenkins ka port 8080 sirf aapke IP se. App server par port 22 sirf Jenkins server ke security group se. Aur app ka port, jaise 8081, aapke IP se aaj ke test ke liye. Jenkins server se app server par bina password ke SSH key chalao, aur wo private key Jenkins credentials mein SSH credential ke type se rakho, kisi file mein nahi. Session 17 ka `jenkins` user aur Session 4 ka key permission `600` yaad rakho.

### [08:40 – 12:15] Scene 8: Lab: Repo, Rules aur Pehla Check
**[VISUAL: A new repo `atithi-rooms`. Branch protection on `main`: require pull request, require one review, require status checks, block force push. A `.gitignore` for Python. A `CODEOWNERS` file. A first pull request that only adds a README.]**

**(Voiceover):**
Is capstone ka ticket, ATITHI-031. Mrs. Mehta kehti hain: "Naya feature jaldi aaye, par site tootay nahi." Done when: review aur check ke bina kuch main mein merge na ho, merge hote hi tests chalein aur naya version app tak pahunche, aur ek jaan-boojh kar toota hua release apne aap wapas ho jaye. Lab: GitHub par `atithi-rooms` repo banao. Branch protection on karo: pull request zaroori, ek review, status checks zaroori, aur force push band. `.gitignore` mein `__pycache__/`, `.venv/` aur `.env`. `CODEOWNERS` mein `Jenkinsfile` aur `deploy/` ka maalik likho. Phir ek chhota test: ek branch banao, README mein ek line jodo, push karo, pull request kholo, aur dekho ki merge button tab tak band hai jab tak review aur check na ho. Abhi check koi nahi hai, to ye agle episodes mein aayega. Bas dekh lo ki `main` par seedha push sach mein rukta hai. Agar kisi ek account ko bypass milta hai, to uski wajah likho aur band karo.

### [12:15 – 12:35] Scene 9: Recap aur Bridge
**[VISUAL: A card: "request path · team flow first: branch, PR, review, required check, merge, then the webhook · decisions written · Definition of Done · infra by hand or by Terraform + Ansible".]**

**(Voiceover):**
Recap: request ka raasta, team ka niyam, faisle aur infra. Ab service aur uski image. Kahaani mein agla kadam: chhoti housekeeping stall, uski jaanch, aur uska set-up sheet.

---

# 📺 EPISODE 2: Service aur Image

### [00:00 – 01:40] Scene 1: Chhoti Stall, Badi Seekh (sirf kahaani)
**[VISUAL: A small housekeeping stall with three counters: the room list, an "open" sign that only says "haan, zinda hoon" without phoning the records office, and a page of meter readings labelled by counter, never by guest. The inspector's two checks run first: "kya room list aati hai?", "kya open sign jawab deta hai?". The stall's set-up sheet from Session 22: the base design, the workshop part left behind, a worker without the master key, the trained counter crew, the stall desk's knock, a "mat bhejo" list that keeps the passwords file out. A ladder on the wall: "pehle apne laptop par": the inspector's checks, set up the stall, knock at all three counters; only then a review request. A designer on a second laptop takes a fresh copy from the vault and gets the same stall; if not, something never went into the vault.]**

**(Voiceover):**
Grand opening mein stall chhoti rakhte hain, kyunki seekhne ki cheez conveyor hai. Housekeeping ki stall, teen counter ke saath. Ek: rooms ki list. Do: "open" sign, jo bas kehta hai "haan, zinda hoon", records office ko phone kiye bina. Teen: meters ka panna, jisme counter ke naam se ginti hai, kabhi guest ke naam se nahi. Inspector ki do jaanch sabse pehle: kya rooms ki list aati hai, aur kya open sign jawab deta hai? Stall ki set-up sheet wahi jo Session 22 mein likhi: base design, workshop wala hissa peeche, bina master key ka kaarigar, trained counter crew, stall desk ki dastak, aur ek "mat bhejo" list jo passwords ki file ko bahar rakhe. Deewar par ek seedhi: pehle apne laptop par. Inspector ki jaanch, stall lagao, teeno counter par dastak; tabhi review request. Aur ek doosre laptop par koi designer vault se taazi copy leta hai, aur wahi stall banti hai. Na bane, to koi cheez vault mein gayi hi nahi thi. Ab asli naam.

### [01:40 – 02:00] Scene 2: Ab Asli Naam: Tests, Health, Metrics, Dockerfile
**[VISUAL: A decoder card: the housekeeping stall → `rooms-service` (Flask) in a container; the room list → `GET /rooms`; the "open" sign → `GET /health` (light, no database call); the meter page labelled by counter → `/metrics` with route labels (Session 26); the inspector's checks → `pytest` tests; the set-up sheet → the multi-stage Dockerfile; "mat bhejo" list → `.dockerignore`; "pehle apne laptop par" → `pytest`, `docker build`, `docker run`, `curl`; a fresh copy from the vault → `git clone` and `docker build` on another machine.]**

**(Voiceover):**
Housekeeping stall hai `rooms-service`. Rooms ki list hai `/rooms`, open sign `/health`, aur meters ka panna `/metrics`. Inspector ki jaanch hain `pytest` tests. Set-up sheet hai Dockerfile, aur "mat bhejo" list `.dockerignore`.

### [02:00 – 02:35] Scene 3: Pipeline ka Kaam, Service ka Nahi
**[VISUAL: A small `rooms-service` with `/rooms`, `/health` and `/metrics`. A large pipeline arrow pointing at it. Text: "The service can be small; the pipeline is the lesson".]**

**(Voiceover):**
Capstone mein service chhoti rakhenge, kyunki seekhne ki cheez pipeline hai. Hum Session 22 ki `rooms-service` lete hain: Flask ki ek app, jo room ki list deti hai, `/health` par zinda hone ka jawab deti hai, aur Session 26 ke baad `/metrics` bhi deti hai. Aap apni Node ya Java app se bhi yahi kar sakte ho: concept wahi.

### [02:35 – 04:00] Scene 4: Service, Tests aur Health
**[VISUAL: `app.py` with `/rooms`, `/health`, `/metrics`. `tests/test_app.py` using Flask's test client. `requirements.txt` with `flask`, `gunicorn`, `prometheus-client`, `pytest`. A terminal run of `pytest -q`.]**

**(Voiceover):**
Ek chhoti app:
```python
from flask import Flask, jsonify

app = Flask(__name__)
ROOMS = [{"id": 1, "type": "deluxe", "free": 4}, {"id": 2, "type": "suite", "free": 1}]

@app.get("/rooms")
def rooms():
    return jsonify(ROOMS)

@app.get("/health")
def health():
    return "ok", 200
```
Aur ek test:
```python
from app import app

def test_rooms_returns_list():
    r = app.test_client().get("/rooms")
    assert r.status_code == 200
    assert len(r.get_json()) >= 1

def test_health():
    assert app.test_client().get("/health").status_code == 200
```
Ek chhoti `pytest.ini` bhi rakho, `[pytest]` aur `pythonpath = .`, warna `tests` folder se `from app import app` nahi milta. `pytest -q` chalao. Pipeline ki sabse pehli suraksha yahi tests hain. `/health` halka rakho, aur database tak na jaao, taaki load balancer aur deploy ka check database ki dikkat par poori fleet ko beemar na dikhaye. `/metrics` Session 26 se aata hai, to wahi code yahan jod do, aur label mein route rakho, room ya guest ki ID nahi.

### [04:00 – 05:20] Scene 5: Dockerfile
**[VISUAL: The multi-stage Dockerfile from Session 22: `python:3.12-slim`, a build stage with dependencies, a final stage copying them, `USER app`, `EXPOSE 5000`, `HEALTHCHECK`, gunicorn `CMD`. A `.dockerignore` with `.git`, `.venv`, `__pycache__`, `.env`, `tests`.]**

**(Voiceover):**
Dockerfile wahi jo Session 22 mein banayi thi:
```dockerfile
FROM python:3.12-slim AS build
WORKDIR /w
COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

FROM python:3.12-slim
RUN apt-get update && apt-get upgrade -y && rm -rf /var/lib/apt/lists/*
RUN useradd -m -u 10001 app
WORKDIR /app
COPY --from=build /install /usr/local
COPY app.py .
USER app
EXPOSE 5000
HEALTHCHECK --interval=30s --timeout=3s \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:5000/health')" || exit 1
CMD ["gunicorn", "-b", "0.0.0.0:5000", "-w", "2", "app:app"]
```
Ek hi baat ka dhyaan: `requirements.txt` pehle copy hota hai, taaki naya code aane par bhi libraries ki layer cache se aaye. Non-root user, gunicorn, `0.0.0.0`, health check: sab Session 22 se. `.dockerignore` mein `.git`, `.env` aur `.venv` zaroor, warna secret image mein ghus sakta hai. Production ke liye base image ko version par pin karo.

### [05:20 – 06:05] Scene 6: Pehle Local, Phir Pipeline
**[VISUAL: A "works on my laptop first" ladder: `pytest`, `docker build`, `docker run`, `curl /health`, `curl /rooms`, `curl /metrics`. A rule card: "never debug the pipeline with an app that has never run".]**

**(Voiceover):**
Ek purana niyam: jo laptop par nahi chalta, use pipeline par mat chalao. Pehle `pytest`. Phir `docker build -t rooms:local .`, `docker run -d -p 8081:5000 rooms:local`, aur `curl localhost:8081/health`, `/rooms`, `/metrics`. Jab teeno sahi, tab pull request. Aur ek aadat: pipeline mein jo bhi command hai, wo pehle haath se chal chuki ho. Isse jab pipeline laal hoti hai, to aap jaante ho ki galti pipeline mein hai, app mein nahi.

### [06:05 – 09:05] Scene 7: Lab: Pehla Pull Request
**[VISUAL: A branch `feature/first-service` with `app.py`, `tests/`, `Dockerfile`, `.dockerignore`, `requirements.txt`. The pull request page with a reviewer comment on the Dockerfile. After approval, the merge button turns green. A second laptop runs `git clone` and `docker build`.]**

**(Voiceover):**
Lab: ek branch banao, jaise `feature/first-service`. Upar ki saari files rakho. `pytest -q`, `docker build`, `docker run`, aur teen `curl`. Phir commit, push, aur pull request. Kisi doosre se, ya khud ek doosre account se, review karwao: kam se kam ek comment Dockerfile par, jaise "base image pin karo". Review ke baad merge. Ek aur laptop par, ya nayi folder mein, `git clone` karke `docker build` chalao, aur dekho ki bina aapke laptop ki kisi cheez ke wahi image banti hai. Agar nahi banti, to koi file repo mein jaana bhool gayi, aur abhi pakadna sasta hai.

### [09:05 – 09:25] Scene 8: Recap aur Bridge
**[VISUAL: A card: "tests · /health light · /metrics by route · Dockerfile from Session 22 · local first · PR with review".]**

**(Voiceover):**
Recap: service, tests, image aur pehla pull request. Ab Jenkins pipeline, jo ye sab khud chalaye. Kahaani mein agla kadam: ghanti, foreman ki conveyor, aur jaan-boojh ke teen haadse.

---

# 📺 EPISODE 3: Jenkins Pipeline

### [00:00 – 02:10] Scene 1: Milao, Baaki Conveyor Karegi (sirf kahaani)
**[VISUAL: A draft joins the master. The vault rings the workshop bell. The foreman's conveyor lights up station by station: the inspector's checks; the stall design is made; the X-ray; and only for the master, the design goes to the supplier's catalogue with an edition label made from the first seven letters of the revision number. A failing check turns its station red and the later stations grey; a design that fails the X-ray never reaches the catalogue. Most weak spots come from the base design, not from Atithi's own goods; a weak spot with no fix yet is set aside, a fix that exists is taken. The key cabinet holds two entries, each in a drawer that only this conveyor can open: the catalogue pass (write packages only) and the app hall's back-door key. The vault's delivery page shows a green tick for the bell; a slow check every few minutes catches a missed bell. Three accidents on purpose: a broken inspector check, an old base design with a known weak spot, a wrong catalogue pass. Each turns one station red, and the logbook shows where.]**

**(Voiceover):**
Ab wo kaam jo haath se hota tha, foreman ko. Draft master mein mila, aur vault ne workshop ki ghanti bajayi. Foreman ki conveyor station ba station jalti hai. Inspector ki jaanch. Stall design banta hai. X-ray. Aur sirf master ke liye, design supplier ke catalogue mein jaata hai, edition label ke saath, jo revision number ke pehle saat akshar se banta hai. Review request par sirf jaanch aur X-ray chalte hain, kyunki unse milane ka faisla hota hai. Koi jaanch toot jaaye to wo station laal aur aage ke sab grey. X-ray mein fail design catalogue tak pahunchta hi nahi. Zyadatar kamzoriyan base design mein hoti hain, Atithi ke apne maal mein nahi. Jiska abhi koi ilaaj nahi, use alag rakho; jiska ilaaj aa gaya, wo le lo. Key cabinet mein do entry, aisi drawer mein jise sirf yahi conveyor khol sake: catalogue ka pass, jo sirf packages likh sake, aur app hall ke back door ki chaabi. Vault ke delivery page par ghanti ka hara nishaan; aur har kuch minute ek dheemi jaanch, jo chhooti hui ghanti pakad le. Phir jaan-boojh ke teen haadse: inspector ki jaanch todo, purana base design rakho jisme kamzori ho, aur catalogue ka galat pass. Har baar ek station laal, aur logbook batata hai kahan. Ab asli naam.

### [02:10 – 02:40] Scene 2: Ab Asli Naam: Jenkinsfile Stages, Gate, Credentials, Webhook
**[VISUAL: A decoder card: the bell → the GitHub webhook to `/github-webhook/`; the conveyor → the Jenkins multibranch pipeline (`Jenkinsfile`); stations → stages Test, Build image, Scan, Push; "only for the master" → `when { branch 'main' }`; the edition label from the revision number → the image tag from the Git SHA (`GIT_COMMIT.take(7)`); the X-ray → `trivy image --exit-code 1`; set aside weak spots without a fix → `--ignore-unfixed`; the catalogue → GHCR; the two key cabinet entries → Jenkins credentials `ghcr` (token with packages scope) and `app-server-key` (SSH); the slow check → a periodic multibranch scan; the logbook → the console log.]**

**(Voiceover):**
Ghanti hai GitHub webhook, aur conveyor Jenkins ki multibranch pipeline. Stations hain Test, Build image, Scan aur Push, aur "sirf master" hai `when { branch 'main' }`. Edition label hai Git SHA se bana image tag. X-ray hai Trivy, aur catalogue GHCR. Key cabinet ki do entry hain Jenkins credentials `ghcr` aur `app-server-key`.

### [02:40 – 03:15] Scene 3: Merge Karo, Baaki Pipeline Karegi
**[VISUAL: A merge to `main`. The webhook fires. The Jenkins stage view lights up stage by stage. A Slack message says "Build #42 passed, rooms-service:3f9a2c1".]**

**(Voiceover):**
Ab wo kaam jo aap haath se karte ho, test, image banana, scan, registry mein bhejna, Jenkins ko do. Hum ek `Jenkinsfile` likhenge jo test se registry tak jaaye. Pull request par sirf test aur scan chalega, kyunki unse merge ka faisla hota hai. `main` par merge ke baad image registry mein bhi jaayegi. Deploy agle episode mein.

### [03:15 – 04:55] Scene 4: Jenkinsfile
**[VISUAL: A Jenkinsfile. `options` with a timeout. `environment` with REGISTRY, IMAGE and TAG from the Git SHA. Stages: Test, Build image, Scan, Push (with `when { branch 'main' }`), and `post` notifications. Callouts: "credentials only where needed", "the push stage runs only on main".]**

**(Voiceover):**
Jenkinsfile:
```groovy
pipeline {
  agent any
  options { timeout(time: 20, unit: 'MINUTES') }
  environment {
    REGISTRY = 'ghcr.io/YOUR_ORG'
    IMAGE    = "${REGISTRY}/rooms-service"
    TAG      = "${env.GIT_COMMIT.take(7)}"
  }
  stages {
    stage('Test') {
      steps {
        sh 'python3 -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt && pytest -q'
      }
    }
    stage('Build image') { steps { sh 'docker build -t $IMAGE:$TAG .' } }
    stage('Scan') {
      steps { sh 'trivy image --ignore-unfixed --severity HIGH,CRITICAL --exit-code 1 $IMAGE:$TAG' }
    }
    stage('Push') {
      when { branch 'main' }
      steps {
        withCredentials([usernamePassword(credentialsId: 'ghcr', usernameVariable: 'U', passwordVariable: 'P')]) {
          sh 'echo "$P" | docker login ghcr.io -u "$U" --password-stdin'
          sh 'docker push $IMAGE:$TAG'
        }
      }
    }
  }
  post { failure { echo "FAILED: ${env.BUILD_URL}" } }
}
```
Image tag Git SHA ke pehle saat akshar: registry mein jo image dikhe, GitHub par uska exact commit mile. `when { branch 'main' }` sirf multibranch project mein chalta hai, jo Session 19 mein dekha. Aur Push stage ke andar hi credentials khulte hain, poori pipeline mein nahi.

### [04:55 – 06:50] Scene 5: Gate: Jo Kharab Hai Wo Aage Nahi Jaata
**[VISUAL: A failing Test stage turns red and the later stages grey. A Trivy report shows a HIGH vulnerability in an old base image, failing the Scan. The GHCR package page shows the pushed image with its short-SHA tag. The pull request page shows two green checks.]**

**(Voiceover):**
Pipeline ka asli kaam rokna hai. Test fail hua to aage ke stages skip, image banegi hi nahi. Trivy ne HIGH ya CRITICAL kamzori dekhi to scan laal, aur image registry tak nahi pahunchti. Kamzori aksar aapke code mein nahi, kisi aur ke base image ya library mein hoti hai. Humare test mein `python:3.12-slim` par pehli hi baar mein 48 HIGH ya CRITICAL mile, jinme se sirf ek ka fix aaya tha. Isliye scan mein `--ignore-unfixed` lagta hai, jo wo kamzori chhodta hai jiska abhi koi fix nahi, aur Dockerfile ki `apt-get upgrade` wali line wo fix le leti hai jo aa chuka hai. Pehli baar Trivy apna database download karta hai, jisme ek-do minute lagte hain. Phir kya karna hai: base image update, ya library upgrade, ya jaan-boojh kar ek chhoti ignore list, jiske saath likha ho ki kyun. Pull request par jo checks dikhte hain, wahi branch protection ke required checks hain. Ek hara nishaan ka matlab hai ki Jenkins ne jaancha, aur tabhi reviewer merge ka button dabata hai. Aur agar scan ya build mein bahut samay lagta hai, to Docker layer cache aur pip cache agent par rakho.

### [06:50 – 08:00] Scene 6: Credentials aur Webhook
**[VISUAL: Jenkins credentials page: `ghcr` (username and token), `app-server-key` (SSH key). A multibranch project with the GitHub source. A webhook in the GitHub repo pointing at `/github-webhook/` with a green delivery tick.]**

**(Voiceover):**
Do cheezein Jenkins credentials mein: `ghcr` ka username aur token, jise sirf packages likhne ki ijaazat ho, aur `app-server-key`, wahi SSH key. Dono aise scope mein ki sirf is project ki pipeline unhe dekh sake. Multibranch project mein GitHub ko source banao. Repo mein webhook lagao, jo Jenkins ke `/github-webhook/` par jaata hai. GitHub ki delivery page par ek hara nishaan dekho. Agar webhook nahi pahunch raha, to aksar teen kaaran: Jenkins tak raasta nahi (security group ya URL), webhook mein galat URL, ya Jenkins mein GitHub plugin ka setting. Ek periodic scan bhi rakho, taaki koi chhoota hua webhook pakda jaye. Fork wale pull request ke liye trust setting wahi: Everyone nahi.

### [08:00 – 08:55] Scene 7: Teen Jaan-boojh ke Haadse
**[VISUAL: Three drills. 1: break a test, Test goes red. 2: pin an old base image with a known vulnerability, Scan goes red. 3: revoke the registry token, Push goes red. For each: where to look in the log.]**

**(Voiceover):**
Ab teen jaan-boojh ke haadse, kyunki pipeline par bharosa tab banta hai jab aapne use todkar dekha ho. Pehla: ek test tod do, to Test laal. Doosra: Dockerfile mein ek purana base image rakho jisme kamzori ho, to Scan laal. Teesra: registry ka token galat kar do, to Push laal. Har laal stage ke log mein dhoondho ki kaaran kahan likha hai. Ye wahi debugging hai jo asli team har hafte karti hai. Ek aur: pull request par Push stage chalta hi nahi, kyunki wo sirf `main` ke liye hai. Ye bhi jaanch lo.

### [08:55 – 12:10] Scene 8: Lab: Pipeline Chalao
**[VISUAL: A multibranch project scanning the repo. A pull request starts a build with Test and Scan. After merge, `main` builds and pushes. GHCR shows `rooms-service:3f9a2c1`. Branch protection updated to require the Jenkins check.]**

**(Voiceover):**
Lab: Jenkinsfile ko ek pull request mein jodo. Multibranch project banao, webhook lagao, `ghcr` credential rakho. Pull request par Test aur Scan chalte dekho, aur Push ko skip hote. Branch protection mein Jenkins ke check ko required banao. Phir merge karo, aur `main` par Push chalte dekho. GHCR ke packages ke page par SHA wala tag dikhega. Teen haadse dobara karo, ek ek karke, aur har baar wapas theek karo. Agar agent par Docker ya Trivy nahi hai, to Session 18 aur 22 ka install wapas dekho. Trivy ka install official guide se, version apna dekh lo. Pehli baar do branch ek saath scan karein to Trivy ka database ek hi jagah download hota hai aur ek scan crash ho sakta hai: bas dobara chalao.

### [12:10 – 12:30] Scene 9: Recap aur Bridge
**[VISUAL: A card: "PR: test + scan required · main: build + push · SHA image tag · credential scopes · webhook that arrives · break it on purpose".]**

**(Voiceover):**
Recap: CI poora ho gaya. Ab CD: container ko server par deploy karo, jaancho, aur zaroorat ho to wapas lo. Kahaani mein agla kadam: deploy ki slip, test kitchen, "haan" ka gate, aur control room.

---

# 📺 EPISODE 4: Deploy, Rollback aur Monitoring

### [00:00 – 02:10] Scene 1: Lagao, Jaancho, Wapas Lo (sirf kahaani)
**[VISUAL: A new stall is set up in the app hall and nobody checks; it closes at opening and for twenty minutes guests see errors. Then the same release with a deploy slip: remember the old stall's edition label, fetch the new design, set up the new stall, knock at its "open" sign twenty times, three seconds apart; if it answers, write one line in the deploy logbook; if not, remove it, bring the old stall back, write "FAILED", and turn the conveyor's station red. The app hall must already hold a catalogue pass. A short pause in service while the stall is swapped: with several halls and the expo coordinator, stalls are swapped one by one instead. Before production: the test kitchen tastes first, then a "haan" gate that holds no workbench, then production. After deployment: the control room draws a line on its screens with the edition label at the moment of change; an alarm if more than one guest in a hundred sees an error for five minutes. Three ways back: the slip's own swap (seconds), an older edition label sent again (minutes), a correction entry in the vault (the book stays honest). A warning: a stall can be swapped back, a change to the records office cannot. Last, a cleanup list and a review with no names.]**

**(Voiceover):**
Nayi stall lagi, kisi ne nahi dekha, aur wo khulte hi band ho gayi. Bees minute tak guests ko error. Isliye deploy ki slip. Pehle purani stall ka edition label yaad rakho. Naya design laao, nayi stall lagao, aur uske open sign par bees baar dastak, har teen second par. Jawab mila, to deploy logbook mein ek line. Nahi mila, to nayi stall hatao, purani wapas lagao, logbook mein "FAILED", aur conveyor ka station laal. App hall ke paas catalogue ka pass pehle se hona chahiye. Stall badalte waqt kuch second ka viraam aata hai; kai halls aur expo coordinator ke saath stalls ek ek karke badli jaati hain. Production se pehle test kitchen, jahan pehle chakha jaata hai, phir "haan" ka gate, jo koi workbench nahi rokta, phir production. Deploy ke baad control room: screens par badlaav ke pal ek lakeer, edition label ke saath, aur ek alarm agar paanch minute tak sau mein se ek se zyada guests ko error dikhe. Wapas jaane ke teen raaste: slip ka apna swap, second mein; purana edition label dobara bhejna, minute mein; aur vault mein sudhaar entry, taaki book imaandar rahe. Ek chetavni: stall wapas laayi ja sakti hai, records office ka badlaav nahi. Aur aakhir mein safai ki soochi, aur bina kisi ka naam liye ek review. Ab asli naam.

### [02:10 – 02:40] Scene 2: Ab Asli Naam: Deploy Script, Approval, Deploy Marker, Rollback
**[VISUAL: A decoder card: the deploy slip → `deploy/deploy.sh` run over SSH; knocking at the open sign → `curl -fsS /health` in a loop; the deploy logbook → `/var/log/atithi-deploys.log`; bringing the old stall back → automatic rollback to the previous image; the station turning red → `exit 1`; the catalogue pass in the app hall → `docker login` on the app server; swapping one by one → rolling or blue-green deploys (Kubernetes); the test kitchen → staging and a smoke test; the "haan" gate → Jenkins `input` with `agent none` and a timeout; the line on the screens → a deploy marker (annotation) in Grafana; the alarm → an error-rate alert; three ways back → script rollback, redeploy an older tag, `git revert`; the records office change → a database migration; the review with no names → a blameless post-incident review.]**

**(Voiceover):**
Deploy ki slip hai `deploy.sh`, aur dastak `curl /health` ka loop. Deploy logbook hai `/var/log/atithi-deploys.log`. Test kitchen hai staging, "haan" ka gate Jenkins ka `input`, aur screens ki lakeer Grafana ka deploy marker. Wapas jaane ke teen raaste hain script ka rollback, purana tag, aur `git revert`.

### [02:40 – 03:15] Scene 3: Deploy Mein Sabse Zyada Galti
**[VISUAL: A new container is started. Nobody checks. The container crashes at startup. For twenty minutes users see errors. Next: the same release with a health check and an automatic rollback, and users never notice.]**

**(Voiceover):**
Deploy wo kadam hai jahan sabse zyada galtiyan hoti hain. Naya container chalu kiya, kisi ne check nahi kiya, aur bees minute tak users ko error dikha. Isliye deploy ke baad health check zaroori hai, aur dono, check aur rollback, automatic hone chahiye. Raat ke teen baje ke insaan se behtar ek script hai, jo har baar wahi kare.

### [03:15 – 05:55] Scene 4: Deploy Script
**[VISUAL: `deploy.sh` run over SSH. Steps: pull the new image, remember the current image, start the new container, check `/health`, keep it, or remove the new one and start the old. A deploy log line appended: time, image, result.]**

**(Voiceover):**
App server par ek chhoti script, `deploy/deploy.sh`:
```bash
#!/usr/bin/env bash
set -euo pipefail
IMAGE="$1"; NAME=rooms
PREV=$(docker inspect -f '{{.Config.Image}}' "$NAME" 2>/dev/null || true)
docker pull "$IMAGE"
docker rm -f "$NAME" 2>/dev/null || true
docker run -d --name "$NAME" --restart unless-stopped -p 8081:5000 "$IMAGE"
for i in $(seq 1 20); do
  if curl -fsS http://localhost:8081/health >/dev/null; then
    echo "$(date -Is) deployed $IMAGE (was ${PREV:-none})" | sudo tee -a /var/log/atithi-deploys.log
    exit 0
  fi
  sleep 3
done
echo "$(date -Is) FAILED $IMAGE, rolling back to ${PREV:-none}" | sudo tee -a /var/log/atithi-deploys.log
docker rm -f "$NAME"
[ -n "$PREV" ] && docker run -d --name "$NAME" --restart unless-stopped -p 8081:5000 "$PREV"
exit 1
```
Pehle purani image ka naam yaad rakhti hai. Nayi image pull karti hai. Container chalati hai. Bees baar, har teen second par, health check. Pass to log mein ek line, fail to purana container wapas aur script `exit 1`, jisse Jenkins ka stage laal ho. Humne ise ek local registry aur ek toote hue release ke saath aazmaya: pehli deploy, upgrade aur rollback teeno sahi chale, aur log mein teeno line aayi. App server par ek baar registry ka `docker login` karo, warna `pull` par `no basic auth credentials` aayega. Ek chhoti baat: rollback ke turant baad purane container ko khud health check mein aane mein kuch second lagte hain, isliye rollback ke baad bhi ek baar health dekho. Ek sachchai: isme kuch second ke liye service ruk jaati hai. Kai servers ke saath rolling ya blue-green se ye bacha jaata hai, jo Kubernetes ka kaam hai. Ek server ke liye ye saaf aur seekhne layak hai.

### [05:55 – 07:00] Scene 5: Pehle Staging, Phir Approval, Phir Production
**[VISUAL: Jenkins stages: Deploy staging, Smoke test, an `input` step "Deploy to production?" with a timeout (with `agent none` so no agent is held), then Deploy production. A box: "approval only by the on-call lead group".]**

**(Voiceover):**
Asli setup mein pehle staging par deploy, phir ek chhota smoke test, jaise `/rooms` ka jawab. Uske baad approval ka stage, `input`, jisme "Production par bhejna hai?" poocha jaata hai. Session 18 ki baat: `input` ke samay agent rok kar mat rakho, yaani `agent none` aur ek timeout. Approval sirf ek tay group se, aur har approval ka naam record mein. Deploy stage mein SSH `sshagent(['app-server-key'])` se, aur script ko `ssh ubuntu@APP_IP 'bash -s' -- "$IMAGE:$TAG" < deploy/deploy.sh` ki tarah chalao, taaki script alag se copy na karni pade. Agar staging aur production alag servers hain, to bas IP ka farq hai. Wahi pipeline, wahi script.

### [07:00 – 08:00] Scene 6: Deploy ke Baad Monitoring
**[VISUAL: Prometheus scraping `/metrics` of the app server. A Grafana panel with request rate, error rate and p95 latency. A vertical line marks the deploy time with the image tag. An alert rule: error rate above one percent for five minutes.]**

**(Voiceover):**
Deploy khatam hone ka matlab kaam khatam nahi. Monitoring dekho. Session 26 ka Prometheus app server ke `/metrics` ko scrape karta hai. Grafana par request rate, errors aur latency. Deploy ke samay ek annotation lagao, jis par image tag likha ho, taaki graph par dikhe ki kab version badla. Agar errors us line ke baad badhe, to pehla shak naye release par. Ek alert bhi rakho: errors ek percent se zyada paanch minute tak. Ye script ke health check se alag hai: health check batata hai ki container zinda hai, aur monitoring batati hai ki users ko theek serve ho raha hai. Dono chahiye.

### [08:00 – 09:00] Scene 7: Jab Rollback bhi Kam Pad Jaye
**[VISUAL: A comparison of three rollback layers. 1: the script's automatic rollback to the previous image (seconds). 2: a manual rerun of the deploy with an older tag (minutes). 3: a `git revert` through a new pull request (the history stays honest). A note: "database changes cannot be rolled back by changing the container".]**

**(Voiceover):**
Rollback ke teen star hain. Pehla: script khud purana container wapas laati hai, kuch second mein. Doosra: koi release baad mein kharab nikla, to Jenkins se ek purane image tag ko dobara deploy karo. Teesra: kharab badlaav ko Git se bhi hatao, `git revert` se naya pull request, taaki history imaandar rahe, jaisa Session 16B mein dekha. Ek chetavani: container wapas laana aasaan hai, par agar naye release ne database mein kuch badal diya, to purana container us database ke saath nahi chal sakta. Isliye database ke badlaav chhote aur backward-compatible hon, pehle database, phir app, aur kabhi ek saath bada badlaav nahi.

### [09:00 – 12:10] Scene 8: Lab: Poora Safar aur Toota Hua Release
**[VISUAL: Add a Deploy stage with `sshagent` to the Jenkinsfile. A change to the `/rooms` response goes through pull request, merge, and the new data appears on the app server. Then a deliberately broken release crashes at startup: the health loop fails, the old container is back, the stage is red, the deploy log shows FAILED and the rollback.]**

**(Voiceover):**
Lab: Jenkinsfile mein Deploy stage jodo, jisme `sshagent(['app-server-key'])` ho. Pehle ek chhota badlaav: `/rooms` mein ek naya room type jodo, pull request, review, merge. Kuch minute mein `curl http://APP_IP:8081/rooms` mein naya data. Ab ek toota hua release: app ke shuru mein jaan-boojh kar ek exception daalo, jisse wo start par crash ho. Pull request par test shayad pass ho jaaye, aur isiliye pehle ye bhi dekho ki kaun sa check is haadse ko nahi pakadta: ek test jodo jo app ko import karke dekhe. Phir bhi, agar release chhoot gaya, to Deploy stage health check par laal hoga, script purana container wapas laayegi, site chalti rahegi, aur `/var/log/atithi-deploys.log` mein FAILED aur rollback ka record rahega. Wahi Fix wala hissa.

### [12:10 – 13:35] Scene 9: Safai aur Post-Incident Review
**[VISUAL: A cleanup checklist: stop or destroy the two servers, revoke the registry token, remove the SSH key from Jenkins credentials, delete test images, check for leftover volumes, public IPs and security groups, budget alert on. Beside it: a short blameless review template: what happened, what the check caught, what it missed, one change.]**

**(Voiceover):**
Pehle handover note likho: kya banaya, kaise chalta hai, status kahan dikhta hai, kitna kharcha, undo kaise karte hain, aur known gaps. Yahan gaps ye hain: practice registry ki jagah asli registry ka push alag se jaanchna hai, aur deploy ek hi app server par hota hai. Safai ka checklist: dono servers band ya delete, registry token revoke, SSH key Jenkins credentials se hatao, test images delete, aur console mein dekho ki koi volume, public IP ya security group baaki to nahi. Aur ek chhota post-incident review likho, bina kisi par ilzaam ke: kya hua, kis check ne pakda, kis ne nahi pakda, aur ek badlaav jo agli baar rokega. Ye likhna asli teams ki aadat hai, aur interview mein bhi kaam aati hai. Aur ab peeche mudo: branch protection, webhook, Jenkins, image, registry, health check, rollback, monitoring. Capstone poora.

### [13:35 – 14:20] Scene 10: Recap aur Bridge
**[VISUAL: A card: "branch → PR → review → required check → merge → webhook → test → image → scan → registry → deploy → health → rollback → monitoring".]**

**(Voiceover):**
Recap: aapne code se production tak ek poori, surakshit pipeline banayi, aur use jaan-boojh kar todkar dekha. Agle session mein AI: pehle ek LLM API jo har user ke sawaal par kaam aaye, phir ek trained model jo apne container mein chalta hai, aur kisi bhi service ki tarah naya version deploy hota hai. Kahaani mein agla kadam: head office ka bahut padha-likha assistant, phone par ek bahari expert, aur ek trained brain wali stall.

---

# 📎 Student handout: Session 31 cheat sheet
*Not spoken. Shown on screen at the end, or given as a download.*

| Cheez | Yaad rakho |
|---|---|
| Request path | DNS (cached) → internet → internet gateway → load balancer → security group → container → database and S3 → response; monitoring watches from the side |
| Team flow | Branch → push → PR → review → required check → merge → webhook |
| Branch protection | Review, required checks, no force push, no direct push to `main` |
| `CODEOWNERS` | `Jenkinsfile` aur `deploy/` ka maalik review mein |
| Definition of Done | Merge se production tak automatic; fail par rukna; ek rollback; deploy ka record |
| Image tag | Git SHA ke pehle 7 akshar |
| Test | `pytest -q` pehle, haath se, phir pipeline mein |
| `/health` | Halka, database tak nahi |
| Image | Multi-stage, non-root, gunicorn, `0.0.0.0`, `HEALTHCHECK`, `.dockerignore` |
| Jenkinsfile | Test → Build → Scan → Push (`when { branch 'main' }`) |
| Scan | Trivy, `--exit-code 1` on HIGH, CRITICAL; `--ignore-unfixed` |
| Credentials | `ghcr` token (sirf packages), `app-server-key`; scope chhota |
| Webhook | `/github-webhook/` + periodic scan; fork trust: Everyone nahi |
| Deploy | Pull, run, 20 health checks, success log ya rollback, `exit 1` |
| Approval | `input` with `agent none` aur timeout; ek tay group |
| Observe | `/metrics`, deploy marker, error alert |
| Rollback | Script (seconds) → older tag (minutes) → `git revert` PR |
| Database | Container wapas ho sakta hai, database badlaav nahi; chhote, backward-compatible badlaav |
| Safai | Servers, tokens, keys, images, volumes, IPs; budget alert; post-incident review |

**Kahaani se asli naam (notebook ke liye):**

| Kahaani | Asli naam |
|---|---|
| Grand opening | Capstone: end-to-end CI/CD |
| Guest ki visit | The request path (DNS to response); monitoring beside it |
| Draft, review request, chief architect, hari batti, master par taala, ghanti | Branch, pull request, reviewer, required check, branch protection, webhook |
| Maalikon ki list, "kaam pura kab" | `CODEOWNERS`, Definition of Done |
| Housekeeping stall, open sign, meters ka panna | `rooms-service`, `/health`, `/metrics` |
| Inspector ki jaanch, set-up sheet, "mat bhejo" list | `pytest`, Dockerfile, `.dockerignore` |
| Foreman ki conveyor, stations | Jenkins pipeline, stages |
| X-ray, supplier ka catalogue | Trivy, GHCR |
| Revision number se edition label | Image tag from the Git SHA |
| Key cabinet ki do entry | Jenkins credentials `ghcr`, `app-server-key` |
| Deploy ki slip, dastak, deploy logbook | `deploy.sh`, `curl /health` loop, deploy log |
| Test kitchen, "haan" ka gate | Staging and smoke test, `input` |
| Screens par lakeer, alarm | Deploy marker, error-rate alert |
| Slip ka swap, purana label, sudhaar entry | Script rollback, older tag, `git revert` |
| Bina naam ki review | Blameless post-incident review |
