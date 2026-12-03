# 🎙️ 02a: TELEPROMPTER / READ-ALOUD SCRIPT: SESSION-30_azure-and-azure-devops

*Extracted word-for-word from `02_script.md` by `tools/teleprompter/extract.py` (voiceover prose only; [VISUAL] directives, code fences and metadata removed; markdown stripped). If you edit spoken text, edit the script first, then re-run extraction. `teleprompter/` videos are built from this file.*

**Spoken words:** ~3,724 · **Episodes:** 4

---

# EPISODE 1: Doosra Cloud

## Doosra Landlord (sirf kahaani)

Atithi ne ek hotel group khareeda, aur uske saare halls ek doosre landlord ke paas hain. Aapne pehle landlord ka kaam seekha tha. Kya wo bekaar ho gaya? Bilkul nahi. Landlord badla hai, par hall, passages, door guard aur records office wahi. Bas naam alag. Isliye ek translation table: teen landlord, aur har row mein wahi cheez. Hall, festival season ke halls, warehouse, private passages, door guard, duty badge, records office, landlord ka chalaya expo coordinator, freelancer, supplier ka catalogue, landlord ki tijori, meters aur CCTV, aur landlord ka apna plan format. Aur ek chautha column, "farq": limits, daam, aur kya default mein private hai. Doosre landlord par teen cheezein alag lagti hain. Ek: har project ki cheezein ek dabbe mein. Do: staff ki directory company ki apni hai, landlord ke account se alag. Teen: hall alag alag hisson mein aata hai: network card, disk, road address aur door guard. Do landlord kyun? Koi niyam, koi khaas seva, koi company khareedi, ya ek par bandhe na rehna. Keemat bhi hai: do tarah ka hunar, do bill, do security ke tareeke, aur saamaan bahar bhejne ka kharcha. Aksar do landlord chahkar nahi, halaat se bante hain. Isliye wo aujaar kaam aate hain jo har landlord par chalte hain: master plan, stalls, expo coordinator, setup crew, meter reader. Ab asli naam.

## Ab Asli Naam: Azure, the Mapping, Three Differences

Doosra landlord hai Microsoft Azure. Hall hai Virtual Machine, warehouse Blob Storage, passages VNet, door guard NSG, records office Azure SQL ya PostgreSQL, coordinator AKS, catalogue ACR, tijori Key Vault, aur meters Azure Monitor. Project ka dabba hai resource group, staff directory Microsoft Entra ID, aur hall ke alag hisse hain NIC, disk, public IP aur NSG.

## Translation Table

Maan lo aapko ek aisi company mein naukri mili jo Azure par hai, aur aapne AWS seekha hai. Ideas wahi, naam alag. Compute: AWS mein EC2, Azure mein Virtual Machines, GCP mein Compute Engine. Object storage: S3, Blob Storage, Cloud Storage. Network: VPC, Azure mein VNet. Firewall: security group, Azure mein NSG, yaani Network Security Group. Database: RDS, Azure mein Azure SQL aur Azure Database for PostgreSQL. Kubernetes: EKS, AKS, GKE. Serverless: Lambda, Azure Functions. Registry: ECR, ACR. Secrets: Secrets Manager, Azure mein Key Vault. Monitoring: CloudWatch, Azure Monitor. Par ek chetavani: mapping lagbhag hoti hai. Har service ke chhote farq hote hain, jaise limits, pricing, aur kaun si cheez default mein private hai. Isliye table ke saath ek column "farq" ka bhi rakho.

## Teen Jagah Jahan Azure Alag Lagta Hai

Teen jagah jahan AWS wale ko Azure alag lagega. Pehla: Azure mein resource group hota hai, jahan ek project ki saari cheezein ek container mein. AWS mein aisa container nahi, tags se kaam chalta hai. Doosra: identity, yaani users aur unki permissions, Azure mein Microsoft Entra ID mein rehti hai, jo company ki apni directory hai, aur subscription alag cheez hai. Teesra: Azure mein ek virtual machine ke saath network interface, disk, public IP aur NSG alag objects ki tarah dikhte hain. In teen cheezon ko samajh liya to baaki aasaan.

## Multi-Cloud kyun aur Kab

