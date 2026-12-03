# 🎙️ 02a: TELEPROMPTER / READ-ALOUD SCRIPT: SESSION-23_kubernetes-architecture

*Extracted word-for-word from `02_script.md` by `tools/teleprompter/extract.py` (voiceover prose only; [VISUAL] directives, code fences and metadata removed; markdown stripped). If you edit spoken text, edit the script first, then re-run extraction. `teleprompter/` videos are built from this file.*

**Spoken words:** ~3,774 · **Episodes:** 4

---

# EPISODE 1: Kubernetes kyun

## Sau Stalls, Das Halls (sirf kahaani)

Ek stall lagana aasaan hai. Ab Atithi ki dus services hain, har ek ki kai stalls, aur das halls. Koi stall band hui to dobara lagao. Kisi hall par zyada bojh ho to stalls doosre hall mein. Naya design aaya to bina guests ko roke ek ek karke badlo. Raat ke teen baje koi hall hi band ho jaaye, to uski stalls ka kya? Ek insaan ye sab haath se nahi kar sakta. Isliye expo coordinator aata hai. Aap use likh kar dete ho: "hamesha paanch housekeeping stalls chalti rahein." Coordinator khali jagah wale hall mein stall lagata hai, band stall ki jagah catalogue se nayi stall, festival season mein zyada stalls, naya design ek ek karke, stalls ko ek doosre ka extension number, aur notice boards. Stall desk ek stall lagati hai, layout chart ek hall mein kuch stalls, aur coordinator bahut saare halls mein. Par sach ye bhi hai: chhote kaam ke liye coordinator bahut bhaari ho sakta hai. Aur coordinator ka daftar chalana mushkil hai, isliye landlord khud ye daftar chalane ki seva deta hai. Ab asli naam.

## Ab Asli Naam: Kubernetes, Cluster, Node, Managed

Expo coordinator hai Kubernetes, ek container orchestrator. Coordinator ke under saare halls hain cluster, aur ek hall hai node. Likha hua hukm hai desired state. Stall desk, layout chart aur coordinator hain Docker, Compose aur Kubernetes. Aur landlord ka chalaya daftar hai managed Kubernetes: GKE, EKS ya AKS.

## Kubernetes Kya Sambhalta Hai

Ab Atithi ke paas dus services hain, har ek ke kai containers, aur das servers. Kubernetes chhe kaam sambhalta hai. Scheduling: kaun sa container kis node par chalega. Self-healing: container mara to naya. Scaling: bheed mein zyada containers, baad mein kam. Rolling updates: naya version ek ek karke, aur galat nikla to rollback. Discovery aur load balancing: containers ek doosre ko naam se dhoondh sakein aur traffic baante. Aur config aur secrets ka prabandh. Ye sab Session 11 ke load balancer, Session 10 ke Auto Scaling aur Session 15 ke alarms ke vichar hain, jo ab containers ke liye ek hi jagah mil gaye. Kubernetes ka vichar Google ke andar ke Borg system se aaya, aur ab ye CNCF ke under open source hai.

## Docker, Compose aur Kubernetes

Docker ek container banata aur chalata hai. Compose ek host par kai containers define karta hai, development ke liye mast. Kubernetes kai nodes ke cluster par containers ko chalata, badhata aur zinda rakhta hai. Ye competitors nahi, alag star ke tool hain. Aur sach ye bhi hai ki ek chhoti team ke ek service ke liye Kubernetes bahut bhaari cheez ho sakti hai: ek ya do EC2 instances, ek Auto Scaling Group aur ek load balancer kaafi ho sakte hain. Hum Kubernetes isliye seekh rahe hain ki jahan scale aur bharose ki zaroorat hai, wahan ye kaise kaam karta hai. Aur control plane khud chalana mushkil hai, isliye zyadatar log GKE, EKS ya AKS jaisi managed service lete hain, jahan cloud provider control plane chalata hai.

