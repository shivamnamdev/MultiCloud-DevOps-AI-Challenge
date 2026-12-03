# 🎙️ 02a: TELEPROMPTER / READ-ALOUD SCRIPT: SESSION-31B_gitops-with-argo-cd

*Extracted word-for-word from `02_script.md` by `tools/teleprompter/extract.py` (voiceover prose only; [VISUAL] directives, code fences and metadata removed; markdown stripped). If you edit spoken text, edit the script first, then re-run extraction. `teleprompter/` videos are built from this file.*

**Spoken words:** ~3,872 · **Episodes:** 4

---

# EPISODE 1: Git hi Sach Hai

## Raat ke Teen Baje ka Haath ka Badlaav (sirf kahaani)

Raat ke teen baje housekeeping par bheed badhi. Kisi ne coordinator ki reception par jaakar haath se standing order badal diya: paanch stalls. Kaam ho gaya. Par vault mein ab bhi teen likha hai. Agle hafte conveyor chali, number wapas teen, aur kisi ko samajh nahi aaya ki guests ki line kyun lambi hai. Sawaal seedha: agar vault hi sach hai, to expo apne aap vault jaisa kyun nahi rehta? Isliye chaar niyam. Orders likhe hue hon. Likhe orders vault mein hon. Koi unhe khud kheench kar lagaye. Aur baar baar milaye aur theek kare. Ab tak foreman expo ke bahar se, expo ki chaabiyon ka guchha lekar, stalls andar dhakelta tha. Workshop par koi daaka dale, to expo ki chaabi bhi gayi. Naya tareeka: ek site warden, jo expo ke andar hi rehta hai, aur bahar vault ko padhta hai. Chaabi andar rehti hai. Do vault: app vault, jisme blueprints hain aur jahan foreman stall design banata hai; aur config vault, jisme sirf standing orders hain, jo warden padhta hai. Foreman ka aakhri kaam ab bas itna: naya design catalogue mein rakho, aur config vault mein ek edition label badlo. Aur "prod mein ye kisne badla?" ka jawab vault ki book mein hai, kisi ki yaadasht mein nahi. Warden ka apna daftar expo ke ek section mein hai: ek milane wala, vault padhne wala, front desk aur screen, chhoti yaadasht, login desk, sandesh wala, aur template clerk. Daftar lagane ka seedha tareeka "Too long" bolta hai; server ki taraf se lagane wala tareeka chalta hai. Ab asli naam.

## Ab Asli Naam: GitOps, Argo CD, Push vs Pull

Likhe hue, vault mein rakhe, kheenche aur baar baar milaye gaye orders hain GitOps. Site warden hai Argo CD. Foreman ka dhakelna hai push deploy, warden ka kheenchna pull deploy. App vault aur config vault hain app repo aur config repo. Warden ka daftar hai argocd namespace, aur server ki taraf se lagana --server-side apply.

## Raat ke Teen Baje, Ek kubectl edit

Raat ke teen baje, rooms-service par load badha. Ek engineer ne jaldi mein kubectl edit kiya aur replicas badha diye. Kaam ho gaya. Par Git mein ab bhi purana number hai. Agle hafte pipeline chali, number wapas ghat gaya, aur kisi ko samajh nahi aaya ki users ki line kyun lambi ho gayi. Ye wahi drift hai jo Session 27 mein Terraform ke saath dekha tha, ab Kubernetes ke andar. Sawaal: agar Git hi sach hai, to cluster apne aap Git jaisa kyun nahi rehta? Is session ka jawab GitOps hai.

## GitOps ke Chaar Niyam

GitOps ke chaar niyam. Ek: jo cluster mein hona chahiye, wo files mein likha ho, yaani manifests, jaise Session 24 ke Deployment aur Service. Do: wo files Git mein rahein, to har badlaav ka naam, tareekh aur review ho. Teen: koi agent unhe khud kheench kar lagaye. Chaar: wo agent baar baar milaye ki asli cluster Git jaisa hai ya nahi, aur farq ho to theek kare. Chaar niyam milkar ek simple baat banate hain: Git mein change karo, cluster apne aap badal jaata hai, aur cluster mein haath se change karo to wo wapas ho jaata hai.