Companies multi-cloud kyun chunti hain? Vendor lock-in se bachne ke liye, kisi niyam ki wajah se, kisi khaas service ke liye, ya kisi doosri company ko khareedne ki wajah se, jo doosre cloud par thi. Keemat bhi hai: complexity, do cloud ki skills, data bahar bhejne ka egress charge, aur har cloud ki sabse achhi cheezein chhodkar common cheezein use karna. Sach ye hai ki aksar companies multi-cloud chahkar nahi, halaat se ban jaati hain. Isi liye wo tools kaam aate hain jo har cloud par chalte hain: Terraform, Docker, Kubernetes, Ansible, Prometheus. Ye hum seekh chuke hain. Ek seedha rule: do cloud tab rakho jab uski wajah likhi ho, sirf "kya pata kabhi zaroorat pade" wajah nahi.

## Lab: Apni Translation Table Banao

Lab: ek table banao: Atithi ki website ke har hisse ke liye AWS, Azure aur GCP ke naam. Website hosting, API, database, cache, queue, secrets, container registry, load balancer, DNS, monitoring, CI/CD, aur infrastructure as code. Har row mein ek line "farq" likho. Jo naam aapko nahi pata, use docs mein dhoondho, aur guess mat likho. Ye table interview mein bhi kaam aati hai, kyunki "AWS mein ye kaise hota hai, Azure mein kaise?" ek pasandida sawaal hai. Aage ke episodes mein hum is table ko Azure ke asli portal se bharte jaayenge.

Is session ka ticket, ATITHI-030. Mrs. Mehta kehti hain: "Kal ko hum doosre cloud par bhi ja sakte hain. Mujhe bharosa chahiye ki jo seekha wo wahan bhi chalega, aur wahan bhi bill haath se bahar na jaye." Done when: tumhari apni translation table ho, delete lock aur tag policy kaam karein, Terraform ka plan, apply aur drift Azure par bhi waisa hi dikhe, AKS par rooms-service chale, aur prod ka stage approval ke bina na chale. Ant mein handover note likhna: AKS paisa leta hai, to usi din group delete karna, aur subscription ID kisi ko mat dikhana.

## Recap aur Bridge

Recap: translation table aur teen farq. Ab Azure ka dhancha: tenant se resource group tak, aur identity kaise milti hai. Kahaani mein agla kadam: company ki directory, project ka dabba, aur bina chaabi ka badge.

---

# EPISODE 2: Azure ka Dhancha

## Dabba, Directory aur Badge (sirf kahaani)

Is landlord par cheezein kahan rakhi jaati hain? Sabse upar company ki staff directory. Uske neeche accounts ke group, jinpar ek saath niyam lagte hain. Phir landlord ke saath ek account: ek bill, aur pahunch ki sabse badi seema. Account ke andar project ke dabbe, aur dabbon ke andar asli cheezein. Ek dabba, jaise "rg-atithi-dev-cin", usme passages, ek hall aur uske hisse, aur ek warehouse. Har cheez par label: env, owner, cost-centre, aur account par budget ki ghanti. Dabba hatao, to andar ka sab hat jaata hai, isliye safai ek hukm mein. Kuch naam poori duniya mein ek hi ho sakte hain, jaise warehouse ka naam, sirf chhote akshar aur ank. Permission ek card hai: kya kar sakte ho (padhna, badalna, maalik), kahan (ek dabba ya poora account), aur kaun (insaan, group ya app). Phir hall ka apna badge, jisme koi chaabi hi nahi: hall directory se ek chhota pass maangta hai, aur tijori aur warehouse use maan lete hain. App ka password wala staff ID, jiska password kisi file mein pada rehta hai, wo aakhri raasta. Master plan wahi, bas is landlord ka authorised builder alag, aur as-built map isi landlord ke warehouse mein, taale ke saath. Aur dabbe par teen pehredaar: landlord ke niyam, jaise "har cheez par owner label" aur "koi warehouse public nahi"; production ke dabbe par "mat lautao" taala; aur assi percent par budget alert. Ab asli naam.

## Ab Asli Naam: Hierarchy, RBAC, Managed Identity, Policy

Staff directory hai tenant, yaani Microsoft Entra ID. Accounts ke group hain management groups, account hai subscription, aur project ka dabba resource group. Permission card hai RBAC role assignment. Bina chaabi ka badge hai managed identity, aur password wala staff ID service principal. Is landlord ka builder hai azurerm provider. Landlord ke niyam hain Azure Policy, aur "mat lautao" taala resource lock.

## Cheezein Kahan Rakhi Jaati Hain