## Lab: Dard Mehsoos Karo

Lab. Pehle problem mehsoos karo. for i in 1 2 3 4 5; do docker run -d --name w$i nginx:alpine; done. Phir docker kill w3 aur docker ps: chaar hi bache, aur koi use wapas nahi laayega. --restart unless-stopped crash par container wapas laata hai: humne sh -c 'sleep 3; exit 1' wale container ko do baar wapas aate dekha. Par docker kill se roka hua container wapas nahi aata, aur ye sab sirf usi ek host par hota hai. Ab socho ki poora host band ho jaaye, ya containers sau hon aur servers das. Docker ko us host ke bahar ki koi khabar hi nahi. Isi khali jagah ko Kubernetes bharta hai. Safai: docker rm -f w1 w2 w3 w4 w5.

Is session ka ticket, ATITHI-023. Mrs. Mehta kehti hain: "Sale wale din ek server gir jaaye to bhi site chalni chahiye, aur patching ke waqt guest ko pata na chale." Done when: teen nodes Ready, ek node band karo to wo lagbhag pachaas second mein NotReady dikhe aur uske pods chhe minute ke aas paas doosre node par aa jaayein, aur planned maintenance cordon aur drain se ho. Session ke ant mein ek chhota handover note likhna: kya banaya, kaise hatana hai, aur kaun si kami baaki hai.

## Recap aur Bridge

Recap: orchestration ka matlab, aur Kubernetes ke chhe kaam. Ab Kubernetes ke andar dekhte hain: control plane aur nodes. Kahaani mein agla kadam: coordinator ka daftar, aur har hall ka resident manager.

---

# EPISODE 2: Kubernetes ke Hisse

## Coordinator ka Daftar aur Halls (sirf kahaani)

Coordinator ka ek daftar hai, aur har hall mein uska ek aadmi. Daftar mein ek reception hai, jahan har hukm aata hai. Ek master record, jisme poori sachchai likhi hai: kitni stalls chahiye, kitni chal rahi hain. Ek allocation officer, jo har nayi stall space ke liye hall chunta hai. Aur floor checkers, har ek ek kism ke hukm par nazar rakhta hai. Ek liaison bhi hai, jo landlord se darwaze aur storerooms ke liye baat karta hai. Niyam: sab sirf reception se baat karte hain, master record ko koi seedha nahi chhoota. Har hall mein ek resident manager, jo us hall ki stall spaces ki list leta hai aur stall desk se stall lagwata hai. Aur ek extension switchboard. Coordinator seedha stall nahi, stall space chalata hai: ek stall, ya ek tight jodi jo ek address aur ek stock-folder share karti hai. Ek hukm ka safar: reception, master record, checkers hukm ko ginti mein aur ginti ko spaces mein badalte hain, allocation officer hall chunta hai, aur us hall ka resident manager stall lagwa kar wapas likhta hai. Do haadse alag hain. Daftar band ho to chalti stalls chalti rehti hain, par kuch naya nahi, aur band stall ki jagah koi nahi. Koi hall chup ho jaaye to lagbhag pachaas second mein checkers use nishaan lagate hain, aur kuch minute baad doosre halls mein nayi stalls lagti hain. Stall kabhi utha kar nahi le jaayi jaati. Aur jab aap khud hall band karna chaho: pehle entrance band, phir stalls ek ek karke bahar, phir entrance wapas khula. Kuch stalls har hall mein zaroori hain, wo wahin rehti hain. Aur ek niyam: kam se kam teen stalls hamesha khuli. Niyam zyada sakht ho, to hall khaali hi nahi hota. Ab asli naam.

## Ab Asli Naam: Control Plane, Node, Pod, Drain

