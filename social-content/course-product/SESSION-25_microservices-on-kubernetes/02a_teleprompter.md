# 🎙️ 02a: TELEPROMPTER / READ-ALOUD SCRIPT: SESSION-25_microservices-on-kubernetes

*Extracted word-for-word from `02_script.md` by `tools/teleprompter/extract.py` (voiceover prose only; [VISUAL] directives, code fences and metadata removed; markdown stripped). If you edit spoken text, edit the script first, then re-run extraction. `teleprompter/` videos are built from this file.*

**Spoken words:** ~4,122 · **Episodes:** 4

---

# EPISODE 1: Monolith se Microservices Tak

## Ek Badi Stall, Ek Galti (sirf kahaani)

Atithi ki booking site ab ek hi badi stall hai, jo sab kuch karti hai: housekeeping, reservations, billing, photos, notifications. Billing ke kone mein ek leak hua, aur poori stall band, rooms ki list bhi. Hotel mein aisa nahi hota. Reservations desk, housekeeping, restaurant, billing, sab alag. Billing counter band ho, to bhi kamre book hote hain. Isliye ek expo: chhoti chhoti stalls, har ek ek hotel service. Faayde: har stall apne din design badle, sirf busy stall ki copies, ek team ek stall. Keemat bhi hai: stalls ab ek doosre ko phone karti hain, aur call dheemi ya fail ho sakti hai, ek guest ki request kai stalls se guzarti hai, aur records kai jagah. Har stall apne records khud rakhti hai: koi doosri stall ka ledger seedha nahi padhta, phone karke poochhta hai. Aur teen aadatein: settings bahar se, logbook counter par khula, aur kuch bhi sirf kaarigar ke dimaag mein nahi. Chhoti team ke liye ek achhi badi stall bhi theek hai. Ab asli naam.

## Ab Asli Naam: Monolith, Microservices, 12-factor

Ek badi stall hai monolith, aur chhoti stalls ka expo microservices. Ek stall ek hotel service: business capability ke hisaab se baantna. Doosri stall ko phone hai network call. Har stall ke apne records: har service ka apna data store. Aur teen aadatein 12-factor ke niyam hain: config environment se, logs stdout par, aur stateless process.

## Faayde aur Keemat

Atithi ki booking site ek hi bade program mein ho, aur payment ke code mein memory leak aaye, to poori site girti hai. Microservices ka vichar: site ko aise todo ki ek gire to baaki chalein. Faayde. Har service alag release hoti hai. Jo zyada busy hai use alag scale karo: sale mein sirf bookings-service. Ek team, ek service, aur ek ki galti chhoti rehti hai. Keemat. Jo function call tha, ab network call hai: dheema, aur fail ho sakta hai. Request kai services se guzarti hai, to debugging kai jagah, aur data kai databases mein. Chalane ko bahut zyada cheezein. Isliye chhoti team ke liye pehle ek achha monolith bhi theek hai. Microservices tab lo jab team aur scale ki zaroorat ho, "kyunki sab karte hain" isliye nahi.

## Kahan Todo: Business ke Hisaab se

Kahan todein? Business ke hisaab se: rooms, bookings, payments, photos, notifications. Technical layers ke hisaab se nahi, jaise ek UI service, ek logic, ek database. Har service apna data khud rakhti hai, aur doosre ka database seedha nahi padhti: baat service ke API ke raaste hoti hai. Ek ka schema badle to doosre nahi tootte.

## Atithi ki Services

Is session ka project: Atithi ki services, atithi namespace mein. web, jo guests ko page dikhata hai. rooms-service, jo kamron ki list deta hai, aur photos Session 12 ke S3 se. bookings-service, jo bookings likhta hai, aur data ke liye Postgres. Har ek apna Deployment aur apna Service. Kuch services stateless hain, jaise web aur rooms. Ek stateful hai: Postgres, jise persistent storage chahiye. Production mein database Session 13 ke RDS mein hota hai; seekhne ke liye hum ek chhota Postgres cluster ke andar chalayenge, taaki storage dikhe. Sabke upar Ingress.

## 12-Factor ke Teen Niyam