## Push vs Pull, aur Do Repo

Session 31 mein Jenkins ne deploy.sh ke saath container ko server par bheja. Isse push kehte hain, aur uske liye Jenkins ke paas target ki credentials chahiye: Kubernetes par cluster ke credentials, CI ke andar. Agar CI par hamla ho, to cluster ki chaabi bhi gayi. Pull ulta hai: Argo CD cluster ke andar rehta hai, aur bahar Git ko padhta hai. Credentials andar hi rehti hain, aur CI ko sirf config repo mein likhne ka haq chahiye. Isliye do repo rakhte hain. Ek app repo, jisme code hai, jis par CI test aur image banata hai. Aur ek config repo, jisme sirf manifests hain, jo Argo CD padhta hai. CI ka kaam banta hai: nayi image registry mein rakho, aur config repo mein image tag badlo. Ek aur faayda: "prod mein ye kisne badla?" ka jawab git log mein hota hai, kisi ke terminal history mein nahi.

## Argo CD ke Hisse aur Install

Argo CD cluster ke andar apne namespace argocd mein chalta hai. Uske hisse: application controller, jo Git aur cluster ko milata hai. Repo server, jo Git padhkar manifests banata hai. API server aur UI. Redis cache ke liye, Dex login ke liye, aur notifications aur ApplicationSet ke controller. Install ek manifest se hota hai, par ek jaal hai. Seedha kubectl apply karo to ApplicationSet ki CRD par error aata hai: Too long: may not be more than 262144 bytes, kyunki client-side apply ek bada annotation likhta hai. Hal: kubectl apply --server-side --force-conflicts. Aur URL mein stable ki jagah ek pakka version likho, taaki aaj aur kal ka install ek jaisa ho. Humare test mein sab pods ek minute mein Running ho gaye.

## Lab: kind par Argo CD

Is session ka ticket, ATITHI-031B. Mrs. Mehta kehti hain: "Naya feature jaldi aaye, par site tootay nahi, aur raat ko koi haath se kuch badal de to wo apne aap theek ho jaye." Done when: Application Git ke folder ko follow kare, haath ka badlaav selfHeal se wapas ho, ek commit sirf dev badle, aur kharab release git revert se theek ho. Ant mein handover note likhna.

Lab. Session 23 ka kind cluster banao: kind create cluster --name argo. Phir:

Jab sab Running ho, pehla password nikalo: kubectl -n argocd get secret argocd-initial-admin-secret -o jsonpath='{.data.password}' | base64 -d, ya argocd admin initial-password -n argocd. Phir kubectl port-forward svc/argocd-server -n argocd 8080:443 aur browser mein https://localhost:8080. Certificate ki chetavani local test mein normal hai. User admin, wahi password. Terminal ke liye argocd CLI bhi lagao aur argocd login localhost:8080 --username admin --insecure se login karo. Pehli cheez: password badlo, aur initial secret hata do, kyunki wo ek khula taala hai. Ek GitHub repo atithi-config banao, aur usme rooms/deployment.yaml aur rooms/service.yaml rakho, jaise Session 24 mein likhe the, jisme CPU request ho.

## Recap aur Bridge

Recap: GitOps ka matlab hai Git hi sach. Argo CD kheenchta hai, credentials andar rehti hain, aur do repo. Install server-side, aur version pakka. Ab Argo CD ko pehla kaam do: ek Application. Kahaani mein agla kadam: warden ka assignment card, aur uski do batti.

---

# EPISODE 2: Application

## Assignment Card aur Do Batti (sirf kahaani)