Daftar hai control plane: reception kube-apiserver, master record etcd, allocation officer kube-scheduler, aur floor checkers controllers. Hall hai worker node: resident manager kubelet, stall desk container runtime, aur switchboard kube-proxy. Stall space hai pod, standing order Deployment, aur ginti ka hukm ReplicaSet. Entrance band karna, stalls bahar, entrance kholna hain cordon, drain aur uncordon, aur "kam se kam teen khuli" hai PodDisruptionBudget.

## Control Plane ke Chaar Mukhya Hisse

Cluster mein do tarah ki machines hain: control plane, jo faisle karta hai, aur worker nodes, jahan pods chalte hain. Jab kuch toote, sabse pehla sawaal yahi hota hai: gadbad control plane mein hai ya node par? Control plane ke chaar mukhya hisse. kube-apiserver: kubectl se lekar saare components isi se baat karte hain, aur koi bhi seedha etcd tak nahi jaata. etcd: ek key-value database jisme cluster ki poori state rehti hai, kya chahiye aur kya chal raha hai. etcd gaya to cluster andha ho gaya, isliye uska backup sabse zaroori hai, jaise Session 19 mein JENKINS_HOME ka. kube-scheduler: naye pod ke liye sahi node chunta hai. Aur kube-controller-manager: kai controllers ek saath chalte hain, jo desired state ko actual state se milate rehte hain. Cloud par ek cloud-controller-manager bhi hota hai, jo cloud ke load balancers aur disks se baat karta hai.

## Node ke Hisse aur Pod

Har worker node mein teen cheezein. kubelet: control plane ka agent, jo us node ke pods ki list leta hai, containers chalwata hai aur API server ko status batata hai. Container runtime, jaise containerd, jo asli mein container chalata hai. Aur kube-proxy, jo Services ke network rules sambhalta hai. Kubernetes seedha container nahi chalata, wo pod chalata hai. Ek pod mein ek ya kuch tight containers hote hain, jo ek IP aur storage share karte hain. Pod sabse chhota deployable unit hai, aur asthayi hai: wo mar sakta hai aur naya ban sakta hai. Isliye kabhi pod ke IP par bharosa mat karo.

## Ek Deployment ka Safar

Ek order ka poora safar dekho. Aap kubectl create deployment likhte ho. Ek: API server aapko authenticate karta hai, object validate karta hai, aur etcd mein likh deta hai. Do: Deployment controller ek ReplicaSet banata hai, aur ReplicaSet controller pod objects. Teen: scheduler har naye pod ke liye ek node chunta hai, resources dekhkar. Chaar: us node ka kubelet dekhta hai ki uske naam ka ek naya pod hai, aur runtime se container chalwata hai. Paanch: wo status API server ke zariye wapas likhta hai. Ek baat dhyaan dene wali: koi bhi component doosre ko seedha order nahi deta. Sab API server ke raaste baat karte hain. Isi liye debugging mein "kis step par atka?" ka jawab Events se milta hai.

## Jab Control Plane ya Node Girta Hai

Do alag haadse alag asar rakhte hain. Agar control plane gir jaaye, to jo pods chal rahe hain wo chalte rehte hain, kyunki kubelet apna kaam jaanta hai. Par naya pod schedule nahi hota, scaling ruk jaati hai, aur mara hua pod replace nahi hota. Isliye production mein control plane ki kai copies chalti hain, aksar teen, aur managed service mein cloud provider ye sambhalta hai. Agar ek node gir jaaye, to node controller dekhta hai ki kubelet ka status aana band ho gaya, kuch der intezaar karta hai, aur phir us node ke pods ko evict karta hai, aur ReplicaSet doosre nodes par naye pods banata hai. Humne lab mein node band kiya: lagbhag pachaas second baad node NotReady dikha, aur naye pods lagbhag chhe minute baad doosre node par aaye. Tab tak purane pods Running hi dikhte rahe. Ye tabhi chalega jab doosre nodes mein jagah ho, aur nodes alag Availability Zones mein phaile hon, jaise Session 14 mein.