Containers Kubernetes par achhi tarah tab chalte hain jab teen niyam pakke hon, jinhe 12-factor soch kehte hain. Ek: config environment se aaye, image ke andar nahi. Do: logs stdout par jaayein, kisi file mein nahi, taaki kubectl logs aur logging tools unhe utha sakein. Teen: process stateless ho, yaani koi bhi container mar kar dobara ban sake bina kuch khoye. Tab Kubernetes unka poora faayda uthata hai: ek pod hatao, dusra aa jaata hai, aur guest ko pata bhi nahi chalta.

## Lab: Services ko Pehchano

Is session ka ticket, ATITHI-025. Mrs. Mehta kehti hain: "Sale wale din bhi site chalni chahiye, aur koi booking gum nahi honi chahiye." Done when: web, rooms aur bookings ek saath chalein aur naam se ek doosre ko dhundhein, database ka data pod delete ke baad bhi rahe, ek galat service poore cluster ko na khaye, aur sirf bookings hi database tak pahunche. Lab, design ka exercise. Paanch services ke liye ek table banao: naam, port, kis par nirbhar, stateful ya nahi, aur ye gir jaaye to kya tootega. Jaise bookings-service ko Postgres chahiye aur wo stateful hai. Payments gire to bookings ko "baad mein payment" ka raasta chahiye. Phir har service par 12-factor ke teen niyam check karo.

## Recap aur Bridge

Recap: microservices ka vichar aur uski keemat. Ab asli kaam: har service ko config, secrets aur resources dena. Kahaani mein agla kadam: notice board, dhaka hua notice, aur section ka budget.

---

# EPISODE 2: ConfigMap, Secret, Resources aur Probes

## Ek Design, Teen Section (sirf kahaani)

Dev, staging aur production ke liye alag alag design banana galat tareeka hai. Ek hi design, aur settings bahar se, har stall ke bagal mein ek notice board par. Password ek dhake hue notice par: dhakkan sirf nazar se bachata hai, taala nahi hai, jise uthane ki ijaazat ho wo padh leta hai. Behtar: value landlord ki tijori mein, aur sirf sahi pehchaan badge wali stall use mangwa sake. Ek jaal: stall khulte waqt hi settings padhti hai, notice badla to stall dobara lagane par hi dikhega. Har stall ki table space aur bijli tay hai: jagah reserve hoti hai, bijli ki ek hadd. Zyada bijli maange to stall dheemi kar di jaati hai, aur tay se zyada table space le to hall ka control office stall band kar deta hai. Har section ka ek kul budget, aur har stall ka ek default allowance. Budget khatam, to nayi stall space banti hi nahi. Har stall par teen jaanch. "Open" sign tabhi jalta hai jab counter taiyaar ho. Resident manager baar baar dastak deta hai, aur jawab na mile to stall dobara chalu. Aur dheere khulne wali stall ko pehle sabr. Dastak halki ho, records stall ko phone karke nahi. Aur stalls ek doosre ko extension se phone karti hain: har call ki samay-seema, thoda ruk kar dobara koshish, aur stall band ho to saaf jawab, "baad mein". Ab asli naam.

## Ab Asli Naam: ConfigMap, Secret, Resources, Quota, Probes

Notice board hai ConfigMap, aur dhaka hua notice Secret, jo base64 hai, encryption nahi. Landlord ki tijori hai cloud ka secret manager. Table space aur bijli hain requests aur limits. Section ka budget hai ResourceQuota, aur stall ka allowance LimitRange. "Open" sign hai readiness probe, dastak liveness probe, aur sabr startup probe.

## ConfigMap aur Secret

Ek hi image, aur settings bahar se. ConfigMap mein aam settings: APP_MODE, ya page par kitne rooms. Secret mein sensitive cheezein, jaise database password. Bahut zaroori: Secret ki value base64 mein hoti hai, jo sirf encoding hai, encryption nahi. Isliye RBAC se access seemit karo, cluster mein secrets ka encryption on rakho, aur bade systems mein cloud ka secret manager, jaise Session 13 mein Secrets Manager. Aur Secret ka YAML kabhi Git repo mein plain mat daalo, jaise Session 20 ke leak ki kahani. Asli production ka tareeka: value Kubernetes ke bahar, Secret Manager mein rakho, aur sirf wahi service account use padh sake jise ijaazat ho. GKE par humne ye test kiya: ijaazat wale pod ko file mein value mili, bina ijaazat wala pod ContainerCreating mein atka raha, aur Kubernetes mein uske liye koi Secret object bana hi nahi. Ek baat dhyaan rakhna: naya version daalne par chalte pod ko wo apne aap nahi dikhta, pod restart karne par latest value mili.