Warden ko kaam dene ke liye ek assignment card. Usme teen sawaal. Orders kahan hain: kaun sa vault, kaun sa edition, kaun sa folder. Kahan lagane hain: kaun sa expo, kaun sa section. Aur kis permit ke saath. Card par do batti. Pehli: kya expo vault jaisa hai? Doosri: kya jo chal raha hai, wo theek chal raha hai? In dono ko mila dena sabse aam galti hai. Orders lagane ke do tareeke: haath se button dabao, ya apne aap. "Apne aap" ke saath do switch. Ek: jo vault se hata, wo expo se bhi hatao. Do: haath ka badlaav wapas karo. Dono tab tak band, jab tak aap chalu na karo. Warden har cheez par ek chhota tag lagata hai, taaki pata rahe kaun si cheez uski hai. Warden lagbhag har teen minute vault tak jaata hai; vault ghanti bajaye to turant. Ab kisi ne haath se housekeeping ki stalls paanch kar di. Doosra switch band ho, to batti kehti hai "vault jaisa nahi", par expo waisa hi rehta hai. Switch chalu, to kuch second mein number wapas. Aur kisi ne stall ka extension number hi hata diya, to wo bhi wapas aa jaata hai. Ab asli naam.

## Ab Asli Naam: Application, Sync, Health, Auto-sync

Assignment card hai Application. Pehli batti hai Sync Status, doosri Health Status. Button hai manual sync, aur "apne aap" hai automated. Do switch hain prune aur selfHeal. Chhota tag hai tracking annotation, aur vault ki ghanti webhook.

## Application ka YAML

Argo CD ko teen sawaal ka jawab chahiye. Manifest kahan rakha hai: repo, branch aur folder. Kahan lagana hai: kaun sa cluster aur kaun sa namespace. Aur kis ijaazat ke saath: project. Ye teen jawab ek Application object mein likhte hain:

https://kubernetes.default.svc ka matlab wahi cluster jisme Argo CD khud chal raha hai. CreateNamespace=true se namespace khud ban jaata hai.

## Synced Hai Ya Healthy?

Application par do alag badge dikhte hain. Sync Status poochta hai: cluster Git se milta hai ya nahi, yaani Synced ya OutOfSync. Health Status poochta hai: jo chal raha hai wo theek chal raha hai ya nahi: Healthy, Progressing, Degraded ya Missing. Pehle sync se pehle Application OutOfSync aur Missing dikhta hai, kyunki Git mein manifest hai par cluster mein kuch nahi. Sync ke baad Synced aur Progressing, aur pods ready hote hi Healthy. Aage dekhenge: ek kharab release Synced bhi ho sakta hai aur Healthy nahi.

## Sync: Haath Se, Phir Apne Aap

Sync ka matlab hai Git ke manifest ko cluster par lagana. Haath se: UI ka Sync button, ya argocd app sync rooms. Argo CD har object par ek annotation argocd.argoproj.io/tracking-id lagata hai, taaki jaane ki kaun si cheez uski hai. Automatic ke liye syncPolicy mein automated likhte hain. Do switch ka dhyaan: prune: true ka matlab hai ki jo cheez Git se hat gayi, wo cluster se bhi hat jaaye. selfHeal: true ka matlab hai ki cluster mein haath se kuch badla to wapas Git jaisa ho. Dono default mein band hain, yaani sirf automated likhna kaafi nahi.

## Kitni Jaldi Pata Chalta Hai, aur Drift ka Ilaaj

Git mein badlaav karo to Argo CD ko kitni der mein pata chalta hai? Default mein wo har teen minute ke aas paas repo ko dekhta hai, jitter ke saath. Humare test mein ek commit ko cluster tak pahunchne mein lagbhag paanch minute lage. Usse pehle chahiye to UI mein refresh dabao, ya repo mein webhook lagao, jo seconds mein bata deta hai. Ab drift. selfHeal band ho aur aap kubectl scale se replicas paanch kar do, to Application OutOfSync dikhata hai, par cluster ko wahin chhod deta hai. selfHeal chalu karo, to kuch seconds mein replicas wapas Git wale number par aa jaate hain. Humare test mein haath se hataya hua Service bhi kuch seconds mein wapas aa gaya.

