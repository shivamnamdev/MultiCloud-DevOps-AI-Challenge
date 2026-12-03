# 🎙️ 02a: TELEPROMPTER / READ-ALOUD SCRIPT: SESSION-24_kubernetes-workloads-on-gke

*Extracted word-for-word from `02_script.md` by `tools/teleprompter/extract.py` (voiceover prose only; [VISUAL] directives, code fences and metadata removed; markdown stripped). If you edit spoken text, edit the script first, then re-run extraction. `teleprompter/` videos are built from this file.*

**Spoken words:** ~4,247 · **Episodes:** 4

---

# EPISODE 1: Pod ki Sehat

## Paanch Beemar Stall Spaces (sirf kahaani)

Subah khabar aayi ki housekeeping sust hai. Coordinator ke board par paanch stall spaces, aur paanch alag nishaan. Pehle kaun sa? Ek hi aadat: board ka haal padho, counter ka sign padho, aur diary padho. Har space ka ek haal hota hai: hall ka intezaar, khuli, kaam pura, fail, ya hall jawab nahi de raha. Counter ke sign wahi hain jo Session 21 mein dekhe, plus do naye: "permission nahi", aur "jo kaam bola wo design mein hai hi nahi". Space ki file ke neeche diary hai, aur jo stall pehle us space mein thi, uska logbook ek baar dekhne ke liye bacha rehta hai. Koi space hall ka intezaar kyun karti hai? Ya kisi hall mein itni table space aur bijli nahi. Ya hall ki entry shart hai, "sirf pass wale andar", aur stall ke paas pass nahi. Ya stall khud kehti hai "mujhe sirf disk=ssd sticker wala hall chahiye", aur aisa hall hai hi nahi. Aur ek aur beemari: stall khulti hai, band hoti hai, phir khulti hai, aur har baar intezaar doguna. Wajah aksar stall ki apni hai. Ab asli naam.

## Ab Asli Naam: Phases, Statuses, Events, Taints

Board ka haal hai pod phase, aur paanch nishaan hain STATUS column. Counter ka sign hai exit code. Diary hai Events, aur pichhli stall ka logbook hai logs --previous. Hall ki entry shart hai taint, aur pass hai toleration. Sticker maangna hai nodeSelector. Aur khulti-band hoti stall hai CrashLoopBackOff.

## Pod ke States

Session 23 mein humne pod chalaya aur wo Running tha. Asli kaam mein kubectl get pods ki list mein paanch pods paanch alag status dikha sakte hain. Is episode ki aadat: status padho, exit code padho, describe ke Events padho. Pod ke paanch asli phases hain. Pending: pod ban gaya par abhi chalu nahi hua, aksar kyunki kisi node mein itna CPU ya memory nahi, ya jis storage ki zaroorat hai wo nahi mila. Running: pod ek node par schedule hua hai aur kam se kam ek container chal raha hai. Succeeded: saare containers kaam poora karke theek tareeke se band hue, jobs ke liye normal. Failed: ek ya zyada container non-zero exit code ke saath band hua. Unknown: node tak pahunch nahi paa rahe. Ek zaroori sudhaar: CrashLoopBackOff aur Terminating phases nahi hain. Ye wo status hain jo kubectl get pods ke STATUS column mein dikhte hain, jaise ImagePullBackOff aur ContainerCreating. Roz dikhte yahi hain, isliye inhe jaanna zaroori hai.

## Exit Code: Container Ne Kya Kaha

Container ka exit code uski aakhri baat hai. Zero: theek se khatam. Ek: aam error, jaise web server config na milne se start nahi hua. 126: permission denied, yaani file executable nahi, chmod ki dikkat, jo Session 4 ka sabak hai. 127: command mili hi nahi, jaise container ne aisi command chalayi jo image mein hai hi nahi. 137: SIGKILL se kill hua, aur sabse aam wajah memory limit paar karna, yaani OOMKilled, jisme kernel process ko maarta hai. Ye 128 plus 9 hai, yaani signal 9. 143: 128 plus 15, SIGTERM, jo tab aata hai jab kubelet ne use band hone ko kaha. Ye Session 5 aur 21 ke signals hain. Exit code ka matlab jaan liya to aadha debugging ho gaya.

