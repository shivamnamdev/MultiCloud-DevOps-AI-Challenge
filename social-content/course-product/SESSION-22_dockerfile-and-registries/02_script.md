# ✍️ 02: SCRIPT — SESSION-22: Dockerfile and Registries
### *DevOps with AI: Build, Ship, Fix — Original Hinglish Script (Faceless Production Edition)*
*Rules: 3s visual hook + promise + course story (Atithi Hotels) + hands-on lab in every episode + binge bridge. Topic map: `SYLLABUS_BLUEPRINT.md` (original wording). Story words: `ANALOGY_STORY.md` (version 2). Story scenes use story words only; real names come in a separate "Ab asli naam" scene; teaching and lab scenes use real names only.*

## 🎯 Production Metadata
- **Script ID:** `DEVOPS-S22`
- **Story version:** v2 (2026-12-03). Docker and Kubernetes module roll-out.
- **Focus:** Dockerfile instructions, `CMD` vs `ENTRYPOINT`, exec form, binding to `0.0.0.0`, a production server instead of the Flask dev server, `HEALTHCHECK`, build context and `.dockerignore`, layer order and the cache, secrets that must not enter layers, multi-stage builds, non-root user, base image choices and pinning, CPU architecture (arm64 vs amd64), tags, digests and Git tags, registries (GHCR, ECR), pushing from CI, scanning, lifecycle of old images
- **Builds on:** Session 06 and 07 (scripts, Python), Session 09 (roles for ECR), Session 12 (lifecycle rules), Session 16B (tags as release stamps), Session 17 to 20 (pipeline, Actions, Trivy), Session 21 (images, layers, run, volumes)
- **Story position:** Zoom level 3, head office. Ab Atithi apni housekeeping stall ka design khud likhta hai: ek set-up sheet. Sheet par kadmon ka order hi design ki speed tay karta hai, sirf finished stall aage jaati hai, workshop ke aujaar peeche rehte hain, aur har design par edition label lagta hai.
- **Story words introduced:** stall ki set-up sheet (Dockerfile), base design (base image), stall desk ko bheja gaya kaagzon ka dher (build context), "mat bhejo" list (`.dockerignore`), ek kadam ke liye dikhayi gayi chaabi (BuildKit secret mount), stall desk ki dastak (`HEALTHCHECK`), trained counter crew (gunicorn), designer ka test counter (Flask dev server), workshop wala hissa aur stall wala hissa (multi-stage build), bina master key ka kaarigar (non-root user), workforce ki kism (CPU architecture), band fittings (read-only file system, dropped capabilities), parts list (SBOM), design par dastakhat (image signing). Stall, stall design, parten, edition label, content number, supplier ka catalogue, stall desk Session 21 se; release ki mohar, revision number, conveyor, X-ray, duty badge pichhle sessions se.
- **Lab project:** Atithi's `rooms-service` (Flask): a first image, a fast cached image, a small non-root multi-stage image, and the pipeline pushing it to a registry with a tag tied to the Git release tag.
- **Cost rule (AWS):** a private registry (ECR) charges for storage and data transfer, and CI runners have limits. Delete lab repositories and old images at the end. Do not leave images with secrets in any registry.
- **Episodes:**
  - Episode 1: Dockerfile: Pehli Image
  - Episode 2: Build ki Speed: Layer Order, Cache aur .dockerignore
  - Episode 3: Chhoti aur Surakshit Image: Multi-stage, Non-root
  - Episode 4: Tags, Registry aur CI se Push

---

# 📺 EPISODE 1: Dockerfile