## Config Badla, Pod ko Pata Nahi

Ek jaal: ConfigMap badal diya, par chalte container ko wahi purani value dikhti hai. Environment variables container ke start hote waqt padhe jaate hain, isliye un mein badlaav tab tak nahi dikhta jab tak pod dobara na bane. Mounted file ke roop mein diya ho to kuch der mein file badal jaati hai, par app ko use phir se padhna aana chahiye. Roz ka hal: kubectl rollout restart deployment/rooms, jo rolling update ki tarah pods ko ek ek karke dobara banata hai.

## Requests aur Limits

Har container ke do aankde. Request: kam se kam kitna chahiye, aur scheduler isi ke hisaab se node chunta hai. Limit: upar ki hadd. CPU limit paar karne par container ko dheema kiya jaata hai, throttle. Memory limit paar karne par kernel ka OOM killer process ko maar deta hai, OOMKilled, exit code 137, jo humne Session 24 mein dekha. CPU ki ikai milli-core hai: 100m ka matlab ek core ka dasva hissa. Request na ho to HPA ko kuch pata nahi chalta, aur node ki planning bhi andhi. Isliye har container par request zaroor likho.

## LimitRange aur ResourceQuota

Do object, jinhe log mila dete hain. ResourceQuota poore namespace ka total budget hai: sab pods milakar kitna CPU, memory aur kitne pods. Notes ki misaal: ek team ko sau rupaye ka budget mila hai, poori team mil kar usse zyada kharch nahi kar sakti. LimitRange har container ka allowance hai: default request, default limit, aur minimum aur maximum. Ek zaroori jodi: agar namespace mein ResourceQuota ho jisme CPU aur memory hain, to har pod ko request aur limit deni hi padti hai, aur LimitRange unhe default de sakta hai. Quota paar hone par pod Pending nahi hota. Pod banta hi nahi: ReplicaSet ke Events mein FailedCreate... exceeded quota likha aata hai.

## Probes: Container Taiyaar Hai?

Probes container ki sehat ki jaanch hain, aur kubelet unhe chalata hai. Readiness: container taiyaar na ho to pod Ready nahi, aur Service use endpoints se hata deti hai, to traffic nahi jaata. Liveness: fail ho to kubelet container ko restart karta hai. Startup: dheere start hone wale container ke liye, jab tak ye pass na ho, baaki do probes ruke rehte hain. Ye Session 22 ke HEALTHCHECK aur Session 11 ke load balancer health check ka Kubernetes roop hai. Probe halka rakho: /health jo sirf 200 de. Liveness database tak gayi aur database dheema hua, to saare containers ek saath restart honge. Readiness rolling update ko bhi bachata hai: Deployment purana pod tab tak nahi hatata jab tak naya Ready na ho.

## Service se Service ki Baat

Services ek doosre ko DNS naam se bulati hain. Same namespace mein http://rooms-service:5000, alag namespace se rooms-service.atithi.svc.cluster.local. Ye URL code mein hardcode nahi, ConfigMap se. Ab network par bharosa nahi: har call par timeout lagao, thoda retry karo, ruk ruk ke, aur fail ho to saaf, chhota jawab do. Bina timeout ke ek dheemi service poori chain ko latka sakti hai, jise cascading failure kehte hain. Retry sirf wahi karo jo do baar chalne par bhi nuksaan na kare, yaani idempotent: ek hi booking do baar aaye, to booking ID se doosri kuch nahi badalti, jaise Session 15 mein Lambda ke saath.

## Lab: Services ko Budget ke Saath Chalao

Lab. kubectl create namespace atithi. Phir kubectl create configmap rooms-config -n atithi --from-literal=APP_MODE=demo aur ek Secret. rooms-service ke Deployment mein Session 22 ki image, envFrom se ConfigMap, resources mein request aur limit, aur readinessProbe /health par. Pehle ek LimitRange lagao, phir ek chhoti ResourceQuota, jaise pods: "4". Ek test pod se wget -qO- http://rooms-service:5000/health karo. Ab Deployment ko paanch tak scale karo: paanchva pod nahi banega. kubectl describe rs -n atithi ke Events mein FailedCreate aur "exceeded quota" padho. Phir do replicas par wapas lao: bhari quota rollout rok deti hai. Ab ConfigMap badlo, kubectl rollout restart se nayi value dikhao.