## describe, Events aur logs --previous

Pod ki kahani kubectl describe pod ke sabse neeche Events table mein hai: kab schedule hua, kab image pull hui, kab fail hua, aur kyun. Upar Containers section mein har container ki State aur Last State hai: usme Reason aur Exit Code hota hai, jaise OOMKilled aur 137. Ab ek sawaal jo har engineer ko milta hai: "raat ke barah baje pod restart hua, par ab naya container chal raha hai, to purane ke logs kahan?" kubectl logs POD -c CONTAINER --previous pichhle container ke logs deta hai, wahi jo crash hua tha. Jab pod mein ek se zyada containers hon, to -c se naam batao. Aur agar pod mein ek hi container hai, to bhi --previous crash ke baad sabse pehla command hai.

## Pending aur CrashLoopBackOff

Do status sabse zyada rulate hain. Pending: describe ke Events mein likha aata hai jaise "teen mein se koi node nahi jisme itna CPU ho." Wajah: pod ne zyada resources maange, ya jis disk ki zaroorat hai wo nahi mili, ya node ka koi niyam match nahi hua. Hal: request kam karo ya node jodo. "Node ka niyam" do tarah ka hota hai, aur lab mein dono dikhe. Pehla, taint: node par likha hota hai "yahan sirf wahi pod aaye jiske paas matching toleration ho." Agar saare workers taint hain aur pod ke paas toleration nahi, to pod Pending rehta hai aur Events mein likha aata hai "untolerated taint". Toleration jodo to chal padta hai, aur taint hata do to Pending pod apne aap schedule ho jaata hai. Dhyaan: NoSchedule chal rahe pod ko chhodta hai, par NoExecute use nikaal deta hai. Doosra, nodeSelector: pod kehta hai "mujhe sirf disk=ssd label wala node chahiye." Agar kisi node par wo label hi nahi, to pod Pending, aur label lagate hi chal padta hai. Taint pods ko door rakhta hai, nodeSelector pod ko kheenchta hai. Ye cordon aur drain se alag cheez hai, wo pods ko hataate hain. CrashLoopBackOff: container start hota hai, mar jaata hai, kubelet use phir chalata hai, aur har baar ruk ruk ke, kuch second se badhte badhte kuch minute tak. Wajah aksar app ki apni galti: database tak abhi pahunch nahi paayi, koi environment variable, ConfigMap ya Secret nahi mila, ya galat command. Hal: logs --previous, phir exit code. Pehle logs, phir change.

## Lab: Paanch Beemar Pods

Lab. Paanch beemar pods banao, ek ek kubectl run ya YAML se. Ek: image nginx:doesnotexist. Do: --command -- sh -c 'exit 1'. Teen: ek container jo tail /dev/zero chalaye aur uski memory limit 32Mi ho. Chaar: ek pod jiski CPU request sau ho. Paanch: sh -c nosuchcmd. Ab har ek ke liye kubectl get pods, phir kubectl describe pod, aur likho: status, exit code, event ka sabse zaroori shabd. Ek hafta aap yahi order dohrao: status se shuru, describe ke Events, logs --previous agar crash ho, aur exit code se wajah. Dhyaan: ek pod mein dusra container jodkar READY ko 1/2 dikha kar dekho, aur samjho ki ye containers ki ginti hai, pods ki nahi. Safai: kubectl delete pod --all.

Is session ka ticket, ATITHI-024. Mrs. Mehta kehti hain: "Sale ke din service apne aap badh jaaye, aur naya release kharab nikle to purana turant wapas aaye." Done when: paanch beemar pods ki paanch wajah tum bata sako, ek kharab release rollout undo se wapas ho, ek Service naam se pods tak pahunchaye, aur HPA load mein pods badhaye. GKE par cluster paise leta hai, to usi din delete karna. Ant mein handover note likhna.

