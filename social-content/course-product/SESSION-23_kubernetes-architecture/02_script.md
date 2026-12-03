# ✍️ 02: SCRIPT — SESSION-23: Kubernetes Architecture
### *DevOps with AI: Build, Ship, Fix — Original Hinglish Script (Faceless Production Edition)*
*Rules: 3s visual hook + promise + course story (Atithi Hotels) + hands-on lab in every episode + binge bridge. Topic map: `SYLLABUS_BLUEPRINT.md` (original wording). Story words: `ANALOGY_STORY.md` (version 2). Story scenes use story words only; real names come in a separate "Ab asli naam" scene; teaching and lab scenes use real names only. Author's class notes: `K8s-Handwritten-Notes.md` (applied as in `NOTES_INTEGRATION_MAP_LINUX_K8S.md` section 2).*

## 🎯 Production Metadata
- **Script ID:** `DEVOPS-S23`
- **Story version:** v2 (2026-12-03). Docker and Kubernetes module roll-out.
- **Focus:** Why orchestration, what Kubernetes gives you, Docker vs Compose vs Kubernetes, managed Kubernetes (GKE, EKS, AKS), control plane (API server, etcd, scheduler, controllers), node (kubelet, container runtime, kube-proxy), what happens when you create a Deployment, desired state and the reconciliation loop, objects (`apiVersion`, `kind`, `metadata`, `spec`, `status`), labels and selectors, `kubectl` and contexts, a local cluster, pods (create, inspect, YAML, dry-run, apply, edit), the READY column, the questions `describe` answers
- **Builds on:** Session 05 (processes, `systemctl`), Session 10 (Auto Scaling), Session 11 (load balancer, health check), Session 14 (Availability Zones), Session 21 and 22 (containers, images, registry, the `rooms-service` image)
- **Story position:** Zoom level 3, head office and the expo. Sau stalls, das halls: haath se sambhalna mumkin nahi. **Expo coordinator** aata hai: aap likhte ho "hamesha paanch housekeeping stalls chalti rahein", aur coordinator asliyat ko us likhe hue ke barabar rakhta hai.
- **Story words introduced:** expo coordinator (Kubernetes), coordinator ke under saare halls (cluster), stalls wala ek hall (node), coordinator ka daftar (control plane), reception (API server), master record (etcd), allocation officer (scheduler), floor checkers (controllers), landlord se baat karne wala liaison (cloud-controller-manager), resident manager (kubelet), hall ki stall desk (container runtime), extension switchboard (kube-proxy), stall space (pod), standing order (Deployment), ginti ka hukm (ReplicaSet), har hall mein zaroori stall (DaemonSet), stickers aur sticker se chunna (labels, selectors), hall ka entrance band karna, stalls ek ek karke bahar, entrance wapas kholna (cordon, drain, uncordon), kam se kam khuli stalls ka niyam (PodDisruptionBudget), reception ka remote (kubectl), kis expo ka number milaya (context), stall space ki diary (Events). Stall, stall design, supplier ka catalogue Session 21 aur 22 se; hall, campus, landlord pichhle sessions se.
- **Lab project:** Atithi's `rooms-service` image (from Session 22) first as a plain pod in a local cluster, then as the object Kubernetes keeps alive.
- **Cost rule:** a local cluster (kind, minikube, Docker Desktop) costs nothing but laptop memory. Stop or delete it after the lab. A cloud cluster is billed from the first minute, so cloud labs start in Session 24.
- **Episodes:**
  - Episode 1: Sau Containers, Ek Insaan: Kubernetes kyun
  - Episode 2: Kubernetes ke Hisse: Control Plane aur Nodes
  - Episode 3: Desired State aur Reconciliation Loop
  - Episode 4: kubectl, Local Cluster aur Pehla Pod

---

# 📺 EPISODE 1: Kubernetes kyun

