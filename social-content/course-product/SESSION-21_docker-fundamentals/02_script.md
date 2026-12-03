# ✍️ 02: SCRIPT — SESSION-21: Docker Fundamentals
### *DevOps with AI: Build, Ship, Fix — Original Hinglish Script (Faceless Production Edition)*
*Rules: 3s visual hook + promise + course story (Atithi Hotels) + hands-on lab in every episode + binge bridge. Topic map: `SYLLABUS_BLUEPRINT.md` (original wording). Story words: `ANALOGY_STORY.md` (version 2). Story scenes use story words only; real names come in a separate "Ab asli naam" scene; teaching and lab scenes use real names only.*

## 🎯 Production Metadata
- **Script ID:** `DEVOPS-S21`
- **Story version:** v2 (2026-12-03). Docker and Kubernetes module roll-out.
- **Focus:** Why containers, container vs VM, what a container really is (process, namespaces, cgroups), Docker client, daemon and registry, images, layers, tags and digests, `docker run` flags, lifecycle and debugging commands, exit codes, Docker's AI assistant Gordon, logs and their disk cost, published ports and the firewall, volumes and bind mounts, user-defined networks, a first look at Compose
- **Builds on:** Session 03 and 05 (processes, signals, `ufw`, disk), Session 04 (groups), Session 10 (EBS, snapshot), Session 13 (why production databases go to RDS), Session 14 (private subnets, security groups), Session 17 to 20 (the pipeline that delivers an artifact)
- **Story position:** Zoom level 3, head office and the expo. Finished unit ab ek **stall** mein pack hoti hai: apna saamaan aur stock saath, hall ki bijli se judi, event team ke niyam maanti hui. Har hotel service, reservations, housekeeping, restaurant, billing, apni stall mein.
- **Story words introduced:** stall (container), stall design (image), design ki parten (layers), stall ka cordon (namespaces), bijli aur jagah ka tay hissa (cgroups), stall desk (Docker daemon), supplier ka catalogue (registry), edition label (tag), content number (digest), serving window ko hall ke darwaze se jodna (port mapping), kholte waqt di gayi settings ki list (environment variables), almari mein stall ka stock-folder (volume), almari ka maujooda folder stall mein kholna (bind mount), work desk ka kona (tmpfs), stalls ka intercom (Docker network), ek hall ka stall layout chart (Compose). Hall, event team, control office, master almari, work order aur token, kandhe par haath (SIGTERM), workforce aur work desks, assistant pichhle sessions se.
- **Lab project:** Atithi's `rooms-service` (housekeeping and room status): an `nginx` page first, then a database container with a volume, run, inspected, broken and repaired.
- **Cost rule:** Docker Engine is free; the lab EC2 instance is billed while it runs. Stop it after the lab. Remove lab containers, volumes and images at the end so the disk does not fill.
- **Episodes:**
  - Episode 1: "Mere Laptop Par Chalta Tha": Container kyun
  - Episode 2: Image, Layers aur Registry
  - Episode 3: Container Chalana: run, Ports, Logs aur Debugging
  - Episode 4: Volumes, Networks aur Compose

---

# 📺 EPISODE 1: Container kyun

### [00:00 – 02:00] Scene 1: Wahi Code, Alag Naseeb (sirf kahaani)
**[VISUAL: The housekeeping service works perfectly in a designer's laptop with tools of version 3.12. In the staging hall the event team has tools of version 3.8, and the same thing fails. Then a stall is set up inside the hall: its own equipment and stock, plugged into the hall's power, following the event team's rules. A cordon around it: the stall sees only its own stock and its own workers. A meter on it: a fixed share of the hall's power and desk space. Side by side: a whole hall with its own event team (heavy, minutes to open) and three stalls inside one hall sharing the one control office (light, seconds to open). A note: the stall's cordon is thinner than a hall's walls. Under the cordon, the stall is really one work order of the event team, with token number one; when that work order ends, the stall closes.]**

**(Voiceover):**
Atithi ki housekeeping service ek designer ke laptop par badiya chalti hai, jahan tools ka version 3.12 hai. Staging hall ki event team ke paas version 3.8 hai, aur wahi cheez wahan fail. Code wahi, hall alag. Workshop ne finished unit to bana di, par wo maan kar chalti hai ki hall mein sahi tools pehle se rakhe hain. Hal: finished unit ke saath uska poora saamaan bhi pack karo, ek **stall** mein. Stall event ke andar lagti hai: apna saamaan, apna stock, hall ki bijli se judi, aur event team ke niyam maanti hui. Har stall ke chaaron taraf ek cordon hai: wo sirf apna stock aur apne log dekhti hai, doosri stall ka nahi. Aur har stall ko hall ki bijli aur jagah ka ek tay hissa milta hai. Poora alag hall lena bhaari hai: apni event team, minuton mein khulta hai. Stall ek hi control office share karti hai, isliye halki hai aur second mein khulti hai. Bas yaad rakho, cordon hall ki deewar jitna mazboot nahi. Aur ek raaz: cordon ke andar stall asal mein event team ka ek work order hi hai, token number ek ke saath. Wo work order khatam, to stall band. Ab asli naam.

### [02:00 – 02:30] Scene 2: Ab Asli Naam: Container, VM, Namespaces, cgroups
**[VISUAL: A decoder card: the stall → a container; a whole separate hall → a VM; the one shared control office → the host's Linux kernel; the cordon → namespaces (what the process can see: processes, network, file system); the fixed share of power and space → cgroups (CPU and memory limits); the work order with token number one → the container's main process, PID 1 inside it; heavy vs light → GB and minutes vs MB and seconds.]**

**(Voiceover):**
Stall hai container, aur poora alag hall hai VM. Shared control office hai host ka Linux kernel. Cordon hai namespaces, aur bijli aur jagah ka tay hissa hai cgroups. Aur token number ek wala work order hai container ka main process, jo andar PID 1 hota hai.

