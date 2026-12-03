# ✍️ 02: SCRIPT — SESSION-25: Microservices on Kubernetes
### *DevOps with AI: Build, Ship, Fix — Original Hinglish Script (Faceless Production Edition)*
*Rules: 3s visual hook + promise + course story (Atithi Hotels) + hands-on lab in every episode + binge bridge. Topic map: `SYLLABUS_BLUEPRINT.md` (original wording). Story words: `ANALOGY_STORY.md` (version 2). Story scenes use story words only; real names come in a separate "Ab asli naam" scene; teaching and lab scenes use real names only. Author's class notes: `K8s-Handwritten-Notes.md` (applied as in `NOTES_INTEGRATION_MAP_LINUX_K8S.md` section 2).*

## 🎯 Production Metadata
- **Script ID:** `DEVOPS-S25`
- **Story version:** v2 (2026-12-03). Docker and Kubernetes module roll-out.
- **Focus:** Monolith vs microservices and the cost, one service per team and per data store, 12-factor basics, ConfigMap and Secret, resource requests and limits, ResourceQuota and LimitRange, probes, service-to-service calls (DNS, timeouts, retries), persistent storage (PV, access modes, reclaim policy, PVC rules and statuses, expansion, StorageClass, StatefulSet), Ingress and the controller, NetworkPolicy, RBAC and ServiceAccounts, Helm, troubleshooting table
- **Builds on:** Session 10 (EBS), Session 13 (RDS, Secrets Manager), Session 14 (private subnets), Session 19 and 20 (secrets), Session 21 and 22 (volumes, `rooms-service` image, health check), Session 23 and 24 (objects, pods, Deployments, namespaces, Services)
- **Story position:** Zoom level 3, head office and the expo. Atithi ab ek poora expo chalata hai: kai chhoti stalls, har ek ek hotel service, jo ek doosre ko extension number se bulati hain. Grand entrance par concierge, records stall ke liye storeroom, aur har section ke liye table space aur bijli ka budget.
- **Story words introduced:** ek badi stall jo sab kare (monolith), chhoti stalls ka expo (microservices), notice board (ConfigMap), dhaka hua notice (Secret: dhaka hai, taala nahi), landlord ki tijori (a cloud secret manager), stall ki tay table space aur bijli (requests and limits), har stall ka allowance (LimitRange), section ka budget (ResourceQuota), "open" sign (readiness probe), resident manager ki dastak (liveness probe), dheere khulne wali stall ka sabr (startup probe), storeroom (PersistentVolume), storeroom ka maang-patra (PersistentVolumeClaim), storeroom types ki list (StorageClass), tay naam wali stalls (StatefulSet), concierge aur uski desk ka staff (Ingress, Ingress controller), intercom ke niyam (NetworkPolicy), stall ka pehchaan badge aur coordinator ki permission list (ServiceAccount, Role, RoleBinding), franchise kit aur settings form (Helm chart, values). Expo coordinator, stall space, standing order, extension number, sections Session 23 aur 24 se.
- **Lab project:** Atithi's microservices in the `atithi` namespace: `web`, `rooms-service` and `bookings-service` with a ConfigMap, a Secret, a quota, probes, an Ingress, a volume for the database, and a rule that only `bookings-service` may reach the database.
- **Cost rule:** local clusters cost nothing. On a cloud cluster the load balancer behind an Ingress, disks behind a volume claim and the cluster itself are billed until deleted. Delete claims and the cluster at the end.
- **Episodes:**
  - Episode 1: Monolith se Microservices Tak
  - Episode 2: ConfigMap, Secret, Resources aur Probes
  - Episode 3: Storage: PV, PVC aur StorageClass
  - Episode 4: Ingress, NetworkPolicy, RBAC aur Helm

---

# 📺 EPISODE 1: Monolith se Microservices Tak

### [00:00 – 01:40] Scene 1: Ek Badi Stall, Ek Galti (sirf kahaani)
**[VISUAL: One giant stall doing everything: housekeeping, reservations, billing, photos, notifications. The billing corner leaks and the whole stall closes; guests cannot even see the rooms. Next frame: a hotel's real layout, an expo of small stalls, one per service: housekeeping, reservations, billing, the front-desk screen. Billing closes, and rooms are still being booked. A scale: plus, each stall can change its design on its own day, only the busy stall gets copies, one team per stall; minus, stalls now phone each other and a call can be slow or fail, a guest's request passes through several stalls, the records are in several places. Each stall keeps its own records; nobody reads another stall's ledger, they phone the stall. Three stall habits: settings from outside, the logbook kept open at the counter, nothing kept only in the worker's head.]**

**(Voiceover):**
Atithi ki booking site ab ek hi badi stall hai, jo sab kuch karti hai: housekeeping, reservations, billing, photos, notifications. Billing ke kone mein ek leak hua, aur poori stall band, rooms ki list bhi. Hotel mein aisa nahi hota. Reservations desk, housekeeping, restaurant, billing, sab alag. Billing counter band ho, to bhi kamre book hote hain. Isliye ek expo: chhoti chhoti stalls, har ek ek hotel service. Faayde: har stall apne din design badle, sirf busy stall ki copies, ek team ek stall. Keemat bhi hai: stalls ab ek doosre ko phone karti hain, aur call dheemi ya fail ho sakti hai, ek guest ki request kai stalls se guzarti hai, aur records kai jagah. Har stall apne records khud rakhti hai: koi doosri stall ka ledger seedha nahi padhta, phone karke poochhta hai. Aur teen aadatein: settings bahar se, logbook counter par khula, aur kuch bhi sirf kaarigar ke dimaag mein nahi. Chhoti team ke liye ek achhi badi stall bhi theek hai. Ab asli naam.

### [01:40 – 02:15] Scene 2: Ab Asli Naam: Monolith, Microservices, 12-factor
**[VISUAL: A decoder card: one giant stall → a monolith; an expo of small stalls → microservices; one stall per hotel service → split by business capability (`rooms-service` = housekeeping, `bookings-service` = reservations, payments = billing, `web` = the front-desk screen); phoning another stall → a network call between services; each stall's own records → a database per service; settings from outside → config from the environment; the open logbook at the counter → logs to stdout; nothing only in the worker's head → stateless processes (12-factor).]**

**(Voiceover):**
Ek badi stall hai monolith, aur chhoti stalls ka expo microservices. Ek stall ek hotel service: business capability ke hisaab se baantna. Doosri stall ko phone hai network call. Har stall ke apne records: har service ka apna data store. Aur teen aadatein 12-factor ke niyam hain: config environment se, logs stdout par, aur stateless process.