Atithi ne Azure par kaam shuru kiya. Pehla sawaal: cheezein kahan rakhi jaayen? Sabse upar tenant hai, yaani company ki identity directory. Uske neeche management groups, jinse kai subscriptions par ek saath niyam lagte hain. Subscription billing aur access ka sabse bada daayra hai, aur AWS ke account jaisa samjho. Subscription ke andar resource groups: ek project ki cheezein ek container mein. Aur uske andar asli resources. Isi dhanche se pata chalta hai ki kharcha kahan dikhega aur kaun kya chhoo sakta hai.

## Resource Group, Region, Naam aur Tags

Resource group ek container hai, jiske andar ek project ki saari cheezein. Group delete karo to andar ka sab delete, isliye lab ke baad safai aasaan: ek command. Har resource ek region mein hota hai, aur group ka bhi ek location hota hai, jahan uska metadata rehta hai. Naming convention banao, jaise rg-atithi-dev-cin, jisme project, environment aur region ho. Tags lagao: env, owner, cost-centre, taaki bill mein dikhe kaun kitna kharch kar raha hai. Aur lab shuru karne se pehle subscription par budget alert lagao, jaise Session 15 mein AWS par lagaya tha. Ek niyam aur: kuch resource ke naam poori duniya mein unique hote hain, jaise storage account, jisme sirf chhote akshar aur ank aate hain.

## Identity: Entra ID aur Azure RBAC

Users kaun hain, ye Microsoft Entra ID tay karta hai, jo pehle Azure AD kehlata tha: users, groups, aur applications ke liye service principals. Kaun kya kar sakta hai, ye Azure RBAC tay karta hai. Ek role assignment mein teen cheezein hoti hain: role, jaise Reader, Contributor ya Owner; scope, jaise ek resource group; aur principal, yaani kisko. Jaise: asha ko rg-atithi-dev-cin par Contributor. Scope jitna chhota, utna surakshit. Contributor resource bana sakta hai par kisi ko role de nahi sakta, Owner de sakta hai, isliye Owner kam logon ko. Wahi least privilege jo Session 09 mein tha.

## Managed Identity

AWS mein EC2 instance ko IAM role milta tha, instance profile ke zariye. Azure mein iska naam managed identity hai. VM ya app ko ek identity milti hai, aur wo bina password ke Entra ID se token leti hai. Phir us identity ko Key Vault ya storage par ek role assignment mil jaata hai. Service principal ke saath secret ya certificate rakhna padta hai, aur wo kisi file mein pada rehta hai. Managed identity mein koi secret hai hi nahi. Sabse achha raasta: jahan bhi ho sake, managed identity. Aur jahan pipeline ko Azure se baat karni ho, wahan workload identity federation, jo OIDC ka wahi idea hai jo humne Session 20 aur 28 mein dekha tha.

## Azure par Terraform

Session 27 mein humne kaha tha ki har cloud ke liye alag provider hota hai. Azure ka provider azurerm hai. Plan, apply, destroy, wahi sab. Naye resource ka naam alag: azurerm_resource_group, azurerm_storage_account. State yahan Azure Blob Storage mein rakhte hain, aur wahan bhi lock milta hai. Provider block mein features {} chahiye. Azure ka apna tool Bicep bhi hai, jo sirf Azure ke liye hai. Par jo team do clouds ke saath kaam karti hai, wo aksar ek hi tool, Terraform, rakhti hai. Version aur authentication ke exact tareeke ke liye provider ke docs dekho.

## Guardrails: Policy, Lock aur Cost

Azure mein teen guardrails Atithi ke kaam ke hain. Pehla Azure Policy: ek niyam jo poore subscription par lagta hai, jaise "har resource par owner tag ho" ya "storage account public na ho". Niyam todne wala resource ban hi nahi paata, ya report mein laal dikhta hai. Ye wahi policy as code ka idea hai jo Session 28 mein tha. Doosra resource lock: production ke group par delete lock lagao, to galti se bhi group delete nahi hota, jab tak koi pehle lock na hataye. Teesra Cost Management: budget aur alert, aur dekho ki kharcha kis tag par ja raha hai. Ye teen ek baar lagao, aur phir naye logon ko Contributor dena bhi kam darawna lagta hai.

## Lab: Azure CLI se Pehla Resource

Lab: Azure free account ya sandbox lo, aur Azure CLI install karo. Pehle az login, phir az account show, taaki dekho ki kaun sa subscription chal raha hai. Phir:

Storage account ka naam chhote akshar aur ank mein, poori duniya mein unique. --allow-blob-public-access false wahi Block Public Access ka idea hai jo Session 12 mein tha. Role assignments dekho. Email se --assignee personal Microsoft account par aksar fail hota hai, isliye apni object ID se dekho. Naye account par pehli baar storage banate waqt SubscriptionNotFound jaisa gumraah karne wala error aa sakta hai; asal wajah ye hoti hai ki Microsoft.Storage provider register nahi hai, to az provider register --namespace Microsoft.Storage chalao aur register hone do. Aakhir mein az group delete --name rg-demo --yes --no-wait, aur portal mein confirm karo ki sab hat gaya. Ek group, ek delete.

## Recap aur Bridge

Recap: Azure ka dhancha, RBAC aur managed identity. Ab core services, ACR aur AKS. Kahaani mein agla kadam: is landlord ke halls, uska serviced hall, aur uska chalaya coordinator.

---

# EPISODE 3: Core Services, ACR aur AKS

## Wahi Chaar Zaroorat (sirf kahaani)

Atithi ki booking site ko doosre landlord par bhi wahi chaar cheezein chahiye: hall, passages, records office aur warehouse. Hall ke liye kai raaste: khaali hall, festival season wale halls, landlord ka poora serviced hall jahan aap bas apna content laate ho, stalls, ya freelancer. Passages aur sets of passages, aur door guard poore set par ya ek hall ke network card par. Do kism ke marshal: ek jo sirf guests ginta aur baantta hai, aur ek jo padhta hai ki guest kahan jaana chahta hai. Passages se landlord ki kisi seva tak seedha ek private darwaza. Warehouse, saanjhi shelves, aur hall ki apni disk. Records office, aur loose forms ki almari. Landlord ki tijori, jo sirf hall ke apne badge se khulti hai. Meters aur CCTV, aur alarm jo ek contact list se phone karta hai. Phir landlord ka chalaya expo coordinator: coordinator ka daftar landlord chalata hai, aur stalls ke liye halls ke group aap chunte ho. Stall designs isi landlord ke supplier catalogue se aate hain, aur coordinator ko use padhne ki ijaazat chahiye. Aapka wahi remote ab is expo ka number milata hai. Niyam: jitna landlord chalaye, utna kam kaam, aur utna kam control. Aur bill par meter: halls, marshal aur road address, sab ghante ke hisaab se. Ab asli naam.

## Ab Asli Naam: Compute, Network, Data, AKS

Khaali hall hai VM, festival season wale halls VM Scale Sets, aur serviced hall App Service. Stalls ke liye Container Apps aur AKS, freelancer ke liye Functions. Ginne wala marshal Load Balancer, raasta padhne wala Application Gateway, aur private darwaza private endpoint. Tijori Key Vault, meters Azure Monitor. Coordinator AKS, catalogue ACR, aur padhne ki ijaazat --attach-acr.

## Compute, Network, Storage aur Database

Atithi ki booking website ko Azure par chalane ke liye wahi cheezein chahiye jo AWS par thi: compute, network, database aur storage. Compute mein Virtual Machine, aur uski Auto Scaling ka naam VM Scale Sets. App Service ek managed web hosting hai: bas code do, servers Azure sambhalta hai. Container Apps aur AKS containers ke liye. Functions serverless ke liye. Network mein VNet aur subnets, aur NSG, jo subnet par ya VM ke network interface par lagta hai. Load Balancer layer 4 par kaam karta hai, Application Gateway layer 7 par, yaani HTTP path dekh kar bhejta hai. Private endpoint se kisi managed service tak raasta VNet ke andar se hi aata hai. Storage mein Blob, shared files ke liye Files, aur VM ki disk ke liye Managed Disks. Database mein Azure SQL, Azure Database for PostgreSQL, aur NoSQL ke liye Cosmos DB. Seedha rule: jitna managed, utna kam kaam, aur utna kam control.

## Key Vault aur Azure Monitor

Secrets ke liye Azure mein Key Vault hai: secrets, keys aur certificates. App ki managed identity ko Key Vault par secrets padhne ka role do, aur password kisi file ya environment mein likhna nahi padega. Monitoring Azure Monitor mein: metrics, logs ke liye Log Analytics, aur alerts, jinhe action group se email ya phone par bheja jaata hai. Ye Session 15 ke CloudWatch aur SNS ka Azure roop hai, aur jo kuch Session 26 mein Prometheus aur Grafana se dekha, wo kisi bhi cloud par waise hi chalega.