## Recap aur Bridge

Recap: config, secrets, resources, probes aur service-to-service calls. Ab ek sawaal jo abhi baaki hai: database ka pod mar gaya to data bhi gaya? Kahaani mein agla kadam: landlord ka storeroom, aur uska maang-patra.

---

# EPISODE 3: Storage

## Stall Band, Records Gaye (sirf kahaani)

Records stall badli, aur uske saath saari bookings gayi. Session 21 mein humne hall ki almari ka folder dekha tha: stall badle to bacha, par hall gaya to wo bhi gaya. Asli jawab: landlord ka ek storeroom, jo jis hall mein stall lage, usi se jud sake, aur jo kisi bhi stall ki zindagi se alag ho. Stall seedha storeroom nahi uthati; wo ek maang-patra deti hai: "paanch GiB, ek hall ek time par likhe". Coordinator kam se kam utna bada storeroom dhoondhta hai, ya agar storeroom ki kism likhi ho, to naya banwa deta hai. Ek list hai storeroom types ki: tez, sasta, kaun sa default, aur kya baad mein bada ho sakta hai. Patre ke niyam: use ki kism match honi chahiye; bada storeroom mila to poora milta hai, extra bekaar padi rehti hai; ek storeroom ek hi patre ka; aur patre ki kism baad mein nahi badalti. Patra phaada, to storeroom ya to saamaan ke saath rakha jaata hai, ya saamaan samet waapas. Database jaisi stalls ke liye tay naam: records-0, records-1, aur har ek ka apna storeroom. Par sach ye hai ki landlord ka chalaya records office aksar behtar hai. Aur ek campus ka storeroom doosre campus ki stall ke saath nahi jaata. Ab asli naam.

## Ab Asli Naam: PV, PVC, StorageClass, Reclaim, StatefulSet

Landlord ka storeroom hai PersistentVolume, PV, aur maang-patra PersistentVolumeClaim, PVC. Storeroom types ki list hai StorageClass, aur naya banwana dynamic provisioning. Use ki kism hai access mode. Patra phaadne par kya ho, ye reclaim policy hai. Tay naam wali stalls hain StatefulSet. Aur ek campus wala storeroom hai zonal disk.

## Pod Mara, Data Gaya

Database ka pod mara, aur uske saath saari bookings. Container asthayi hai, aur Session 21 mein humne yahi dekha: volume ke bina data container ke saath jaata hai. Par ek aur kamzori: agar volume sirf ek node ke disk par hai, to us node ke girte hi data tak pahunch nahi. Kubernetes ka jawab PersistentVolume hai: cluster ka storage, jo kisi bhi pod ki zindagi se alag hai aur jise doosre node par chal rahe naye pod se bhi joda ja sakta hai.

## PV, PVC aur StorageClass: Teen Cheezein

Teen cheezein, aur teeno ke naam alag. PersistentVolume, PV: storage khud, kitna bada, kahan, kaise. PersistentVolumeClaim, PVC: pod ki taraf se request, "mujhe paanch GiB chahiye, ek time par ek likhne wala." Aur StorageClass: kaun se storage types milte hain, jaise tez SSD ya sasta HDD, aur unhe kaun sa provisioner banata hai. Pod seedha PV se nahi judta. Pod PVC se judta hai, aur Kubernetes PVC ke liye ek PV dhoondhta hai. Agar StorageClass diya ho, to PV khud ban jaata hai, jise dynamic provisioning kehte hain. Cloud par PV asli mein ek EBS volume ya Persistent Disk hota hai, jo Session 10 mein dekha tha, ab Kubernetes ke naam se.

## PV ka YAML aur Access Modes

PV ka YAML: capacity mein size, accessModes mein kaun kaise use kar sakta hai, persistentVolumeReclaimPolicy mein PVC hatne par kya ho, aur ek backend, jaise hostPath: /tmp/data, jo sirf ek node ka folder hai aur sirf seekhne ke liye. Access modes. ReadOnlyMany: bahut saare padh sakte hain. ReadWriteOnce: ek node ek time par padh aur likh sakta hai. ReadWriteMany: bahut saare ek saath padh aur likh sakte hain. Ek sudhaar: ReadWriteOnce ek pod nahi, ek node par lagta hai, to ek hi node ke kai pods usse share kar sakte hain. Sirf ek pod tak rokne ke liye ReadWriteOncePod hai.