## Recap aur Bridge

Recap: pod ke states, exit code, describe aur --previous. Par ab bhi ek akela pod mara to koi wapas nahi laata. Agle episode mein Deployment. Kahaani mein agla kadam: standing order, aur stalls ki ek ek karke adla-badli.

---

# EPISODE 2: ReplicaSet aur Deployment

## Standing Order (sirf kahaani)

Ek akeli stall space hata do, to wo gayi, aur koi wapas nahi laata, kyunki kisi ne "hamesha teen" kaha hi nahi. Isliye ginti ka hukm: "is sticker ki teen spaces hamesha." Uske teen khaane: kitni chahiye, kitni bani, kitni taiyaar. Ek mazedaar baat: aapne haath se ek stall lagayi jiska sticker same hai, to ginti ka hukm use apni maan leta hai, aur ginti poori hone par hata bhi sakta hai. Ginti ke hukm ke upar standing order hai. Design badla, to standing order ek naya ginti ka hukm likhta hai, naye ko badhata hai aur purane ko ghatata hai, ek ek karke, event khula rehte hue. Do dial hain: adla-badli mein kitni extra stalls khadi ho sakti hain, aur kitni kam. Galat edition label wala design aaya, to nayi stalls khulti hi nahi, aur purani guests ko serve karti rehti hain. Standing order purane ginti ke hukm sambhal kar rakhta hai, isliye ek kadam mein purane design par wapas ja sakta hai. Har badlaav ke saath ek chhota note: kyun badla. Ab asli naam.

## Ab Asli Naam: ReplicaSet, Deployment, Rolling Update, Rollback

Ginti ka hukm hai ReplicaSet, aur standing order hai Deployment. Ek ek karke adla-badli hai rolling update, aur do dial hain maxSurge aur maxUnavailable. Purane design par wapas jaana hai kubectl rollout undo, aur badlaav ka note rollout history mein dikhta hai.

## Pod Mara, Koi Wapas Nahi Laya

Bare pod ko kubectl delete pod karo, to wo gaya, aur koi use wapas nahi laata, kyunki kisi ne "hamesha teen" kaha hi nahi. Isliye pods ko hum seedha nahi chalate. Pehla level hai ReplicaSet: ek object jo kehta hai "is label ke teen pods hamesha rahein." Doosra level Deployment hai, jo ReplicaSet ko sambhalta hai aur release ka kaam bhi. Dono ka status dekhna padta hai jab kuch galat ho.

## ReplicaSet ka YAML aur Columns

ReplicaSet ka YAML: apiVersion: apps/v1, kind: ReplicaSet. spec mein replicas, ek selector jo batata hai kaun se pods apne hain, aur template, jisme pod ka nuskha hai. Template ke labels selector se match hone chahiye, nahi to ReplicaSet banta hi nahi. kubectl get rs ke columns: DESIRED, CURRENT aur READY. DESIRED matlab kitne pods hone chahiye. CURRENT jitne bane hain. READY jitne taiyaar hain. kubectl describe rs NAME mein Containers ke neeche image dikhti hai, aur pods ready kyun nahi, ye kisi pod ka describe dekhne se pata chalta hai. Resource ka type hamesha likho: kubectl get new-replica-set nahi, kubectl get rs new-replica-set chalta hai.

## Scale, Replace aur Delete