## ACR aur AKS

AKS Azure ka managed Kubernetes hai, GKE jaisa. API server, etcd aur scheduler, yaani control plane, Azure sambhalta hai. Aap node pools chalate ho, jo VM scale sets par chalte hain. Images ACR, yaani Azure Container Registry, mein rakhte hain: wahi registry jo Session 22 mein thi. AKS ko ACR se pull karne ki permission az aks update --attach-acr se, ya cluster banate waqt --attach-acr flag se, mil jaati hai. az aks get-credentials kubeconfig mein naya context jod deta hai. Uske baad sab kuch wahi kubectl get, apply, describe, logs jo GKE par kiya tha. Yahi multi-cloud ka asli fayda hai: ek baar seekha, kai clouds par chala. Ek chetavani: control plane ka paisa tier par nirbhar hai, aur node, load balancer, public IP sab ghante ke hisaab se lagte hain.

## Lab: ACR aur AKS par rooms-service

Lab: pehle budget alert. Phir:

Free account par az acr build aksar TasksOperationsNotAllowed deta hai, kyunki ACR Tasks band hota hai. Tab laptop par docker build --platform linux/amd64, phir az acr login aur docker push karo; Apple chip par --platform zaroori hai kyunki AKS ke node amd64 hote hain. Aur az aks create mein --node-vm-size do: free account par har size allowed nahi hota, aur error khud allowed sizes ki list dikha deta hai. Cluster banne mein kuch minute lagte hain. kubectl get nodes se dekho ki ek node Ready hai. Session 24 ka Deployment aur LoadBalancer Service YAML lo, image ka naam ACR ke address se badlo, kubectl apply, aur kubectl get svc -w se EXTERNAL-IP aane do. Browser ya curl se /health. Wahi YAML, naya cloud. Aakhir mein az group delete --name rg-aks --yes --no-wait, kyunki node aur load balancer paisa lete hain. Flags aur size ke naam badalte rehte hain, isliye az aks create --help se apna version dekh lo.

## Recap aur Bridge

Recap: Azure ke core services, aur AKS par wahi Kubernetes. Ab Azure ka DevOps platform: Azure DevOps. Kahaani mein agla kadam: landlord ka ready-made head office.

---

# EPISODE 4: Azure DevOps

## Ready-made Head Office (sirf kahaani)

Head office ke kamre hum pehle se jaante hain: vault, foreman ka workshop, aur vault ke andar ki conveyor. Doosra landlord ek poora ready-made head office deta hai, paanch kamron ke saath. Planning wall, jahan kaam ke cards lagte hain. Vault, jahan blueprints. Conveyor. Inspection ka kamra. Aur parts store, jahan taiyaar parts rakhe jaate hain. Ek card planning wall se chalta hai: vault mein draft, review request, conveyor, parts store, aur hall mein delivery, aur har kadam par card ka number saath. Vault par wahi master ka taala: review, ek juda hua card, aur conveyor ki hari batti zaroori. Conveyor ki sheet vault mein: kab jaage, kaun sa workbench group, stations, aur andar ke kadam. Landlord se baat karne ke liye conveyor ek connection badge le jaati hai, jo taazi signed chitthi se milta hai, koi lambi chaabi nahi. Production ka darwaza ek tay insaan ki "haan" ka intezaar karta hai aur sirf master ko andar aane deta hai, aur intezaar mein koi workbench nahi rukti. Key cabinet landlord ki tijori se juda hai, to sheet par koi password nahi. Naye head office ko shuru mein muft workbench minutes nahi milte, to aap apne laptop se apni workbench laate ho. Aur aakhir mein ek tulna ka board: landlord ka head office, vault ki apni conveyor, aur foreman ka workshop. Kamre aur vichar wahi, bas board alag. Ab asli naam.

## Ab Asli Naam: Boards, Repos, Pipelines, Environments

Ready-made head office hai Azure DevOps. Planning wall Boards, vault Repos, conveyor Pipelines, inspection Test Plans, aur parts store Artifacts. Master ka taala hai branch policy. Connection badge hai service connection, workload identity federation ke saath. Production ka darwaza hai environment par approval. Tijori se juda key cabinet hai Key Vault se juda variable group, aur apni workbench self-hosted agent.

## Boards se Artifacts Tak