## Lab: Pehla Sync aur Drift

Lab. Upar wala Application apne repo ke URL ke saath kubectl apply -f karo. Tile OutOfSync aur Missing dikhegi. Sync dabao: Synced, phir Healthy, aur kubectl -n atithi get pods mein do pods. Ab Git mein replicas ko teen karo, commit karo, aur refresh dabao ya intezaar karo. Phir syncPolicy mein automated: {prune: true} jodo. kubectl -n atithi scale deploy rooms --replicas=5 karo: OutOfSync, par number wahin atka rehta hai. Ab selfHeal: true jodo, aur dekho ki number kuch seconds mein teen par wapas. Aakhir mein kubectl -n atithi delete svc rooms karo aur dekho ki Service wapas aa jaati hai.

## Recap aur Bridge

Recap: Application, do alag badge, auto-sync ke do switch, aur drift ka ilaaj. Ab ek asli sawaal: naya version dev se prod tak kaise jaaye, aur kuch kharab ho to wapas kaise aayein. Kahaani mein agla kadam: base orders, har section ka badlaav, aur sudhaar entry se wapasi.

---

# EPISODE 3: Naya Version

## Naya Edition Label Kahan Se Aata Hai (sirf kahaani)

Naya version aise chalta hai. App vault mein badlaav, foreman ki conveyor jaanch karti hai, stall design banati hai, X-ray karti hai, aur catalogue mein edition label ke saath rakhti hai, bilkul Session 31 jaisa. Aakhri station alag hai: wo config vault mein sirf ek line badalta hai, naya edition label, aur ek review request kholta hai. Conveyor ke paas expo ki koi chaabi nahi. Chief architect review karta hai, request master mein milti hai, aur warden naya design expo mein laata hai. Config vault mein base orders, jo har section ke liye same hain, aur har section ka ek chhota badlaav ka panna: dev mein ek stall, prod mein teen. Promotion ka matlab: pehle dev ke panne par label badlo, dev theek ho, to prod ke panne par wahi ek line. Milane se pehle warden ek preview dikhata hai ki prod mein bilkul kya badlega. Ab kharab release: aisa edition label jo catalogue mein hai hi nahi. Pehli batti kehti hai "vault jaisa", doosri kehti hai "abhi shuru ho raha hai": nayi stall ko design nahi mila, aur purani stalls guests ko serve kar rahi hain. "Vault jaisa" ka matlab sahi nahi, bas vault jaisa. Wapasi config vault mein ek sudhaar entry se, aur kuch second mein doosri batti hari. Warden ka apna "wapas jao" button, automatic ke saath, mana hai, kyunki warden use turant undo kar dega. Do aur tareeke chhote mein: stalls ke do poore set, aur extension ko ek se doosre par badal do; ya bahut purani stalls ke beech kuch nayi. Aur config vault mein saaf likha password kabhi nahi. Teen taala-band raaste: ek thaili jise sirf expo khol sake, landlord ki tijori ka hawala, ya team ki chaabi se band file. Ab asli naam.

## Ab Asli Naam: Overlays, Promotion, Rollback, Secrets

Conveyor ka aakhri station hai config repo mein image tag ka pull request. Base orders hain Kustomize base, aur section ka panna overlay. Warden ka preview hai argocd app diff. Synced par Progressing ka matlab: Git jaisa, par theek nahi. Sudhaar entry hai git revert. Teen taala-band raaste hain Sealed Secrets, External Secrets aur SOPS.

## Naya Image Tag Kahan Se Aata Hai

GitOps mein naya version aise chalta hai. App repo mein badlaav, CI pipeline test karti hai, image banati hai, scan karti hai, aur registry mein tag ke saath rakhti hai, bilkul Session 31 jaisa. Aakhri stage alag hai: wo config repo mein sirf ek line badalta hai, naya image tag, aur ek pull request kholta hai. Reviewer use review karta hai, jaise Session 16B mein. Merge hote hi Argo CD naya tag cluster par lagata hai. Pipeline ko cluster ke credentials kabhi nahi chahiye.