Ab wahi node jab aap khud band karna chahte ho, patching ya reboot ke liye, to haadse ka intezaar mat karo, use tameez se khaali karo. Teen kadam. kubectl cordon NODE: node par naye pods schedule nahi honge, par jo chal rahe hain wo wahin rahenge. kubectl drain NODE: pods ko ek ek karke evict karo, taaki wo doosre nodes par ban jaayein. kubectl uncordon NODE: node phir schedulable. Lab mein teen baatein dikhin. Ek, drain bina flag ke ruk jaata hai kyunki har node par kindnet aur kube-proxy jaise DaemonSet pods hote hain, to --ignore-daemonsets lagana padta hai. Do, jis pod ke peeche koi Deployment nahi, usse --force ke saath drain karoge to wo hamesha ke liye delete ho jaata hai, wapas nahi aata. --force roz ka flag nahi hai, ye "main ye pod khone ko taiyaar hoon" hai. Teen, uncordon pods ko wapas nahi bhejta, wo jahan the wahin rehte hain. Aur ek suraksha: PodDisruptionBudget. Aap likhte ho "kam se kam teen pods hamesha chalte rahein", aur drain ek ek karke chalta hai. Agar budget itna sakht ho ki ek bhi pod hata na sako, to drain atak jaata hai aur node cordoned hi reh jaata hai. Lab mein humne yahi dekha.

## Lab: Apne Cluster ke Hisse Dekho

Lab. Ye episode agle episode ke cluster ke baad bhi kar sakte ho. kubectl get nodes -o wide mein nodes, unka IP aur version. kubectl get pods -n kube-system mein control plane aur system ke pods: kube-apiserver, etcd, kube-scheduler, kube-controller-manager, coredns, kube-proxy. kubectl describe node NODE_NAME mein capacity, allocatable, conditions, aur node par chalte pods dekho. Allocatable aur capacity ka farq: kuch hissa system ke liye rakha jaata hai, par kind mein dono barabar dikhte hain. Aur kind mein kindnet ka bhi ek pod har node par hai, jo network ka plugin hai. GKE jaise managed cluster mein control plane ke pods aapko dikhenge hi nahi, kyunki wo cloud provider ke paas hain. Phir lab guide ka B3b karo: ek node ko cordon, phir drain --ignore-daemonsets, phir uncordon, aur ek PodDisruptionBudget ke saath dekho ki drain kab atakta hai.

## Recap aur Bridge

Recap: control plane, node, pod, ek order ka safar, aur node ko surakshit khaali karna. Ab Kubernetes ka sabse bada vichar: aap likho kya chahiye, Kubernetes khud karega. Kahaani mein agla kadam: master record mein likha hukm, aur floor checkers ka chakkar.

---

# EPISODE 3: Desired State

## Likha Hua Hukm (sirf kahaani)

Master record mein ek hukm likha hai: housekeeping stalls, paanch. Asliyat mein chaar khuli hain. Ek floor checker lagataar ek chakkar lagata hai: dekho, milao, sudharo. Paanchvi stall lag jaati hai, aur chakkar chalta rehta hai. Do tareeke se hukm diya ja sakta hai. Kadmon ki list: lagao, phir ek aur, band ho to phir lagao. Ya ek line jisme bas likha ho ki kya chahiye. Coordinator doosra tareeka maanta hai. Har hukm ka ek tay roop hai: kis niyam-pustika ka hai, kis kism ka hukm hai, uska naam aur stickers, aur aap kya chahte ho. Aur ek aakhri hissa jo coordinator khud bharta hai: abhi asliyat kya hai. Stall spaces par stickers lagte hain, jaise "app: rooms", aur checker sticker se spaces chunta hai, naam se nahi. Agar sticker mein ek akshar galat ho, to wo space chupchap chhoot jaati hai, aur koi shikayat bhi nahi karta. Reception par hukm dene ki teen khidkiyan: "sirf naya", jo pehle se ho to mana kar de; "naya ya badlaav", jo yaad rakhe ki aapne kya likha; aur "poora badlo". Aur ek preview: kya badlega, pehle dikhao. Ab asli naam.