### [02:30 – 03:50] Scene 3: Container vs VM
**[VISUAL: Left: a VM stack. Hardware → hypervisor → three VMs, each with its own OS and kernel → apps. Right: a container stack. Hardware → one host OS and kernel → three containers sharing it. Labels: "GB, minutes" and "MB, seconds".]**

**(Voiceover):**
Atithi ki rooms-service laptop par Python 3.12 ke saath chalti hai, staging server par Python 3.8 hai, aur wahi code error deta hai. Isko "mere laptop par to chal raha tha" kehte hain. Container app ke saath uski saari dependencies pack karta hai. VM aur container ka farq: VM mein poora alag operating system aur apna kernel hota hai, jaise Session 1 mein hypervisor ne ek physical server ko kai VMs mein baanta tha. Container host ka kernel share karta hai, par uski apni file system, apne packages aur apna process view hota hai. Isliye container MB mein hota hai aur seconds mein chalu, VM GB mein aur minutes mein. Ek dhyaan: container ka isolation VM jitna gehra nahi, kyunki kernel shared hai. Security ke liye ek aur soch chahiye, jo hum aage dekhenge.

### [03:50 – 04:55] Scene 4: Container Asli Mein Ek Process Hai
**[VISUAL: A host's `ps aux` output with a `python app.py` process, highlighted. A box drawn around it with two labels: "namespaces: what it can see (processes, network, file system)" and "cgroups: how much it can use (CPU, memory)". A caption: "container ends when its main process ends".]**

**(Voiceover):**
Container mein koi jaadu nahi. Ye Linux ke do features ka khel hai. Namespaces tay karte hain ki process kya dekh sakta hai: sirf apne process, apna network, apni file system. Cgroups tay karte hain ki wo kitna use kar sakta hai: kitna CPU aur memory. Docker bas inhe ek aasan interface mein baandh deta hai. Isliye container sach mein ek process hai, jo host ke `ps aux` mein bhi dikhta hai. Aur jis din container ka main process khatam hota hai, container khatam hota hai. Container ke andar ka pehla process, PID 1, aur Session 5 ke signals yahan bahut kaam aate hain, jo hum Episode 3 mein dekhenge.

### [04:55 – 05:55] Scene 5: Kab Container, Kab VM
**[VISUAL: A decision card. "Container: one app, quick start, same everywhere, scale by copies, short life". "VM: different operating system or kernel, strong isolation, long-lived, many services together". A third row: "Often both: containers inside VMs".]**

**(Voiceover):**
Hamesha container nahi, hamesha VM nahi. Container tab, jab ek app ko apni dependencies ke saath tez chalana ho, kai copies mein, aur jo kabhi bhi gir kar dobara ban sake. VM tab, jab alag operating system ya alag kernel chahiye, bahut gehra isolation chahiye, ya ek lambi zindagi wali machine jisme kai cheezein saath chalti hain. Aksar dono saath hote hain: containers, VM ke andar. Atithi ke EC2 instances Session 8 se chal rahe hain, aur unke andar ab containers chalenge. Aur ek baat jo Kubernetes tak jaati hai: container ko aisi cheez maano jo kabhi bhi hat kar dobara ban sakti hai.

### [05:55 – 09:50] Scene 6: Lab: Docker Install aur Pehla Container
**[VISUAL: Terminal on an Ubuntu instance. Install Docker Engine from the official docs. `sudo usermod -aG docker $USER`, log out and in, `docker version` showing Client and Server, `docker run hello-world`, then `docker info | head`.]**

**(Voiceover):**
Lab. Ubuntu instance par Docker Engine ko official documentation ke steps se install karo, kyunki repository ke details badalte rehte hain. Phir `sudo usermod -aG docker $USER`, logout aur login, taaki har command par sudo na lage. Session 4 aur 18 ka sabak yaad rakho: `docker` group mein hona us machine par root jaisa hai. `docker version` mein Client aur Server dono dikhne chahiye, aur `docker info` mein storage driver aur containers ki ginti. Phir `docker run hello-world`. Output dhyaan se padho: Docker ne image dhoondhi, download ki, container chalaya aur message print kiya. Mac par Docker Desktop ek chhoti Linux VM ke andar yahi karta hai.

Is session ka ticket, ATITHI-021. Mrs. Mehta kehti hain: "Mere developer ke laptop par chalta hai, par server par nahi chalta, aisa dobara nahi hona chahiye." Done when: Docker chale, container ke andar process PID ek dikhe, memory aur CPU ki limit sach mein lagein, memory kill par exit one thirty seven aur OOMKilled true dikhe, aur settings bahar ki file se aayein. Ant mein handover note likhna aur ye bhi ki Linux par ufw ka bypass humne Mac par test nahi kiya.

### [09:50 – 10:10] Scene 7: Recap aur Bridge
**[VISUAL: A card: "container = app + its dependencies · shares the host kernel · namespaces + cgroups · it is a process · docker group = root".]**

**(Voiceover):**
Recap: container kya hai, VM se kaise alag, aur andar se kaise bana hai. Ab Docker ke parts: client, daemon, registry, aur image ke layers. Kahaani mein agla kadam: stall design, stall desk, aur supplier ka catalogue.

---

# 📺 EPISODE 2: Image, Layers aur Registry

### [00:00 – 02:00] Scene 1: Design aur Stall (sirf kahaani)
**[VISUAL: One stall design on a board; many identical stalls set up from it. The design never changes; each stall is a running copy. In the hall, the event team's stall desk takes your instruction, fetches designs and sets up stalls; it can also take instructions from far away, so its door must stay shut to strangers. A supplier's catalogue lists designs: a public catalogue anyone can browse, and private ones. The design is built in layers (parten): the base, then fittings, then our own goods, each layer with its own number; two designs share the same base layers. A running stall gets one thin scratch layer on top, thrown away when the stall goes. Each design carries an edition label that can be moved to a newer design, and a content number worked out from what is inside, which can never move. A sign: "jaane maane supplier, aur X-ray ke baad".]**

**(Voiceover):**
Stall design ek naksha hai, aur stall us design se lagi asli dukaan. Ek design se jitni chaho utni stalls, sab ek jaisi. Design kabhi nahi badalta; stall uski chalti hui copy hai. Hall mein event team ki ek stall desk hai. Aap desk par hukm dete ho, aur desk design laati hai, stall lagati hai, sambhalti hai. Desk door se bhi hukm le sakti hai, isliye uska darwaza anjaan logon ke liye band rehna chahiye. Designs ek supplier ke catalogue mein milte hain, kuch sabke liye khule, kuch private. Har design parton mein bana hota hai: neeche base, phir fittings, phir hamara apna maal. Har parat ka apna number hai, aur do designs ek hi base parat share kar sakte hain, to laana aur rakhna dono sasta. Jab stall chalti hai, uske upar ek patli kachchi parat judti hai, jo stall hatate hi phenk di jaati hai. Har design par ek edition label hai, jo kal kisi naye design par lag sakta hai. Aur ek content number, jo design ke andar ki cheez se banta hai, aur kabhi nahi hilta. Aur niyam: sirf jaane maane supplier ke design, aur X-ray ke baad. Ab asli naam.

### [02:00 – 02:30] Scene 2: Ab Asli Naam: Image, Daemon, Registry, Layers, Tag, Digest
**[VISUAL: A decoder card: stall design → an image (read-only); a stall set up from it → a container; the stall desk → the Docker daemon `dockerd`; giving an instruction → the `docker` client; the supplier's catalogue → a registry (Docker Hub public; ECR, GHCR, Artifact Registry private); parten → image layers (each with a hash, cached and shared); the thin scratch layer → the container's writable layer; the edition label → a tag (`nginx:1.27-alpine`, `latest` moves); the content number → a digest (`sha256:...`); the X-ray → Trivy (Session 20).]**

**(Voiceover):**
Stall design hai image, aur lagi hui stall container. Stall desk hai Docker daemon, `dockerd`, aur aapka hukm `docker` client. Supplier ka catalogue hai registry. Parten hain image layers, aur patli kachchi parat hai container ki writable layer. Edition label hai tag, aur content number hai digest.

### [02:30 – 03:15] Scene 3: Image aur Container
**[VISUAL: A master image. Many identical containers started from it. A label "image is read-only; containers are running copies".]**

**(Voiceover):**
Image ek template hai, container uss image se chala hua instance. Ek image se aap kitne bhi containers chala sakte ho, sab ek jaise. Image read-only hoti hai aur badalti nahi. Container uski chalti hui copy hai. Is farq ko pakka kar lo, kyunki aage ka sab kuch isi par tika hai. Jab hum kehte hain "image banao", to template banta hai. Jab kehte hain "container chalao", to ek process uss template se chalu hota hai.

### [03:15 – 04:20] Scene 4: Client, Daemon aur Registry
**[VISUAL: The `docker` CLI (client) sends commands to the daemon `dockerd` on the host. The daemon holds local images and containers, and talks to a registry (Docker Hub, GHCR, ECR). Arrows: build, push, pull, run. The client and daemon can be on different machines.]**

**(Voiceover):**
Docker teen hisson mein hai. Client, yaani `docker` command, jo aap type karte ho. Daemon, `dockerd`, jo host par background mein asli kaam karta hai: images aur containers sambhalna. Aur registry, jahan images rakhi jaati hain: Docker Hub public hai, ECR, GHCR aur Artifact Registry aksar private ke liye. `docker pull` registry se image laata hai, `docker push` bhejta hai, `docker run` container chalata hai. Client aur daemon alag machines par bhi ho sakte hain, isliye aap door ke host ke Docker ko control kar sakte ho. Isi wajah se daemon ka API internet par kholna khatarnak hai, jaise Session 19 mein Jenkins controller ka darwaza.

### [04:20 – 05:15] Scene 5: Layers aur Cache
**[VISUAL: An image drawn as stacked slabs with hashes: base OS, system packages, Python packages, app code. A change to the top slab rebuilds only that slab. Two images share the same lower slabs. A thin writable slab on top of a running container.]**

**(Voiceover):**
Image ek akhand file nahi, layers ka stack hai. Har layer ek badlaav hai: sabse neeche base operating system, phir packages, phir aapka code. Layers read-only hoti hain aur cache hoti hain, isliye jab sirf aapka code badla, to neeche ki layers dobara nahi banti. Aur kai images ek hi base layer share karti hain, to download aur disk dono bachte hain. Jab container chalta hai, uske upar ek patli writable layer judti hai. Container hata, wo layer bhi gayi. Session 22 mein hum is order ka faayda uthana seekhenge.

### [05:15 – 06:15] Scene 6: Tag aur Digest
**[VISUAL: An image reference broken into parts: `registry/namespace/name:tag`, with `nginx:1.27-alpine` highlighted. Beside it, a digest `nginx@sha256:...`. A warning on `latest`: "a label that moves". A line: "same tag, different image next month".]**

**(Voiceover):**
Image ka poora naam hota hai `registry/namespace/name:tag`, jaise `nginx:1.27-alpine`. Tag ek label hai, jo ek image se doosri par ja sakta hai. `latest` sirf ek naam hai, ye zaroori nahi ki sabse naya ho, aur aaj ka `latest` agle mahine kuch aur ho sakta hai. Isliye production mein ek tay version tag, ya sabse pakka, digest: `nginx@sha256:...`. Digest image ke content ka hash hai, aur wo badal nahi sakta. Ek khatra aur: Docker Hub ki public images par bina dekhe bharosa mat karo. Official images aur bharose ke publishers ko chuno, aur Session 20 ke Trivy se scan karo.

### [06:15 – 09:15] Scene 7: Lab: Images ko Dekho
**[VISUAL: Terminal: `docker pull nginx:alpine`, `docker pull nginx:latest`, `docker images`, `docker history nginx:alpine`, `docker image inspect nginx:alpine --format '{{.Id}} {{.Size}}'`, `docker system df`. Two image sizes side by side.]**

**(Voiceover):**
Lab. `docker pull nginx:alpine` aur `docker pull nginx:latest`. `docker images` mein dono ke size dekho: alpine wali bahut chhoti hai, kyunki uska base chhota hai. `docker history nginx:alpine` se layers ki list dekho, har layer ka size aur wo command jisse bani. `docker image inspect nginx:alpine --format '{{.Id}}'` se image ki pehchaan padho. Aur `docker system df` se dekho ki Docker disk par kitna le raha hai. Ye Session 5 ke `df` ka sahi saathi hai, kyunki purani images aur band containers chupchap disk bhar dete hain. Safai ke liye `docker image rm` aur, savdhani se, `docker image prune`.

### [09:15 – 09:35] Scene 8: Recap aur Bridge
**[VISUAL: A card: "image = read-only template · container = running copy · client / daemon / registry · layers + cache · tag moves, digest does not · scan what you pull".]**

**(Voiceover):**
Recap: image, container, registry, layers, tag aur digest. Ab containers ko chalana aur sambhalna. Kahaani mein agla kadam: stall kholna, serving window ko hall ke darwaze se jodna, aur stall band kyun hui, ye padhna.

---

# 📺 EPISODE 3: Container Chalana

### [00:00 – 02:10] Scene 1: Teen Second mein Stall (sirf kahaani)
**[VISUAL: One instruction at the stall desk, and a stall serving guests in three seconds; earlier, setting up the same service by hand in Session 5B took an afternoon. The stall's serving window is connected to a numbered door of the hall; the landlord's guard at the hall door must also allow that number. A settings list is handed over when the stall opens: "staging", "production"; the design stays the same. A trap: the stall desk quietly opens the serving window through its own side door, before the event team's own door guard checks its list. A stall that closed: a sign at the counter shows how it ended: "kaam pura" (0), "khud galti se band" (1), "kandhe par haath, samet liya" (143), "desk se turant hataya gaya" (137). A stall that was given a hand on the shoulder but whose main worker never listened, and so was removed after the wait. A worker changes a poster inside a running stall; the stall is replaced from the design and the poster is gone. The assistant offers to read the stall's logbook, and waits for a "haan".]**

**(Voiceover):**
Ek hukm, aur teen second mein stall guests ko serve kar rahi hai. Session 5B mein yahi kaam haath se poori dopahar leta tha. Stall ki serving window hall ke ek number wale darwaze se judti hai, aur landlord ka guard bhi us number ko allow kare, tabhi guest pahunchta hai. Settings stall kholte waqt ek list mein di jaati hain, staging ya production, aur design wahi rehta hai. Password design mein kabhi nahi, kyunki design koi bhi padh sakta hai. Ek jaal: stall desk serving window apne ek side door se khol deti hai, event team ke apne door guard ki list dekhne se pehle hi. Phir, stall band ho jaaye to counter par likha hota hai kaise: kaam pura, khud galti se band, kandhe par haath rakh kar samet liya, ya desk se turant hata diya. Kabhi stall ka main kaarigar kandhe ka haath sunta hi nahi, aur intezaar ke baad use hata diya jaata hai. Aur ek galti: kisi ne chalti stall ke andar poster badal diya. Stall design se dobara lagi, to poster gayab. Badlaav design ya settings mein hota hai, stall ke andar nahi. Aur assistant madad ko taiyaar hai: stall ka logbook padh kar wajah batata hai, par har kadam se pehle aapki "haan" maangta hai. Ab asli naam.

### [02:10 – 02:50] Scene 2: Ab Asli Naam: run, Ports, Env, Exit Codes, Gordon
**[VISUAL: A decoder card: one instruction → `docker run`; the serving window joined to a numbered door → a published port `-p 8080:80` (host:container); the landlord's guard → the security group; the settings list → environment variables (`-e`, `--env-file`); the stall desk's side door → Docker writing its own iptables rules ahead of `ufw`; the sign at the counter → the exit code; hand on the shoulder → SIGTERM (143); removed from the desk → SIGKILL (137, often the memory limit); the main worker who does not listen → PID 1 without a signal handler; the poster that vanished → the container's writable layer; the assistant → Gordon (`docker ai`).]**

**(Voiceover):**
Ek hukm hai `docker run`. Serving window ka darwaza hai published port, `-p host:container`. Settings ki list hai environment variables. Side door hai Docker ke apne firewall rules, jo `ufw` se pehle chalte hain. Counter ka sign hai exit code: kandhe par haath SIGTERM, desk se turant hatana SIGKILL. Na sunne wala kaarigar hai bina signal handler ka PID 1. Aur assistant hai Docker ka Gordon.

### [02:50 – 03:40] Scene 3: Ek Command, Ek Web Server
**[VISUAL: Terminal: `docker run -d --name web -p 8080:80 nginx:alpine`. A browser opens `http://SERVER_IP:8080` and shows the nginx welcome page. A timer reads 3 seconds.]**

**(Voiceover):**
Ek command, aur ek web server chalu. Pehle ye install, config aur service start ka kaam hota tha, jaise Session 5B mein Apache ke saath humne kiya tha. Ab teen second. Aaj hum `docker run` ke zaroori flags, containers ko sambhalne ki commands, aur container ke andar ki dikkat dhoondhna seekhenge. Aur ek dhyaan ki baat: Session 8 ke security group mein 8080 allow karna padega, warna browser tak jawab nahi aayega. Container ka published port aur security group ka rule, dono chahiye.

### [03:40 – 04:50] Scene 4: docker run ke Flags
**[VISUAL: A breakdown of `docker run -d --name web -p 8080:80 -e GREETING=hi --memory 256m --cpus 0.5 --restart unless-stopped --log-opt max-size=10m --log-opt max-file=3 nginx:alpine` with each flag labelled.]**

**(Voiceover):**
`-d` container ko background mein chalata hai. `--name web` naam deta hai. `-p 8080:80` host ke port ko container ke port se jodta hai: baayein host, daayein container. `-e` environment variable deta hai, jaise Session 6 mein parameter. `--memory 256m` aur `--cpus 0.5` cgroups ki taakat se hadd lagate hain, aur memory ki hadd paar hone par kernel container ke process ko kill kar deta hai. `--restart unless-stopped` crash ya reboot par container ko dobara chalata hai. `-it` interactive terminal ke liye, `--rm` band hote hi container hatane ke liye. Aur ek flag jo sab bhool jaate hain: `--log-opt max-size=10m`, kyunki Linux Engine ke default mein log kabhi rotate nahi hote aur disk bhar sakti hai.

### [04:50 – 05:55] Scene 5: Port aur Firewall ka Jaal
**[VISUAL: A host with a `ufw` rule "deny 8080". A container started with `-p 8080:80` still answers from the internet. An arrow shows Docker writing its own rule ahead of `ufw`. A fix: `-p 127.0.0.1:8080:80` binds only to the loopback.]**

**(Voiceover):**
Session 5 mein hum ne `ufw` seekha tha. Ab ek chhupa jaal: Docker apne rules host ke firewall mein khud likh deta hai, aur wo `ufw` ke rules se pehle chal jaate hain. Matlab `ufw deny 8080` likha ho, phir bhi `-p 8080:80` wala container internet par khula reh sakta hai. Isliye do niyam. Ek, sirf wahi port publish karo jiski zaroorat hai. Do, agar container sirf usi host ke andar kisi aur ko dikhana hai, to `-p 127.0.0.1:8080:80` se sirf loopback par bandho. Aur asli suraksha EC2 ka security group rakho, jo Session 8 aur 14 ne sikhaya. Database ka port kabhi publish mat karo.

### [05:55 – 07:00] Scene 6: Lifecycle aur Debugging
**[VISUAL: A state diagram: created → running → paused or exited → removed. Commands listed: `docker ps`, `docker ps -a`, `docker stop`, `start`, `restart`, `rm`, `logs --tail 50 -f`, `exec -it web sh`, `inspect --format`, `stats`, `top`, `cp`.]**

**(Voiceover):**
`docker ps` chalte containers dikhata hai, `docker ps -a` band wale bhi. `docker stop`, `start`, `restart`, `rm`. Debugging ke liye: `docker logs --tail 50 -f web` live log, `docker exec -it web sh` chalte container ke andar ek shell, `docker inspect web` poori detail, `docker stats` live CPU aur memory, aur `docker top web` container ke process. Ek rule: container ko aisi cheez maano jo kabhi bhi mar kar dobara ban sakti hai. Andar jaake haath se settings badalna aur use yaad rakhna, ye galat tareeka hai, kyunki image se naya container banate hi sab gayab. Badlaav hamesha image ya parameter mein hota hai, container ke andar nahi.

### [07:00 – 08:45] Scene 7: Container Mar Gaya: Exit Code Padho
**[VISUAL: `docker ps -a` showing a status "Exited (137)", "Exited (1)", "Exited (143)". A decode table: 0 normal, 1 app error, 137 killed (often out of memory), 143 stopped by SIGTERM. A line "docker stop = SIGTERM, a grace period, then SIGKILL". A second table: `sleep` as PID 1 stops with 137 after the wait, with `--init` at once with 143.]**

**(Voiceover):**
Container gir jaaye to pehle exit code padho. `docker ps -a` mein "Exited (1)" ka matlab app ne khud galti ke saath band kiya. 0 matlab theek band hua. 137 matlab use SIGKILL mila, aksar memory ki hadd paar karne par. 143 matlab SIGTERM se band hua, jo `docker stop` bhejta hai, aur grace period mein na rukne par SIGKILL, yaani 137. Ye Session 5 ke signals hain, aur lab mein ek ajeeb baat dikhi: container ka pehla process, PID 1, bina apne signal handler ke SIGTERM ko andekha kar deta hai. `docker run alpine sleep 1000` ko stop karo to wo poori wait ke baad 137 par girta hai, aur `--init` ke saath turant 143 par. Grace period kitni hai, apni machine par `time docker stop` se naapo, ya `-t` khud do. Isi liye app ko container ka pehla process banao aur exec form mein chalao, taaki signal seedha uske paas pahunche. Phir `docker logs` se wajah padho, aur `docker inspect --format '{{.State.OOMKilled}}' web` se pata karo ki memory ne maara ya nahi.

### [08:45 – 10:30] Scene 8: Docker ka AI Assistant: Gordon
**[VISUAL: Docker Desktop with a Gordon panel, and `docker ai` in a terminal. A dead container's exit code 137. Gordon proposes an action card: "Run: docker logs rooms --tail 50" with Approve and Deny buttons. A tag: "draft by the assistant, check by you".]**

**(Voiceover):**
Docker ka apna AI assistant hai: Gordon. Ye Docker Desktop mein side bar se, ya terminal mein `docker ai` se chalta hai. Wo Docker ke concepts samjhata hai, Dockerfile likhne ya sudharne mein madad karta hai, aur container mar jaaye to logs padhkar wajah aur fix ka sujhav deta hai. Docker ke docs ke mutabik wo har kaam pehle propose karta hai aur aap approve karte ho, aur permissions har session mein dobara maangi jaati hain. Ye wahi baat hai jo Session 2 mein assistant ke liye seekhi: draft assistant ka, jaanch aapki. Isliye pehle exit code aur logs aap khud padhna seekho, jo humne abhi kiya, taaki aap jaan sako ki Gordon ka sujhav sahi hai ya nahi. Dhyaan: ise signed-in Docker account aur naya Docker Desktop chahiye, version docs mein dekho, aur uska istemaal plan ki limit mein aata hai. Isliye "approve all" bina soche mat dabana. Lab: pichhle lab ke kharab container par Gordon se poochho "ye kyun mar gaya?", aur uska jawab apni padhi hui exit code se milao.

### [10:30 – 11:30] Scene 9: Settings Container ke Bahar se
**[VISUAL: One image started three times with different `-e ENV=dev`, `-e ENV=staging`, `-e ENV=prod` and an `--env-file prod.env` that is listed in `.gitignore`. A red cross over an image with a password baked into a layer.]**

**(Voiceover):**
Ek image, teen jagah: dev, staging aur production. Image ek hi rahegi, to farq kahan jaayega? Settings container ke bahar se aati hain. `-e ENV=staging` se ek-ek variable, ya `--env-file prod.env` se poori list, jaisa Session 15 ke Lambda mein environment variables the. Isse "twelve-factor" soch kehte hain: code ek, settings bahar se. Aur ek pakka niyam: password ya token image ke andar kabhi nahi. Image ki layers ko koi bhi registry se pull karke padh sakta hai. `prod.env` jaisi file `.gitignore` mein rahe, aur asli secrets Secrets Manager jaisi jagah se aayein, container ke bahar se, chalne ke waqt.

### [11:30 – 14:35] Scene 10: Lab: Todo, Dekho, Sudharo
**[VISUAL: Run nginx, edit the page inside with `docker exec`, remove and re-run: the change is gone. A container that exits at once, read with `docker logs`. A memory-limited container killed by an allocation, `OOMKilled` true. `docker system df`, prune.]**

**(Voiceover):**
Lab. `docker run -d --name web -p 8080:80 nginx:alpine`. Phir `docker exec web sh -c 'echo changed > /usr/share/nginx/html/index.html'` aur browser mein badlaav dekho. Ab `docker rm -f web` aur wahi `docker run` dobara: badlaav gayab. Sabak: writable layer asthayi hai. Doosra test: `docker run --name bad alpine sh -c 'echo oops; exit 1'`, phir `docker ps -a` aur `docker logs bad`, aur exit code padho. Teesra: `docker run --name lim --memory 32m alpine sh -c 'tail /dev/zero'`, phir `docker inspect lim --format '{{.State.OOMKilled}}'`. Aakhir mein `docker rm -f` se saare lab containers hatao, aur `docker system df` se dekho ki kitni jagah wapas aayi.

### [14:35 – 15:05] Scene 11: Recap aur Bridge
**[VISUAL: A card: "-d -p -e --name --restart --memory --cpus --log-opt · docker adds its own firewall rules · logs, exec, inspect, stats · read the exit code · the writable layer is temporary".]**

**(Voiceover):**
Recap: run ke flags, port aur firewall ka jaal, debugging aur exit code. Ab ek sawaal: agar container ka data asthayi hai, to guests ki bookings kahan rakhein? Aur containers aapas mein baat kaise karte hain? Kahaani mein agla kadam: almari mein stall ka stock-folder, aur stalls ka intercom.

---

# 📺 EPISODE 4: Volumes, Networks aur Compose

### [00:00 – 02:00] Scene 1: Stall Hati, Stock Bhi Gaya (sirf kahaani)
**[VISUAL: A reservations stall holding twenty bookings is removed; the bookings vanish with it. Second take: a folder in the hall's master almari is set aside for that stall's stock; the new stall opens the same folder and the bookings are there. Two more ways: an existing folder of the almari opened straight into the stall (handy while designing, awkward with locks), and a corner of the work desk that is wiped when the stall closes. A note: the folder is still in the hall's almari, so if the hall goes, the folder goes too; a photograph of the hall's storeroom or a packed copy is the backup. Stalls talk over an intercom: on the hall's default line only by a stall number that keeps changing; on your own line, by name, "reservations", "housekeeping". The serving window is only for guests from outside; stalls on the intercom need none. Finally, a stall layout chart for one hall: which stalls, which folders, which intercom line, set up or removed with one instruction. A sign: "asli bookings landlord ke records office mein".]**

**(Voiceover):**
Reservations stall mein bees bookings thi, aur kisi ne stall hata di. Saari bookings gayi. Stall asthayi hai, isliye keemti stock stall ke andar nahi rakhte. Hall ki master almari mein us stall ke liye ek alag folder rakha jaata hai, aur nayi stall wahi folder kholti hai: bookings wapas. Do aur tareeke hain. Almari ka koi maujooda folder seedha stall mein khol do, jo design karte waqt kaam ka hai par taalon ki dikkat deta hai. Ya work desk ka ek kona, jo stall band hote hi saaf. Par yaad rakho, wo folder hall ki almari mein hi hai: hall gaya, to folder bhi gaya. Isliye uska backup alag. Ab stalls aapas mein baat kaise karein? Ek intercom par. Hall ki default line par sirf stall number se, jo badalta rehta hai. Apni line banao, to naam se: "reservations", "housekeeping". Serving window sirf bahar ke guests ke liye hai; intercom wali stalls ko uski zaroorat nahi. Aur ek hall ke liye ek stall layout chart: kaun si stalls, kaun se folder, kaun si line, sab ek hukm se lagao ya hatao. Asli bookings phir bhi landlord ke records office mein rehti hain. Ab asli naam.

### [02:00 – 02:30] Scene 2: Ab Asli Naam: Volume, Bind Mount, tmpfs, Network, Compose
**[VISUAL: A decoder card: the folder set aside for the stall's stock → a named volume (`/var/lib/docker/volumes/...` on the host); an existing almari folder opened into the stall → a bind mount; the corner of the work desk → tmpfs (memory only); the hall's almari → the host's disk; the hall's default line by number → the default bridge network, by IP; your own line by name → a user-defined bridge network with DNS by container name; the layout chart → a `compose.yaml` and `docker compose`; the records office → RDS (Session 13).]**

**(Voiceover):**
Stall ka stock-folder hai named volume. Almari ka maujooda folder stall mein kholna hai bind mount, aur work desk ka kona hai tmpfs, sirf memory mein. Intercom hai Docker network: default bridge par sirf IP se, apne user-defined bridge par naam se. Aur stall layout chart hai Compose.

### [02:30 – 04:05] Scene 3: Volume, Bind Mount aur tmpfs
**[VISUAL: Three panels. 1: named volume `pgdata` managed by Docker, stored under `/var/lib/docker/volumes`, label "portable, managed". 2: bind mount of a host folder `./src:/app`, label "dev convenience". 3: tmpfs, memory only, label "gone when the container stops".]**

**(Voiceover):**
Ek database container chalaya, usme bookings daali, aur kisi ne container hata diya. Saari bookings gayi. Isliye data container ke bahar, volume mein. Teen tareeke. Volume: Docker khud sambhalta hai, `docker volume create pgdata`, aur `-v pgdata:/var/lib/postgresql/data` se container mein lagta hai. Container hata do, volume bacha rehta hai. Bind mount: host ka ek folder seedha container mein lagta hai, jaise `-v "$PWD/src:/app"`, jo development mein code ko turant dekhne ke liye achha hai, par permissions ki dikkat deta hai. Aur tmpfs: sirf memory mein, container band to gayab, jaise temporary secrets ke liye. Production ke data ke liye volume. Ek dhyaan: volume host ki disk par rehta hai, isliye host gaya to volume bhi. Isliye volume ka backup alag lena padta hai, aur Session 10 ka EBS snapshot us disk ki copy ban sakta hai. Ek aur note: production ki bookings Session 13 ke RDS mein rakhte hain; container mein database seekhne aur testing ke liye achha hai.

### [04:05 – 05:10] Scene 4: Volume ka Backup
**[VISUAL: A command: `docker run --rm -v pgdata:/data -v "$PWD":/backup alpine tar czf /backup/pgdata-$(date +%Y%m%d).tgz -C /data .` creating a tarball on the host. A restore command in the other direction. A caution: "a copy of a live database folder may be inconsistent; for databases use the database's own dump".]**

**(Voiceover):**
Volume ka backup ek chhoti, tez trick se ho jaata hai. Ek temporary container chalao jisme volume bhi lage aur host ka ek folder bhi: `docker run --rm -v pgdata:/data -v "$PWD":/backup alpine tar czf /backup/pgdata.tgz -C /data .` Ye Session 6 ka `tar` hai, bas container ke andar. Restore ulte tareeke se. Par database ke liye ek savdhani: chalte database ka folder copy karna ek adhoora snapshot ho sakta hai. Database ka apna dump, jaise `pg_dump`, ya container band karke copy. Aur asli production mein RDS ka automated backup. Volume ka backup sirf wahan kaam aata hai jahan aap container ko stateful ki tarah chala rahe ho.

### [05:10 – 06:25] Scene 5: Docker Network
**[VISUAL: Two panels. Default bridge: containers reachable by IP only, IPs change. A user-defined bridge `appnet`: containers resolve each other by name, `db` and `app`. Beside them, host and none as options. A line: "published ports = doors to the outside; internal containers need none".]**

**(Voiceover):**
Containers ek network par chalte hain. Default bridge par wo sirf IP se baat karte hain, aur IP badal sakta hai. Apna user-defined bridge network banao: `docker network create appnet`, aur usme containers daalo, to wo ek doosre ko naam se bula sakte hain, jaise `db`. Docker ka built-in DNS naam ko IP mein badalta hai. Isse app ke config mein `DB_HOST=db` likh sakte ho, jaise Session 13 mein endpoint ka naam tha. Ek aur baat: network ke andar ke containers ko port publish karne ki zaroorat nahi. Wo sirf host ke bahar walon ke liye hota hai. Isiliye database container ka port kabhi bahar mat kholo. Ye Session 14 ke private subnet jaisa soch hai: andar ka traffic andar hi.

### [06:25 – 07:35] Scene 6: Compose: Ek File Mein Poora Setup
**[VISUAL: A `compose.yaml` with services `app` and `db`, a volume `pgdata`, a network, and an `environment` block. Commands: `docker compose up -d`, `docker compose ps`, `docker compose logs -f app`, `docker compose down`. A caution on `down -v`.]**

**(Voiceover):**
Do containers, ek network, ek volume, aur kai flags: har baar itni lambi command likhna thaka deta hai aur galti bhi karwata hai. Isliye Compose: ek `compose.yaml` file mein `app` aur `db` service, volume, aur environment. `docker compose up -d` se sab ek saath, `docker compose ps` se halat, `docker compose logs -f app` se log, `docker compose down` se sab hat jaata hai. `down -v` volume bhi hata deta hai, to data ke saath savdhan. Compose ek host par kuch containers chalane ke liye hai. Kai hosts par bade setup ko Kubernetes sambhalega, jo hum Session 23 se dekhenge. Aur compose file bhi Git repo mein, code ke saath, review ke saath.

### [07:35 – 11:55] Scene 7: Lab: App aur Database
**[VISUAL: `docker network create appnet`; `docker run -d --name db --network appnet -e POSTGRES_PASSWORD=secret -v pgdata:/var/lib/postgresql/data postgres:16`; a one-off container with `psql` creating a table and inserting a row; `docker rm -f db`; the same `docker run` again; `select * from t` shows the row.]**

**(Voiceover):**
Lab:
```bash
docker network create appnet
docker run -d --name db --network appnet \
  -e POSTGRES_PASSWORD=secret -v pgdata:/var/lib/postgresql/data postgres:16
until docker exec db pg_isready -h 127.0.0.1 -U postgres; do sleep 1; done
docker run --rm -e PGPASSWORD=secret --network appnet postgres:16 \
  psql -h db -U postgres -c 'create table if not exists t(x int); insert into t values (1); select * from t;'
```
Dhyaan: database ko shuru hone mein kuch second lagte hain, isliye `until docker exec db pg_isready` wali line se intezaar karte hain. Uske bina `psql` ka pehla try aksar `Connection refused` deta hai. Aur `-h 127.0.0.1` zaroori hai: naye volume par Postgres pehle ek chhota temporary server chalata hai jo sirf socket par sunta hai, aur bina `-h` ke `pg_isready` usi ko "accepting connections" bol deta hai. Humne teen baar bina `-h` ke aazmaya aur teeno baar `Connection refused` mila, `-h 127.0.0.1` ke saath teeno baar theek. Ab `docker rm -f db`, wahi `docker run` dobara (intezaar ke saath), aur `select * from t;` wali command phir chalao, bina table banaye: data abhi bhi hai. Phir `docker volume ls` aur `docker volume inspect pgdata` se volume ki jagah dekho. Password yahan sirf example ke liye hai: asli kaam mein secrets ek alag tareeke se dete hain, jaise Session 13 mein. Safai: `docker rm -f db`, `docker volume rm pgdata`, `docker network rm appnet`, aur instance ko stop karo.

### [11:55 – 12:35] Scene 8: Recap aur Bridge
**[VISUAL: A card: "volume survives the container · back it up separately · user-defined network, names not IPs · do not publish the database port · compose = several containers on one host".]**

**(Voiceover):**
Recap: Docker ka poora basic toolkit. Par abhi tak hum ne dusron ki images chalayi. Atithi ki apni rooms-service ki image kaise bane? Uske liye ek likhi hui file chahiye: image mein kya kya jaayega, kis order mein. Agle session mein Dockerfile, chhoti aur surakshit images, aur registry mein unhe rakhna. Kahaani mein agla kadam: stall ki set-up sheet, aur supplier ke catalogue mein apna design.

---

# 📎 Student handout: Session 21 cheat sheet
*Not spoken. Shown on screen at the end, or given as a download.*

| Cheez | Yaad rakho |
|---|---|
| Container vs VM | Container host ka kernel share karta hai; MB aur seconds; isolation kam |
| Andar se | Ek process + namespaces (kya dikhe) + cgroups (kitna mile) |
| Docker parts | Client, daemon (`dockerd`), registry |
| Image vs container | Image read-only; container uski chalti copy; upar patli writable layer |
| Tag | Label hai, badal sakta hai; `latest` par nahi; digest pakka |
| `docker run` | `-d --name -p -e --memory --cpus --restart --rm -it` |
| Log | `--log-opt max-size` lagao, nahi to disk bharti hai |
| Port | `-p host:container`; Docker ufw se pehle rules likhta hai; `-p 127.0.0.1:...` |
| Debug | `ps -a`, `logs`, `exec -it`, `inspect`, `stats`, `top` |
| Exit code | 0 theek, 1 app error, 137 SIGKILL (aksar memory), 143 SIGTERM |
| Gordon | `docker ai` ya Desktop; har kaam pehle propose, aap approve; draft uska, jaanch aapki; account aur plan limit |
| Volume | `-v name:/path`; container hata, data bacha; host gaya to volume bhi |
| Bind mount | Dev ke liye; tmpfs sirf memory mein |
| Backup | `tar` wala temporary container; database ke liye dump |
| Network | User-defined bridge, naam se baat; database port publish nahi |
| Compose | `compose.yaml`; `up -d`, `ps`, `logs`, `down` (`-v` savdhani) |
| Safai | `rm`, `volume rm`, `network rm`, `system df`, `prune` savdhani se |

**Kahaani se asli naam (notebook ke liye):**

| Kahaani | Asli naam |
|---|---|
| Stall, poora alag hall | Container, VM |
| Ek hi control office | Host kernel |
| Stall ka cordon, bijli aur jagah ka tay hissa | Namespaces, cgroups |
| Token number ek wala work order | Main process (PID 1) |
| Stall design, uski parten, patli kachchi parat | Image, layers, writable layer |
| Stall desk, aapka hukm | Docker daemon, `docker` client |
| Supplier ka catalogue | Registry |
| Edition label, content number | Tag, digest |
| Serving window ko hall ke darwaze se jodna | Published port (`-p`) |
| Kholte waqt settings ki list | Environment variables |
| Stall desk ka side door | Docker's own firewall rules before `ufw` |
| Counter ka sign | Exit code |
| Kandhe par haath, desk se turant hatana | SIGTERM (143), SIGKILL (137) |
| Assistant | Gordon |
| Almari mein stall ka stock-folder | Named volume |
| Almari ka maujooda folder stall mein | Bind mount |
| Work desk ka kona | tmpfs |
| Intercom, apni line par naam se | Docker network, user-defined bridge DNS |
| Ek hall ka stall layout chart | Compose |