Hum pehle se GitHub, Jenkins aur GitHub Actions dekh chuke hain. Azure DevOps ek hi jagah sab deta hai: Boards, jahan kaam track hota hai. Repos, jahan Git ka code rehta hai. Pipelines, yaani CI/CD. Test Plans, manual aur exploratory testing ke liye. Aur Artifacts, jahan packages rakhe jaate hain. Ek work item shuru se deploy tak traceable rehta hai.

## Boards, Repos aur Branch Policies

Boards mein epics, user stories aur tasks, Kanban ya Scrum ke saath. Repos mein Git, aur branch policies, jo wahi branch protection hai jo Session 16B mein GitHub par thi: main par seedha push band, pull request mein kam se kam ek review, aur build successful hona zaroori. Commit ya PR mein AB#123 likho to wo work item se judta hai. Ye traceability audit mein kaam aati hai: kaun sa feature, kis code se, kis deploy se. Aur agar aapka code GitHub par hai, to Azure Pipelines GitHub ke repo ke saath bhi chalta hai. Code ka Azure Repos mein hona zaroori nahi.

## YAML Pipeline: Stages, Jobs, Steps

Azure Pipelines mein pipeline YAML mein likhi jaati hai: trigger kab chalegi, pool kaun se agents, stages, har stage ke andar jobs, aur jobs ke andar steps. Jenkins se mila lo to: stage wahi, job ek agent par chalne wala block, step wahi sh. Azure se baat karne ke liye service connection, jo ek stored credential hai. Behtar hai ki wo workload identity federation se bane, yaani koi lambi umar wala secret nahi. Concept bilkul wahi jo Jenkins aur GitHub Actions mein tha. Sirf syntax alag hai, aur isliye ek baar seekha to teeno aate hain.

## Environments, Approvals aur Secrets

Deploy ke liye environments. Environment par approvals aur checks lagte hain: prod ke liye ek lead ki manzoori, ya sirf main branch se deploy. Ye wahi input step hai jo Jenkins mein tha, par yahan ye platform ka hissa hai aur kisi agent ko nahi rokta. Secrets ke liye variable groups, jo Key Vault se jode ja sakte hain, to password pipeline ke YAML ya Git mein nahi aata. Pipeline logs mein secrets mask hote hain, par masking ek parda hai, isliye unhe print mat karo. Artifacts mein build ka output ya package rakho, jise baad ke stages utha sakte hain, jaise Session 17 mein archive kiya tha.

## Lab: Do Stage ki Pipeline

Lab: free Azure DevOps organization aur ek project banao. Apna Python repo import karo, ya Atithi ka rooms-service. Phir azure-pipelines.yml:

Pipeline banao aur chalao. Phir ek prod environment banao, us par approval check lagao, aur ek teesra stage jodo. Dekho ki wo manzoori ka intezaar karta hai. Nayi organization ko shuru mein free hosted minutes nahi milte; pipeline No hosted parallelism has been purchased or granted se fail hoti hai, aur request ka purana form band ho chuka hai. Tab ek self-hosted agent apne laptop par chalao, jo free aur unlimited minutes deta hai, aur YAML mein pool: name: Default likho. Pehli run par pipeline ko pool aur environment ki permission dene wala Permit button dabana padta hai. prod par approval check lagao, aur akele learner ko apna hi approval dene ke liye branch policy mein creator ka vote count hone do. Aakhir mein pipeline ko ACR par image push karne wale step se jodne ki koshish karo, jo isi session ke Episode 3 se mil jaata hai.

## Kab Azure DevOps, Kab Baaki

Kab kaun sa platform? Agar company Microsoft ke tools par hai, aur planning, code aur pipeline ek hi jagah chahiye, to Azure DevOps theek hai. Agar code GitHub par hai aur community badi hai, to GitHub aur Actions. Agar bahut khaas plugins ya on-premise chahiye, to Jenkins. Teeno mein wahi concepts hain: repo, trigger, pipeline, stage, approval, credentials. Isliye naya tool aane par ghabrao mat. Ye table interview ke liye bhi kaam aati hai.

## Recap aur Bridge

Recap: Azure ki translation, uska dhancha, AKS, aur Azure DevOps. Atithi ke paas ab teen clouds ka gyaan hai, aur har tool ka ek ghar. Ab sab kuch ek saath jodte hain: capstone. Ek commit GitHub par jaata hai, webhook bajta hai, Jenkins build karta hai, ek image banti hai, aur ek guest ko serve karti hai. Agla session. Kahaani mein agla kadam: pehli grand opening.