ReplicaSet banane ke liye kubectl create -f, update ke baad kubectl apply -f, ya kubectl replace -f. Paanch pods tak le jaane ke do tareeke. kubectl scale rs rooms-rs --replicas=5. Ya kubectl edit rs rooms-rs, jahan spec mein replicas badal kar save karo. Hatane ke liye kubectl delete rs rooms-rs, ya kubectl delete -f rs.yaml. Ek naya sawaal: ek pod hata diya, phir bhi paanch hi kyun dikhte hain? Kyunki ReplicaSet dekhta hai ki desired paanch aur current chaar hai, aur turant ek naya bana deta hai. Ek hairan karne wali baat: agar aapne haath se ek pod banaya jiska label ReplicaSet ke selector se milta hai, to ReplicaSet use apna maan leta hai, aur ginti poori hone par use hata bhi sakta hai. Isliye labels sochkar rakho.

## Deployment: Release ka Maalik

Deployment ReplicaSet ke upar ka object hai. Aap Deployment likhte ho, wo ek ReplicaSet banata hai, aur ReplicaSet pods. Image badalne par Deployment ek naya ReplicaSet banata hai, aur purane ko dheere dheere kam karta hai. Isi ko rolling update kehte hain. maxSurge batata hai ki ek saath kitne extra pods ban sakte hain, aur maxUnavailable ki kitne kam ho sakte hain. Dono ka default pachchees percent hai. Purana ReplicaSet kuch samay bacha rehta hai, aur isi se rollback ho paata hai. Deployment ka READY column 3/3 hota hai, yaani teen mein se teen taiyaar. Dhyaan: pod ke READY mein containers gine jaate hain, Deployment ke READY mein pods. 0/4 ka matlab chaar pods chahiye aur ek bhi taiyaar nahi.

## Release, Galat Release aur Rollback

Naya version chalane ke liye YAML mein tag badal kar kubectl apply, ya kubectl set image deploy/rooms rooms=ghcr.io/atithi/rooms-service:1.0.1. kubectl rollout status deploy/rooms progress dikhata hai. rollout history purane revisions, aur rollout undo pichhle par wapas, ya --to-revision se kisi tay par. Agar nayi image galat ho, jaise tag ka naam galat, to naye pods ImagePullBackOff mein atak jaate hain, par purane pods chalte rehte hain, kyunki Deployment tab tak purane nahi hatata jab tak naye taiyaar na hon. Guests tak asar nahi. Ye tab hi sachchi suraksha hai jab pod mein readiness probe bhi ho, jise hum agle session mein dekhenge. Aur har release par change-cause ka note rakho.

## Lab: Deployment, Galat Release, Wapas

Lab. Deployment ka YAML kubectl create deployment rooms --image=nginx:1.26-alpine --replicas=3 --dry-run=client -o yaml > rooms.yaml se banao, aur kubectl apply -f rooms.yaml. Phir kubectl delete pod karke dekho ki replacement turant aata hai. Ab kubectl set image deploy/rooms nginx=nginx:doesnotexist, kyunki create deployment ne container ka naam nginx rakha hai. kubectl get pods mein naye pod ImagePullBackOff mein hain par purane Running. kubectl rollout status atka rahega. Phir kubectl rollout undo deploy/rooms. Ab sahi tag, nginx:1.27-alpine, set karo aur dekho ki pods ek ek karke badalte hain, aur kubectl rollout history mein revisions. Safai: kubectl delete deploy rooms.

## Recap aur Bridge

Recap: ReplicaSet, Deployment, rollout aur rollback. Ab sawaal: pods badalte rehte hain, to guests ko kaun sa address milega? Aur ek hi cluster mein dev, staging aur production ko kaise alag rakhein? Kahaani mein agla kadam: expo ke sections, aur permanent extension number.

---

# EPISODE 3: Namespaces aur Services

## Ek Expo, Teen Section, Ek Extension (sirf kahaani)