## Binding ke Niyam aur PVC

PVC ka YAML: accessModes aur resources.requests.storage, jaise 5Gi. Binding ke niyam. Access mode match hona chahiye: PV ReadWriteMany ka ho aur PVC ReadWriteOnce ka, to bind nahi hoga. Size ke liye Kubernetes kam se kam utna bada PV dhoondhta hai, kabhi chhota nahi. Agar sirf saat GiB ka PV mila, to poora PV us claim ke naam ho jaata hai, aur extra jagah bekaar rakhi rehti hai chahe pod use kare ya nahi. Ek PV sirf ek PVC se bandhta hai, par ek PVC ko kai pods use kar sakte hain, agar access mode ijaazat de. Koi PV nahi mila to PVC Pending rehta hai. Khaas PV se jodna ho to PVC ke spec mein volumeName: my-pv.

## Reclaim Policy aur Statuses

PVC hata do, to PV ka kya hoga? Reclaim policy tay karti hai. Retain: PV aur uska data bache rehte hain, aur aapko haath se saaf ya dobara use karna padta hai. Delete: PV aur peeche ka disk dono hat jaate hain. Recycle purani aur deprecated hai. Jab PVC hata, PV ka status Bound se Released ho jaata hai. PVC ke statuses: Pending, jab tak PV na mile. Bound, jab mil gaya. Lost, jab jis PV se bandha tha wo ab nahi raha. Ek zaroori baat: pod ko volume se alag karne par data nahi jaata. Data tabhi jaata hai jab policy Delete ho aur PVC hata diya jaaye. Isliye production ke data par Retain, aur backup alag.

## PVC ke Jaal aur Badhana

PVC ke kuch jaal. Pehla: PVC banne ke baad uska access mode badal nahi sakte, hatao aur nayi banao. Do: jis PVC ko koi pod use kar raha ho, use hatane par wo Terminating mein atak jaata hai, jab tak pod na hate. Teen: storageClassName ek baar set hone ke baad badalta nahi, doosri class ke liye nayi PVC banao. Volume bada karna ho to kubectl patch pvc my-pvc -p '{"spec":{"resources":{"requests":{"storage":"10Gi"}}}}'. Dhyaan: field requests hai, request nahi. Ye tabhi chalta hai jab StorageClass allowVolumeExpansion de. Kind ki default class allowVolumeExpansion nahi deti, to wahan patch Forbidden aata hai. Bada karna aasaan hai, chhota karna nahi.

## StorageClass aur StatefulSet

kubectl get storageclass mein default class par (default) likha hota hai. PVC mein class na likho to wahi mil jaati hai, aur PV khud ban jaata hai, bina kisi ke haath se banaye. Database jaisi stateful apps ke liye StatefulSet hota hai: pods ke naam tay, pg-0, pg-1, aur har pod ka apna PVC. Par ek honest salah: asli production mein database ko Kubernetes ke andar khud chalana mushkil hai, backup, upgrade aur failover sab aapke zimme. Session 13 ka RDS aksar behtar hai. Asli cloud par PV ek asli disk hota hai. GKE par humne Jenkins ko do GB ke disk par chalaya: pod hata diya to wo lagbhag ek minute mein wapas aaya aur data wahi tha. Pod ko doosre node par bhejne mein lagbhag aadha minute laga, jisme disk ke detach hone ka lagbhag bees second ka intezaar bhi tha. Dhyaan: ye isliye chala kyunki dono nodes ek hi zone mein the, kyunki ek zonal disk doosre zone ke pod ke saath nahi jaata.

## Lab: PV, PVC aur Pod