## Base aur Overlay: Dev aur Prod

Dev aur prod mein zyadatar cheezein ek jaisi hoti hain, bas replicas, namespace aur image tag alag. Isliye Kustomize: ek base folder mein common manifests, aur har environment ka ek chhota overlay. Argo CD Kustomize aur Helm dono ko seedha samajhta hai, kuch extra install nahi karna.

overlays/dev mein wahi, par count: 1 aur namespace: atithi-dev. Phir do Application, ek overlays/dev par aur ek overlays/prod par. Image tag sirf images mein badalta hai.

## Promotion: Pehle Dev, Phir Prod, Diff ke Saath

Promotion ka matlab hai wahi image tag pehle dev mein, aur jab dev theek ho, prod mein. Har step ek pull request: dev ki file badlo, Argo CD dev par lagata hai, tum dekhte ho. Phir prod ki file mein wahi ek line, review ke saath. Merge se pehle argocd app diff rooms-prod --refresh chalao: wo bilkul batata hai ki cluster mein kya badlega, humare test mein sirf image: rooms:s22 se rooms:s31. Yaani prod mein kya jaa raha hai, ye deploy se pehle review mein dikh jaata hai.

## Kharab Release aur Rollback: Git Revert

Ab jaan-boojh kar kharab release: image tag jo registry mein hai hi nahi. Application dikhata hai Synced, kyunki cluster Git jaisa hi hai, par Health Progressing, kyunki naya pod ImagePullBackOff mein hai. Rolling update ki wajah se purane pods abhi users ko serve kar rahe hain. Synced ka matlab sahi nahi hota, Git jaisa hota hai. Rollback ka natural tareeka Git mein hai: git revert aur push. Humare test mein revert ke kuch seconds baad Application wapas Healthy tha. Ek jaal: argocd app rollback rooms 1 auto-sync ke saath mana hai, error aata hai ki rollback cannot be initiated when auto-sync is enabled, kyunki Argo CD use turant undo kar deta. Isliye rollback hamesha Git ka badlaav hai. argocd app history rooms purane syncs ki list dikhata hai.

Kharab release se bachne ke do aur tareeke, jo lab guide mein optional hain. Blue-green: purana aur naya version dono chalte hain, aur Service ka selector ek se doosre par badal do. Humare test mein chaalis mein se chaalis requests naye version par chali gayin, aur selector wapas karte hi sab purane par. Yahi turant rollback hai, bas ek line ka badlaav, aur GitOps mein wo line Git mein jaati hai. Ek baat: patch ke turant baad ek baar purana jawab dikha, to kuch second ruk ke check karo. Canary: naye version ke sirf kuch pods. Plain Service sirf pods ki ginti se baantti hai: das mein se ek pod par do sau mein se satrah requests, yaani saade aath percent, aur teen mein se ek par chhattis percent. To paanch percent chahiye to bees mein ek pod. Sahi percent ke liye Gateway API ya service mesh chahiye, jo humne nahi aazmaya.

## Secrets Git Mein Nahi

Ek sawaal turant uthta hai: secrets ka kya? Secret ka manifest Git mein plain mat daalo, base64 sirf encoding hai, Session 25 aur Session 20 ki wahi baat. Teen raaste hain, aur teeno alag tool hain jo Argo CD ke saath chalte hain. Sealed Secrets, jise sirf cluster khol sake. External Secrets, jo cloud ke secret manager se padhta hai. Ya SOPS jaisi encrypted file, jo team ki key se khulti hai. Tool apni team ke saath chuno, aur uska doc padho. Sabka niyam ek hai: config repo mein jo bhi hai, wo public hone par bhi nuksaan na kare.

## Lab: Overlay, Promotion aur Revert