### [00:00 – 01:50] Scene 1: Dusron ki Stall Nahi, Apni (sirf kahaani)
**[VISUAL: The housekeeping service on a desk, with a question: "ise har hall mein kaise lagayein?". A set-up sheet slides in: start from a base design, a work corner, copy in the goods, run the fitting steps, a note of which window number it serves on, which worker runs it, what to start when it opens. The stall serves from its window to the whole hall, not only inside its cordon. A designer's test counter carries a sign "sirf jaanch ke liye"; a trained counter crew takes its place for guests. Every thirty seconds the stall desk knocks: "sab theek?"; the stall answers from inside, without phoning the records office. A note: the knock comes from inside the stall, so it says nothing about the road outside.]**

**(Voiceover):**
Pichhle session mein humne dusron ke stall designs lagaye. Ab Atithi ki apni housekeeping service ko stall mein pack karna hai. Uske liye ek set-up sheet: kis base design se shuru karna hai, andar ka kaam ka kona kaun sa, kaun sa saamaan andar aayega, kaun se fitting ke kadam chalenge, stall kis window number par serve karegi, kaun sa kaarigar chalayega, aur stall khulte hi kya shuru hoga. Ye sheet bhi blueprint ka hissa hai: vault mein, review ke saath. Do galtiyan shuru mein hi dikhti hain. Ek, stall sirf apne cordon ke andar serve kare, to bahar wale guest tak kuch nahi pahunchta; use poore hall ki taraf window kholni hai. Do, designer ka test counter, jis par khud likha hai "sirf jaanch ke liye", guests ke saamne nahi lagta; wahan ek trained counter crew chahiye. Aur stall desk har tees second mein dastak deti hai: "sab theek?" Stall andar se jawab deti hai, records office ko phone kiye bina. Par yaad rakho, dastak andar se hai, wo bahar ki sadak ke baare mein kuch nahi batati. Ab asli naam.

### [01:50 – 02:15] Scene 2: Ab Asli Naam: Dockerfile, Instructions, Bind, Server, Health
**[VISUAL: A decoder card: the set-up sheet → a Dockerfile; base design → `FROM`; work corner → `WORKDIR`; copying goods in → `COPY`; fitting steps → `RUN` (build time); window number note → `EXPOSE` (documentation only); which worker → `USER`; what starts on opening → `CMD` / `ENTRYPOINT`; serving to the whole hall → binding to `0.0.0.0`, not `127.0.0.1`; designer's test counter → Flask's development server; trained counter crew → gunicorn; the stall desk's knock → `HEALTHCHECK` and the `(healthy)` status.]**

**(Voiceover):**
Set-up sheet hai Dockerfile, aur uske kadam hain instructions: `FROM`, `WORKDIR`, `COPY`, `RUN`, `EXPOSE`, `USER`, `CMD`. Poore hall ki taraf window kholna hai `0.0.0.0` par bind karna. Test counter hai Flask ka development server, aur trained crew hai gunicorn. Stall desk ki dastak hai `HEALTHCHECK`.

### [02:15 – 03:30] Scene 3: Zaroori Instructions
**[VISUAL: A Dockerfile with each instruction highlighted: FROM, WORKDIR, COPY, RUN, ENV, ARG, EXPOSE, USER, HEALTHCHECK, CMD, ENTRYPOINT. Side labels: "when building" for FROM, COPY, RUN, ARG; "when running" for CMD, ENTRYPOINT, ENV.]**

**(Voiceover):**
Dockerfile ek text file hai jisme likha hota hai ki image kaise banegi. `FROM` batata hai kis base image se shuru karna hai, jaise `python:3.12-slim`. `WORKDIR` andar ka kaam ka folder. `COPY` host ki files image mein. `RUN` build ke waqt command chalata hai, jaise `pip install`. `ENV` environment variable jo container mein bhi rehta hai, aur `ARG` sirf build ke waqt. `EXPOSE` sirf dastavez hai ki app kaun sa port sunti hai, wo port khud nahi kholta. `USER` batata hai kaun chalayega. `HEALTHCHECK` ek chhoti jaanch hai jo Docker baar baar chalata hai. `CMD` container chalu hote hi default command. `ENTRYPOINT` ek tay command, jisme CMD uske arguments ban sakte hain. Dono ko hamesha exec form mein likho, `["python","app.py"]`, taaki signal sahi pahunche.

### [03:30 – 04:25] Scene 4: Pehli Dockerfile
**[VISUAL: The Dockerfile on screen and a build log. `docker build -t rooms:1.0 .` then `docker run -d -p 5000:5000 rooms:1.0`. A highlighted line: `app.run(host="0.0.0.0")`.]**

**(Voiceover):**
Ek chhoti Flask service ki Dockerfile:
```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 5000
CMD ["python", "app.py"]
```
`docker build -t rooms:1.0 .` image banata hai, aur `docker run -d -p 5000:5000 rooms:1.0` container chalata hai. Ek dhyaan ki baat: app ko `host="0.0.0.0"` par sunna hoga. Agar wo `127.0.0.1` par sunegi, to sirf container ke andar se dikhegi, aur published port kaam nahi karega. Kaun sa process kis address par sunta hai, yahi tay karta hai ki usse kaun baat kar sakta hai.

### [04:25 – 05:20] Scene 5: CMD vs ENTRYPOINT aur Dev Server
**[VISUAL: Left: `CMD ["python","app.py"]` with the Flask development server warning. Right: `CMD ["gunicorn","-b","0.0.0.0:5000","-w","2","app:app"]`. A table: CMD is replaced by arguments to `docker run`; ENTRYPOINT stays and CMD becomes its arguments.]**

**(Voiceover):**
CMD aur ENTRYPOINT ka farq ek misaal se. `CMD ["python","app.py"]` default hai: `docker run rooms:1.0 sh` likhoge to ye replace ho jaayega. `ENTRYPOINT ["python"]` aur `CMD ["app.py"]` likhoge to `docker run rooms:1.0 other.py` sirf argument badlega. Ek aur zaroori sudhaar: `python app.py` Flask ka development server chalata hai, aur Flask khud likhta hai ki production ke liye nahi. Asli service ke liye gunicorn jaisa server: `CMD ["gunicorn","-b","0.0.0.0:5000","-w","2","app:app"]`, aur `requirements.txt` mein `gunicorn`. Wahi Session 5B ke Apache wali baat: production web server ek alag, taiyaar cheez hai, jo bheed sambhalta hai.

### [05:20 – 06:30] Scene 6: Health Check
**[VISUAL: A Dockerfile line `HEALTHCHECK --interval=30s --timeout=3s CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:5000/health')" || exit 1`. `docker ps` shows `(healthy)` and later `(unhealthy)`.]**

**(Voiceover):**
Container chal raha hai, par kya wo jawab de raha hai? Process zinda ho aur app atki ho, ye ho sakta hai. Isliye `HEALTHCHECK`: ek chhoti command jo Docker har kuch second par container ke andar chalata hai. App par ek `/health` route rakho jo sirf 200 de, aur Dockerfile mein `HEALTHCHECK --interval=30s --timeout=3s CMD python -c "..." || exit 1`. `docker ps` mein status healthy ya unhealthy dikhta hai. Session 11 ke load balancer ka health check bahar se aata hai; ye andar se. Yahi baat aage Kubernetes mein probes ban jaati hai. Dhyaan: health check halka ho, database tak na jaaye, nahi to database ki dikkat par saare containers unhealthy dikhenge.

### [06:30 – 10:15] Scene 7: Lab: Apni Service ki Image
**[VISUAL: `app.py` with `/` and `/health` routes. `requirements.txt` with `flask` and `gunicorn`. Build, run, `curl localhost:5000/health`. Then the same with `127.0.0.1` binding failing from outside.]**

**(Voiceover):**
Is session ka ticket, ATITHI-022. Mrs. Mehta kehti hain: "Naya feature jaldi aaye, par site tootay nahi." Done when: rooms service ek container image ban jaye jo `/health` par jawab de, non-root user se chale, chhota ho, aur version ke tag ke saath registry mein jaye. Lab. `app.py`:
```python
from flask import Flask
app = Flask(__name__)

@app.get("/")
def home():
    return "Atithi rooms-service"

@app.get("/health")
def health():
    return "ok"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
```
`requirements.txt` mein `flask` aur `gunicorn`. Dockerfile mein CMD gunicorn wala rakho, aur build karo. `docker run -d -p 5000:5000 --name rooms rooms:1.0`, phir `curl localhost:5000/health`. Mac par port 5000 aksar AirPlay ke paas hota hai, to `-p 5050:5000` aur `curl localhost:5050/health` chalao. Ab gunicorn ka bind `127.0.0.1:5000` kar do, dobara build karo, aur dekho ki bahar se jawab nahi aata. `docker ps` mein health status dekho: wo phir bhi healthy dikhega, kyunki jaanch container ke andar se hoti hai, bahar ke raaste ko nahi dekhti. Ye bahut aam galti hai, aur ise samajhna networking ka ek zaroori sabak hai.

### [10:15 – 10:35] Scene 8: Recap aur Bridge
**[VISUAL: A card: "FROM · WORKDIR · COPY · RUN · ENV/ARG · USER · HEALTHCHECK · CMD / ENTRYPOINT in exec form · bind 0.0.0.0 · gunicorn, not the dev server".]**

**(Voiceover):**
Recap: Dockerfile ke instructions, CMD aur ENTRYPOINT, aur production server. Ab ek sawaal: har baar build karne par itna samay kyun lagta hai? Kahaani mein agla kadam: sheet par kadmon ka order, aur "mat bhejo" list.

---

# 📺 EPISODE 2: Build ki Speed

### [00:00 – 01:45] Scene 1: Ek Line Badli, Poora Saamaan Dobara (sirf kahaani)
**[VISUAL: A designer changes one line of the housekeeping goods. The stall desk re-fits every supply from scratch for three minutes. Then the sheet is reordered: the rarely-changing supplies first, our own goods last; now only the last layer is redone. A pile of papers is carried to the stall desk with every build: old revision books, big boxes of test data, a sealed file of passwords. A "mat bhejo" list stops them at the door. One fitting step needs a private supplier's key: it is shown to that one step and taken back, never written on any layer. A wrong way: the key written on the sheet, and anyone who reads the design's layer history can see it.]**

**(Voiceover):**
Designer ne sirf ek line badli, aur stall desk ne saara saamaan shuru se phir fit kiya. Teen minute. Din mein bees baar. Ye sheet ke order ki galti hai. Har kadam ek parat banata hai, aur jo parat nahi badli, desk use pichhli baar se utha leti hai. Par ek parat badli, to uske baad ki saari parten dobara. Isliye jo saamaan kam badalta hai, wo sheet mein pehle, aur hamara roz badalne wala maal sabse aakhir mein. Phir, har build ke saath kaagzon ka ek dher stall desk tak jaata hai. Usme purani revision book, test data ke bade dabbe, aur passwords ki file bhi. Ek "mat bhejo" list unhe darwaze par hi rok deti hai. Aur kabhi ek fitting ke kadam ko kisi private supplier ki chaabi chahiye hoti hai. Wo chaabi sirf us ek kadam ko dikhayi jaati hai aur wapas le li jaati hai, kisi parat par likhi nahi jaati. Galat tareeka hai chaabi sheet par likh dena: design ki parton ka itihaas koi bhi padh sakta hai. Ab asli naam.

### [01:45 – 02:15] Scene 2: Ab Asli Naam: Build Cache, Context, .dockerignore, Secret Mount
**[VISUAL: A decoder card: reusing a layer from last time → the build cache (`CACHED`); one changed layer redoes the rest → cache invalidation; rarely-changing supplies first → `COPY requirements.txt` and `pip install` before `COPY . .`; the pile of papers → the build context (the `.` in `docker build .`); the "mat bhejo" list → `.dockerignore`; the key shown to one step → BuildKit `RUN --mount=type=secret`; the key written on the sheet → `ARG` or `ENV` secrets, visible in `docker history`.]**

**(Voiceover):**
Pichhli baar ki parat dobara use karna hai build cache. Kaagzon ka dher hai build context, aur "mat bhejo" list hai `.dockerignore`. Ek kadam ko dikhayi gayi chaabi hai BuildKit ka secret mount, aur sheet par likhi chaabi hai `ARG` ya `ENV` wala secret, jo `docker history` mein dikh jaata hai.

### [02:15 – 03:35] Scene 3: Cache ka Niyam
**[VISUAL: Two Dockerfiles. Bad: `COPY . .` then `RUN pip install`, every step re-run after a code change. Good: `COPY requirements.txt .`, `RUN pip install`, then `COPY . .`, with `CACHED` on the install step. An arrow: "once a layer changes, every layer after it rebuilds".]**

**(Voiceover):**
Ek line code badli aur Docker ne phir se saare packages install kar diye, teen minute, din mein bees baar, aur CI ke minutes bhi. Niyam: har instruction ek layer banata hai, aur agar instruction aur uski input files nahi badli, to Docker cache se uthata hai. Par ek layer badli to uske baad ki saari layers dobara banti hain. Isliye jo cheez kam badalti hai, jaise dependencies, use pehle rakho, aur jo roz badalti hai, jaise aapka code, baad mein. Pehle sirf `requirements.txt` copy karo aur `pip install`, aur phir `COPY . .`. Ab code badalne par install wali layer CACHED rahegi. Isi tarah `RUN apt-get update && apt-get install -y ...` ek hi `RUN` mein likho, aur baad mein `rm -rf /var/lib/apt/lists/*`, taaki purani package list cache mein na atke.

### [03:35 – 04:40] Scene 4: Build Context aur .dockerignore
**[VISUAL: A project folder with `.git`, `node_modules`, `.env`, `__pycache__`, `data/`. A `.dockerignore` listing them. A build log line: "transferring context: 1.2GB" shrinking to "12KB".]**

**(Voiceover):**
`docker build .` ka dot build context hai, yaani wo folder jo Docker daemon ko bheja jaata hai. Agar usme `.git`, bade datasets ya `node_modules` ho, to wo sab daemon ko jaata hai aur build dheema hota hai. `.dockerignore` mein inhe likho: `.git`, `__pycache__`, `.env`, `*.md`, `tests/` agar zaroorat nahi. Aur ek bahut zaroori baat: `.env` aur key ki files kabhi image mein na jaayein. Layer mein ek baar gaya hua secret baad mein delete karne par bhi image ki history mein reh sakta hai, aur registry se koi bhi pull karke padh sakta hai. Isliye `.dockerignore` mein `.env`, aur build ke time par secret chahiye to BuildKit ka `--mount=type=secret`.

### [04:40 – 05:45] Scene 5: Secret Build ke Time
**[VISUAL: A Dockerfile line `RUN --mount=type=secret,id=pipcred pip install ...` with `docker build --secret id=pipcred,src=pip.conf .`. Next to it, a red `ARG TOKEN` line with `docker history` revealing the value.]**

**(Voiceover):**
Kabhi build mein hi ek secret chahiye hota hai, jaise private package index ka token. `ARG TOKEN` ya `ENV TOKEN` kabhi nahi, kyunki wo `docker history` mein dikh jaata hai. Sahi tareeka BuildKit ka secret mount: Dockerfile mein `RUN --mount=type=secret,id=pipcred pip install -r requirements.txt`, aur build karte waqt `docker build --secret id=pipcred,src=pip.conf .`. Secret sirf us ek step ke liye ek file ki tarah dikhta hai, aur kisi layer mein nahi jaata. CI mein wahi secret Jenkins credentials ya Actions ke secrets se aata hai, Session 19 aur 20 ke niyamon ke saath. Aur final check: `docker history rooms:1.0` aur Trivy ke secret scan se dekho ki kuch leak to nahi.

### [05:45 – 09:05] Scene 6: Lab: Build Time Naapo
**[VISUAL: `time docker build -t rooms:cache .` cold, then a one-line change to `app.py` and a second build with CACHED lines, and then the reordered bad Dockerfile rebuilding the install. A `.dockerignore` and the context size before and after.]**

**(Voiceover):**
Lab. Sahi order wali Dockerfile ko `time docker build -t rooms:cache .` se build karo. Phir `app.py` mein ek line badlo aur dobara build karo: install step par CACHED likha aayega aur build second mein khatam. Ab Dockerfile mein `COPY . .` ko install se pehle rakh do, aur wahi karo: install dobara chalega. Dono ka samay note karo. Sirf flask aur gunicorn ke saath farq chhota hai, humne teen second aur aadha second naape. `numpy` aur `pandas` jod do, to barah second aur aadhe second se bhi kam. Phir `.dockerignore` banao, usme `.git`, `__pycache__` aur `.env` likho, aur build ke context size ka farq dekho. Aakhir mein `docker history rooms:cache` padho aur dekho ki koi secret ya password to nahi dikh raha. Agle episode mein hum image ka size ghataenge.

### [09:05 – 09:25] Scene 7: Recap aur Bridge
**[VISUAL: A card: "deps first, code last · one RUN for apt · .dockerignore · no secrets in layers · BuildKit secret mount · docker history is public".]**

**(Voiceover):**
Recap: cache, ignore aur secrets ka dhyaan. Ab image ko chhota aur surakshit banate hain. Kahaani mein agla kadam: workshop ke aujaar peeche, sirf stall aage, aur bina master key ka kaarigar.

---

# 📺 EPISODE 3: Chhoti aur Surakshit Image

### [00:00 – 01:40] Scene 1: Hello World, 1.6 GB (sirf kahaani)
**[VISUAL: A stall design that weighs as much as a lorry because the whole workshop was packed in with it: lathes, compilers, spare tools. Next to it, a design split in two parts: a workshop part where the goods are made, then a stall part that takes only the finished goods; the workshop part stays behind. The X-ray of the light stall shows far fewer weak spots. The stall's worker has no master key. A stall built for one kind of workforce is sent to a hall whose workforce is of another kind, and nobody there can run it: "yeh kaam hamare kaarigar nahi samajhte". A fix: build for both kinds. Last, inside the stall most fittings are locked, only a scratch corner on the work desk is open for writing, special permissions are taken away, and the stall cannot grab more workers than allowed.]**

**(Voiceover):**
Ek chhoti si service ki stall, aur wazan 1.6 GB? Kyunki saath mein poora workshop pack ho gaya: aujaar, compilers, faltu parts. Bhaari design dheema aata hai, jagah khata hai, aur har extra cheez ek aur jagah hai jahan se kamzori aa sakti hai; X-ray utni hi zyada kamiyan dikhata hai. Isliye design do hisson mein: pehla workshop wala hissa, jahan maal banta hai, aur doosra stall wala hissa, jo sirf taiyaar maal leta hai. Workshop peeche reh jaata hai. Stall ka kaarigar master key nahi rakhta, taaki koi ghus bhi aaye to nuksaan kam ho. Ek aur jaal: design ek kism ki workforce ke liye bana, aur aisi hall mein bhej diya jahan ki workforce doosri kism ki hai. Wahan koi use chala hi nahi sakta. Hal: dono kism ke liye banao. Aur chalte waqt stall ki fittings band: sirf work desk ka ek kona likhne ke liye khula, khaas ijaazatein waapas, aur stall tay ginti se zyada kaarigar nahi le sakti. Ab asli naam.

### [01:40 – 02:10] Scene 2: Ab Asli Naam: Multi-stage, Non-root, Architecture, Hardening
**[VISUAL: A decoder card: the workshop part and the stall part → a multi-stage build (`FROM ... AS build`, `COPY --from=build`); the worker without a master key → a non-root `USER`; the kind of workforce → the CPU architecture (amd64, arm64); "nobody can run it" → `exec format error`; build for both kinds → `docker buildx build --platform linux/amd64,linux/arm64`; locked fittings → `--read-only`; the scratch corner of the work desk → `--tmpfs /tmp`; special permissions taken away → `--cap-drop ALL`, `no-new-privileges`; a cap on workers → `--pids-limit`.]**

**(Voiceover):**
Workshop aur stall ke do hisse hain multi-stage build. Bina master key ka kaarigar hai non-root user. Workforce ki kism hai CPU architecture, aur "koi chala nahi sakta" hai `exec format error`. Band fittings hain `--read-only`, work desk ka kona `--tmpfs`, aur khaas ijaazatein hatana `--cap-drop ALL`.

### [02:10 – 03:05] Scene 3: Size kyun Maayne Rakhta Hai
**[VISUAL: A bar chart of image sizes: `python:3.12` about 1.6 GB, `slim` about 200 MB, a Python service with the compiler left behind a little smaller or the same, and a Go or Java binary-only image under 100 MB. Next to it, a count of high and critical findings shrinking from about five hundred to about fifty.]**

**(Voiceover):**
Humne `python:3.12` ki poori image naapi to lagbhag 1.6 GB nikli, jabki `slim` sirf lagbhag 200 MB ki thi. Badi image ka matlab dheema download, zyada disk, aur zyada packages, yaani hamle ke zyada raaste. Har extra package ek aur jagah hai jahan se koi kamzori aa sakti hai, aur Session 20 ka Trivy utni hi zyada findings dikhata hai. Chhoti image tez, sasti aur surakshit hoti hai. Teen tareeke: chhota base, multi-stage build, aur non-root user. Aur ek chauthi cheez: image mein sirf wahi jaaye jo app chalane ke liye chahiye, build tools nahi.

### [03:05 – 04:45] Scene 4: Multi-stage Build
**[VISUAL: A Dockerfile with two stages. Stage 1 "build": compilers and build tools build wheels or a binary. Stage 2 "runtime": a slim base, `COPY --from=build`. A size bar: with a compiler needed, large before and smaller after; for pure Python, nearly unchanged. The build stage is discarded.]**

**(Voiceover):**
Multi-stage build mein pehla stage build ka hai: saare build tools, compilers aur dependencies. Doosre stage mein sirf runtime: wo cheezein jo chalane ke liye chahiye. `COPY --from=build` se sirf built files, jaise Python wheels ya ek compiled binary, saath aati hain. Compiler aur tools final image mein jaate hi nahi. Isse image chhoti aur attack surface kam. Ek sachchai: agar aapki Python service ko compiler ki zaroorat nahi, jaise sirf Flask aur gunicorn, to `slim` base par multi-stage se size lagbhag wahi rehta hai, humne naapa to dono images 227 aur 228 MB ki thi. Multi-stage ka asli fayda tab dikhta hai jab build ko gcc ya headers chahiye, ya Java aur Go mein, jahan akeli binary ya jar aati hai. Java ke liye bhi wahi: pehle stage mein Maven aur JDK, doosre mein sirf JRE aur `.jar`, jo Session 17 ke artifact ko seedha image mein daalta hai. Go jaisi languages mein ek akeli binary se aur bhi chhoti image milti hai.

### [04:45 – 05:50] Scene 5: Non-root aur Base ka Chunav
**[VISUAL: `RUN useradd -m -u 10001 app` and `USER app`. A comparison table of bases: full, slim, alpine, distroless. Notes: "alpine uses musl, some Python wheels fail", "distroless has no shell, debugging is harder", "pin the version or digest".]**

**(Voiceover):**
Container ko by default root se chalana khatarnak hai. `RUN useradd -m -u 10001 app` aur `USER app` se non-root par chalao, taaki agar service hack ho, to nuksaan kam ho. Session 4 ke service user ka wahi sabak: ek kaam, kam ijaazat. Base ka chunav: slim aksar sahi balance hai. Alpine bahut chhota hai, par musl ki wajah se kabhi kabhi Python packages mein dikkat. Distroless mein shell tak nahi, jo security ke liye achha par debugging ke liye mushkil. Base ko ek tay version par pin karo, jaise `python:3.12.7-slim`, ya digest se, aur use niyam se update karo, Dependabot ya Renovate se, taaki naye security patches milte rahein.

### [05:50 – 07:15] Scene 6: Mac par Banao, Server par Chalao: Architecture
**[VISUAL: A laptop with an M-series chip building `rooms:1.0` and a cloud server running Intel or AMD. A message on the server: "exec format error". A fix: `docker build --platform linux/amd64 .` and `docker buildx build --platform linux/amd64,linux/arm64 ...`.]**

**(Voiceover):**
Ek jaal jo Mac ya ARM laptop wale ko zaroor milta hai. Image usi CPU architecture ke liye banti hai jis par build hua. M-series Mac par build kiya to arm64 image. Use Intel ya AMD wale EC2 instance par chalao, to "exec format error". Hal: `--platform linux/amd64` ke saath build karo, par Mac par ye Docker Desktop ke emulation par tika hai. Humare lab mein wo band tha aur build khud "exec format error" par gira, to emulation chalu karo ya amd64 runner par build karo. Ya `docker buildx build --platform linux/amd64,linux/arm64`, jo ek hi naam mein dono architectures ki image rakhta hai. Isse Session 10 ke `t4g` jaise Graviton, yaani ARM, instances par bhi wahi image chal sakti hai, jo aksar saste hote hain. Aur CI mein jo runner hai, wahi architecture banata hai, to wahan ke build par bharosa zyada hota hai.

### [07:15 – 09:00] Scene 7: Container ko Aur Kasna: Read-only aur Kam Ijaazat
**[VISUAL: A command `docker run -d --read-only --tmpfs /tmp --cap-drop ALL --security-opt no-new-privileges --memory 256m --pids-limit 100 rooms:slim`. A list of what each flag blocks.]**

**(Voiceover):**
Image ko non-root banane ke baad ek aur parat chalte waqt lagti hai. `--read-only` container ki file system ko read-only kar deta hai, aur jahan likhna zaroori ho, jaise `/tmp`, wahan `--tmpfs /tmp`. Isse koi hamlavar andar aakar kuch likh nahi paata. `--cap-drop ALL` Linux ki khaas ijaazatein, yaani capabilities, saari hata deta hai, aur jo chahiye wahi `--cap-add` se wapas. `--security-opt no-new-privileges` ye rokta hai ki koi process aur zyada ijaazat le le. `--memory` aur `--pids-limit` se ek bigda container poore host ko nahi kha sakta. Ek jaal: naye gunicorn mein aisa bhi hota hai ki read-only file system par wo apne home folder mein ek control file likhne ki koshish karta hai, aur log mein `Read-only file system` ka error dikhta hai, jabki service chalti rehti hai. Isko ya to is feature ko band karke, ya ek aur `--tmpfs` lagakar sambhalte hain, aur apne gunicorn version ke docs dekh lo. Ye Session 4 ke least privilege ka container wala roop hai, aur Kubernetes mein wahi baatein security context ban jaati hain.

### [09:00 – 12:20] Scene 8: Lab: Multi-stage aur Non-root
**[VISUAL: The multi-stage Dockerfile on screen. `docker images` showing two sizes. `docker run --rm rooms:slim id` printing `uid=10001(app)`. `trivy image rooms:slim` count compared with the single-stage image.]**

**(Voiceover):**
Lab:
```dockerfile
FROM python:3.12-slim AS build
WORKDIR /w
COPY requirements.txt .
RUN pip wheel --no-cache-dir -w /wheels -r requirements.txt

FROM python:3.12-slim
RUN useradd -m -u 10001 app
WORKDIR /app
COPY --from=build /wheels /wheels
RUN pip install --no-cache-dir --no-index --find-links=/wheels /wheels/* && rm -rf /wheels
COPY --chown=app:app . .
USER app
EXPOSE 5000
CMD ["gunicorn", "-b", "0.0.0.0:5000", "-w", "2", "app:app"]
```
Build karo, `docker images` mein size dekho, aur `docker run --rm rooms:slim id` se check karo ki user root nahi hai. Agar Trivy install hai, to `trivy image rooms:slim` chalao aur pehle wali image se findings ki ginti milao. Ek aur test: container ke andar `touch /etc/x` karo aur dekho ki permission denied aata hai. Aur ek baat: `rm -rf /wheels` se size nahi ghatta, kyunki wheels `COPY` ki layer mein pehle hi ja chuki hain.

### [12:20 – 12:40] Scene 9: Recap aur Bridge
**[VISUAL: A card: "multi-stage: build tools stay behind · non-root user · slim base, pinned · arm64 and amd64 need the right platform · scan with Trivy".]**

**(Voiceover):**
Recap: multi-stage, non-root, base ka chunav aur architecture ka jaal. Ab image par tag lagana aur registry mein rakhna. Kahaani mein agla kadam: edition label, supplier ka catalogue, aur conveyor se seedha catalogue tak.

---

# 📺 EPISODE 4: Tags, Registry aur CI se Push

### [00:00 – 01:35] Scene 1: Halls mein Kaun Sa Edition? (sirf kahaani)
**[VISUAL: Every hall runs a stall marked only "latest". A fault appears and nobody knows which revision it came from, or which design to go back to. Next frame: each design carries three marks: an edition label "1.4.2" for people, the revision number of the blueprint it came from, and the content number that can never move. When the owner stamps a release on the master page, the conveyor puts the same edition label on the design. The supplier's catalogue asks for a pass; a duty badge works, a plain password is not taken. In the catalogue, four hundred old editions pile up; a rule keeps the last twenty labelled ones and throws away unlabelled ones after a week, but never the edition running in the halls. Three papers travel with a design: the X-ray report, a parts list of everything inside, and the conveyor's signature, which a hall checks before it sets up the stall.]**

**(Voiceover):**
Har hall mein stall par sirf "latest" likha hai. Ek kharabi aayi, aur kisi ko nahi pata ki ye kis revision se aayi, ya wapas kis design par jaana hai. Isliye har design par teen nishaan. Edition label, jaise 1.4.2, logon ke liye. Blueprint ka revision number, jo seedha code tak le jaaye. Aur content number, jo kabhi nahi hilta. Jab owner master ke panne par release ki mohar lagata hai, conveyor design par wahi edition label lagati hai. Supplier ka catalogue pass maangta hai: duty badge chalega, saada password nahi. Catalogue mein chaar sau purane editions ka dher lag jaata hai, to ek niyam: pichhle bees labelled editions rakho, bina label wale ek hafte mein hatao, par jo edition halls mein chal raha hai, wo kabhi nahi. Aur har design ke saath teen kaagaz: X-ray ki report, andar ki har cheez ki parts list, aur conveyor ke dastakhat, jo hall stall lagane se pehle jaanchta hai. Ab asli naam.

### [01:35 – 02:05] Scene 2: Ab Asli Naam: Tags, Registry Login, Lifecycle, SBOM, Signing
**[VISUAL: A decoder card: the edition label → a version tag (`1.4.2`); the blueprint's revision number → a Git SHA tag (`sha-a1b2c3d`); the content number → the digest; the release stamp → a Git tag `v1.4.2`; the catalogue's pass → `docker login` with a token or a cloud role (ECR via `aws ecr get-login-password`); the rule for old editions → a registry lifecycle policy; the X-ray report → a Trivy scan; the parts list → an SBOM; the conveyor's signature → image signing (cosign), checked before deploy.]**

**(Voiceover):**
Edition label hai version tag, revision number hai Git SHA tag, aur content number hai digest. Release ki mohar hai Git tag. Catalogue ka pass hai `docker login`, token ya cloud role ke saath. Purane editions ka niyam hai registry lifecycle policy. Parts list hai SBOM, aur conveyor ke dastakhat hain image signing.

### [02:05 – 02:50] Scene 3: Production Mein Kaun Sa Version?
**[VISUAL: A production server runs `rooms:latest`. A bug appears and nobody knows which commit it came from. Next frame: `rooms:1.4.2-a1b2c3d`, traceable to a commit and a Git tag.]**

**(Voiceover):**
Production mein `rooms:latest` chal raha hai, aur ek bug aaya. Ab kaun sa code chal raha hai? Koi nahi jaanta, kyunki `latest` badalta rehta hai. Rollback bhi mushkil: pichhla version kaun sa tha? Achhi tagging se aap kisi bhi container ko ek commit tak wapas jod sakte ho, aur rollback ek command ka kaam ban jaata hai. Ye wahi Session 16B ke Git tag ki kahani hai, bas ab usse image ka tag banana hai.

### [02:50 – 03:40] Scene 4: Tagging ki Strategy
**[VISUAL: Tag examples on one image: `1.4.2` (semantic version), `sha-a1b2c3d` (commit SHA), `main` (branch), and an immutable digest `sha256:...`. A flow: Git tag `v1.4.2` on GitHub → pipeline → image tags `1.4.2` and `sha-a1b2c3d`.]**

**(Voiceover):**
Teen pehchaan saath chalti hain. Semantic version, jaise `1.4.2`, jo logon ke liye. Git commit ka SHA, jaise `sha-a1b2c3d`, jo exact code se jodta hai. Aur digest, `sha256:...`, jo content ki asli pehchaan hai. Rule: Git tag `v1.4.2` lagate hi pipeline wahi image `1.4.2` aur `sha-a1b2c3d` ke naam se registry mein rakhe. Isse Git ka release aur registry ka tag ek hi kahani kehte hain. Deploy hamesha version, SHA ya digest se, `latest` se kabhi nahi. Naam ka format hai `registry/namespace/name:tag`, jaise `ghcr.io/atithi/rooms-service:1.4.2`.

### [03:40 – 04:40] Scene 5: Registry aur Login
**[VISUAL: Registries: Docker Hub, GHCR, AWS ECR, Google Artifact Registry, Azure ACR. A flow: `docker login`, `docker tag rooms:1.0 REGISTRY/rooms:1.0`, `docker push`, `docker pull`. For ECR: `aws ecr get-login-password | docker login --username AWS --password-stdin ACCOUNT.dkr.ecr.REGION.amazonaws.com`.]**

**(Voiceover):**
Registry images ka ghar hai. Docker Hub public aur private dono, GHCR GitHub ke saath, ECR AWS ke liye, Artifact Registry GCP ke liye, ACR Azure ke liye. Flow: `docker login`, `docker tag rooms:1.0 REGISTRY/rooms:1.0`, `docker push REGISTRY/rooms:1.0`. Login ke liye password nahi, token ya cloud ka role. ECR mein: `aws ecr get-login-password | docker login --username AWS --password-stdin ACCOUNT.dkr.ecr.REGION.amazonaws.com`, aur wo token instance ke IAM role se aata hai, jaise Session 9 mein. Private registry mein extras bhi hote hain: push par scan, tags ko immutable banana, aur purani images ke liye lifecycle rule, jaise Session 12 ke S3 mein.

### [04:40 – 05:40] Scene 6: Purani Images ka Kachra
**[VISUAL: A registry with 400 old versions, each 60 MB, and a storage bill. A lifecycle rule: "keep the last 20 tagged images, delete untagged after 7 days". An "untagged" list of orphaned layers.]**

**(Voiceover):**
Har push ek naya version rakhta hai, aur registry mein purani images ka dher lag jaata hai. Chaar sau versions, har ek saath MB ka, aur har mahine storage ka bill. ECR mein lifecycle policy likho: "pichhli bees tagged images rakho, aur untagged ko saat din baad hatao." Dhyaan: jo version production mein chal raha hai, ya jis par rollback ho sakta hai, wo kabhi na hate. Isliye release tags, jaise `1.4.2`, ko alag niyam do. Aur registry mein scanning on rakho, taaki purani image bhi tab pakdi jaaye jab uski nayi kamzori mile, Session 20 ke raat wale scan ki tarah.

### [05:40 – 06:55] Scene 7: Scan, SBOM aur Signature
**[VISUAL: A built image with three attachments: a Trivy report, an SBOM listing every package inside, and a signature from a signing tool. A deploy gate that checks the signature before running.]**

**(Voiceover):**
Registry mein image jaane se pehle teen cheezein sochne ki hain. Ek, scan: Trivy ki report, aur gate ki wahi niyam jo Session 20 mein tay hue, yaani fixable HIGH aur CRITICAL par fail. Do, SBOM: image ke andar ke har package ki ek soochi. Kal koi nayi kamzori aaye, to aap seedhe dekh sakte ho ki kaun si images mein wo package hai. Teen, signature: cosign jaise signing tool se image par ek digital hastakshar, taaki deploy karne wala check kar sake ki ye image sach mein hamari pipeline se aayi hai, kisi aur ne registry mein chupke se badli nahi. Ye teeno aaj ek lab nahi, par ek achhi aadat ki disha hain, aur bade teams mein ye zaroori hote hain.

### [06:55 – 10:55] Scene 8: Lab: Actions se Build aur Push
**[VISUAL: A workflow using `docker/login-action`, `docker/metadata-action`, `docker/build-push-action` that pushes to GHCR on a Git tag `v*` and on `main`. The repository's Packages tab shows the image with its tags. A Trivy step runs before push.]**

**(Voiceover):**
Lab. GitHub repo mein Actions ka ek workflow:
```yaml
name: image
on:
  push:
    branches: [main]
    tags: ['v*']
permissions: { contents: read, packages: write }
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: docker/metadata-action@v6
        id: meta
        with:
          images: "ghcr.io/${{ github.repository }}"
          tags: |
            type=semver,pattern={{version}}
            type=sha
            type=ref,event=branch
          flavor: latest=false
      - uses: docker/login-action@v4
        with: { registry: ghcr.io, username: "${{ github.actor }}", password: "${{ secrets.GITHUB_TOKEN }}" }
      - uses: docker/build-push-action@v7
        with: { push: true, tags: "${{ steps.meta.outputs.tags }}", labels: "${{ steps.meta.outputs.labels }}" }
```
Push karo, aur Packages mein image dikhegi. Ek Git tag `v1.0.0` lagao aur dekho ki wahi image `1.0.0` aur `sha-` wale tag ke saath aati hai. Dhyaan: bina `tags` ke metadata action `v1.0.0` aur `latest` deta hai, isliye humne tags aur flavor khud likhe. Action versions ke liye docs dekh lena, aur Session 20 ki tarah unhe pin karo. Aakhir mein koi bhi doosra server `docker pull` karke wahi container chala sakta hai. Ab handover note likho: kaunsi image aur kaunsa tag, kahan se pull hogi, size kitna hai aur kaunsa user chalata hai, undo kaise karte hain, aur known gaps. Yahan gaps ye hain: image signed nahi hai, aur koi gate nahi jo bina scan ke release ko roke.

### [10:55 – 11:35] Scene 9: Recap aur Bridge
**[VISUAL: A card: "version + SHA tags · Git tag → image tag · digest · registry with scan + lifecycle · push from CI with a role or token · never deploy latest".]**

**(Voiceover):**
Recap: Docker ka poora safar: Dockerfile likhna, image chhoti aur surakshit banana, tag lagana aur registry mein bhejna. Aur ek sawaal jo ab bada ho gaya hai: sau containers, das servers. Koi gir jaaye to kaun use dobara chalayega? Naya version kaun ek ek karke badlega, bina guests ko roke? Isi kaam ke liye Kubernetes. Agle session se. Kahaani mein agla kadam: expo coordinator.

---

# 📎 Student handout: Session 22 cheat sheet
*Not spoken. Shown on screen at the end, or given as a download.*

| Cheez | Yaad rakho |
|---|---|
| Dockerfile | `FROM`, `WORKDIR`, `COPY`, `RUN`, `ENV` / `ARG`, `USER`, `HEALTHCHECK`, `CMD` / `ENTRYPOINT` |
| Exec form | `["python","app.py"]`; signal sahi pahunche |
| Bind | `0.0.0.0`, `127.0.0.1` nahi |
| Server | Flask dev server nahi; gunicorn jaisa asli server |
| Health check | Halka, `/health`; database tak nahi |
| Cache | Dependencies pehle, code baad mein; ek `RUN` mein apt |
| `.dockerignore` | `.git`, `.env`, `__pycache__`, bade folders |
| Secrets | Image mein nahi; `ARG` / `ENV` nahi; `--mount=type=secret`; `docker history` dekho |
| Multi-stage | Build tools peeche, sirf runtime aage; `COPY --from=build` |
| Non-root | `USER app`; base pin karo; update niyam se |
| Architecture | Mac par amd64 ke liye `--platform linux/amd64` ya buildx |
| Tags | Version + SHA + digest; `latest` par deploy nahi |
| Git tag → image tag | `v1.4.2` tag se `1.4.2` aur `sha-` aur 7 akshar |
| Registry | GHCR, ECR, Artifact Registry, ACR; role ya token, password nahi |
| Registry ki safai | Lifecycle rule, scan on push; chalte version ko mat hatao |
| CI push | login, metadata, build-push; Trivy pehle; actions pin |

**Kahaani se asli naam (notebook ke liye):**

| Kahaani | Asli naam |
|---|---|
| Set-up sheet, base design | Dockerfile, base image (`FROM`) |
| Poore hall ki taraf window | Bind to `0.0.0.0` |
| Test counter, trained counter crew | Flask dev server, gunicorn |
| Stall desk ki dastak | `HEALTHCHECK` |
| Pichhli parat dobara use karna | Build cache |
| Kaagzon ka dher, "mat bhejo" list | Build context, `.dockerignore` |
| Ek kadam ko dikhayi chaabi | BuildKit secret mount |
| Workshop wala hissa, stall wala hissa | Multi-stage build (build stage, runtime stage) |
| Bina master key ka kaarigar | Non-root `USER` |
| Workforce ki kism | CPU architecture (amd64, arm64) |
| Band fittings, desk ka kona, ijaazatein waapas | `--read-only`, `--tmpfs`, `--cap-drop ALL` |
| Edition label, revision number, content number | Version tag, Git SHA tag, digest |
| Catalogue ka pass | `docker login` with a token or role |
| Purane editions ka niyam | Registry lifecycle policy |
| Parts list, conveyor ke dastakhat | SBOM, image signing |