### [00:00 – 01:50] Scene 1: Sau Stalls, Das Halls (sirf kahaani)
**[VISUAL: One person at a desk facing a wall of one hundred stalls spread across ten halls. Some stalls close, one hall is overloaded, one stall needs the new design. A phone buzzes and a "haath se" counter overflows. Then the expo coordinator arrives with a written order: "hamesha paanch housekeeping stalls". The coordinator places stalls in halls with space, replaces a closed stall with a fresh one from the catalogue, adds stalls in festival season, swaps stalls to a new design one at a time while the event stays open, lets stalls find each other by extension, and keeps notice boards. A comparison strip: the stall desk sets up one stall; a layout chart arranges a few stalls in one hall; the coordinator runs stalls across many halls. A sign: "chhota kaam? coordinator bahut bhaari ho sakta hai". Last frame: the landlord offers to run the coordinator's office for you.]**

**(Voiceover):**
Ek stall lagana aasaan hai. Ab Atithi ki dus services hain, har ek ki kai stalls, aur das halls. Koi stall band hui to dobara lagao. Kisi hall par zyada bojh ho to stalls doosre hall mein. Naya design aaya to bina guests ko roke ek ek karke badlo. Raat ke teen baje koi hall hi band ho jaaye, to uski stalls ka kya? Ek insaan ye sab haath se nahi kar sakta. Isliye **expo coordinator** aata hai. Aap use likh kar dete ho: "hamesha paanch housekeeping stalls chalti rahein." Coordinator khali jagah wale hall mein stall lagata hai, band stall ki jagah catalogue se nayi stall, festival season mein zyada stalls, naya design ek ek karke, stalls ko ek doosre ka extension number, aur notice boards. Stall desk ek stall lagati hai, layout chart ek hall mein kuch stalls, aur coordinator bahut saare halls mein. Par sach ye bhi hai: chhote kaam ke liye coordinator bahut bhaari ho sakta hai. Aur coordinator ka daftar chalana mushkil hai, isliye landlord khud ye daftar chalane ki seva deta hai. Ab asli naam.

### [01:50 – 02:20] Scene 2: Ab Asli Naam: Kubernetes, Cluster, Node, Managed
**[VISUAL: A decoder card: the expo coordinator → Kubernetes (container orchestration); all halls under one coordinator → a cluster; one hall that hosts stalls → a node; the written order → desired state in YAML; placing stalls → scheduling; replacing a closed stall → self-healing; festival season → scaling; one at a time → rolling update and rollback; extension numbers → service discovery and load balancing; notice boards → ConfigMaps and Secrets; stall desk / layout chart / coordinator → Docker / Compose / Kubernetes; the landlord running the office → managed Kubernetes (GKE, EKS, AKS).]**

**(Voiceover):**
Expo coordinator hai Kubernetes, ek container orchestrator. Coordinator ke under saare halls hain cluster, aur ek hall hai node. Likha hua hukm hai desired state. Stall desk, layout chart aur coordinator hain Docker, Compose aur Kubernetes. Aur landlord ka chalaya daftar hai managed Kubernetes: GKE, EKS ya AKS.

### [02:20 – 03:35] Scene 3: Kubernetes Kya Sambhalta Hai
**[VISUAL: Six cards: Scheduling, Self-healing, Scaling, Rolling updates and rollbacks, Discovery and load balancing, Config and secrets. A small note: "from Google's Borg, now open source under the CNCF".]**

**(Voiceover):**
Ab Atithi ke paas dus services hain, har ek ke kai containers, aur das servers. Kubernetes chhe kaam sambhalta hai. Scheduling: kaun sa container kis node par chalega. Self-healing: container mara to naya. Scaling: bheed mein zyada containers, baad mein kam. Rolling updates: naya version ek ek karke, aur galat nikla to rollback. Discovery aur load balancing: containers ek doosre ko naam se dhoondh sakein aur traffic baante. Aur config aur secrets ka prabandh. Ye sab Session 11 ke load balancer, Session 10 ke Auto Scaling aur Session 15 ke alarms ke vichar hain, jo ab containers ke liye ek hi jagah mil gaye. Kubernetes ka vichar Google ke andar ke Borg system se aaya, aur ab ye CNCF ke under open source hai.

### [03:35 – 04:50] Scene 4: Docker, Compose aur Kubernetes
**[VISUAL: A three-row comparison. Docker: build and run one container. Compose: describe a few containers on one host. Kubernetes: run and keep alive containers across many nodes. An honest tag: "small project? Kubernetes can be too much".]**

**(Voiceover):**
Docker ek container banata aur chalata hai. Compose ek host par kai containers define karta hai, development ke liye mast. Kubernetes kai nodes ke cluster par containers ko chalata, badhata aur zinda rakhta hai. Ye competitors nahi, alag star ke tool hain. Aur sach ye bhi hai ki ek chhoti team ke ek service ke liye Kubernetes bahut bhaari cheez ho sakti hai: ek ya do EC2 instances, ek Auto Scaling Group aur ek load balancer kaafi ho sakte hain. Hum Kubernetes isliye seekh rahe hain ki jahan scale aur bharose ki zaroorat hai, wahan ye kaise kaam karta hai. Aur control plane khud chalana mushkil hai, isliye zyadatar log GKE, EKS ya AKS jaisi managed service lete hain, jahan cloud provider control plane chalata hai.

### [04:50 – 08:55] Scene 5: Lab: Dard Mehsoos Karo
**[VISUAL: Terminal. Start five containers with a loop, `docker kill w3`, `docker ps` shows only four, and no one brings w3 back. A second take: `docker run --restart unless-stopped` brings back a container that crashes, on the same host only; a container stopped with `docker kill` stays down.]**

**(Voiceover):**
Lab. Pehle problem mehsoos karo. `for i in 1 2 3 4 5; do docker run -d --name w$i nginx:alpine; done`. Phir `docker kill w3` aur `docker ps`: chaar hi bache, aur koi use wapas nahi laayega. `--restart unless-stopped` crash par container wapas laata hai: humne `sh -c 'sleep 3; exit 1'` wale container ko do baar wapas aate dekha. Par `docker kill` se roka hua container wapas nahi aata, aur ye sab sirf usi ek host par hota hai. Ab socho ki poora host band ho jaaye, ya containers sau hon aur servers das. Docker ko us host ke bahar ki koi khabar hi nahi. Isi khali jagah ko Kubernetes bharta hai. Safai: `docker rm -f w1 w2 w3 w4 w5`.

Is session ka ticket, ATITHI-023. Mrs. Mehta kehti hain: "Sale wale din ek server gir jaaye to bhi site chalni chahiye, aur patching ke waqt guest ko pata na chale." Done when: teen nodes Ready, ek node band karo to wo lagbhag pachaas second mein NotReady dikhe aur uske pods chhe minute ke aas paas doosre node par aa jaayein, aur planned maintenance cordon aur drain se ho. Session ke ant mein ek chhota handover note likhna: kya banaya, kaise hatana hai, aur kaun si kami baaki hai.

### [08:55 – 09:15] Scene 6: Recap aur Bridge
**[VISUAL: A card: "schedule · self-heal · scale · roll out · discover · config · across many nodes · managed control plane in the cloud".]**

**(Voiceover):**
Recap: orchestration ka matlab, aur Kubernetes ke chhe kaam. Ab Kubernetes ke andar dekhte hain: control plane aur nodes. Kahaani mein agla kadam: coordinator ka daftar, aur har hall ka resident manager.

---

# 📺 EPISODE 2: Kubernetes ke Hisse

### [00:00 – 02:55] Scene 1: Coordinator ka Daftar aur Halls (sirf kahaani)
**[VISUAL: The coordinator's office with a reception window, a master record in a safe, an allocation officer with a map of halls, and a row of floor checkers, each with one kind of order to watch; a liaison who phones the landlord for doors and storerooms. Everyone talks only through the reception; nobody touches the master record directly. In each hall: a resident manager who takes the list of stall spaces for that hall, a stall desk that sets the stalls up, and an extension switchboard. A stall space holds one stall, or a tight pair that shares one address and one stock-folder. A numbered path: order handed in at reception → written in the master record → a checker turns the standing order into a count order, the count order into stall spaces → the allocation officer picks a hall for each → that hall's resident manager sees a new space in its name and has the stall desk set it up → it writes back how it went. Two accidents: the office goes down (stalls keep serving, but nothing new, nothing replaced); a hall goes quiet (after about fifty seconds the checkers mark it, and around six minutes later fresh stalls appear in other halls; a stall is never carried). Then a planned closing: the hall's entrance closed to new stalls, stalls moved out one by one, the entrance reopened. Some stalls must be in every hall and stay put. A rule on the wall: "kam se kam teen stalls hamesha khuli". When the rule is too strict, the move gets stuck and the entrance stays closed.]**

**(Voiceover):**
Coordinator ka ek daftar hai, aur har hall mein uska ek aadmi. Daftar mein ek reception hai, jahan har hukm aata hai. Ek master record, jisme poori sachchai likhi hai: kitni stalls chahiye, kitni chal rahi hain. Ek allocation officer, jo har nayi stall space ke liye hall chunta hai. Aur floor checkers, har ek ek kism ke hukm par nazar rakhta hai. Ek liaison bhi hai, jo landlord se darwaze aur storerooms ke liye baat karta hai. Niyam: sab sirf reception se baat karte hain, master record ko koi seedha nahi chhoota. Har hall mein ek resident manager, jo us hall ki stall spaces ki list leta hai aur stall desk se stall lagwata hai. Aur ek extension switchboard. Coordinator seedha stall nahi, stall space chalata hai: ek stall, ya ek tight jodi jo ek address aur ek stock-folder share karti hai. Ek hukm ka safar: reception, master record, checkers hukm ko ginti mein aur ginti ko spaces mein badalte hain, allocation officer hall chunta hai, aur us hall ka resident manager stall lagwa kar wapas likhta hai. Do haadse alag hain. Daftar band ho to chalti stalls chalti rehti hain, par kuch naya nahi, aur band stall ki jagah koi nahi. Koi hall chup ho jaaye to lagbhag pachaas second mein checkers use nishaan lagate hain, aur kuch minute baad doosre halls mein nayi stalls lagti hain. Stall kabhi utha kar nahi le jaayi jaati. Aur jab aap khud hall band karna chaho: pehle entrance band, phir stalls ek ek karke bahar, phir entrance wapas khula. Kuch stalls har hall mein zaroori hain, wo wahin rehti hain. Aur ek niyam: kam se kam teen stalls hamesha khuli. Niyam zyada sakht ho, to hall khaali hi nahi hota. Ab asli naam.

### [02:55 – 03:30] Scene 2: Ab Asli Naam: Control Plane, Node, Pod, Drain
**[VISUAL: A decoder card: the coordinator's office → the control plane; reception → kube-apiserver; master record → etcd; allocation officer → kube-scheduler; floor checkers → controllers in kube-controller-manager; the liaison → cloud-controller-manager; resident manager → kubelet; the hall's stall desk → the container runtime (containerd); extension switchboard → kube-proxy; stall space → a pod; standing order → Deployment; count order → ReplicaSet; the hall gone quiet → node NotReady; closing the entrance → `kubectl cordon`; moving stalls out → `kubectl drain`; reopening → `kubectl uncordon`; stalls that must be in every hall → DaemonSet pods; "at least three open" → a PodDisruptionBudget.]**

**(Voiceover):**
Daftar hai control plane: reception `kube-apiserver`, master record `etcd`, allocation officer `kube-scheduler`, aur floor checkers controllers. Hall hai worker node: resident manager `kubelet`, stall desk container runtime, aur switchboard `kube-proxy`. Stall space hai pod, standing order Deployment, aur ginti ka hukm ReplicaSet. Entrance band karna, stalls bahar, entrance kholna hain `cordon`, `drain` aur `uncordon`, aur "kam se kam teen khuli" hai PodDisruptionBudget.

### [03:30 – 04:55] Scene 3: Control Plane ke Chaar Mukhya Hisse
**[VISUAL: A control-plane box with four parts: kube-apiserver, etcd, kube-scheduler, kube-controller-manager. An optional fifth: cloud-controller-manager. Arrows show everyone talking only to the API server.]**

**(Voiceover):**
Cluster mein do tarah ki machines hain: control plane, jo faisle karta hai, aur worker nodes, jahan pods chalte hain. Jab kuch toote, sabse pehla sawaal yahi hota hai: gadbad control plane mein hai ya node par? Control plane ke chaar mukhya hisse. `kube-apiserver`: kubectl se lekar saare components isi se baat karte hain, aur koi bhi seedha etcd tak nahi jaata. `etcd`: ek key-value database jisme cluster ki poori state rehti hai, kya chahiye aur kya chal raha hai. etcd gaya to cluster andha ho gaya, isliye uska backup sabse zaroori hai, jaise Session 19 mein `JENKINS_HOME` ka. `kube-scheduler`: naye pod ke liye sahi node chunta hai. Aur `kube-controller-manager`: kai controllers ek saath chalte hain, jo desired state ko actual state se milate rehte hain. Cloud par ek `cloud-controller-manager` bhi hota hai, jo cloud ke load balancers aur disks se baat karta hai.

### [04:55 – 05:55] Scene 4: Node ke Hisse aur Pod
**[VISUAL: A worker node with kubelet, a container runtime (containerd), kube-proxy (network rules), and several pods. A pod drawn as a box with one or two containers sharing one IP and one volume.]**

**(Voiceover):**
Har worker node mein teen cheezein. `kubelet`: control plane ka agent, jo us node ke pods ki list leta hai, containers chalwata hai aur API server ko status batata hai. Container runtime, jaise containerd, jo asli mein container chalata hai. Aur `kube-proxy`, jo Services ke network rules sambhalta hai. Kubernetes seedha container nahi chalata, wo pod chalata hai. Ek pod mein ek ya kuch tight containers hote hain, jo ek IP aur storage share karte hain. Pod sabse chhota deployable unit hai, aur asthayi hai: wo mar sakta hai aur naya ban sakta hai. Isliye kabhi pod ke IP par bharosa mat karo.

### [05:55 – 07:10] Scene 5: Ek Deployment ka Safar
**[VISUAL: A flow diagram. `kubectl create deployment` → API server (authenticate, validate) → etcd stores the object → the Deployment controller creates a ReplicaSet → the ReplicaSet controller creates pod objects → scheduler picks a node for each → kubelet on that node tells the runtime to start the container → kubelet reports status back. Each step numbered.]**

**(Voiceover):**
Ek order ka poora safar dekho. Aap `kubectl create deployment` likhte ho. Ek: API server aapko authenticate karta hai, object validate karta hai, aur etcd mein likh deta hai. Do: Deployment controller ek ReplicaSet banata hai, aur ReplicaSet controller pod objects. Teen: scheduler har naye pod ke liye ek node chunta hai, resources dekhkar. Chaar: us node ka kubelet dekhta hai ki uske naam ka ek naya pod hai, aur runtime se container chalwata hai. Paanch: wo status API server ke zariye wapas likhta hai. Ek baat dhyaan dene wali: koi bhi component doosre ko seedha order nahi deta. Sab API server ke raaste baat karte hain. Isi liye debugging mein "kis step par atka?" ka jawab Events se milta hai.

### [07:10 – 10:50] Scene 6: Jab Control Plane ya Node Girta Hai
**[VISUAL: A split picture. Left: the control plane goes down; existing containers keep running but nothing new is scheduled and a dead container is not replaced. Right: a node goes down; the node controller notices the kubelet has stopped reporting and the pods are recreated on other nodes.]**

**(Voiceover):**
Do alag haadse alag asar rakhte hain. Agar control plane gir jaaye, to jo pods chal rahe hain wo chalte rehte hain, kyunki kubelet apna kaam jaanta hai. Par naya pod schedule nahi hota, scaling ruk jaati hai, aur mara hua pod replace nahi hota. Isliye production mein control plane ki kai copies chalti hain, aksar teen, aur managed service mein cloud provider ye sambhalta hai. Agar ek node gir jaaye, to node controller dekhta hai ki kubelet ka status aana band ho gaya, kuch der intezaar karta hai, aur phir us node ke pods ko evict karta hai, aur ReplicaSet doosre nodes par naye pods banata hai. Humne lab mein node band kiya: lagbhag pachaas second baad node NotReady dikha, aur naye pods lagbhag chhe minute baad doosre node par aaye. Tab tak purane pods Running hi dikhte rahe. Ye tabhi chalega jab doosre nodes mein jagah ho, aur nodes alag Availability Zones mein phaile hon, jaise Session 14 mein.

Ab wahi node jab aap khud band karna chahte ho, patching ya reboot ke liye, to haadse ka intezaar mat karo, use tameez se khaali karo. Teen kadam. `kubectl cordon NODE`: node par naye pods schedule nahi honge, par jo chal rahe hain wo wahin rahenge. `kubectl drain NODE`: pods ko ek ek karke evict karo, taaki wo doosre nodes par ban jaayein. `kubectl uncordon NODE`: node phir schedulable. Lab mein teen baatein dikhin. Ek, drain bina flag ke ruk jaata hai kyunki har node par `kindnet` aur `kube-proxy` jaise DaemonSet pods hote hain, to `--ignore-daemonsets` lagana padta hai. Do, jis pod ke peeche koi Deployment nahi, usse `--force` ke saath drain karoge to wo hamesha ke liye delete ho jaata hai, wapas nahi aata. `--force` roz ka flag nahi hai, ye "main ye pod khone ko taiyaar hoon" hai. Teen, `uncordon` pods ko wapas nahi bhejta, wo jahan the wahin rehte hain. Aur ek suraksha: PodDisruptionBudget. Aap likhte ho "kam se kam teen pods hamesha chalte rahein", aur drain ek ek karke chalta hai. Agar budget itna sakht ho ki ek bhi pod hata na sako, to drain atak jaata hai aur node cordoned hi reh jaata hai. Lab mein humne yahi dekha.

### [10:50 – 14:15] Scene 7: Lab: Apne Cluster ke Hisse Dekho
**[VISUAL: Terminal on a running cluster: `kubectl get nodes -o wide`, `kubectl get pods -n kube-system`, highlighting kube-apiserver, etcd, kube-scheduler, kube-controller-manager, coredns, kube-proxy. `kubectl describe node NODE` showing capacity, allocatable, conditions, and non-terminated pods.]**

**(Voiceover):**
Lab. Ye episode agle episode ke cluster ke baad bhi kar sakte ho. `kubectl get nodes -o wide` mein nodes, unka IP aur version. `kubectl get pods -n kube-system` mein control plane aur system ke pods: `kube-apiserver`, `etcd`, `kube-scheduler`, `kube-controller-manager`, `coredns`, `kube-proxy`. `kubectl describe node NODE_NAME` mein capacity, allocatable, conditions, aur node par chalte pods dekho. Allocatable aur capacity ka farq: kuch hissa system ke liye rakha jaata hai, par kind mein dono barabar dikhte hain. Aur kind mein `kindnet` ka bhi ek pod har node par hai, jo network ka plugin hai. GKE jaise managed cluster mein control plane ke pods aapko dikhenge hi nahi, kyunki wo cloud provider ke paas hain. Phir lab guide ka B3b karo: ek node ko `cordon`, phir `drain --ignore-daemonsets`, phir `uncordon`, aur ek PodDisruptionBudget ke saath dekho ki drain kab atakta hai.

### [14:15 – 14:40] Scene 8: Recap aur Bridge
**[VISUAL: A card: "apiserver · etcd · scheduler · controllers | kubelet · runtime · kube-proxy | pod = smallest unit · everyone talks through the API server · cordon, drain, uncordon".]**

**(Voiceover):**
Recap: control plane, node, pod, ek order ka safar, aur node ko surakshit khaali karna. Ab Kubernetes ka sabse bada vichar: aap likho kya chahiye, Kubernetes khud karega. Kahaani mein agla kadam: master record mein likha hukm, aur floor checkers ka chakkar.

---

# 📺 EPISODE 3: Desired State

### [00:00 – 01:55] Scene 1: Likha Hua Hukm (sirf kahaani)
**[VISUAL: A written order in the master record: "housekeeping stalls: 5". Below it the count of what is really open: 4. A floor checker walks a loop: look, compare, fix; a fifth stall appears; the loop goes on. Two ways of instructing: a list of steps ("lagao, phir ek aur, band ho to phir lagao") vs one line of what you want. Each order has a fixed form: which rulebook it follows, what kind of order it is, its name and stickers, what you want; and a last part the coordinator fills in, "abhi kya hai". Stickers on stall spaces: "app: rooms". A checker picks every space with that sticker; a space whose sticker has one wrong letter is quietly left out, and no one complains. Three windows at reception: "sirf naya" (refuses if it already exists), "naya ya badlaav" (remembers what you wrote), "poora badlo" (refuses if it does not exist), and a preview of what would change.]**

**(Voiceover):**
Master record mein ek hukm likha hai: housekeeping stalls, paanch. Asliyat mein chaar khuli hain. Ek floor checker lagataar ek chakkar lagata hai: dekho, milao, sudharo. Paanchvi stall lag jaati hai, aur chakkar chalta rehta hai. Do tareeke se hukm diya ja sakta hai. Kadmon ki list: lagao, phir ek aur, band ho to phir lagao. Ya ek line jisme bas likha ho ki kya chahiye. Coordinator doosra tareeka maanta hai. Har hukm ka ek tay roop hai: kis niyam-pustika ka hai, kis kism ka hukm hai, uska naam aur stickers, aur aap kya chahte ho. Aur ek aakhri hissa jo coordinator khud bharta hai: abhi asliyat kya hai. Stall spaces par stickers lagte hain, jaise "app: rooms", aur checker sticker se spaces chunta hai, naam se nahi. Agar sticker mein ek akshar galat ho, to wo space chupchap chhoot jaati hai, aur koi shikayat bhi nahi karta. Reception par hukm dene ki teen khidkiyan: "sirf naya", jo pehle se ho to mana kar de; "naya ya badlaav", jo yaad rakhe ki aapne kya likha; aur "poora badlo". Aur ek preview: kya badlega, pehle dikhao. Ab asli naam.

### [01:55 – 04:30] Scene 2: Ab Asli Naam: Desired State, Reconciliation, Objects, Labels
**[VISUAL: A decoder card: the written order → desired state (`spec`); what is really open → actual state (`status`); the checker's loop → the reconciliation loop of a controller; list of steps vs one line → imperative vs declarative; the fixed form → `apiVersion`, `kind`, `metadata`, `spec`; the part the coordinator fills → `status`; stickers → labels; picking by sticker → selectors; the three windows → `kubectl create -f`, `apply -f`, `replace -f`; the preview → `kubectl diff -f`.]**

**(Voiceover):**
Likha hukm hai desired state, aur asliyat actual state. Checker ka chakkar hai reconciliation loop. Kadmon ki list imperative hai, ek line declarative. Hukm ka roop hai object ke hisse: `apiVersion`, `kind`, `metadata`, `spec`, aur coordinator ka bhara `status`. Stickers hain labels, aur sticker se chunna selector. Teen khidkiyan hain `create`, `apply` aur `replace`, aur preview `kubectl diff`.

### [04:30 – 05:55] Scene 3: Declarative vs Imperative aur Loop
**[VISUAL: Left: imperative steps "start a container, start another, if one dies start again". Right: declarative file "replicas: 3". A loop in the centre: observe → compare → act → observe.]**

**(Voiceover):**
Kubernetes mein aap batate ho ki aap kya chahte ho, jaise paanch rooms-service pods, aur Kubernetes lagataar use sach banaye rakhta hai. Ise desired state kehte hain, aur jo asli mein chal raha hai use actual state. Imperative mein aap steps batate ho: ye karo, phir ye karo, aur agar wo mare to phir ye karo. Declarative mein aap end result likhte ho: "mujhe rooms-service ke teen pods chahiye." Controllers ek loop chalate hain: dekho abhi kya hai, tulna karo ki kya hona chahiye, farq ho to sudharo. Isi ko reconciliation loop kehte hain. Isi liye ek pod mara to controller dekhta hai ki do hain aur teen chahiye, aur ek naya bana deta hai, bina kisi ke kahe. Ye wahi soch hai jo aage Terraform mein dikhegi: pehle batao ki kya chahiye, phir tool ko farq nikaalne do.

### [05:55 – 06:55] Scene 4: Object ke Chaar Hisse
**[VISUAL: A YAML on screen with four coloured parts: `apiVersion`, `kind`, `metadata` (name, labels, namespace), `spec`. A fifth part, `status`, shown in grey, "written by Kubernetes, not by you". Tools: `kubectl explain pod.spec.containers` and `kubectl api-resources | grep replicaset`.]**

**(Voiceover):**
Kubernetes mein har cheez ek object hai, aur har object ke YAML mein chaar hisse. `apiVersion`: kaun si API ka hissa, jaise pod ke liye `v1` aur Deployment ke liye `apps/v1`. `kind`: object ka type. `metadata`: naam, labels, namespace. `spec`: aap kya chahte ho. Ek paanchva hissa `status` hai, jo Kubernetes khud likhta hai: actual kya hai. Ise aap nahi likhte. Agar kisi kind ka `apiVersion` yaad na ho, to `kubectl api-resources | grep replicaset` batata hai `apps/v1`. Aur har field ka matlab `kubectl explain pod.spec.containers` se built-in milta hai, bina Google kiye. Ye do commands YAML likhte waqt sabse bade dost hain.

### [06:55 – 09:55] Scene 5: Labels aur Selectors
**[VISUAL: Pods with labels `app=rooms` and `tier=web`. A Service and a ReplicaSet each with a selector `app=rooms` pulling in only matching pods. A pod with a mismatched label left out.]**

**(Voiceover):**
Labels chhote key-value tag hain, jaise `app: rooms`. Selector un labels ke zariye objects ko chunta hai. Isi tarah ReplicaSet apne pods ko pehchanta hai, aur Service apne pods ko, naam se nahi, label se. Ye design bahut flexible hai: pods badalte rehte hain, par label wahi rehta hai. Ek chhota jaal bhi hai. Agar selector aur pod ke label mein ek akshar ka bhi farq ho, to Service ya ReplicaSet use dekh hi nahi paata, aur koi error bhi nahi aata. Wo sirf chupchap khaali rehta hai. Isliye "kuch nahi ho raha" wale haalat mein pehle labels mila kar dekho.

### [09:55 – 11:30] Scene 6: create, apply, replace
**[VISUAL: A table. `create -f`: fails if the object exists. `apply -f`: creates or updates, remembers your intent. `replace -f`: swaps the object for the file, fails if it does not exist. `delete -f`: removes what the file describes. A "diff" preview: `kubectl diff -f`.]**

**(Voiceover):**
YAML ko cluster tak pahunchane ke teen tareeke. `kubectl create -f` naya object banata hai, aur wo pehle se ho to error deta hai. `kubectl apply -f` banata bhi hai aur update bhi karta hai, aur ye aapke likhe hue ko yaad rakhta hai, isliye roz ke kaam ke liye wahi sahi hai. `kubectl replace -f` purane object ko file se badal deta hai, aur object na ho to fail hota hai. Hatane ke liye `kubectl delete -f file.yaml`, jo wahi object hatata hai jo file mein likha hai. Aur kuch badalne se pehle `kubectl diff -f file.yaml` dikha deta hai ki kya badlega. File Git repo mein hogi, aur badlaav pull request se, jaise Session 17 ki Jenkinsfile. Field ka matlab bhool jao to `kubectl explain pod.spec.containers` cluster se seedha batata hai, aur `kubectl api-resources` har object ka naam aur short form, jaise `po`, `deploy`, `svc`. Ye dono commands lab aur interview, dono mein kaam aate hain.

### [11:30 – 14:35] Scene 7: Lab: Pod Mara, Naya Aaya
**[VISUAL: `kubectl create deployment rooms --image=nginx:alpine --replicas=3`; `kubectl get pods -w` in one terminal; `kubectl delete pod POD` in another; a new pod appears within seconds. Then `kubectl scale deployment rooms --replicas=5` and `kubectl get deployment rooms`.]**

**(Voiceover):**
Lab. `kubectl create deployment rooms --image=nginx:alpine --replicas=3`. Ek terminal mein `kubectl get pods -w` chalaye rakho. Doosre mein ek pod ka naam lekar `kubectl delete pod POD_NAME`. Dekho: ek pod Terminating hota hai, ek naya Pending se Running hota hai, aur total teen hi rehte hain. Ye self-healing hai, aur ye wahi loop hai jo abhi samjha. Ab `kubectl scale deployment rooms --replicas=5` aur dekho ki do aur aaye. Phir pod ke labels dekhne ke liye `kubectl get pods --show-labels`, aur ek pod ka label `kubectl label pod POD app=other --overwrite` se badlo: ReplicaSet use apna maanna chhod dega, aur ek naya bana dega. Safai: `kubectl delete deployment rooms`.

### [14:35 – 14:55] Scene 8: Recap aur Bridge
**[VISUAL: A card: "desired vs actual · observe, compare, act · apiVersion / kind / metadata / spec (+ status) · labels and selectors · apply for daily use · diff before apply".]**

**(Voiceover):**
Recap: desired state, objects, labels, aur create, apply, replace. Ab apna cluster banate hain, aur kubectl se pehla pod chalate hain. Kahaani mein agla kadam: reception ka remote, aur pehli stall space.

---

# 📺 EPISODE 4: kubectl aur Pehla Pod

### [00:00 – 01:40] Scene 1: Reception ka Remote (sirf kahaani)
**[VISUAL: A remote in your hand that talks only to the coordinator's reception. A small card inside it lists three expos you can dial: "practice", "staging", "production". A red warning: the practice clean-up order sent to the production expo. A practice expo set up on your own laptop. The first stall space three ways: a direct order; an order drafted on paper but not handed in, then edited; and the edited order handed in. Reading a space: which hall it is in, how many stalls it holds, how many of them are open ("1 of 2"), which designs. The space's diary at the bottom of its file: what happened, when, and who said so. Only a few things on a placed space can be changed in place, such as which design its stall uses.]**

**(Voiceover):**
Aapke haath mein ek remote hai, jo sirf coordinator ki reception se baat karta hai. Remote ke andar ek card hai, jisme kai expos ke number hain: practice, staging, production. Sabse bada haadsa: practice wala safai ka hukm galti se production expo ko chala jaana. Isliye hukm se pehle dekho ki abhi kaun sa number laga hai. Seekhne ke liye ek practice expo apne laptop par hi lag jaata hai. Pehli stall space teen tareeke se: seedha hukm; ya hukm kaagaz par likhwao par reception ko mat do, phir use sudharo; aur sudhara hua hukm do. Space ko padhna seekho: kis hall mein hai, usme kitni stalls hain, unme se kitni khuli hain, jaise "do mein se ek", aur kaun se designs. Aur space ki file ke neeche uski diary: kya hua, kab hua, aur kisne bataya. Kuch gadbad ho, to pehle diary. Aur yaad rakho, lagi hui space mein bas kuch hi cheezein badal sakti hain, jaise stall ka design. Ab asli naam.

### [01:40 – 02:05] Scene 2: Ab Asli Naam: kubectl, Context, kind, Dry-run, READY, Events
**[VISUAL: A decoder card: the remote → `kubectl`; the card of expos → `~/.kube/config` with contexts; which number is dialled → `kubectl config current-context`; the practice expo on a laptop → kind, minikube or Docker Desktop Kubernetes; a direct order → `kubectl run`; an order drafted on paper → `--dry-run=client -o yaml`; handing it in → `kubectl apply -f`; "1 of 2 open" → the READY column; the space's file → `kubectl describe pod`; its diary → Events; changing the design in place → editing the image with `apply` or `kubectl edit`.]**

**(Voiceover):**
Remote hai `kubectl`, aur expos ka card hai `~/.kube/config` ke contexts. Laga hua number hai `current-context`. Practice expo hai kind, minikube ya Docker Desktop. Kaagaz par hukm hai `--dry-run=client -o yaml`. "Do mein se ek" hai READY column, aur space ki diary hai Events.

### [02:05 – 02:55] Scene 3: Cluster ka Remote: kubectl aur Context
**[VISUAL: `kubectl` pointing at a cluster. A file `~/.kube/config` with three contexts: `kind-lab`, `gke-staging`, `eks-prod`. A red label on the wrong context.]**

**(Voiceover):**
`kubectl` API server se baat karta hai, aur kis cluster se baat karni hai, ye `~/.kube/config` mein likha hota hai, jisme kai contexts ho sakte hain: ek lab ka, ek staging ka, ek production ka. Sabse aam disaster: production ke context par lab wali delete command chal jaana. Isliye command chalane se pehle context dekho: `kubectl config current-context`. Aur ek achhi aadat: production context ke naam ko lal rang ke prompt mein dikhao, aur `kubectl config use-context` se jaan boojh kar badlo.

### [02:55 – 03:55] Scene 4: Local Cluster aur Command ka Pattern
**[VISUAL: Local cluster options in a row: kind, minikube, Docker Desktop Kubernetes, k3d. A commands list: `get`, `describe`, `logs`, `exec -it`, `apply -f`, `delete`, `explain`, `-o wide`, `-o yaml`, `-n`.]**

**(Voiceover):**
Seekhne ke liye local cluster banate hain: kind, minikube, ya Docker Desktop ka Kubernetes. Commands ka pattern aasan hai. `kubectl get` list dikhata hai. `describe` ek object ki poori detail aur sabse neeche Events. `logs` container ke logs. `exec -it` andar jaane ke liye. `apply -f` YAML se banane ya badalne ke liye, aur `delete`. `-o wide` extra columns, `-o yaml` poora object, aur `-n` namespace ke liye. Ye pattern har resource par ek jaisa chalta hai: `kubectl get pods`, `get deployments`, `get services`. Aur `kubectl get all` ek namespace ki badi cheezein ek saath dikhata hai.

### [03:55 – 04:55] Scene 5: Pehla Pod: Teen Tareeke
**[VISUAL: Three ways side by side. 1: `kubectl run rooms --image=nginx:alpine`. 2: `kubectl run rooms --image=nginx:alpine --dry-run=client -o yaml > rooms-pod.yaml`. 3: the YAML opened, edited, then `kubectl apply -f rooms-pod.yaml`. A note: "dry-run=client builds the object but does not create it".]**

**(Voiceover):**
Pod banane ke teen tareeke. Seedha: `kubectl run rooms --image=nginx:alpine`, jahan `rooms` pod ka naam aur `--image` container image. Doosra: YAML haath se likhne ki jagah kubectl se banwao: `kubectl run rooms --image=nginx:alpine --dry-run=client -o yaml > rooms-pod.yaml`. `--dry-run=client` object banata hai par cluster mein rakhta nahi, aur `-o yaml` use YAML mein likhta hai. Teesra: us file ko kholo, jo badalna ho badlo, aur `kubectl apply -f rooms-pod.yaml`. YAML file ko manifest bhi kehte hain. Ye dry-run wali trick roz kaam aati hai, kyunki khaali page se YAML likhne se behtar hai ki kubectl ka likha hua dhancha badlo.

### [04:55 – 06:10] Scene 6: Pod ko Padhna: describe aur READY
**[VISUAL: `kubectl get pods -o wide` with columns NAME, READY, STATUS, RESTARTS, AGE, IP, NODE. A pod with READY `1/2`. A table: "Which node?" → NODE column; "How many containers?" → `Containers:`; "Which images?" → `Image:`; "State of container X?" → `State:`; "Why in error?" → Events at the bottom.]**

**(Voiceover):**
`kubectl get pods -o wide` ke columns: NAME, READY, STATUS, RESTARTS, AGE, IP aur NODE. NODE column batata hai ki pod kis node par hai, aur sabse tez tareeka wahi hai. READY mein `x/y` hota hai: y pod ke andar kitne containers hain, aur x mein se kitne ready hain. Matlab `1/2` ka arth hai ki pod mein do containers hain aur ek hi ready hai. READY pods ki ginti nahi hai. Ab `kubectl describe pod rooms`: usme image, state, mounts, conditions, aur sabse neeche Events ki table: Type, Reason, Age, From, Message. Kuch galat ho to pehle wahi dekho. Kaun sa node, kitne containers, kaun si images, kis container ki kya state, aur kyun error: in paanch sawaalon ke jawab describe mein hain.

### [06:10 – 07:15] Scene 7: Pod Badalna aur Hatana
**[VISUAL: A diff of the YAML changing `image: nginx:alpine` to `image: nginx:1.27-alpine`, then `kubectl apply -f rooms-pod.yaml`. A second panel: `kubectl edit pod rooms` opens an editor and prints `pod/rooms edited`. A note: "only a few pod fields can change in place, such as the image".]**

**(Voiceover):**
Pod ka image badalne ke do tareeke. Ek: YAML mein image ka naam badlo aur `kubectl apply -f rooms-pod.yaml`. Do: chalte object ko seedha badlo, `kubectl edit pod rooms`, jo pod ka YAML kholta hai, aur save karne par `pod/rooms edited` likhta hai. Dhyaan: ek chalte pod mein sirf kuch hi fields badal sakte hain, jaise image. Baaki ke liye pod ko hatana aur dobara banana padta hai. Isiliye asli kaam mein hum pod ko seedha nahi, Deployment ke zariye chalate hain, jo agle session mein aayega: wo image badalne par khud naya pod banata hai aur purana hatata hai. Hatane ke liye `kubectl delete pod rooms`.

### [07:15 – 10:35] Scene 8: Lab: Cluster Banao aur Pehla Pod Chalao
**[VISUAL: `kind create cluster --name lab`, `kubectl config current-context`, `kubectl get nodes`, `docker build -t rooms:slim .`, `kind load docker-image rooms:slim --name lab`, a pod YAML with `imagePullPolicy: IfNotPresent`, `kubectl apply`, `kubectl port-forward pod/rooms 8080:5000`, `curl localhost:8080/health`.]**

**(Voiceover):**
Lab. `kind create cluster --name lab`, ya `minikube start`, ya Docker Desktop mein Kubernetes on karo. `kubectl config current-context` se pakka karo ki aap lab cluster par ho. `kubectl get nodes` mein Ready dekho. Ab Session 22 ki `rooms:slim` image lo. Local cluster ko usse dene ke liye `kind load docker-image rooms:slim --name lab`, ya minikube mein `minikube image load rooms:slim`. Pod YAML `kubectl run rooms --image=rooms:slim --dry-run=client -o yaml` se banao, usme `imagePullPolicy: IfNotPresent` jodo, aur `kubectl apply -f`. Ek jaal: tag `latest` ho to Kubernetes har baar registry se pull karna chahta hai, aur local image milti nahi. Phir `kubectl port-forward pod/rooms 8080:5000` aur dusre terminal mein `curl localhost:8080/health`. `describe` ke Events mein pod ki poori kahani padho. Safai: `kubectl delete pod rooms`, aur cluster band: `kind delete cluster --name lab`.

### [10:35 – 11:05] Scene 9: Recap aur Bridge
**[VISUAL: A card: "check the context · kind / minikube / Docker Desktop · run, dry-run → YAML, apply · READY = ready containers / total containers · describe → Events at the bottom · image is one of few editable fields".]**

**(Voiceover):**
Recap: kubectl, local cluster, pehla pod, aur describe ke sawaal. Par pod akela asthayi hai. Agle session mein asli workloads: pod ki sehat aur exit code, Deployments, Services, namespaces, aur cloud par GKE. Kahaani mein agla kadam: standing order, extension number, aur landlord ka chalaya coordinator.

---

# 📎 Student handout: Session 23 cheat sheet
*Not spoken. Shown on screen at the end, or given as a download.*

| Cheez | Yaad rakho |
|---|---|
| Kubernetes ke kaam | Scheduling, self-healing, scaling, rolling update, discovery, config |
| Docker / Compose / K8s | Ek container / ek host par kai / kai nodes ka cluster |
| Control plane | apiserver, etcd, scheduler, controller-manager |
| Node | kubelet, container runtime, kube-proxy |
| Pod | Sabse chhota unit; ek ya kuch tight containers; asthayi; IP par bharosa nahi |
| Control plane gir jaye | Chalte pods chalte hain; naya kuch nahi, mara wapas nahi |
| Node gir jaye | ~50 s NotReady; pods ~6 min baad doosre node par |
| Maintenance | `cordon`, `drain --ignore-daemonsets`, `uncordon`; PDB drain rok sakta hai |
| Desired vs actual | Likho kya chahiye; loop farq mitata hai |
| Object | `apiVersion`, `kind`, `metadata`, `spec` (+ `status`) |
| YAML ki madad | `kubectl explain`, `kubectl api-resources \| grep <kind>` |
| Labels | Selector se chuno; ek akshar ka farq = chupchap khaali |
| create / apply / replace | Naya / banao ya badlo (roz) / file se badlo |
| Pehle dekho | `kubectl diff -f`; `current-context` |
| Pod banana | `kubectl run <naam> --image=<image>`; `--dry-run=client -o yaml > file` |
| READY | Ready containers / kul containers pod mein, pods ki ginti nahi |
| `describe` | Image, state, conditions; neeche Events |
| Pod badalna | `apply` ya `kubectl edit pod`; kuch hi fields badalte hain |
| Local image | `kind load docker-image` / `minikube image load`; `imagePullPolicy` |
| Safai | `kubectl delete`, `kind delete cluster` |

**Kahaani se asli naam (notebook ke liye):**

| Kahaani | Asli naam |
|---|---|
| Expo coordinator | Kubernetes |
| Coordinator ke under saare halls, ek hall | Cluster, node |
| Coordinator ka daftar | Control plane |
| Reception, master record | kube-apiserver, etcd |
| Allocation officer, floor checkers | kube-scheduler, controllers |
| Landlord se baat karne wala liaison | cloud-controller-manager |
| Resident manager, hall ki stall desk, extension switchboard | kubelet, container runtime, kube-proxy |
| Stall space | Pod |
| Standing order, ginti ka hukm | Deployment, ReplicaSet |
| Har hall mein zaroori stall | DaemonSet pod |
| Entrance band, stalls bahar, entrance khula | `cordon`, `drain`, `uncordon` |
| Kam se kam khuli stalls ka niyam | PodDisruptionBudget |
| Likha hukm, asliyat | Desired state (`spec`), actual state (`status`) |
| Checker ka chakkar | Reconciliation loop |
| Stickers, sticker se chunna | Labels, selectors |
| Reception ki teen khidkiyan, preview | `create`, `apply`, `replace`; `diff` |
| Reception ka remote, expos ka card | `kubectl`, kubeconfig contexts |
| Practice expo | kind, minikube, Docker Desktop |
| Kaagaz par hukm | `--dry-run=client -o yaml` |
| Space ki diary | Events |
| Landlord ka chalaya daftar | GKE, EKS, AKS |