Lab. Config repo ko base aur overlays/dev, overlays/prod mein baanto, jaise upar. Do Application banao. Dono Synced aur Healthy: dev mein ek pod, prod mein teen. Dev ki newTag badlo aur dekho ki sirf dev badalta hai. Phir prod ke liye pehle argocd app diff rooms-prod --refresh, phir badlao. Ab jaan-boojh kar prod mein newTag mein aisa tag likho jo registry mein nahi hai. Dekho Synced aur Progressing, kubectl -n atithi-prod get pods mein ImagePullBackOff. argocd app rollback try karke error padho. Phir git revert HEAD aur push, aur Healthy wapas aate dekho.

## Recap aur Bridge

Recap: CI sirf tag likhti hai. Base aur overlay, promotion pull request se, diff pehle, rollback git revert se, aur secrets Git mein plain nahi. Ab Argo CD ko kuch limit chahiye: wo kis repo se, kis namespace mein, kya laga sakta hai. Kahaani mein agla kadam: warden ka permit, aur ek template se kai cards.

---

# EPISODE 4: Guard Rails

## Warden ki Hadd (sirf kahaani)

Warden bahut taaqatwar hai: expo mein kahin bhi kuch bhi laga sakta hai. Isliye har assignment card ke saath ek permit. Kaun se vault padh sakta hai, kaun se sections chhoo sakta hai, jaise sirf "atithi-" wale, aur kaun si cheezein laga sakta hai. Koi card coordinator ke apne section ki taraf jaaye, to gate par likha hua inkaar. Default permit sab kuch allow karta hai, isliye Atithi apna permit likhta hai. Ek template clerk ek template aur ek list, "dev", "prod", se do cards khud bana deta hai; list vault ke folders se ya expos ki list se bhi aa sakti hai. Warden ke daftar ka darwaza bhi surakshit: company ki sign-in desk se login, roles, shuruaati "admin" chaabi band, aur front desk sadak par nahi, concierge ke peeche, sealed envelope ke saath. Private config vault ho, to warden ke daftar mein ek read-only vault pass. Turant kaam ke liye vault warden ki ghanti bajata hai. Aur warden ki apni settings aur cards bhi config vault mein. Ab capstone phir se: purana aakhri station, deploy ki slip ko back door se app hall tak le jaana, uski jagah "config vault update karo", aur warden ki doosri batti sehat batati hai; control room waisa hi. Hadd ka board: warden stall design nahi banata, wo foreman ka kaam hai; halls aur passages book nahi karta, wo master plan ka kaam hai; aur ghanti ke bina kuch minute rukta hai. Board par do aur naam: doosri company ka ek aur warden, aur ek madadgaar jo stalls ko dheere, kadam ba kadam badalta hai. Aakhir mein: raat ko emergency mein haath ka badlaav, "haath ka badlaav wapas karo" switch chalu ke saath, do second mein ulta. Emergency ka raasta bhi vault ki ek entry hai. Ab asli naam.

## Ab Asli Naam: AppProject, ApplicationSet, Access, Capstone

Permit hai AppProject, aur inkaar InvalidSpecError. Template clerk hai ApplicationSet. Sign-in desk hai Dex ke zariye SSO, aur read-only vault pass deploy key. Capstone mein deploy.sh ki jagah config repo ka update. Doosra warden hai Flux, aur dheere badalne wala madadgaar Argo Rollouts.

## AppProject: Argo CD ki Hadd

Argo CD bahut taaqatwar hai, wo cluster mein kuch bhi laga sakta hai. Isliye har Application ek project ke andar chalta hai, aur project batata hai: kaun se repo, kaun se namespace, aur kaun se object allowed hain. Ye Session 9 ka least privilege hai, Argo CD ke andar.

Is project mein koi Application kube-system mein lagana chahe, to Argo CD mana karta hai: application destination ... do not match any of the allowed destinations in project 'atithi'. Default project sab kuch allow karta hai, isliye asli kaam ke liye apna project banao.

## ApplicationSet: Ek Template, Kai Application