### [02:15 – 03:30] Scene 3: Faayde aur Keemat
**[VISUAL: A balanced scale. Plus: independent releases, scale only what is busy, one team owns one service, a failure stays small. Minus: calls over the network that can fail or be slow, debugging across many services, data in many places, more to operate.]**

**(Voiceover):**
Atithi ki booking site ek hi bade program mein ho, aur payment ke code mein memory leak aaye, to poori site girti hai. Microservices ka vichar: site ko aise todo ki ek gire to baaki chalein. Faayde. Har service alag release hoti hai. Jo zyada busy hai use alag scale karo: sale mein sirf bookings-service. Ek team, ek service, aur ek ki galti chhoti rehti hai. Keemat. Jo function call tha, ab network call hai: dheema, aur fail ho sakta hai. Request kai services se guzarti hai, to debugging kai jagah, aur data kai databases mein. Chalane ko bahut zyada cheezein. Isliye chhoti team ke liye pehle ek achha monolith bhi theek hai. Microservices tab lo jab team aur scale ki zaroorat ho, "kyunki sab karte hain" isliye nahi.

### [03:30 – 04:05] Scene 4: Kahan Todo: Business ke Hisaab se
**[VISUAL: A boundary drawn around business capabilities: Rooms, Bookings, Payments, Photos, Notifications. A wrong split drawn by technical layer (UI, logic, database) crossed out. Each service owns its own data store.]**

**(Voiceover):**
Kahan todein? Business ke hisaab se: rooms, bookings, payments, photos, notifications. Technical layers ke hisaab se nahi, jaise ek UI service, ek logic, ek database. Har service apna data khud rakhti hai, aur doosre ka database seedha nahi padhti: baat service ke API ke raaste hoti hai. Ek ka schema badle to doosre nahi tootte.

### [04:05 – 05:00] Scene 5: Atithi ki Services
**[VISUAL: An architecture. Guest → Ingress → `web` → `rooms-service` and `bookings-service`. `bookings-service` → Postgres. `rooms-service` → photos in S3. Each service in its own Deployment and Service, all in one namespace named `atithi`. A table: Service, Port, Depends on, Stateful?]**

**(Voiceover):**
Is session ka project: Atithi ki services, `atithi` namespace mein. `web`, jo guests ko page dikhata hai. `rooms-service`, jo kamron ki list deta hai, aur photos Session 12 ke S3 se. `bookings-service`, jo bookings likhta hai, aur data ke liye Postgres. Har ek apna Deployment aur apna Service. Kuch services stateless hain, jaise web aur rooms. Ek stateful hai: Postgres, jise persistent storage chahiye. Production mein database Session 13 ke RDS mein hota hai; seekhne ke liye hum ek chhota Postgres cluster ke andar chalayenge, taaki storage dikhe. Sabke upar Ingress.

### [05:00 – 05:50] Scene 6: 12-Factor ke Teen Niyam
**[VISUAL: A checklist next to each service: "config comes from the environment", "logs go to stdout", "no state kept in the process". A container whose log goes to a file inside the container, crossed out.]**

**(Voiceover):**
Containers Kubernetes par achhi tarah tab chalte hain jab teen niyam pakke hon, jinhe 12-factor soch kehte hain. Ek: config environment se aaye, image ke andar nahi. Do: logs stdout par jaayein, kisi file mein nahi, taaki `kubectl logs` aur logging tools unhe utha sakein. Teen: process stateless ho, yaani koi bhi container mar kar dobara ban sake bina kuch khoye. Tab Kubernetes unka poora faayda uthata hai: ek pod hatao, dusra aa jaata hai, aur guest ko pata bhi nahi chalta.

### [05:50 – 09:00] Scene 7: Lab: Services ko Pehchano
**[VISUAL: A worksheet with five rows (web, rooms, bookings, payments, notifications) and four columns: port, depends on, stateful, what breaks if it is down. A check against each of the three 12-factor rules.]**

**(Voiceover):**
Is session ka ticket, ATITHI-025. Mrs. Mehta kehti hain: "Sale wale din bhi site chalni chahiye, aur koi booking gum nahi honi chahiye." Done when: web, rooms aur bookings ek saath chalein aur naam se ek doosre ko dhundhein, database ka data pod delete ke baad bhi rahe, ek galat service poore cluster ko na khaye, aur sirf bookings hi database tak pahunche. Lab, design ka exercise. Paanch services ke liye ek table banao: naam, port, kis par nirbhar, stateful ya nahi, aur ye gir jaaye to kya tootega. Jaise bookings-service ko Postgres chahiye aur wo stateful hai. Payments gire to bookings ko "baad mein payment" ka raasta chahiye. Phir har service par 12-factor ke teen niyam check karo.

### [09:00 – 09:20] Scene 8: Recap aur Bridge
**[VISUAL: A card: "split by business, not by layer · each service owns its data · cost = distributed complexity · config in env, logs to stdout, stateless".]**

**(Voiceover):**
Recap: microservices ka vichar aur uski keemat. Ab asli kaam: har service ko config, secrets aur resources dena. Kahaani mein agla kadam: notice board, dhaka hua notice, aur section ka budget.

---

# 📺 EPISODE 2: ConfigMap, Secret, Resources aur Probes

### [00:00 – 02:20] Scene 1: Ek Design, Teen Section (sirf kahaani)
**[VISUAL: One stall design used in the dev, staging and production sections, with settings pinned on a notice board beside each stall. A password is on a covered notice: the cover hides it from a glance but is not a lock; anyone allowed to lift it can read it. A better way: the value stays in the landlord's safe, and only a stall wearing the right identity badge can fetch it. Settings are read when a stall opens; a changed notice is seen only after the stall is set up again. Each stall gets an allotted table space and power: the space is reserved, the power has a ceiling; a stall that wants more power is slowed down, a stall that grabs more table space than allowed is shut by the hall's control office. Each section has a total budget, and each stall a default allowance; when the budget is used up, a new stall space is not even created. Three checks on each stall: the "open" sign goes on only when the counter is ready; the resident manager knocks regularly and restarts a stall that does not answer; a slow-opening stall gets patience first. A light knock, not a phone call to the records stall. Stalls phone each other by extension; every call has a time limit, a short retry, and a clear "baad mein" answer when a stall is down.]**