Ek hi expo mein dev, staging aur production, aur kai teams. Sab ek jagah ho, to naam takrate hain, aur ek ki galti doosre ko tod sakti hai. Isliye expo ke sections. Dev section mein bhi "backend" naam ki stall, staging mein bhi, aur koi takraav nahi. Section hatao, to uske andar ki har cheez hat jaati hai. Kuch cheezein kisi section ki hoti hi nahi, jaise khud halls. Ek section se doosre section ki stall ko bulana ho, to poora extension, section ke naam ke saath. Par yaad rakho, section deewar nahi hai: jab tak koi niyam mana na kare, koi bhi kisi ko phone kar sakta hai. Ab guest ka sawaal: stall space badalti rehti hai, aur uska apna number bhi. Jo usi number par phone karta rahe, uski call tootegi. Isliye ek permanent extension number: wo hamesha unhi stalls par bajta hai jinka sticker sahi hai aur jo taiyaar hain. Switchboard ke paas ek list hai: ye number abhi kin stalls par baj raha hai. Jo taiyaar nahi, wo list mein nahi. Number teen kism ke: sirf andar ka extension; har hall par ek hi range ka ek darwaza number; aur saamne landlord ka marshal, sadak ke public address ke saath, jo paisa leta hai. Ab asli naam.

## Ab Asli Naam: Namespace, Service, Endpoints, Service Types

Expo ka section hai namespace, aur poora extension hai <service>.<namespace>.svc.cluster.local. Section deewar nahi, kyunki bina NetworkPolicy ke isolation nahi. Permanent extension number hai Service, aur switchboard ki list hai endpoints. Teen kism ke number hain ClusterIP, NodePort aur LoadBalancer.

## Namespace kyun aur uske Commands

Ek cluster mein dev, staging aur production ho, to naam takrate hain: dono jagah frontend aur backend. Namespace cluster ke andar ek alag hissa hai: alag naam, alag access, alag resource ki hadd. Notes ki ek achhi misaal: cluster ek library hai aur namespace alag alag bookshelf; do shelf par ek hi naam ki kitaab ho sakti hai. Namespace ka YAML: apiVersion: v1, kind: Namespace, aur metadata mein name aur labels. Naam mein underscore nahi chalta, isliye dev-team, dev_team nahi. Bina YAML ke kubectl create namespace dev. kubectl get namespaces list, describe detail. Kisi namespace mein kaam ke liye -n dev: kubectl get pods -n dev, kubectl run redis --image=redis -n dev, kubectl create -f x.yaml -n dev. Ek pod kis namespace mein hai ye bhoolo to kubectl get pods -A | grep blue. Flag -A ya --all-namespaces hai. Ek khatra: kubectl delete namespace dev us namespace ki saari cheezein hata deta hai. Aur kuch cheezein namespace ki hoti hi nahi, jaise nodes aur persistent volumes. Cluster ke default namespaces: default, kube-system, kube-public aur kube-node-lease.

## Namespace Badalna aur Namespace Paar Baat

Har command ke saath -n dev thakane wala hai. Isliye kubectl config set-context --current --namespace=dev: ab bina -n ke har command dev namespace mein chalega. Isme bhi khatra: bhool jao ki ab dev mein ho. Isliye prompt mein namespace dikhao. Kya ek namespace ka pod doosre namespace ke pod se baat kar sakta hai? Haan, service ke poore naam se: <service>.<namespace>.svc.cluster.local, jaise backend.dev.svc.cluster.local. Apne namespace mein sirf backend kaafi hai. Ye dhyaan rakho ki namespace akeli suraksha ki deewar nahi: bina network policy ke koi bhi pod kisi bhi namespace se baat kar sakta hai. Network policy hum Session 25 mein dekhenge.

## Service: Stable IP aur DNS Naam

Pod ka IP naya pod banne par badal jaata hai. Jo client usi IP se baat karta rahe, wo tootega. Service ek tay IP aur DNS naam deti hai, jo peeche ke pods ko label ke zariye dhoondhti hai aur traffic baantti hai. Cluster mein ek Service pehle se hoti hai: kubernetes. kubectl get services mein uska TYPE dikhta hai, aur kubectl describe service kubernetes mein TargetPort, Labels aur Endpoints. Endpoints wahi pods hain jinhe Service abhi traffic bhej rahi hai. Aur sirf Ready pods hi endpoints mein aate hain. Ye Session 11 ke load balancer ke health check jaisa hai, bas cluster ke andar.