Dev aur prod ke liye do alag Application likhna theek hai. Par das services aur teen environments ho jaayein, to tees file. ApplicationSet ek template aur ek list se Applications khud banata hai:

Humare test mein rooms-dev aur rooms-prod is ek file se khud ban gaye. List ke alawa folders ya clusters par bhi generator hota hai.

## Kaun Andar Aa Sakta Hai, aur Private Repo

Argo CD ka apna access bhi surakshit rakho. admin account sirf shuruaat ke liye hai: SSO se login, role ke hisaab se access, aur admin ko band karo. UI aur API ko seedha internet par mat kholo; Ingress aur HTTPS ke peeche, jaise Session 25 mein. Agar config repo private hai, to Argo CD ko ek read-only deploy key do, wahi Session 17 ka sabak: sirf padhne ki key, aur wo Argo CD ke repository credential mein. Instant sync chahiye to repo ka webhook Argo CD ke API ko bhejo. Exact steps apne version ke docs mein dekho, kyunki settings badalti rehti hain. Aur Argo CD ki apni settings aur Applications bhi config repo mein rakho, taaki Argo CD par bhi wahi review lage jo app par lagta hai.

## Capstone Mein Kahan Baithta Hai

Session 31 mein aakhri stage deploy.sh tha: SSH se server par jaao, container badlo, health check karo. Kubernetes par wahi stage config repo ka update ban jaata hai. Pipeline config repo ko clone karti hai, overlays/dev/kustomization.yaml mein newTag ko naye image tag se badalti hai, commit aur push karti hai. Baaki kaam Argo CD ka: naya tag lagana, aur health batana. Health check aur rollback ab Argo CD ke Health aur git revert mein hain. Monitoring, yaani Prometheus aur Grafana, jaise the waise rehte hain. Pehle dev par aazmao, aur prod ke liye pull request zaroori rakho.

## Kab Nahi, aur Kya Alag Hai

Argo CD sab kaam ka tool nahi hai. Wo Kubernetes ke manifests lagane mein achha hai, kai environments ke saath, aur har badlaav Git mein record hota hai. Wo image nahi banata, wo CI ka kaam hai. Wo infrastructure, yaani Terraform ka kaam, nahi karta. Aur pull ka matlab hai thodi der: webhook ke bina kuch minute. Do naam jo aap sunoge: Flux, ek aur GitOps tool jo isi vichar par chalta hai, aur Argo Rollouts, jo dheere dheere ya canary rollout deta hai, jaise Session 11 ke weighted target groups, par Kubernetes ke andar. Pehle Argo CD ke ye basics seekho, phir aage ke tools dekhna.

## Lab: Project aur ApplicationSet

Lab. Upar wala AppProject apply karo. Ek Application banao jo kube-system mein lagana chahe, aur dekho ki wo InvalidSpecError ke saath ruk jaata hai. Phir do haath se banaye Application hata do, ApplicationSet apply karo, aur dekho ki rooms-dev aur rooms-prod khud ban gaye, dono Synced aur Healthy. Ek aakhri sawaal: prod mein selfHeal ke saath aap emergency mein kubectl edit karo to kya hoga? Aazma kar dekho, kyunki asli raat ke teen baje yahi sawaal aayega. Humare test mein haath ka badlaav do second mein wapas ho gaya, aur ApplicationSet wale Application par argocd app set --sync-policy none bhi kaam nahi karta, kyunki set use wapas likh deta hai. Emergency ka raasta Git commit hai. Safai: kind delete cluster --name argo.

## Recap aur Bridge

Recap: Git hi sach hai. Argo CD kheenchta hai, Sync aur Health alag hain, rollback git revert hai, project Argo CD ki hadd tay karta hai, aur ApplicationSet ek template se kai Application banata hai. Agle session mein AI apps aur MLOps. Kahaani mein agla kadam: head office ka bahut padha-likha assistant, phone par bahari expert, aur ek trained brain wali stall.