**(Voiceover):**
Dev, staging aur production ke liye alag alag design banana galat tareeka hai. Ek hi design, aur settings bahar se, har stall ke bagal mein ek notice board par. Password ek dhake hue notice par: dhakkan sirf nazar se bachata hai, taala nahi hai, jise uthane ki ijaazat ho wo padh leta hai. Behtar: value landlord ki tijori mein, aur sirf sahi pehchaan badge wali stall use mangwa sake. Ek jaal: stall khulte waqt hi settings padhti hai, notice badla to stall dobara lagane par hi dikhega. Har stall ki table space aur bijli tay hai: jagah reserve hoti hai, bijli ki ek hadd. Zyada bijli maange to stall dheemi kar di jaati hai, aur tay se zyada table space le to hall ka control office stall band kar deta hai. Har section ka ek kul budget, aur har stall ka ek default allowance. Budget khatam, to nayi stall space banti hi nahi. Har stall par teen jaanch. "Open" sign tabhi jalta hai jab counter taiyaar ho. Resident manager baar baar dastak deta hai, aur jawab na mile to stall dobara chalu. Aur dheere khulne wali stall ko pehle sabr. Dastak halki ho, records stall ko phone karke nahi. Aur stalls ek doosre ko extension se phone karti hain: har call ki samay-seema, thoda ruk kar dobara koshish, aur stall band ho to saaf jawab, "baad mein". Ab asli naam.

### [02:20 – 02:50] Scene 2: Ab Asli Naam: ConfigMap, Secret, Resources, Quota, Probes
**[VISUAL: A decoder card: the notice board → a ConfigMap; the covered notice → a Secret (base64 encoding, not encryption); the landlord's safe and the identity badge → a cloud secret manager read by an allowed ServiceAccount; read on opening → environment variables are read at container start (`kubectl rollout restart`); table space and power → `requests` and `limits`; slowed down → CPU throttling; shut by the control office → OOMKilled, exit 137; the section's budget → ResourceQuota; each stall's default allowance → LimitRange; "not even created" → `FailedCreate ... exceeded quota`; the "open" sign → readiness probe; the resident manager's knock → liveness probe (kubelet restarts the container); patience → startup probe; phoning by extension with a time limit → DNS name, timeouts, retries with backoff, idempotency.]**

**(Voiceover):**
Notice board hai ConfigMap, aur dhaka hua notice Secret, jo base64 hai, encryption nahi. Landlord ki tijori hai cloud ka secret manager. Table space aur bijli hain `requests` aur `limits`. Section ka budget hai ResourceQuota, aur stall ka allowance LimitRange. "Open" sign hai readiness probe, dastak liveness probe, aur sabr startup probe.

### [02:50 – 04:30] Scene 3: ConfigMap aur Secret
**[VISUAL: A ConfigMap `rooms-config` with `APP_MODE: production` and `ROOMS_PER_PAGE: "20"`. A Secret `bookings-db` with a base64 value. A pod using `envFrom` and a mounted file. A red tag on the Secret: "base64 is encoding, not encryption".]**

**(Voiceover):**
Ek hi image, aur settings bahar se. ConfigMap mein aam settings: `APP_MODE`, ya page par kitne rooms. Secret mein sensitive cheezein, jaise database password. Bahut zaroori: Secret ki value base64 mein hoti hai, jo sirf encoding hai, encryption nahi. Isliye RBAC se access seemit karo, cluster mein secrets ka encryption on rakho, aur bade systems mein cloud ka secret manager, jaise Session 13 mein Secrets Manager. Aur Secret ka YAML kabhi Git repo mein plain mat daalo, jaise Session 20 ke leak ki kahani. Asli production ka tareeka: value Kubernetes ke bahar, Secret Manager mein rakho, aur sirf wahi service account use padh sake jise ijaazat ho. GKE par humne ye test kiya: ijaazat wale pod ko file mein value mili, bina ijaazat wala pod ContainerCreating mein atka raha, aur Kubernetes mein uske liye koi Secret object bana hi nahi. Ek baat dhyaan rakhna: naya version daalne par chalte pod ko wo apne aap nahi dikhta, pod restart karne par latest value mili.

### [04:30 – 05:20] Scene 4: Config Badla, Pod ko Pata Nahi
**[VISUAL: A ConfigMap changed with `kubectl edit`. A pod using the value through an environment variable still shows the old value. A mounted file shows the new value after a short delay. A fix: `kubectl rollout restart deployment/rooms`.]**

**(Voiceover):**
Ek jaal: ConfigMap badal diya, par chalte container ko wahi purani value dikhti hai. Environment variables container ke start hote waqt padhe jaate hain, isliye un mein badlaav tab tak nahi dikhta jab tak pod dobara na bane. Mounted file ke roop mein diya ho to kuch der mein file badal jaati hai, par app ko use phir se padhna aana chahiye. Roz ka hal: `kubectl rollout restart deployment/rooms`, jo rolling update ki tarah pods ko ek ek karke dobara banata hai.

### [05:20 – 06:20] Scene 5: Requests aur Limits
**[VISUAL: A container spec with `requests: cpu 100m, memory 128Mi` and `limits: cpu 500m, memory 256Mi`. A node with a fixed capacity; requests reserve space, limits are the ceiling. CPU past the limit is throttled; memory past the limit is killed with exit code 137.]**

**(Voiceover):**
Har container ke do aankde. Request: kam se kam kitna chahiye, aur scheduler isi ke hisaab se node chunta hai. Limit: upar ki hadd. CPU limit paar karne par container ko dheema kiya jaata hai, throttle. Memory limit paar karne par kernel ka OOM killer process ko maar deta hai, OOMKilled, exit code 137, jo humne Session 24 mein dekha. CPU ki ikai milli-core hai: `100m` ka matlab ek core ka dasva hissa. Request na ho to HPA ko kuch pata nahi chalta, aur node ki planning bhi andhi. Isliye har container par request zaroor likho.

### [06:20 – 07:25] Scene 6: LimitRange aur ResourceQuota
**[VISUAL: Two panels. LimitRange: per-container defaults (default limit cpu 500m, memory 512Mi; default request cpu 200m, memory 256Mi). ResourceQuota: a total for the namespace: requests.cpu 4, requests.memory 8Gi, limits.cpu 10, limits.memory 16Gi, pods 10. A table "applies to / controls".]**

**(Voiceover):**
Do object, jinhe log mila dete hain. ResourceQuota poore namespace ka total budget hai: sab pods milakar kitna CPU, memory aur kitne pods. Notes ki misaal: ek team ko sau rupaye ka budget mila hai, poori team mil kar usse zyada kharch nahi kar sakti. LimitRange har container ka allowance hai: default request, default limit, aur minimum aur maximum. Ek zaroori jodi: agar namespace mein ResourceQuota ho jisme CPU aur memory hain, to har pod ko request aur limit deni hi padti hai, aur LimitRange unhe default de sakta hai. Quota paar hone par pod Pending nahi hota. Pod banta hi nahi: ReplicaSet ke Events mein `FailedCreate... exceeded quota` likha aata hai.