## Service ke Types aur YAML

Service ke teen mukhya types. ClusterIP default hai: sirf cluster ke andar. NodePort har node par 30000 se 32767 ke beech ek port kholta hai. LoadBalancer cloud ka load balancer banata hai aur ek external IP deta hai, jo Session 11 ke load balancer ka Kubernetes roop hai. YAML mein selector batata hai kaun se pods, port Service ka port, aur targetPort container ka port. Ek chhoti command: kubectl expose pod redis --port=6379 --name redis-service, jo ek chalte pod ke liye ek Service bana deti hai, jo cluster ke andar redis ko 6379 par dikhaye. Aur ek jaani pehchaani galti: Service ka selector aur pod ka label mile nahi, to kubectl get endpoints rooms khaali aayega. Wahi Session 23 ka label jaal.

## Lab: Dev, Staging, Ek Naam

Lab. kubectl create namespace dev aur kubectl create namespace staging. Dono mein kubectl create deployment rooms --image=nginx:alpine --replicas=2 -n dev aur wahi staging mein, aur kubectl expose deployment rooms --port=80 -n dev, staging mein bhi. kubectl get pods -A | grep rooms se dono namespaces ke pods dekho. Ab staging mein ek test pod: kubectl run tmp -n staging --rm -it --image=busybox:1.36 --restart=Never -- wget -qO- rooms.dev.svc.cluster.local. Nginx ka page aayega. Phir kubectl get endpoints rooms -n dev mein do IP. Naye Kubernetes mein ye command deprecated ka warning deti hai, kyunki ab EndpointSlice use hota hai, to kubectl get endpointslices -n dev bhi aazma lo. Ab kubectl edit svc rooms -n dev se selector galat kar do aur get endpoints dobara: khaali. Aakhir mein kubectl delete namespace dev staging aur dekho ki sab saath hat gaya.

## Recap aur Bridge

Recap: namespaces aur Services. Ab sawaal: guests ki line badhe to kya karein? Aur ye sab cloud par kaise chalayein? Kahaani mein agla kadam: festival season mein zyada stalls, aur landlord ka chalaya coordinator.

---

# EPISODE 4: Scaling aur GKE

## Festival Season (sirf kahaani)

Festival season mein booking counter par line badh jaati hai. Do hi raaste: zyada ek jaisi stalls kholo, ya ek stall ki table aur bijli badi karo. Reception jaisi stalls ki ginti badhao. Par records wali stall ko bada karo, kyunki ek ledger ki kai copiyan aapas mein milti nahi. Ek checker har stall ka meter dekhta hai: unki average vyastata, unki tay bijli ke mukable. Zyada ho to ek hadd tak stalls badhata hai. Line ghati, to kuch minute rukta hai, phir ghatata hai, taaki ek shaant second mein wo stalls band na ho jaayein jo phir chahiye. Ek salahkaar bhi hai jo batata hai ki kis stall ko asal mein kitni table space chahiye. Aur agar kisi hall mein nayi stalls ki jagah hi nahi, to coordinator landlord se ek aur hall maangta hai. Landlord do tareeke deta hai. Ya wo coordinator ka daftar aur halls dono chalaye, aur bill har stall ki tay jagah par. Ya sirf daftar chalaye, aur halls ka size aap chuno. Upgrade mein pehle daftar, phir halls; aur jab koi hall khaali kiya jaata hai, to wahan akeli chalti stall thodi der band hoti hai. Landlord ka apna supplier catalogue bhi hai, par halls ke duty badge ko use padhne ki ijaazat chahiye, warna stalls ko design hi nahi milta. Saamne landlord ka marshal, public address ke saath. Aur shaam ko sab kuch usi din waapas. Ab asli naam.

## Ab Asli Naam: Scaling, HPA, VPA, Node Autoscaling, GKE