Lab. Ek PV banao: 1Gi, ReadWriteOnce, Retain, hostPath: /tmp/data, aur storageClassName: manual. Phir ek PVC: ReadWriteOnce, 500Mi, wahi storageClassName: manual. Class likhna zaroori hai: bina class ka PVC cluster ki default class le leta hai, Pending rehta hai, aur hamara PV Available hi pada rehta hai. kubectl get pv,pvc mein dono Bound dikhne chahiye, aur dekho ki PVC ne chhota maanga par poora PV mila. Ab ek pod jisme PVC /data par mount ho. kubectl exec se echo hi > /data/a. Pod hatao, naya pod banao, aur cat /data/a: data bacha hai. Phir PVC hatao aur dekho ki PV Released ho gaya aur data abhi bhi disk par hai. Doosra part: kubectl get storageclass dekho, ek PVC bina PV ke banao, aur dekho ki PV khud ban gaya. Kind mein wo tabhi banta hai jab koi pod PVC ko use kare. kubectl describe pvc aur kubectl get events mein poori kahani. Safai: PVC, PV, aur pods.

## Recap aur Bridge

Recap: PV, PVC, StorageClass aur reclaim policy. Ab bahar se andar aane ka ek raasta, aur production ki suraksha. Kahaani mein agla kadam: grand entrance ka concierge, intercom ke niyam, aur franchise kit.

---

# EPISODE 4: Ingress, NetworkPolicy, RBAC aur Helm

## Ek Entrance, Kai Stalls (sirf kahaani)

Har stall ke liye landlord ka alag marshal lagao, to har ek ka alag address aur alag bill. Isliye ek grand entrance aur ek concierge, jo har guest se poochta hai kahan jaana hai: seedha front-desk screen, /api/rooms housekeeping, /api/bookings reservations. Concierge ke niyam ek card par likhe hain, par desk ke peeche koi staff na ho to card kuch nahi karta. HTTPS ka sealed envelope bhi concierge ke paas. Ab andar ki baat: expo mein har stall har stall ko phone kar sakti hai. Agar front-desk stall par koi kabza kar le, to wo seedha records stall tak pahunch jaata hai. Isliye intercom ke niyam. Pehle "is section mein koi call nahi". Phir allow list: reservations records ko ek line par bula sakti hai, aur concierge ke section se teen public stalls tak call. Niyam tabhi chalte hain jab switchboard unhe maane. Har stall ek pehchaan badge pehenti hai, aur coordinator ki ek permission list us badge par lagi hai: "tum notice board padh sakti ho." Poochho: kya ye badge secrets padh sakta hai? Jawab: nahi. Aur aakhir mein franchise kit: templates aur har section ke liye settings form; ek hukm se poora expo, ek se upgrade, ek se rollback. Ab asli naam.

## Ab Asli Naam: Ingress, Controller, NetworkPolicy, RBAC, Helm

Grand entrance ka concierge hai Ingress, aur desk ke peeche ka staff Ingress controller. Intercom ke niyam hain NetworkPolicy, aur switchboard hai network plugin. Stall ka pehchaan badge hai ServiceAccount, permission list Role, aur use badge par lagana RoleBinding. Franchise kit hai Helm chart, aur settings form values.yaml.

## Har Service ka Alag Load Balancer?

Agar har service ke liye alag LoadBalancer banao, to har ek ka alag IP aur alag bill. Ingress ek hi entry deta hai, jo HTTP rules se tay karta hai ki kaun si request kaun si service ko jaaye. Rule host aur path par chalte hain: atithi.example ka / web ko, /api/rooms rooms-service ko, /api/bookings bookings-service ko.

## Ingress aur uska Controller

Ingress sirf ek rule ka object hai. Rule ko asli mein chalane ke liye Ingress controller chahiye: Traefik jaisa koi controller, ya cloud ka apna. Ek zaroori khabar: community ka ingress-nginx March 2026 mein retire ho gaya, isliye naye kaam mein use mat chuno; Gateway API ya kisi maintained controller ki taraf jao. Controller ke bina Ingress likha rehta hai, kaam nahi karta. GKE mein built-in controller ek Google load balancer banata hai. Ingress mein ingressClassName se controller chuna jaata hai, aur TLS ke liye Secret mein certificate jodte hain, jaise Session 11 mein load balancer par HTTPS.

## NetworkPolicy

By default Kubernetes mein koi bhi pod kisi bhi pod se baat kar sakta hai, kisi bhi namespace mein. Agar web pod hack ho jaaye, to hamlavar seedha database tak pahunch sakta hai. NetworkPolicy ek allow-list hai: kaun kisse baat kare. Pehle default-deny lagao: namespace ka sab traffic band. Phir sirf zaroori raaste kholo: postgres ke pods sirf bookings-service ke pods se port 5432 par traffic lein. Dhyaan: policy tab kaam karti hai jab cluster ka network plugin use enforce kare. Apne cluster mein check karo, kyunki kuch local clusters mein policy likhne par bhi asar nahi hota. Aur agar egress bhi deny karo, to DNS ke liye raasta kholna mat bhoolo.