## Ab Asli Naam: Desired State, Reconciliation, Objects, Labels

Likha hukm hai desired state, aur asliyat actual state. Checker ka chakkar hai reconciliation loop. Kadmon ki list imperative hai, ek line declarative. Hukm ka roop hai object ke hisse: apiVersion, kind, metadata, spec, aur coordinator ka bhara status. Stickers hain labels, aur sticker se chunna selector. Teen khidkiyan hain create, apply aur replace, aur preview kubectl diff.

## Declarative vs Imperative aur Loop

Kubernetes mein aap batate ho ki aap kya chahte ho, jaise paanch rooms-service pods, aur Kubernetes lagataar use sach banaye rakhta hai. Ise desired state kehte hain, aur jo asli mein chal raha hai use actual state. Imperative mein aap steps batate ho: ye karo, phir ye karo, aur agar wo mare to phir ye karo. Declarative mein aap end result likhte ho: "mujhe rooms-service ke teen pods chahiye." Controllers ek loop chalate hain: dekho abhi kya hai, tulna karo ki kya hona chahiye, farq ho to sudharo. Isi ko reconciliation loop kehte hain. Isi liye ek pod mara to controller dekhta hai ki do hain aur teen chahiye, aur ek naya bana deta hai, bina kisi ke kahe. Ye wahi soch hai jo aage Terraform mein dikhegi: pehle batao ki kya chahiye, phir tool ko farq nikaalne do.

## Object ke Chaar Hisse

Kubernetes mein har cheez ek object hai, aur har object ke YAML mein chaar hisse. apiVersion: kaun si API ka hissa, jaise pod ke liye v1 aur Deployment ke liye apps/v1. kind: object ka type. metadata: naam, labels, namespace. spec: aap kya chahte ho. Ek paanchva hissa status hai, jo Kubernetes khud likhta hai: actual kya hai. Ise aap nahi likhte. Agar kisi kind ka apiVersion yaad na ho, to kubectl api-resources | grep replicaset batata hai apps/v1. Aur har field ka matlab kubectl explain pod.spec.containers se built-in milta hai, bina Google kiye. Ye do commands YAML likhte waqt sabse bade dost hain.

## Labels aur Selectors

Labels chhote key-value tag hain, jaise app: rooms. Selector un labels ke zariye objects ko chunta hai. Isi tarah ReplicaSet apne pods ko pehchanta hai, aur Service apne pods ko, naam se nahi, label se. Ye design bahut flexible hai: pods badalte rehte hain, par label wahi rehta hai. Ek chhota jaal bhi hai. Agar selector aur pod ke label mein ek akshar ka bhi farq ho, to Service ya ReplicaSet use dekh hi nahi paata, aur koi error bhi nahi aata. Wo sirf chupchap khaali rehta hai. Isliye "kuch nahi ho raha" wale haalat mein pehle labels mila kar dekho.

## create, apply, replace

YAML ko cluster tak pahunchane ke teen tareeke. kubectl create -f naya object banata hai, aur wo pehle se ho to error deta hai. kubectl apply -f banata bhi hai aur update bhi karta hai, aur ye aapke likhe hue ko yaad rakhta hai, isliye roz ke kaam ke liye wahi sahi hai. kubectl replace -f purane object ko file se badal deta hai, aur object na ho to fail hota hai. Hatane ke liye kubectl delete -f file.yaml, jo wahi object hatata hai jo file mein likha hai. Aur kuch badalne se pehle kubectl diff -f file.yaml dikha deta hai ki kya badlega. File Git repo mein hogi, aur badlaav pull request se, jaise Session 17 ki Jenkinsfile. Field ka matlab bhool jao to kubectl explain pod.spec.containers cluster se seedha batata hai, aur kubectl api-resources har object ka naam aur short form, jaise po, deploy, svc. Ye dono commands lab aur interview, dono mein kaam aate hain.