Zyada stalls hai horizontal scaling, aur badi stall vertical. Meter wala checker hai HPA, aur meter hai metrics-server. Tay bijli hai CPU request. Salahkaar hai VPA, aur naya hall maangna node autoscaling. Landlord ka poora chalaya hai GKE Autopilot, sirf daftar wala GKE Standard. Landlord ka catalogue hai Artifact Registry, aur halls ka duty badge hai node service account.

## Horizontal ya Vertical

Bheed badhe to do hi raaste hain. Zyada pods kholo, ya ek pod ko bada karo. Pehle ko horizontal scaling kehte hain, out aur in. Doosre ko vertical scaling, up aur down. Horizontal tab, jab app ke independent copies ban sakte hon: web server, microservices. Vertical tab, jab ek hi strong instance chahiye, jaise database jisme peak ghanton mein complex queries chalte hain; copies banane se data sync ki dikkat aati hai. Session 13 ka wahi sabak: instance class badalna vertical hai, aur read replica horizontal. Seedha rule: web ko phailao, database ko mazboot karo, aur database ko phailana ho to uska poora alag tareeka hai.

## HPA: Apne Aap Zyada Pods

HPA, Horizontal Pod Autoscaler, ek controller hai jo pods ka average CPU dekhta hai aur replicas badhata ya ghatata hai. kubectl autoscale deployment rooms --cpu=50% --min=2 --max=5. Iske do shart hain. Metrics ka source chahiye, yaani metrics-server, jo GKE mein pehle se hota hai aur local cluster mein alag lagana padta hai. Aur pod ke container mein CPU request likha hona chahiye, kyunki percent usi request ka hota hai. Scale up tez hota hai, par scale down jaan boojh kar dheere: kuch minute ka intezaar, taaki load ek second ke liye ghat jaaye to pods hat na jaayein. Ye intezaar ek setting hai, stabilization window, aur default teen sau second ka hai. Local cluster par humne maapa: load band hone ke lagbhag paanch minute baad replicas ghatne shuru hue. behavior.scaleDown.stabilizationWindowSeconds tees par rakha to pehli kami lagbhag chalis second mein aayi. Chhota window paisa bachata hai, par bursty traffic mein pods ghatte aur phir badhte rehte hain, jise flapping kehte hain. Humne bursty load nahi aazmaya, isliye tees second class ki value hai, production ki nahi.

## Vertical, aur Nodes ka Sawaal

Vertical ke liye Kubernetes mein Vertical Pod Autoscaler jaisa ek alag tool hai, jo dekhta hai ki pod ko asli mein kitna chahiye, aur request badalne ki salah deta hai. Aur ek aur baat: HPA ne pods badha diye, par nodes mein jagah nahi hui to naye pods Pending ho jaayenge. Wahan node ka scaling aata hai: cluster autoscaler. Autopilot jaise mode mein cloud provider ye khud karta hai. Ek HPA aur VPA ek hi resource par CPU aur memory ke liye saath mat chalao.

## GKE: Managed Kubernetes

Control plane khud chalana mehnat ka kaam hai: upgrades, etcd ka backup, security patches. GKE, Google Kubernetes Engine, ye kaam Google ko de deta hai. Iske do mode. Autopilot mein nodes bhi Google sambhalta hai, aur bill pods ke maange hue resources par aata hai, isliye resource requests likhna zaroori ho jaata hai. Request na likho to Autopilot khud default laga deta hai, aadha vCPU aur do GiB, aur bahut chhoti request ko minimum tak badha deta hai, jaise CPU ke liye 250 milli. Standard mein aap node pools khud chalate ho: machine type, autoscaling, aur zyada control. AWS par wahi kaam EKS karta hai, aur Azure par AKS. Cluster se judne ke liye gcloud container clusters get-credentials, jo kubeconfig mein ek naya context jod deta hai. kubectl ko GKE se baat karne ke liye gke-gcloud-auth-plugin chahiye: gcloud components install gke-gcloud-auth-plugin. Docs mein ab --region ki jagah --location likha hota hai, dono chalte hain. Ek asli nateeja, Standard cluster par test kiya: wahan upgrade aapke haath mein hota hai. Pehle control plane, phir nodes, kyunki nodes control plane se naye nahi ho sakte. Humare test mein control plane ka upgrade lagbhag saade nau minute laga aur node pool ka lagbhag saade aath minute. API ek baar bhi fail nahi hui, par ek replica wali Jenkins do baar, har drain par ek baar, lagbhag ek minute ke liye band hui. Iska ilaaj: do replicas, ek PodDisruptionBudget, aur ek shaant ghanta. Autopilot mein ye kaam Google khud karta hai.