### [07:25 – 08:40] Scene 7: Probes: Container Taiyaar Hai?
**[VISUAL: A timeline for one pod: startup probe → readiness passes → traffic starts. Liveness fails twice → container restart. A pod marked not Ready is removed from the Service's endpoints. A caution: "a liveness probe that checks the database restarts everyone".]**

**(Voiceover):**
Probes container ki sehat ki jaanch hain, aur kubelet unhe chalata hai. Readiness: container taiyaar na ho to pod Ready nahi, aur Service use endpoints se hata deti hai, to traffic nahi jaata. Liveness: fail ho to kubelet container ko restart karta hai. Startup: dheere start hone wale container ke liye, jab tak ye pass na ho, baaki do probes ruke rehte hain. Ye Session 22 ke HEALTHCHECK aur Session 11 ke load balancer health check ka Kubernetes roop hai. Probe halka rakho: `/health` jo sirf 200 de. Liveness database tak gayi aur database dheema hua, to saare containers ek saath restart honge. Readiness rolling update ko bhi bachata hai: Deployment purana pod tab tak nahi hatata jab tak naya Ready na ho.

### [08:40 – 09:40] Scene 8: Service se Service ki Baat
**[VISUAL: `bookings-service` calling `http://rooms-service:5000/rooms/101` in the same namespace. A call from another namespace to `rooms-service.atithi.svc.cluster.local`. A chain of three services with a timeout at every hop and a short retry with backoff. A red picture of a slow service holding up the whole chain.]**

**(Voiceover):**
Services ek doosre ko DNS naam se bulati hain. Same namespace mein `http://rooms-service:5000`, alag namespace se `rooms-service.atithi.svc.cluster.local`. Ye URL code mein hardcode nahi, ConfigMap se. Ab network par bharosa nahi: har call par timeout lagao, thoda retry karo, ruk ruk ke, aur fail ho to saaf, chhota jawab do. Bina timeout ke ek dheemi service poori chain ko latka sakti hai, jise cascading failure kehte hain. Retry sirf wahi karo jo do baar chalne par bhi nuksaan na kare, yaani idempotent: ek hi booking do baar aaye, to booking ID se doosri kuch nahi badalti, jaise Session 15 mein Lambda ke saath.

### [09:40 – 12:40] Scene 9: Lab: Services ko Budget ke Saath Chalao
**[VISUAL: Namespace `atithi`. `kubectl create configmap`, `kubectl create secret generic`. A Deployment YAML for `rooms-service` with `envFrom`, `resources`, `readinessProbe` on `/health`. A LimitRange and a ResourceQuota. A test pod calls `rooms-service`. Scaling beyond the quota shows `FailedCreate` in `kubectl describe rs`.]**

**(Voiceover):**
Lab. `kubectl create namespace atithi`. Phir `kubectl create configmap rooms-config -n atithi --from-literal=APP_MODE=demo` aur ek Secret. `rooms-service` ke Deployment mein Session 22 ki image, `envFrom` se ConfigMap, `resources` mein request aur limit, aur `readinessProbe` `/health` par. Pehle ek LimitRange lagao, phir ek chhoti ResourceQuota, jaise `pods: "4"`. Ek test pod se `wget -qO- http://rooms-service:5000/health` karo. Ab Deployment ko paanch tak scale karo: paanchva pod nahi banega. `kubectl describe rs -n atithi` ke Events mein `FailedCreate` aur "exceeded quota" padho. Phir do replicas par wapas lao: bhari quota rollout rok deti hai. Ab ConfigMap badlo, `kubectl rollout restart` se nayi value dikhao.

### [12:40 – 13:00] Scene 10: Recap aur Bridge
**[VISUAL: A card: "ConfigMap + Secret (base64 is not secure) · restart to see new env · requests, limits · LimitRange per container · ResourceQuota per namespace · FailedCreate, not Pending · readiness gates traffic · timeouts + retries".]**

**(Voiceover):**
Recap: config, secrets, resources, probes aur service-to-service calls. Ab ek sawaal jo abhi baaki hai: database ka pod mar gaya to data bhi gaya? Kahaani mein agla kadam: landlord ka storeroom, aur uska maang-patra.

---

# 📺 EPISODE 3: Storage

### [00:00 – 02:05] Scene 1: Stall Band, Records Gaye (sirf kahaani)
**[VISUAL: The records stall holding bookings is replaced and its bookings vanish. A folder in one hall's almari would survive the stall, but not the hall. The real answer: a storeroom from the landlord, which can be attached to whichever hall the stall lands in, and which lives apart from any stall. A stall does not grab a storeroom; it hands in a request form: "paanch GiB, ek hall ek time par likhe". The coordinator finds a storeroom at least that big, or, if a storeroom type is named, has one made. A list of storeroom types: fast, cheap, which one is the default, and whether a storeroom can later be made bigger. Rules on the form: kind of use must match, a bigger storeroom is given whole and the extra sits unused, one storeroom serves one form, a form cannot change its kind of use or type later. When the form is torn up, the storeroom is either kept with its contents or released with them. Stalls with fixed names, "records-0", "records-1", each with its own storeroom. A note: a real records office run by the landlord is usually better. A storeroom in one campus cannot follow a stall to another campus.]**

**(Voiceover):**
Records stall badli, aur uske saath saari bookings gayi. Session 21 mein humne hall ki almari ka folder dekha tha: stall badle to bacha, par hall gaya to wo bhi gaya. Asli jawab: landlord ka ek storeroom, jo jis hall mein stall lage, usi se jud sake, aur jo kisi bhi stall ki zindagi se alag ho. Stall seedha storeroom nahi uthati; wo ek maang-patra deti hai: "paanch GiB, ek hall ek time par likhe". Coordinator kam se kam utna bada storeroom dhoondhta hai, ya agar storeroom ki kism likhi ho, to naya banwa deta hai. Ek list hai storeroom types ki: tez, sasta, kaun sa default, aur kya baad mein bada ho sakta hai. Patre ke niyam: use ki kism match honi chahiye; bada storeroom mila to poora milta hai, extra bekaar padi rehti hai; ek storeroom ek hi patre ka; aur patre ki kism baad mein nahi badalti. Patra phaada, to storeroom ya to saamaan ke saath rakha jaata hai, ya saamaan samet waapas. Database jaisi stalls ke liye tay naam: records-0, records-1, aur har ek ka apna storeroom. Par sach ye hai ki landlord ka chalaya records office aksar behtar hai. Aur ek campus ka storeroom doosre campus ki stall ke saath nahi jaata. Ab asli naam.

### [02:05 – 02:35] Scene 2: Ab Asli Naam: PV, PVC, StorageClass, Reclaim, StatefulSet
**[VISUAL: A decoder card: the hall's almari folder → `hostPath` or a node-local volume; the landlord's storeroom → a PersistentVolume (PV), on a cloud an EBS volume or a Persistent Disk; the request form → a PersistentVolumeClaim (PVC); the list of storeroom types → StorageClass (`(default)`, `allowVolumeExpansion`); having one made → dynamic provisioning; kind of use → access modes (ReadWriteOnce, ReadOnlyMany, ReadWriteMany, ReadWriteOncePod); kept or released when the form is torn → reclaim policy Retain or Delete; fixed-name stalls → a StatefulSet; the landlord's records office → RDS; one campus → a zonal disk in one Availability Zone.]**

**(Voiceover):**
Landlord ka storeroom hai PersistentVolume, PV, aur maang-patra PersistentVolumeClaim, PVC. Storeroom types ki list hai StorageClass, aur naya banwana dynamic provisioning. Use ki kism hai access mode. Patra phaadne par kya ho, ye reclaim policy hai. Tay naam wali stalls hain StatefulSet. Aur ek campus wala storeroom hai zonal disk.

### [02:35 – 03:25] Scene 3: Pod Mara, Data Gaya
**[VISUAL: A Postgres container holding bookings. The pod is deleted and its bookings vanish. A second take with a persistent volume: the new pod opens the same bookings. A note on the node: "a disk on one node is not central".]**

**(Voiceover):**
Database ka pod mara, aur uske saath saari bookings. Container asthayi hai, aur Session 21 mein humne yahi dekha: volume ke bina data container ke saath jaata hai. Par ek aur kamzori: agar volume sirf ek node ke disk par hai, to us node ke girte hi data tak pahunch nahi. Kubernetes ka jawab PersistentVolume hai: cluster ka storage, jo kisi bhi pod ki zindagi se alag hai aur jise doosre node par chal rahe naye pod se bhi joda ja sakta hai.

### [03:25 – 04:30] Scene 4: PV, PVC aur StorageClass: Teen Cheezein
**[VISUAL: Three objects in a chain. A StorageClass (fast SSD, cheap HDD). A claim from a pod (PVC: "5 GiB, one writer"). The volume itself (PV) bound to that claim. Arrows show both a manual path and a dynamic path.]**

**(Voiceover):**
Teen cheezein, aur teeno ke naam alag. PersistentVolume, PV: storage khud, kitna bada, kahan, kaise. PersistentVolumeClaim, PVC: pod ki taraf se request, "mujhe paanch GiB chahiye, ek time par ek likhne wala." Aur StorageClass: kaun se storage types milte hain, jaise tez SSD ya sasta HDD, aur unhe kaun sa provisioner banata hai. Pod seedha PV se nahi judta. Pod PVC se judta hai, aur Kubernetes PVC ke liye ek PV dhoondhta hai. Agar StorageClass diya ho, to PV khud ban jaata hai, jise dynamic provisioning kehte hain. Cloud par PV asli mein ek EBS volume ya Persistent Disk hota hai, jo Session 10 mein dekha tha, ab Kubernetes ke naam se.

### [04:30 – 05:30] Scene 5: PV ka YAML aur Access Modes
**[VISUAL: A PV YAML: `capacity: storage: 1Gi`, `accessModes: [ReadWriteOnce]`, `persistentVolumeReclaimPolicy: Retain`, `hostPath: path: /tmp/data`. A table of three modes: ReadOnlyMany, ReadWriteOnce, ReadWriteMany, plus `ReadWriteOncePod`.]**

**(Voiceover):**
PV ka YAML: `capacity` mein size, `accessModes` mein kaun kaise use kar sakta hai, `persistentVolumeReclaimPolicy` mein PVC hatne par kya ho, aur ek backend, jaise `hostPath: /tmp/data`, jo sirf ek node ka folder hai aur sirf seekhne ke liye. Access modes. ReadOnlyMany: bahut saare padh sakte hain. ReadWriteOnce: ek node ek time par padh aur likh sakta hai. ReadWriteMany: bahut saare ek saath padh aur likh sakte hain. Ek sudhaar: ReadWriteOnce ek pod nahi, ek node par lagta hai, to ek hi node ke kai pods usse share kar sakte hain. Sirf ek pod tak rokne ke liye `ReadWriteOncePod` hai.

### [05:30 – 06:40] Scene 6: Binding ke Niyam aur PVC
**[VISUAL: A PVC YAML: `accessModes: [ReadWriteMany]`, `resources.requests.storage: 5Gi`. Matching rules drawn as a funnel: size at least 5Gi, access mode matches, class matches. A 7Gi PV bound to a 5Gi claim, the extra 2Gi reserved. A claim that finds nothing stays Pending.]**

**(Voiceover):**
PVC ka YAML: `accessModes` aur `resources.requests.storage`, jaise `5Gi`. Binding ke niyam. Access mode match hona chahiye: PV `ReadWriteMany` ka ho aur PVC `ReadWriteOnce` ka, to bind nahi hoga. Size ke liye Kubernetes kam se kam utna bada PV dhoondhta hai, kabhi chhota nahi. Agar sirf saat GiB ka PV mila, to poora PV us claim ke naam ho jaata hai, aur extra jagah bekaar rakhi rehti hai chahe pod use kare ya nahi. Ek PV sirf ek PVC se bandhta hai, par ek PVC ko kai pods use kar sakte hain, agar access mode ijaazat de. Koi PV nahi mila to PVC Pending rehta hai. Khaas PV se jodna ho to PVC ke spec mein `volumeName: my-pv`.

### [06:40 – 07:50] Scene 7: Reclaim Policy aur Statuses
**[VISUAL: A PVC deleted while its PV stays. A table of reclaim policies: Retain (PV and data stay, clean up by hand), Delete (PV and the underlying disk are removed), Recycle (deprecated). PV statuses: Available, Bound, Released. PVC statuses: Pending, Bound, Lost.]**

**(Voiceover):**
PVC hata do, to PV ka kya hoga? Reclaim policy tay karti hai. Retain: PV aur uska data bache rehte hain, aur aapko haath se saaf ya dobara use karna padta hai. Delete: PV aur peeche ka disk dono hat jaate hain. Recycle purani aur deprecated hai. Jab PVC hata, PV ka status Bound se Released ho jaata hai. PVC ke statuses: Pending, jab tak PV na mile. Bound, jab mil gaya. Lost, jab jis PV se bandha tha wo ab nahi raha. Ek zaroori baat: pod ko volume se alag karne par data nahi jaata. Data tabhi jaata hai jab policy Delete ho aur PVC hata diya jaaye. Isliye production ke data par Retain, aur backup alag.

### [07:50 – 08:55] Scene 8: PVC ke Jaal aur Badhana
**[VISUAL: Four warnings. 1: a PVC's access mode cannot be edited, delete and recreate. 2: deleting a PVC a pod still uses leaves it Terminating. 3: check that no PVC uses a PV before deleting it. 4: `storageClassName` cannot be changed after creation. Then a command: `kubectl patch pvc my-pvc -p '{"spec":{"resources":{"requests":{"storage":"10Gi"}}}}'` with a note on `allowVolumeExpansion`.]**

**(Voiceover):**
PVC ke kuch jaal. Pehla: PVC banne ke baad uska access mode badal nahi sakte, hatao aur nayi banao. Do: jis PVC ko koi pod use kar raha ho, use hatane par wo Terminating mein atak jaata hai, jab tak pod na hate. Teen: `storageClassName` ek baar set hone ke baad badalta nahi, doosri class ke liye nayi PVC banao. Volume bada karna ho to `kubectl patch pvc my-pvc -p '{"spec":{"resources":{"requests":{"storage":"10Gi"}}}}'`. Dhyaan: field `requests` hai, `request` nahi. Ye tabhi chalta hai jab StorageClass `allowVolumeExpansion` de. Kind ki default class `allowVolumeExpansion` nahi deti, to wahan patch Forbidden aata hai. Bada karna aasaan hai, chhota karna nahi.

### [08:55 – 10:35] Scene 9: StorageClass aur StatefulSet
**[VISUAL: `kubectl get storageclass` with a class marked `(default)`. A PVC naming no class and still getting a PV automatically. A StatefulSet with pods `pg-0` and `pg-1`, each with its own PVC. A note: "managed database for production".]**

**(Voiceover):**
`kubectl get storageclass` mein default class par `(default)` likha hota hai. PVC mein class na likho to wahi mil jaati hai, aur PV khud ban jaata hai, bina kisi ke haath se banaye. Database jaisi stateful apps ke liye StatefulSet hota hai: pods ke naam tay, `pg-0`, `pg-1`, aur har pod ka apna PVC. Par ek honest salah: asli production mein database ko Kubernetes ke andar khud chalana mushkil hai, backup, upgrade aur failover sab aapke zimme. Session 13 ka RDS aksar behtar hai. Asli cloud par PV ek asli disk hota hai. GKE par humne Jenkins ko do GB ke disk par chalaya: pod hata diya to wo lagbhag ek minute mein wapas aaya aur data wahi tha. Pod ko doosre node par bhejne mein lagbhag aadha minute laga, jisme disk ke detach hone ka lagbhag bees second ka intezaar bhi tha. Dhyaan: ye isliye chala kyunki dono nodes ek hi zone mein the, kyunki ek zonal disk doosre zone ke pod ke saath nahi jaata.

### [10:35 – 14:10] Scene 10: Lab: PV, PVC aur Pod
**[VISUAL: A PV with `hostPath`, a PVC bound to it, a pod mounting it at `/data`. `kubectl get pv,pvc` shows Bound. A file is written, the pod deleted, a new pod mounts the same PVC and reads the file. Then the PVC deleted and the PV moves to Released with policy Retain.]**

**(Voiceover):**
Lab. Ek PV banao: `1Gi`, `ReadWriteOnce`, `Retain`, `hostPath: /tmp/data`, aur `storageClassName: manual`. Phir ek PVC: `ReadWriteOnce`, `500Mi`, wahi `storageClassName: manual`. Class likhna zaroori hai: bina class ka PVC cluster ki default class le leta hai, Pending rehta hai, aur hamara PV Available hi pada rehta hai. `kubectl get pv,pvc` mein dono Bound dikhne chahiye, aur dekho ki PVC ne chhota maanga par poora PV mila. Ab ek pod jisme PVC `/data` par mount ho. `kubectl exec` se `echo hi > /data/a`. Pod hatao, naya pod banao, aur `cat /data/a`: data bacha hai. Phir PVC hatao aur dekho ki PV Released ho gaya aur data abhi bhi disk par hai. Doosra part: `kubectl get storageclass` dekho, ek PVC bina PV ke banao, aur dekho ki PV khud ban gaya. Kind mein wo tabhi banta hai jab koi pod PVC ko use kare. `kubectl describe pvc` aur `kubectl get events` mein poori kahani. Safai: PVC, PV, aur pods.

### [14:10 – 14:30] Scene 11: Recap aur Bridge
**[VISUAL: A card: "PV = the storage · PVC = the claim · StorageClass = the types · access mode must match · bigger PV is wasted · one PV, one PVC · Retain keeps data · patch to expand · RDS for real databases".]**

**(Voiceover):**
Recap: PV, PVC, StorageClass aur reclaim policy. Ab bahar se andar aane ka ek raasta, aur production ki suraksha. Kahaani mein agla kadam: grand entrance ka concierge, intercom ke niyam, aur franchise kit.

---

# 📺 EPISODE 4: Ingress, NetworkPolicy, RBAC aur Helm

### [00:00 – 02:00] Scene 1: Ek Entrance, Kai Stalls (sirf kahaani)
**[VISUAL: Four stalls each with its own landlord's marshal and a rising bill. Replaced by one grand entrance with a concierge who reads where each guest wants to go: "/" to the front-desk screen, "/api/rooms" to housekeeping, "/api/bookings" to reservations. The concierge's rules are a card on the desk; without staff behind the desk, the card does nothing. A sealed envelope for HTTPS is kept with the concierge. Inside the expo, every stall can phone every other stall. A compromised front-desk stall phones the records stall directly. Then intercom rules: first "no calls at all in this section", then an allow list: reservations may call records on one line; the concierge's section may call the three public stalls. The rules work only if the switchboard enforces them. Each stall wears an identity badge; a permission list says what that badge may ask the coordinator ("notice board padh sakte ho"), pinned to the badge. "Kya ye badge secrets padh sakta hai?" "Nahi." Finally a franchise kit: templates plus a settings form per section; one command sets up the whole expo, another upgrades it, another rolls back.]**

**(Voiceover):**
Har stall ke liye landlord ka alag marshal lagao, to har ek ka alag address aur alag bill. Isliye ek grand entrance aur ek concierge, jo har guest se poochta hai kahan jaana hai: seedha front-desk screen, `/api/rooms` housekeeping, `/api/bookings` reservations. Concierge ke niyam ek card par likhe hain, par desk ke peeche koi staff na ho to card kuch nahi karta. HTTPS ka sealed envelope bhi concierge ke paas. Ab andar ki baat: expo mein har stall har stall ko phone kar sakti hai. Agar front-desk stall par koi kabza kar le, to wo seedha records stall tak pahunch jaata hai. Isliye intercom ke niyam. Pehle "is section mein koi call nahi". Phir allow list: reservations records ko ek line par bula sakti hai, aur concierge ke section se teen public stalls tak call. Niyam tabhi chalte hain jab switchboard unhe maane. Har stall ek pehchaan badge pehenti hai, aur coordinator ki ek permission list us badge par lagi hai: "tum notice board padh sakti ho." Poochho: kya ye badge secrets padh sakta hai? Jawab: nahi. Aur aakhir mein franchise kit: templates aur har section ke liye settings form; ek hukm se poora expo, ek se upgrade, ek se rollback. Ab asli naam.

### [02:00 – 02:30] Scene 2: Ab Asli Naam: Ingress, Controller, NetworkPolicy, RBAC, Helm
**[VISUAL: A decoder card: a marshal per stall → a `type: LoadBalancer` Service per service; the grand entrance and concierge → an Ingress with host and path rules; staff behind the desk → an Ingress controller (Traefik, the cloud's own; or the Gateway API); the sealed envelope → a TLS certificate in a Secret; every stall can phone every stall → the default: all pods can talk; intercom rules → NetworkPolicy, default-deny plus allow lists; the switchboard that enforces them → the CNI network plugin; the stall's identity badge → a ServiceAccount; the permission list and pinning it → a Role and a RoleBinding (RBAC); "kya ye badge secrets padh sakta hai?" → `kubectl auth can-i`; the franchise kit and settings form → a Helm chart and `values.yaml`.]**

**(Voiceover):**
Grand entrance ka concierge hai Ingress, aur desk ke peeche ka staff Ingress controller. Intercom ke niyam hain NetworkPolicy, aur switchboard hai network plugin. Stall ka pehchaan badge hai ServiceAccount, permission list Role, aur use badge par lagana RoleBinding. Franchise kit hai Helm chart, aur settings form `values.yaml`.

### [02:30 – 03:05] Scene 3: Har Service ka Alag Load Balancer?
**[VISUAL: Four services each with its own cloud load balancer and a rising bill. Replaced by one entrance with rules by path.]**

**(Voiceover):**
Agar har service ke liye alag LoadBalancer banao, to har ek ka alag IP aur alag bill. Ingress ek hi entry deta hai, jo HTTP rules se tay karta hai ki kaun si request kaun si service ko jaaye. Rule host aur path par chalte hain: `atithi.example` ka `/` web ko, `/api/rooms` rooms-service ko, `/api/bookings` bookings-service ko.

### [03:05 – 04:05] Scene 4: Ingress aur uska Controller
**[VISUAL: Internet → one load balancer → ingress controller (Traefik or the cloud's own) → rules: `/` → web, `/api/rooms` → rooms-service, `/api/bookings` → bookings-service. A TLS certificate stored in a Secret attached to the Ingress. A side note about Gateway API.]**

**(Voiceover):**
Ingress sirf ek rule ka object hai. Rule ko asli mein chalane ke liye Ingress controller chahiye: Traefik jaisa koi controller, ya cloud ka apna. Ek zaroori khabar: community ka `ingress-nginx` March 2026 mein retire ho gaya, isliye naye kaam mein use mat chuno; Gateway API ya kisi maintained controller ki taraf jao. Controller ke bina Ingress likha rehta hai, kaam nahi karta. GKE mein built-in controller ek Google load balancer banata hai. Ingress mein `ingressClassName` se controller chuna jaata hai, aur TLS ke liye Secret mein certificate jodte hain, jaise Session 11 mein load balancer par HTTPS.

### [04:05 – 05:10] Scene 5: NetworkPolicy
**[VISUAL: A network graph of all pods fully connected. A hacked `web` pod reaches the database directly. Then cut lines until only `bookings-service → postgres` remains.]**

**(Voiceover):**
By default Kubernetes mein koi bhi pod kisi bhi pod se baat kar sakta hai, kisi bhi namespace mein. Agar web pod hack ho jaaye, to hamlavar seedha database tak pahunch sakta hai. NetworkPolicy ek allow-list hai: kaun kisse baat kare. Pehle default-deny lagao: namespace ka sab traffic band. Phir sirf zaroori raaste kholo: postgres ke pods sirf bookings-service ke pods se port 5432 par traffic lein. Dhyaan: policy tab kaam karti hai jab cluster ka network plugin use enforce kare. Apne cluster mein check karo, kyunki kuch local clusters mein policy likhne par bhi asar nahi hota. Aur agar egress bhi deny karo, to DNS ke liye raasta kholna mat bhoolo.

### [05:10 – 06:05] Scene 6: RBAC: Kaun Kya Kar Sakta Hai
**[VISUAL: A ServiceAccount `bookings-sa`, a Role allowing `get` on ConfigMaps in the namespace, and a RoleBinding. A command `kubectl auth can-i list secrets --as=system:serviceaccount:atithi:bookings-sa -n atithi` printing `no`. Pod security: non-root, read-only filesystem.]**

**(Voiceover):**
NetworkPolicy batati hai ki pods aapas mein kaun baat karein. RBAC alag hai: kaun Kubernetes API par kya kar sakta hai. Har service ko apni ServiceAccount do, aur ek Role jisme sirf zaroori ijaazat hon, jaise apne namespace ke ConfigMap padhna. Role ko RoleBinding se jodo. Check karne ke liye `kubectl auth can-i list secrets --as=system:serviceaccount:atithi:bookings-sa -n atithi`. Jawab `no` hona chahiye. Aur pod ko khud bhi kasna: non-root user, read-only filesystem, aur kam capabilities, jaise Session 22 mein `docker run` ke flags the, bas ab pod ke YAML ke `securityContext` mein.

### [06:05 – 07:00] Scene 7: Helm
**[VISUAL: A chart folder with `Chart.yaml`, `values.yaml`, `templates/`. A diagram: templates + values = rendered YAML. Commands: `helm lint`, `helm template`, `helm install atithi ./atithi -f values-prod.yaml`, `helm upgrade`, `helm rollback atithi 1`.]**

**(Voiceover):**
Teen services ke liye teen YAML theek hain. Par das services aur teen namespaces ke liye copy paste ka jungle ban jaata hai. Helm Kubernetes ka package manager hai: ek chart mein templates aur `values.yaml` hota hai, aur har environment ke liye alag values file. `helm lint` chart ko jaanchta hai, `helm template` bina lagaye final YAML dikhata hai. `helm install atithi ./atithi -f values-prod.yaml` poori app lagata hai, `helm upgrade` update karta hai, aur `helm rollback atithi 1` pichhle release par wapas. Chart bhi Git repo mein rehta hai, pull request ke saath.

### [07:00 – 07:50] Scene 8: Khoj ka Kram
**[VISUAL: A troubleshooting table. Pending → describe, look at Events (room, quota, storage). CrashLoopBackOff → `logs --previous`, exit code. ImagePullBackOff → image name, registry access. Empty endpoints → labels vs selector. Ingress 502 or 404 → backend not Ready, wrong port, wrong path. PVC Pending → no matching PV or StorageClass.]**

**(Voiceover):**
Ab ek table jo apne paas rakho. Pod Pending: `kubectl describe pod` ke Events: jagah, quota ya storage. CrashLoopBackOff: `kubectl logs --previous`, aur exit code. ImagePullBackOff: image ka naam ya registry ki ijaazat. Service ke endpoints khaali: label aur selector ka mismatch. Ingress se 502 ya 404: backend pod Ready nahi, port galat, ya path galat. PVC Pending: koi matching PV ya StorageClass nahi. Aur sabka pehla kadam wahi: `kubectl get events --sort-by=.lastTimestamp` aur `describe`. Session 5 ka seedha sawaal: pehle jaano kya toota, phir badlo.

### [07:50 – 11:55] Scene 9: Lab: Ingress aur NetworkPolicy
**[VISUAL: An Ingress with three paths applied; `curl` through the entry reaches web, rooms and bookings. A default-deny NetworkPolicy; the `web` pod can no longer reach postgres; an allow policy for `bookings-service` restores only that path. `kubectl auth can-i` checks.]**

**(Voiceover):**
Lab. Ek Ingress YAML likho: `/` web ko, `/api/rooms` rooms-service ko, `/api/bookings` bookings-service ko. Local cluster mein Helm se Traefik jaisa maintained controller lagao, jaise `helm install traefik traefik/traefik -n traefik --create-namespace`, aur GKE mein built-in. Ek jaal: Ingress path ko jyon ka tyon service tak bhejta hai. `/api/rooms` rooms-service ko jaaye to wo `/api/rooms/health` dekhega aur 404 dega. Isliye service ko wahi prefix do, ya controller ka strip-prefix rule lagao. Apply karke teeno raaste `curl` se test karo. Phir `atithi` namespace mein ek default-deny NetworkPolicy lagao: pods aapas mein baat nahi kar paate. Ab sirf zaroori allow policies jodo: web se rooms aur bookings, bookings se rooms aur postgres, aur controller ke namespace se web, rooms aur bookings. Controller wali policy bhoolne par default-deny ke baad Ingress bhi pods tak nahi pahunchta. Test pod se web se postgres tak koshish karo: nahi pahunchta. Ek ServiceAccount banao aur `kubectl auth can-i` se check karo. Aakhir mein `helm template` chalao. Safai: namespace hatao, PVC hatao. Ab handover note likho: kaun si services chal rahi hain, kaise pahunchenge, data kahan rehta hai, kitna kharcha, undo kaise, aur known gaps. Yahan gaps ye hain: database ek hi hai bina replica aur backup ke, aur abhi koi TLS nahi.

### [11:55 – 12:25] Scene 10: Recap aur Bridge
**[VISUAL: A card: "Ingress rules + controller · TLS in a Secret · default-deny + allow lists · RBAC least privilege · securityContext · Helm for repeatable deploys · describe → logs → events".]**

**(Voiceover):**
Recap: Ingress, storage, NetworkPolicy, RBAC aur Helm: ek poori microservices app. Ab ek sawaal jo har raat poocha jaayega: ye sab theek chal raha hai, ye hum kaise jaanenge? Agle session mein Prometheus aur Grafana. Kahaani mein agla kadam: control room, meter reader, alarm desk aur screens ki deewar.

---

# 📎 Student handout: Session 25 cheat sheet
*Not spoken. Shown on screen at the end, or given as a download.*

| Cheez | Yaad rakho |
|---|---|
| Microservices | Business ke hisaab se todo; har service ka apna data; keemat = distributed complexity |
| 12-factor | Config env se, logs stdout par, stateless process |
| ConfigMap / Secret | Aam settings / sensitive; base64 encoding hai, encryption nahi; env badle to restart |
| Requests / limits | Request = scheduling aur HPA; CPU limit = throttle; memory limit = OOM kill (137) |
| LimitRange | Har container ka default, min, max |
| ResourceQuota | Poore namespace ka total; quota paar = `FailedCreate`, Pending nahi |
| Probes | Readiness traffic rokta hai; liveness restart; startup pehle; halka `/health` |
| Service calls | DNS naam, timeout, retry ruk ke, idempotent |
| PV / PVC / StorageClass | Storage / claim / types; dynamic provisioning |
| Access modes | ReadOnlyMany, ReadWriteOnce (ek node), ReadWriteMany, ReadWriteOncePod |
| Binding | Mode match, size kam se kam utna; poora PV reserved; PV ek PVC se; `volumeName` |
| Reclaim | Retain (data rahe), Delete (disk jaye), Recycle (deprecated) |
| PVC ke jaal | Mode aur class badalte nahi; use mein ho to Terminating; expand = `patch` + `allowVolumeExpansion` |
| StatefulSet | Stable naam, har pod ka apna PVC; production database RDS |
| Ingress | Rules + controller; TLS Secret; Gateway API aage |
| NetworkPolicy | Default-deny + allow-list; plugin enforce kare (kind ke naye version mein hota hai, tested); DNS egress mat bhoolo |
| RBAC | ServiceAccount + Role + RoleBinding; `auth can-i` |
| Helm | `lint`, `template`, `install`, `upgrade`, `rollback` |
| Khoj | `describe`, events, `logs --previous`, endpoints, labels |
| Safai | Ingress, PVC, PV, namespace, cluster |

**Kahaani se asli naam (notebook ke liye):**

| Kahaani | Asli naam |
|---|---|
| Ek badi stall, chhoti stalls ka expo | Monolith, microservices |
| Notice board, dhaka hua notice | ConfigMap, Secret (base64, not encryption) |
| Landlord ki tijori | Cloud secret manager |
| Tay table space aur bijli | `requests`, `limits` |
| Control office ne stall band ki | OOMKilled (kernel OOM killer, exit 137) |
| Section ka budget, stall ka allowance | ResourceQuota, LimitRange |
| "Open" sign, resident manager ki dastak, sabr | Readiness, liveness, startup probes |
| Storeroom, maang-patra, storeroom types | PV, PVC, StorageClass |
| Use ki kism | Access modes |
| Patra phaadne par storeroom rakho ya lautao | Reclaim policy Retain, Delete |
| Tay naam wali stalls | StatefulSet |
| Concierge, desk ka staff | Ingress, Ingress controller |
| Intercom ke niyam, switchboard | NetworkPolicy, CNI plugin |
| Pehchaan badge, permission list, badge par lagana | ServiceAccount, Role, RoleBinding |
| Franchise kit, settings form | Helm chart, `values.yaml` |