## Lab: Pod Mara, Naya Aaya

Lab. kubectl create deployment rooms --image=nginx:alpine --replicas=3. Ek terminal mein kubectl get pods -w chalaye rakho. Doosre mein ek pod ka naam lekar kubectl delete pod POD_NAME. Dekho: ek pod Terminating hota hai, ek naya Pending se Running hota hai, aur total teen hi rehte hain. Ye self-healing hai, aur ye wahi loop hai jo abhi samjha. Ab kubectl scale deployment rooms --replicas=5 aur dekho ki do aur aaye. Phir pod ke labels dekhne ke liye kubectl get pods --show-labels, aur ek pod ka label kubectl label pod POD app=other --overwrite se badlo: ReplicaSet use apna maanna chhod dega, aur ek naya bana dega. Safai: kubectl delete deployment rooms.

## Recap aur Bridge

Recap: desired state, objects, labels, aur create, apply, replace. Ab apna cluster banate hain, aur kubectl se pehla pod chalate hain. Kahaani mein agla kadam: reception ka remote, aur pehli stall space.

---

# EPISODE 4: kubectl aur Pehla Pod

## Reception ka Remote (sirf kahaani)

Aapke haath mein ek remote hai, jo sirf coordinator ki reception se baat karta hai. Remote ke andar ek card hai, jisme kai expos ke number hain: practice, staging, production. Sabse bada haadsa: practice wala safai ka hukm galti se production expo ko chala jaana. Isliye hukm se pehle dekho ki abhi kaun sa number laga hai. Seekhne ke liye ek practice expo apne laptop par hi lag jaata hai. Pehli stall space teen tareeke se: seedha hukm; ya hukm kaagaz par likhwao par reception ko mat do, phir use sudharo; aur sudhara hua hukm do. Space ko padhna seekho: kis hall mein hai, usme kitni stalls hain, unme se kitni khuli hain, jaise "do mein se ek", aur kaun se designs. Aur space ki file ke neeche uski diary: kya hua, kab hua, aur kisne bataya. Kuch gadbad ho, to pehle diary. Aur yaad rakho, lagi hui space mein bas kuch hi cheezein badal sakti hain, jaise stall ka design. Ab asli naam.

## Ab Asli Naam: kubectl, Context, kind, Dry-run, READY, Events

Remote hai kubectl, aur expos ka card hai ~/.kube/config ke contexts. Laga hua number hai current-context. Practice expo hai kind, minikube ya Docker Desktop. Kaagaz par hukm hai --dry-run=client -o yaml. "Do mein se ek" hai READY column, aur space ki diary hai Events.

## Cluster ka Remote: kubectl aur Context

kubectl API server se baat karta hai, aur kis cluster se baat karni hai, ye ~/.kube/config mein likha hota hai, jisme kai contexts ho sakte hain: ek lab ka, ek staging ka, ek production ka. Sabse aam disaster: production ke context par lab wali delete command chal jaana. Isliye command chalane se pehle context dekho: kubectl config current-context. Aur ek achhi aadat: production context ke naam ko lal rang ke prompt mein dikhao, aur kubectl config use-context se jaan boojh kar badlo.

## Local Cluster aur Command ka Pattern

Seekhne ke liye local cluster banate hain: kind, minikube, ya Docker Desktop ka Kubernetes. Commands ka pattern aasan hai. kubectl get list dikhata hai. describe ek object ki poori detail aur sabse neeche Events. logs container ke logs. exec -it andar jaane ke liye. apply -f YAML se banane ya badalne ke liye, aur delete. -o wide extra columns, -o yaml poora object, aur -n namespace ke liye. Ye pattern har resource par ek jaisa chalta hai: kubectl get pods, get deployments, get services. Aur kubectl get all ek namespace ki badi cheezein ek saath dikhata hai.