## RBAC: Kaun Kya Kar Sakta Hai

NetworkPolicy batati hai ki pods aapas mein kaun baat karein. RBAC alag hai: kaun Kubernetes API par kya kar sakta hai. Har service ko apni ServiceAccount do, aur ek Role jisme sirf zaroori ijaazat hon, jaise apne namespace ke ConfigMap padhna. Role ko RoleBinding se jodo. Check karne ke liye kubectl auth can-i list secrets --as=system:serviceaccount:atithi:bookings-sa -n atithi. Jawab no hona chahiye. Aur pod ko khud bhi kasna: non-root user, read-only filesystem, aur kam capabilities, jaise Session 22 mein docker run ke flags the, bas ab pod ke YAML ke securityContext mein.

## Helm

Teen services ke liye teen YAML theek hain. Par das services aur teen namespaces ke liye copy paste ka jungle ban jaata hai. Helm Kubernetes ka package manager hai: ek chart mein templates aur values.yaml hota hai, aur har environment ke liye alag values file. helm lint chart ko jaanchta hai, helm template bina lagaye final YAML dikhata hai. helm install atithi ./atithi -f values-prod.yaml poori app lagata hai, helm upgrade update karta hai, aur helm rollback atithi 1 pichhle release par wapas. Chart bhi Git repo mein rehta hai, pull request ke saath.

## Khoj ka Kram

Ab ek table jo apne paas rakho. Pod Pending: kubectl describe pod ke Events: jagah, quota ya storage. CrashLoopBackOff: kubectl logs --previous, aur exit code. ImagePullBackOff: image ka naam ya registry ki ijaazat. Service ke endpoints khaali: label aur selector ka mismatch. Ingress se 502 ya 404: backend pod Ready nahi, port galat, ya path galat. PVC Pending: koi matching PV ya StorageClass nahi. Aur sabka pehla kadam wahi: kubectl get events --sort-by=.lastTimestamp aur describe. Session 5 ka seedha sawaal: pehle jaano kya toota, phir badlo.

## Lab: Ingress aur NetworkPolicy

Lab. Ek Ingress YAML likho: / web ko, /api/rooms rooms-service ko, /api/bookings bookings-service ko. Local cluster mein Helm se Traefik jaisa maintained controller lagao, jaise helm install traefik traefik/traefik -n traefik --create-namespace, aur GKE mein built-in. Ek jaal: Ingress path ko jyon ka tyon service tak bhejta hai. /api/rooms rooms-service ko jaaye to wo /api/rooms/health dekhega aur 404 dega. Isliye service ko wahi prefix do, ya controller ka strip-prefix rule lagao. Apply karke teeno raaste curl se test karo. Phir atithi namespace mein ek default-deny NetworkPolicy lagao: pods aapas mein baat nahi kar paate. Ab sirf zaroori allow policies jodo: web se rooms aur bookings, bookings se rooms aur postgres, aur controller ke namespace se web, rooms aur bookings. Controller wali policy bhoolne par default-deny ke baad Ingress bhi pods tak nahi pahunchta. Test pod se web se postgres tak koshish karo: nahi pahunchta. Ek ServiceAccount banao aur kubectl auth can-i se check karo. Aakhir mein helm template chalao. Safai: namespace hatao, PVC hatao. Ab handover note likho: kaun si services chal rahi hain, kaise pahunchenge, data kahan rehta hai, kitna kharcha, undo kaise, aur known gaps. Yahan gaps ye hain: database ek hi hai bina replica aur backup ke, aur abhi koi TLS nahi.

## Recap aur Bridge

Recap: Ingress, storage, NetworkPolicy, RBAC aur Helm: ek poori microservices app. Ab ek sawaal jo har raat poocha jaayega: ye sab theek chal raha hai, ye hum kaise jaanenge? Agle session mein Prometheus aur Grafana. Kahaani mein agla kadam: control room, meter reader, alarm desk aur screens ki deewar.