## Registry se Image aur Bahar ka Raasta

Pehle registry banao: gcloud artifacts repositories create REPO --repository-format=docker --location=REGION, aur gcloud auth configure-docker REGION-docker.pkg.dev se Docker ko login sikhao. Phir apni image ko Artifact Registry mein push karo: docker tag, docker push REGION-docker.pkg.dev/PROJECT/REPO/rooms-service:1.0.0. Cluster ko use pull karne ki ijaazat chahiye: nodes ke service account ko registry padhne ka role. Naye project mein us service account ke paas koi role hota hi nahi, to pehli baar pods ImagePullBackOff mein aate hain, aur kubectl get events mein 403 Forbidden dikhta hai. Hal: gcloud artifacts repositories add-iam-policy-binding REPO --location=REGION --member=serviceAccount:PROJECT_NUMBER-compute@developer.gserviceaccount.com --role=roles/artifactregistry.reader. Session 9 ka wahi sabak: kaun kya kar sakta hai. Service ko type: LoadBalancer karo, to GKE ek Google load balancer banata hai aur kuch der mein EXTERNAL-IP dikhata hai. Load balancer aur uski IP bhi paisa leti hain, isliye lab ke baad sab hatao.

## Lab: GKE par Poora Deploy

Lab. GCP project mein billing on karo, aur gcloud services enable container.googleapis.com artifactregistry.googleapis.com se Kubernetes Engine aur Artifact Registry API chalu karo. gcloud container clusters create-auto atithi-lab --region=YOUR_REGION, jisme saat-aath minute lagte hain, aur cluster shuru mein bina kisi node ke hota hai. Phir gcloud container clusters get-credentials atithi-lab --region=YOUR_REGION aur kubectl config current-context se pakka karo ki aap sahi cluster par ho. Deployment aur type: LoadBalancer Service ke YAML kubectl apply -f karo, jisme container ki CPU request zaroor ho. kubectl get svc -w mein EXTERNAL-IP aaye to browser mein kholo. Pehli baar pods kareeb teen minute Pending rehte hain, kyunki Autopilot pehle node lata hai. Ek rolling update karo aur rollback bhi. Phir kubectl autoscale deployment rooms --cpu=50% --min=2 --max=5, ek chhote load generator se load badhao, aur kubectl get hpa -w dekho. Humare test mein replicas do se paanch kareeb ek minute mein ho gaye, aur wapas do hone mein das se pandrah minute lage. Scale down jaan boojh kar dheere hai. Sabse aakhir mein gcloud container clusters delete atithi-lab --region=YOUR_REGION, aur console mein dekho ki koi load balancer, forwarding rule, disk ya image nahi bacha.

## Recap aur Bridge

Recap: Kubernetes ke asli workloads: pod ki sehat, Deployment, namespaces, Services, scaling, aur GKE. Ab Atithi ki poori application: kai chhoti services, jo ek doosre ko naam se bulati hain, ek Ingress jo bahar ki requests ko sahi service tak le jaaye, aur ek volume jisme database ka data bache. Agle session mein microservices. Kahaani mein agla kadam: chhoti stalls ka poora expo, aur grand entrance ka concierge.