## Pehla Pod: Teen Tareeke

Pod banane ke teen tareeke. Seedha: kubectl run rooms --image=nginx:alpine, jahan rooms pod ka naam aur --image container image. Doosra: YAML haath se likhne ki jagah kubectl se banwao: kubectl run rooms --image=nginx:alpine --dry-run=client -o yaml > rooms-pod.yaml. --dry-run=client object banata hai par cluster mein rakhta nahi, aur -o yaml use YAML mein likhta hai. Teesra: us file ko kholo, jo badalna ho badlo, aur kubectl apply -f rooms-pod.yaml. YAML file ko manifest bhi kehte hain. Ye dry-run wali trick roz kaam aati hai, kyunki khaali page se YAML likhne se behtar hai ki kubectl ka likha hua dhancha badlo.

## Pod ko Padhna: describe aur READY

kubectl get pods -o wide ke columns: NAME, READY, STATUS, RESTARTS, AGE, IP aur NODE. NODE column batata hai ki pod kis node par hai, aur sabse tez tareeka wahi hai. READY mein x/y hota hai: y pod ke andar kitne containers hain, aur x mein se kitne ready hain. Matlab 1/2 ka arth hai ki pod mein do containers hain aur ek hi ready hai. READY pods ki ginti nahi hai. Ab kubectl describe pod rooms: usme image, state, mounts, conditions, aur sabse neeche Events ki table: Type, Reason, Age, From, Message. Kuch galat ho to pehle wahi dekho. Kaun sa node, kitne containers, kaun si images, kis container ki kya state, aur kyun error: in paanch sawaalon ke jawab describe mein hain.

## Pod Badalna aur Hatana

Pod ka image badalne ke do tareeke. Ek: YAML mein image ka naam badlo aur kubectl apply -f rooms-pod.yaml. Do: chalte object ko seedha badlo, kubectl edit pod rooms, jo pod ka YAML kholta hai, aur save karne par pod/rooms edited likhta hai. Dhyaan: ek chalte pod mein sirf kuch hi fields badal sakte hain, jaise image. Baaki ke liye pod ko hatana aur dobara banana padta hai. Isiliye asli kaam mein hum pod ko seedha nahi, Deployment ke zariye chalate hain, jo agle session mein aayega: wo image badalne par khud naya pod banata hai aur purana hatata hai. Hatane ke liye kubectl delete pod rooms.

## Lab: Cluster Banao aur Pehla Pod Chalao

Lab. kind create cluster --name lab, ya minikube start, ya Docker Desktop mein Kubernetes on karo. kubectl config current-context se pakka karo ki aap lab cluster par ho. kubectl get nodes mein Ready dekho. Ab Session 22 ki rooms:slim image lo. Local cluster ko usse dene ke liye kind load docker-image rooms:slim --name lab, ya minikube mein minikube image load rooms:slim. Pod YAML kubectl run rooms --image=rooms:slim --dry-run=client -o yaml se banao, usme imagePullPolicy: IfNotPresent jodo, aur kubectl apply -f. Ek jaal: tag latest ho to Kubernetes har baar registry se pull karna chahta hai, aur local image milti nahi. Phir kubectl port-forward pod/rooms 8080:5000 aur dusre terminal mein curl localhost:8080/health. describe ke Events mein pod ki poori kahani padho. Safai: kubectl delete pod rooms, aur cluster band: kind delete cluster --name lab.

## Recap aur Bridge

Recap: kubectl, local cluster, pehla pod, aur describe ke sawaal. Par pod akela asthayi hai. Agle session mein asli workloads: pod ki sehat aur exit code, Deployments, Services, namespaces, aur cloud par GKE. Kahaani mein agla kadam: standing order, extension number, aur landlord ka chalaya coordinator.
