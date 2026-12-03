# ✍️ 02: SCRIPT — SESSION-30: Azure and Azure DevOps
### *DevOps with AI: Build, Ship, Fix — Original Hinglish Script (Faceless Production Edition)*
*Rules: 3s visual hook + promise + course story (Atithi Hotels) + hands-on lab in every episode + binge bridge. Topic map: `SYLLABUS_BLUEPRINT.md` (original wording). Story words: `ANALOGY_STORY.md` (version 2). Story scenes use story words only; real names come in a separate "Ab asli naam" scene; teaching and lab scenes use real names only.*

## 🎯 Production Metadata
- **Script ID:** `DEVOPS-S30`
- **Story version:** v2 (2026-12-03). Azure module roll-out.
- **Focus:** Multi-cloud mapping (AWS, Azure, GCP) and when multi-cloud is worth its cost; Azure hierarchy (tenant, management group, subscription, resource group, resource), regions and zones, naming and tags, budgets; Microsoft Entra ID, Azure RBAC (role, scope, principal), managed identity, service principal; core services (VM, VNet, NSG, Blob, App Service, Azure SQL and PostgreSQL, Key Vault, Azure Monitor); AKS and ACR; Terraform with the `azurerm` provider; Azure DevOps (Boards, Repos with branch policies, Pipelines with YAML stages and environments, Artifacts, service connections, variable groups)
- **Builds on:** Session 01 (cloud models), Session 09 (IAM, roles, least privilege), Session 10 to 14 (instance, load balancer, S3, RDS, VPC), Session 15 (budget alerts, CloudWatch), Session 17 to 20 (Jenkins, Actions), Session 22 (registry, image), Session 24 (GKE, `kubectl`), Session 27 and 28 (provider, Terraform code, state)
- **Story position:** Zoom levels 2 and 3. Atithi ek doosre landlord, Azure, ke saath sign karta hai. Wahi halls, wahi passages, wahi door guards, bas naam alag. Is landlord ke paas ek ready-made head office bhi hai: planning wall, vault, conveyor, inspection aur parts store.
- **Story words introduced:** doosra landlord (Azure), translation table aur uska "farq" column, company ki staff directory (tenant, Microsoft Entra ID), accounts ke group (management groups), landlord ke saath account (subscription), project ka dabba (resource group), permission = role + daayra + kaun (Azure RBAC), hall ka apna badge bina chaabi ke (managed identity), app ka password wala staff ID (service principal), landlord ke niyam (Azure Policy), "mat lautao" taala (resource lock), landlord ka serviced hall (App Service), raasta padhne wala marshal (Application Gateway), landlord service tak andar ka darwaza (private endpoint), landlord ka ready-made head office (Azure DevOps): planning wall (Boards), vault (Repos), conveyor (Pipelines), inspection (Test Plans), parts store (Artifacts), landlord tak conveyor ka badge (service connection), key cabinet jo tijori se jude (variable group linked to Key Vault). Halls, passages, door guard, warehouse, records office, landlord ki tijori, meters aur CCTV, freelancer, supplier ka catalogue, landlord ka chalaya coordinator, authorised builder, as-built map, taazi signed chitthi, "haan" wala production darwaza pichhle sessions se.
- **Lab project:** Atithi's translation table filled from the real Azure portal, one resource group with a storage account created and deleted from the CLI, the `rooms-service` image from Session 22 pushed to ACR and run on a small AKS cluster, and a two-stage Azure Pipeline with an approval on the `prod` environment.
- **Cost rule (Azure):** AKS nodes, load balancers and public IPs are billed while they exist. Create everything in one resource group per lab, set a budget alert first, and finish with `az group delete`. Check the portal after deletion. Free account credits and free tiers change often; read the current offer before starting.
- **Episodes:**
  - Episode 1: Doosra Cloud: AWS, Azure, GCP ka Naksha
  - Episode 2: Azure ka Dhancha: Subscription, Resource Group aur Identity
  - Episode 3: Core Services, ACR aur AKS
  - Episode 4: Azure DevOps

---

# 📺 EPISODE 1: Doosra Cloud

### [00:00 – 02:10] Scene 1: Doosra Landlord (sirf kahaani)
**[VISUAL: Atithi buys a hotel group whose halls are all with a second landlord. A worried face: "maine to pehle landlord ka kaam seekha tha". A translation table appears, three columns for three landlords, rows for the same things: a hall, festival-season halls, a warehouse, the private passages, a door guard, a duty badge, the records office, the landlord-run expo coordinator, the freelancer, the supplier's catalogue, the landlord's safe, the meters and CCTV, the landlord's own plan format. A fourth column, "farq", with small notes: limits, prices, what is private by default. Three surprises at the second landlord: every project's items sit in one box; the staff directory is the company's own and sits apart from the account; a hall arrives as separate parts (its network card, its disk, its road address, its door guard). A scale: reasons to have two landlords (a rule, a special service, a company bought, not being tied to one) against costs (two skills, two bills, two security models, fees for moving goods out). A note: "aksar do landlord halaat se bante hain". Tools that work at every landlord: the master plan, the stalls, the expo coordinator, the setup crew, the meter reader.]**

**(Voiceover):**
Atithi ne ek hotel group khareeda, aur uske saare halls ek doosre landlord ke paas hain. Aapne pehle landlord ka kaam seekha tha. Kya wo bekaar ho gaya? Bilkul nahi. Landlord badla hai, par hall, passages, door guard aur records office wahi. Bas naam alag. Isliye ek translation table: teen landlord, aur har row mein wahi cheez. Hall, festival season ke halls, warehouse, private passages, door guard, duty badge, records office, landlord ka chalaya expo coordinator, freelancer, supplier ka catalogue, landlord ki tijori, meters aur CCTV, aur landlord ka apna plan format. Aur ek chautha column, "farq": limits, daam, aur kya default mein private hai. Doosre landlord par teen cheezein alag lagti hain. Ek: har project ki cheezein ek dabbe mein. Do: staff ki directory company ki apni hai, landlord ke account se alag. Teen: hall alag alag hisson mein aata hai: network card, disk, road address aur door guard. Do landlord kyun? Koi niyam, koi khaas seva, koi company khareedi, ya ek par bandhe na rehna. Keemat bhi hai: do tarah ka hunar, do bill, do security ke tareeke, aur saamaan bahar bhejne ka kharcha. Aksar do landlord chahkar nahi, halaat se bante hain. Isliye wo aujaar kaam aate hain jo har landlord par chalte hain: master plan, stalls, expo coordinator, setup crew, meter reader. Ab asli naam.

### [02:10 – 02:45] Scene 2: Ab Asli Naam: Azure, the Mapping, Three Differences
**[VISUAL: A decoder card: the second landlord → Microsoft Azure (and GCP as a third); hall → Azure Virtual Machines; festival-season halls → VM Scale Sets; warehouse → Blob Storage; private passages → VNet; door guard → Network Security Group (NSG); duty badge → managed identity; records office → Azure SQL, Azure Database for PostgreSQL; landlord-run coordinator → AKS; freelancer → Azure Functions; supplier's catalogue → Azure Container Registry (ACR); the landlord's safe → Key Vault; meters and CCTV → Azure Monitor; the landlord's own plan format → ARM and Bicep; one box per project → resource group; the company's staff directory → Microsoft Entra ID; a hall in separate parts → NIC, managed disk, public IP, NSG.]**

**(Voiceover):**
Doosra landlord hai Microsoft Azure. Hall hai Virtual Machine, warehouse Blob Storage, passages VNet, door guard NSG, records office Azure SQL ya PostgreSQL, coordinator AKS, catalogue ACR, tijori Key Vault, aur meters Azure Monitor. Project ka dabba hai resource group, staff directory Microsoft Entra ID, aur hall ke alag hisse hain NIC, disk, public IP aur NSG.

### [02:45 – 04:00] Scene 3: Translation Table
**[VISUAL: A table with three columns: AWS, Azure, GCP. Rows: EC2, Azure Virtual Machines, Compute Engine. S3, Blob Storage, Cloud Storage. VPC, VNet, VPC. Security group, NSG, firewall rules. IAM role, managed identity, service account. RDS, Azure SQL or Azure Database for PostgreSQL, Cloud SQL. EKS, AKS, GKE. Lambda, Azure Functions, Cloud Functions. ECR, ACR, Artifact Registry. CloudWatch, Azure Monitor, Cloud Monitoring. Secrets Manager, Key Vault, Secret Manager. CloudFormation, ARM and Bicep, Deployment Manager.]**

**(Voiceover):**
Maan lo aapko ek aisi company mein naukri mili jo Azure par hai, aur aapne AWS seekha hai. Ideas wahi, naam alag. Compute: AWS mein EC2, Azure mein Virtual Machines, GCP mein Compute Engine. Object storage: S3, Blob Storage, Cloud Storage. Network: VPC, Azure mein VNet. Firewall: security group, Azure mein NSG, yaani Network Security Group. Database: RDS, Azure mein Azure SQL aur Azure Database for PostgreSQL. Kubernetes: EKS, AKS, GKE. Serverless: Lambda, Azure Functions. Registry: ECR, ACR. Secrets: Secrets Manager, Azure mein Key Vault. Monitoring: CloudWatch, Azure Monitor. Par ek chetavani: mapping lagbhag hoti hai. Har service ke chhote farq hote hain, jaise limits, pricing, aur kaun si cheez default mein private hai. Isliye table ke saath ek column "farq" ka bhi rakho.

### [04:00 – 04:55] Scene 4: Teen Jagah Jahan Azure Alag Lagta Hai
**[VISUAL: Three callouts. 1. Azure groups resources in resource groups; AWS has none. 2. Azure identity lives in Microsoft Entra ID, separate from the subscription; AWS IAM is inside the account. 3. A VM in Azure comes with separate objects: NIC, disk, public IP, NSG; in AWS most of these hide behind one launch.]**

**(Voiceover):**
Teen jagah jahan AWS wale ko Azure alag lagega. Pehla: Azure mein resource group hota hai, jahan ek project ki saari cheezein ek container mein. AWS mein aisa container nahi, tags se kaam chalta hai. Doosra: identity, yaani users aur unki permissions, Azure mein Microsoft Entra ID mein rehti hai, jo company ki apni directory hai, aur subscription alag cheez hai. Teesra: Azure mein ek virtual machine ke saath network interface, disk, public IP aur NSG alag objects ki tarah dikhte hain. In teen cheezon ko samajh liya to baaki aasaan.

### [04:55 – 06:05] Scene 5: Multi-Cloud kyun aur Kab
**[VISUAL: A balanced scale. Left: avoid lock-in, regulations, a special service, company acquisitions, resilience. Right: complexity, skills, egress fees, lowest common denominator, two bills and two security models. A note: "most companies are multi-cloud by accident".]**

**(Voiceover):**
Companies multi-cloud kyun chunti hain? Vendor lock-in se bachne ke liye, kisi niyam ki wajah se, kisi khaas service ke liye, ya kisi doosri company ko khareedne ki wajah se, jo doosre cloud par thi. Keemat bhi hai: complexity, do cloud ki skills, data bahar bhejne ka egress charge, aur har cloud ki sabse achhi cheezein chhodkar common cheezein use karna. Sach ye hai ki aksar companies multi-cloud chahkar nahi, halaat se ban jaati hain. Isi liye wo tools kaam aate hain jo har cloud par chalte hain: Terraform, Docker, Kubernetes, Ansible, Prometheus. Ye hum seekh chuke hain. Ek seedha rule: do cloud tab rakho jab uski wajah likhi ho, sirf "kya pata kabhi zaroorat pade" wajah nahi.

### [06:05 – 10:00] Scene 6: Lab: Apni Translation Table Banao
**[VISUAL: A spreadsheet with twelve rows for Atithi: website hosting, API, database, cache, queue, secrets, container registry, load balancer, DNS, monitoring, CI/CD, infrastructure as code. Columns: AWS, Azure, GCP, "farq".]**

**(Voiceover):**
Lab: ek table banao: Atithi ki website ke har hisse ke liye AWS, Azure aur GCP ke naam. Website hosting, API, database, cache, queue, secrets, container registry, load balancer, DNS, monitoring, CI/CD, aur infrastructure as code. Har row mein ek line "farq" likho. Jo naam aapko nahi pata, use docs mein dhoondho, aur guess mat likho. Ye table interview mein bhi kaam aati hai, kyunki "AWS mein ye kaise hota hai, Azure mein kaise?" ek pasandida sawaal hai. Aage ke episodes mein hum is table ko Azure ke asli portal se bharte jaayenge.

Is session ka ticket, ATITHI-030. Mrs. Mehta kehti hain: "Kal ko hum doosre cloud par bhi ja sakte hain. Mujhe bharosa chahiye ki jo seekha wo wahan bhi chalega, aur wahan bhi bill haath se bahar na jaye." Done when: tumhari apni translation table ho, delete lock aur tag policy kaam karein, Terraform ka plan, apply aur drift Azure par bhi waisa hi dikhe, AKS par rooms-service chale, aur prod ka stage approval ke bina na chale. Ant mein handover note likhna: AKS paisa leta hai, to usi din group delete karna, aur subscription ID kisi ko mat dikhana.

### [10:00 – 10:20] Scene 7: Recap aur Bridge
**[VISUAL: A card: "same ideas, new names · table with a farq column · resource group, Entra ID, separate objects · multi-cloud has real costs · portable tools".]**

**(Voiceover):**
Recap: translation table aur teen farq. Ab Azure ka dhancha: tenant se resource group tak, aur identity kaise milti hai. Kahaani mein agla kadam: company ki directory, project ka dabba, aur bina chaabi ka badge.

---

# 📺 EPISODE 2: Azure ka Dhancha

### [00:00 – 02:20] Scene 1: Dabba, Directory aur Badge (sirf kahaani)
**[VISUAL: A ladder from top to bottom: the company's staff directory; groups of accounts that share rules; an account with the landlord (one bill, one access boundary); project boxes inside the account; the items inside each box. A box named "rg-atithi-dev-cin" holding passages, a hall and its parts, a warehouse; labels on everything: env, owner, cost-centre; a budget bell on the account. Removing a box removes everything in it. Some names must be unique in the whole world (warehouse names, small letters and digits only). A permission card: what you may do (read, change, own), where (one box, the whole account), and who (a person, a group, an app). A hall wearing its own badge with no key at all: it asks the directory for a short pass and the safe and warehouse accept it. An app's staff ID with a password kept in a file, crossed out. The same master plan used with this landlord, a different authorised builder, the as-built map in this landlord's warehouse with a lock. Three guards on a box: landlord rules ("har cheez par owner label", "koi warehouse public nahi"), a "mat lautao" padlock on the production box, and a budget alert at eighty percent.]**

**(Voiceover):**
Is landlord par cheezein kahan rakhi jaati hain? Sabse upar company ki staff directory. Uske neeche accounts ke group, jinpar ek saath niyam lagte hain. Phir landlord ke saath ek account: ek bill, aur pahunch ki sabse badi seema. Account ke andar project ke dabbe, aur dabbon ke andar asli cheezein. Ek dabba, jaise "rg-atithi-dev-cin", usme passages, ek hall aur uske hisse, aur ek warehouse. Har cheez par label: env, owner, cost-centre, aur account par budget ki ghanti. Dabba hatao, to andar ka sab hat jaata hai, isliye safai ek hukm mein. Kuch naam poori duniya mein ek hi ho sakte hain, jaise warehouse ka naam, sirf chhote akshar aur ank. Permission ek card hai: kya kar sakte ho (padhna, badalna, maalik), kahan (ek dabba ya poora account), aur kaun (insaan, group ya app). Phir hall ka apna badge, jisme koi chaabi hi nahi: hall directory se ek chhota pass maangta hai, aur tijori aur warehouse use maan lete hain. App ka password wala staff ID, jiska password kisi file mein pada rehta hai, wo aakhri raasta. Master plan wahi, bas is landlord ka authorised builder alag, aur as-built map isi landlord ke warehouse mein, taale ke saath. Aur dabbe par teen pehredaar: landlord ke niyam, jaise "har cheez par owner label" aur "koi warehouse public nahi"; production ke dabbe par "mat lautao" taala; aur assi percent par budget alert. Ab asli naam.

### [02:20 – 02:55] Scene 2: Ab Asli Naam: Hierarchy, RBAC, Managed Identity, Policy
**[VISUAL: A decoder card: the company's staff directory → the tenant (Microsoft Entra ID); groups of accounts → management groups; the account with the landlord → a subscription; project box → resource group; labels → tags; permission card → an Azure RBAC role assignment (role + scope + principal); the hall's own keyless badge → a managed identity; the short pass → an Entra ID token; the app's staff ID with a password → a service principal with a secret; this landlord's builder → the `azurerm` provider; the map in this warehouse → state in Azure Blob Storage; landlord rules → Azure Policy; "mat lautao" padlock → a resource lock (CanNotDelete); budget alert → Cost Management budget.]**

**(Voiceover):**
Staff directory hai tenant, yaani Microsoft Entra ID. Accounts ke group hain management groups, account hai subscription, aur project ka dabba resource group. Permission card hai RBAC role assignment. Bina chaabi ka badge hai managed identity, aur password wala staff ID service principal. Is landlord ka builder hai `azurerm` provider. Landlord ke niyam hain Azure Policy, aur "mat lautao" taala resource lock.

### [02:55 – 03:45] Scene 3: Cheezein Kahan Rakhi Jaati Hain
**[VISUAL: A hierarchy: Tenant (Entra ID directory) → Management groups → Subscriptions → Resource groups → Resources. Cost and policy boundaries shown beside each level. The AWS account drawn as roughly one subscription.]**

**(Voiceover):**
Atithi ne Azure par kaam shuru kiya. Pehla sawaal: cheezein kahan rakhi jaayen? Sabse upar tenant hai, yaani company ki identity directory. Uske neeche management groups, jinse kai subscriptions par ek saath niyam lagte hain. Subscription billing aur access ka sabse bada daayra hai, aur AWS ke account jaisa samjho. Subscription ke andar resource groups: ek project ki cheezein ek container mein. Aur uske andar asli resources. Isi dhanche se pata chalta hai ki kharcha kahan dikhega aur kaun kya chhoo sakta hai.

### [03:45 – 04:55] Scene 4: Resource Group, Region, Naam aur Tags
**[VISUAL: A group `rg-atithi-dev-cin` containing a VNet, a VM, its disk, its NIC, a storage account. A tag list: `env=dev`, `owner=asha`, `cost-centre=web`. A budget alert at the subscription. A red delete button on the group.]**

**(Voiceover):**
Resource group ek container hai, jiske andar ek project ki saari cheezein. Group delete karo to andar ka sab delete, isliye lab ke baad safai aasaan: ek command. Har resource ek region mein hota hai, aur group ka bhi ek location hota hai, jahan uska metadata rehta hai. Naming convention banao, jaise `rg-atithi-dev-cin`, jisme project, environment aur region ho. Tags lagao: `env`, `owner`, `cost-centre`, taaki bill mein dikhe kaun kitna kharch kar raha hai. Aur lab shuru karne se pehle subscription par budget alert lagao, jaise Session 15 mein AWS par lagaya tha. Ek niyam aur: kuch resource ke naam poori duniya mein unique hote hain, jaise storage account, jisme sirf chhote akshar aur ank aate hain.

### [04:55 – 05:55] Scene 5: Identity: Entra ID aur Azure RBAC
**[VISUAL: Left: Microsoft Entra ID with users, groups, service principals, managed identities. Right: Azure RBAC as three boxes: Role (Reader, Contributor, Owner) + Scope (subscription, resource group, resource) + Principal (user, group, identity) = Role assignment.]**

**(Voiceover):**
Users kaun hain, ye Microsoft Entra ID tay karta hai, jo pehle Azure AD kehlata tha: users, groups, aur applications ke liye service principals. Kaun kya kar sakta hai, ye Azure RBAC tay karta hai. Ek role assignment mein teen cheezein hoti hain: role, jaise Reader, Contributor ya Owner; scope, jaise ek resource group; aur principal, yaani kisko. Jaise: asha ko `rg-atithi-dev-cin` par Contributor. Scope jitna chhota, utna surakshit. Contributor resource bana sakta hai par kisi ko role de nahi sakta, Owner de sakta hai, isliye Owner kam logon ko. Wahi least privilege jo Session 09 mein tha.

### [05:55 – 07:05] Scene 6: Managed Identity
**[VISUAL: A VM and an AKS node, each with a managed identity. The identity asks Entra ID for a token; Key Vault and Blob Storage accept the token. A comparison: "service principal secret in a file" crossed out; "managed identity, no secret" ticked.]**

**(Voiceover):**
AWS mein EC2 instance ko IAM role milta tha, instance profile ke zariye. Azure mein iska naam managed identity hai. VM ya app ko ek identity milti hai, aur wo bina password ke Entra ID se token leti hai. Phir us identity ko Key Vault ya storage par ek role assignment mil jaata hai. Service principal ke saath secret ya certificate rakhna padta hai, aur wo kisi file mein pada rehta hai. Managed identity mein koi secret hai hi nahi. Sabse achha raasta: jahan bhi ho sake, managed identity. Aur jahan pipeline ko Azure se baat karni ho, wahan workload identity federation, jo OIDC ka wahi idea hai jo humne Session 20 aur 28 mein dekha tha.

### [07:05 – 08:00] Scene 7: Azure par Terraform
**[VISUAL: A Terraform file with `provider "azurerm" { features {} }`, a `azurerm_resource_group`, an `azurerm_storage_account`. The state is stored in a Blob container with a lock. A side note: "the same plan, init, apply workflow".]**

**(Voiceover):**
Session 27 mein humne kaha tha ki har cloud ke liye alag provider hota hai. Azure ka provider `azurerm` hai. Plan, apply, destroy, wahi sab. Naye resource ka naam alag: `azurerm_resource_group`, `azurerm_storage_account`. State yahan Azure Blob Storage mein rakhte hain, aur wahan bhi lock milta hai. Provider block mein `features {}` chahiye. Azure ka apna tool Bicep bhi hai, jo sirf Azure ke liye hai. Par jo team do clouds ke saath kaam karti hai, wo aksar ek hi tool, Terraform, rakhti hai. Version aur authentication ke exact tareeke ke liye provider ke docs dekho.

### [08:00 – 09:10] Scene 8: Guardrails: Policy, Lock aur Cost
**[VISUAL: Three guard icons on a resource group. Azure Policy: "storage accounts must block public access; resources must have an `owner` tag". A delete lock: a padlock on the production group. Cost Management: a budget line with an alert at eighty percent.]**

**(Voiceover):**
Azure mein teen guardrails Atithi ke kaam ke hain. Pehla Azure Policy: ek niyam jo poore subscription par lagta hai, jaise "har resource par `owner` tag ho" ya "storage account public na ho". Niyam todne wala resource ban hi nahi paata, ya report mein laal dikhta hai. Ye wahi policy as code ka idea hai jo Session 28 mein tha. Doosra resource lock: production ke group par delete lock lagao, to galti se bhi group delete nahi hota, jab tak koi pehle lock na hataye. Teesra Cost Management: budget aur alert, aur dekho ki kharcha kis tag par ja raha hai. Ye teen ek baar lagao, aur phir naye logon ko Contributor dena bhi kam darawna lagta hai.

### [09:10 – 13:00] Scene 9: Lab: Azure CLI se Pehla Resource
**[VISUAL: `az login`, `az account show`, `az group create --name rg-demo --location centralindia`, `az storage account create ...`, `az group list -o table`, `az role assignment list --all --assignee-object-id ... -o table`, `az group delete --name rg-demo --yes --no-wait`.]**

**(Voiceover):**
Lab: Azure free account ya sandbox lo, aur Azure CLI install karo. Pehle `az login`, phir `az account show`, taaki dekho ki kaun sa subscription chal raha hai. Phir:
```bash
az group create --name rg-demo --location centralindia
az storage account create --name YOUR_UNIQUE_NAME --resource-group rg-demo \
  --sku Standard_LRS --kind StorageV2 --allow-blob-public-access false
az group list -o table
az role assignment list --all --assignee-object-id $(az ad signed-in-user show --query id -o tsv) -o table
```
Storage account ka naam chhote akshar aur ank mein, poori duniya mein unique. `--allow-blob-public-access false` wahi Block Public Access ka idea hai jo Session 12 mein tha. Role assignments dekho. Email se `--assignee` personal Microsoft account par aksar fail hota hai, isliye apni object ID se dekho. Naye account par pehli baar storage banate waqt `SubscriptionNotFound` jaisa gumraah karne wala error aa sakta hai; asal wajah ye hoti hai ki `Microsoft.Storage` provider register nahi hai, to `az provider register --namespace Microsoft.Storage` chalao aur register hone do. Aakhir mein `az group delete --name rg-demo --yes --no-wait`, aur portal mein confirm karo ki sab hat gaya. Ek group, ek delete.

### [13:00 – 13:20] Scene 10: Recap aur Bridge
**[VISUAL: A card: "tenant → subscription → resource group · naming + tags + budget · RBAC = role + scope + principal · managed identity, no secret · azurerm provider · delete the group".]**

**(Voiceover):**
Recap: Azure ka dhancha, RBAC aur managed identity. Ab core services, ACR aur AKS. Kahaani mein agla kadam: is landlord ke halls, uska serviced hall, aur uska chalaya coordinator.

---

# 📺 EPISODE 3: Core Services, ACR aur AKS

### [00:00 – 02:10] Scene 1: Wahi Chaar Zaroorat (sirf kahaani)
**[VISUAL: Atithi's booking site at the second landlord needs the same four things: a hall, passages, the records office and the warehouse. Choices for the hall: a bare hall; festival-season halls; a hall the landlord fully services where you only bring your content; stalls; the freelancer. Passages and sets of passages, with a door guard on a whole set or on one hall's network card. Two marshals: one who only counts and spreads guests, one who reads where each guest wants to go. A private doorway from the passages straight to a landlord service. The warehouse, shared shelves, a hall's own disk; the records office, and a cabinet of loose forms. The landlord's safe, opened only by a hall's own badge. Meters and CCTV, with alarms phoning through a contact list. Then the landlord-run expo coordinator: the landlord runs the coordinator's office; you choose groups of halls for the stalls; stall designs come from this landlord's supplier catalogue, with permission for the coordinator to read it; your same remote now dials this expo. A sign: "jitna landlord chalaye, utna kam kaam, utna kam control". A meter on the bill: halls, the marshal and road addresses all count by the hour.]**

**(Voiceover):**
Atithi ki booking site ko doosre landlord par bhi wahi chaar cheezein chahiye: hall, passages, records office aur warehouse. Hall ke liye kai raaste: khaali hall, festival season wale halls, landlord ka poora serviced hall jahan aap bas apna content laate ho, stalls, ya freelancer. Passages aur sets of passages, aur door guard poore set par ya ek hall ke network card par. Do kism ke marshal: ek jo sirf guests ginta aur baantta hai, aur ek jo padhta hai ki guest kahan jaana chahta hai. Passages se landlord ki kisi seva tak seedha ek private darwaza. Warehouse, saanjhi shelves, aur hall ki apni disk. Records office, aur loose forms ki almari. Landlord ki tijori, jo sirf hall ke apne badge se khulti hai. Meters aur CCTV, aur alarm jo ek contact list se phone karta hai. Phir landlord ka chalaya expo coordinator: coordinator ka daftar landlord chalata hai, aur stalls ke liye halls ke group aap chunte ho. Stall designs isi landlord ke supplier catalogue se aate hain, aur coordinator ko use padhne ki ijaazat chahiye. Aapka wahi remote ab is expo ka number milata hai. Niyam: jitna landlord chalaye, utna kam kaam, aur utna kam control. Aur bill par meter: halls, marshal aur road address, sab ghante ke hisaab se. Ab asli naam.

### [02:10 – 02:45] Scene 2: Ab Asli Naam: Compute, Network, Data, AKS
**[VISUAL: A decoder card: a bare hall → a VM; festival-season halls → VM Scale Sets; a fully serviced hall → App Service (PaaS); stalls → Container Apps or AKS; the freelancer → Azure Functions; a door guard on a set or on a hall's network card → an NSG on a subnet or on a NIC; the marshal who only counts → Azure Load Balancer (layer 4); the marshal who reads the path → Application Gateway (layer 7); a private doorway → a private endpoint; shared shelves / a hall's disk → Azure Files / Managed Disks; loose forms → Cosmos DB; the safe → Key Vault; meters, CCTV, contact list → Azure Monitor, Log Analytics, action groups; the landlord-run coordinator → AKS (managed control plane, node pools on VM scale sets); this landlord's catalogue → ACR; permission to read it → `--attach-acr`; your remote dialling this expo → `az aks get-credentials` and `kubectl`.]**

**(Voiceover):**
Khaali hall hai VM, festival season wale halls VM Scale Sets, aur serviced hall App Service. Stalls ke liye Container Apps aur AKS, freelancer ke liye Functions. Ginne wala marshal Load Balancer, raasta padhne wala Application Gateway, aur private darwaza private endpoint. Tijori Key Vault, meters Azure Monitor. Coordinator AKS, catalogue ACR, aur padhne ki ijaazat `--attach-acr`.

### [02:45 – 04:15] Scene 3: Compute, Network, Storage aur Database
**[VISUAL: Four columns. Compute: VM, VM Scale Sets, App Service, Container Apps, AKS, Functions. Network: VNet, subnet, NSG, Load Balancer, Application Gateway, private endpoint. Storage: Blob, Files, Managed Disks. Database: Azure SQL, Azure Database for PostgreSQL or MySQL, Cosmos DB.]**

**(Voiceover):**
Atithi ki booking website ko Azure par chalane ke liye wahi cheezein chahiye jo AWS par thi: compute, network, database aur storage. Compute mein Virtual Machine, aur uski Auto Scaling ka naam VM Scale Sets. App Service ek managed web hosting hai: bas code do, servers Azure sambhalta hai. Container Apps aur AKS containers ke liye. Functions serverless ke liye. Network mein VNet aur subnets, aur NSG, jo subnet par ya VM ke network interface par lagta hai. Load Balancer layer 4 par kaam karta hai, Application Gateway layer 7 par, yaani HTTP path dekh kar bhejta hai. Private endpoint se kisi managed service tak raasta VNet ke andar se hi aata hai. Storage mein Blob, shared files ke liye Files, aur VM ki disk ke liye Managed Disks. Database mein Azure SQL, Azure Database for PostgreSQL, aur NoSQL ke liye Cosmos DB. Seedha rule: jitna managed, utna kam kaam, aur utna kam control.

### [04:15 – 05:10] Scene 4: Key Vault aur Azure Monitor
**[VISUAL: A Key Vault with secrets and a role assignment for an app's managed identity. An Azure Monitor chart with a metric alert, a log query, and an action group that sends email and a phone message.]**

**(Voiceover):**
Secrets ke liye Azure mein Key Vault hai: secrets, keys aur certificates. App ki managed identity ko Key Vault par secrets padhne ka role do, aur password kisi file ya environment mein likhna nahi padega. Monitoring Azure Monitor mein: metrics, logs ke liye Log Analytics, aur alerts, jinhe action group se email ya phone par bheja jaata hai. Ye Session 15 ke CloudWatch aur SNS ka Azure roop hai, aur jo kuch Session 26 mein Prometheus aur Grafana se dekha, wo kisi bhi cloud par waise hi chalega.

### [05:10 – 06:30] Scene 5: ACR aur AKS
**[VISUAL: An AKS cluster. The control plane is labelled "Azure runs this". Node pools run on VM scale sets. ACR holds the `rooms-service` image. An arrow shows AKS pulling from ACR with permission from `az aks update --attach-acr`. `az aks get-credentials` adds a context; the same `kubectl` commands from Session 24.]**

**(Voiceover):**
AKS Azure ka managed Kubernetes hai, GKE jaisa. API server, etcd aur scheduler, yaani control plane, Azure sambhalta hai. Aap node pools chalate ho, jo VM scale sets par chalte hain. Images ACR, yaani Azure Container Registry, mein rakhte hain: wahi registry jo Session 22 mein thi. AKS ko ACR se pull karne ki permission `az aks update --attach-acr` se, ya cluster banate waqt `--attach-acr` flag se, mil jaati hai. `az aks get-credentials` kubeconfig mein naya context jod deta hai. Uske baad sab kuch wahi `kubectl get`, `apply`, `describe`, `logs` jo GKE par kiya tha. Yahi multi-cloud ka asli fayda hai: ek baar seekha, kai clouds par chala. Ek chetavani: control plane ka paisa tier par nirbhar hai, aur node, load balancer, public IP sab ghante ke hisaab se lagte hain.

### [06:30 – 10:35] Scene 6: Lab: ACR aur AKS par rooms-service
**[VISUAL: `az group create`, `az acr create`, `az acr build` or `docker push`, `az aks create --attach-acr`, `az aks get-credentials`, `kubectl apply`, `kubectl get svc -w`, `curl http://EXTERNAL_IP/health`, then `az group delete`.]**

**(Voiceover):**
Lab: pehle budget alert. Phir:
```bash
az group create --name rg-aks --location centralindia
az acr create --resource-group rg-aks --name YOUR_ACR_NAME --sku Basic
az acr build --registry YOUR_ACR_NAME --image rooms-service:1.0 .
az aks create --resource-group rg-aks --name aks-atithi --node-count 1 \
  --attach-acr YOUR_ACR_NAME --generate-ssh-keys
az aks get-credentials --resource-group rg-aks --name aks-atithi
```
Free account par `az acr build` aksar `TasksOperationsNotAllowed` deta hai, kyunki ACR Tasks band hota hai. Tab laptop par `docker build --platform linux/amd64`, phir `az acr login` aur `docker push` karo; Apple chip par `--platform` zaroori hai kyunki AKS ke node amd64 hote hain. Aur `az aks create` mein `--node-vm-size` do: free account par har size allowed nahi hota, aur error khud allowed sizes ki list dikha deta hai. Cluster banne mein kuch minute lagte hain. `kubectl get nodes` se dekho ki ek node Ready hai. Session 24 ka Deployment aur LoadBalancer Service YAML lo, image ka naam ACR ke address se badlo, `kubectl apply`, aur `kubectl get svc -w` se EXTERNAL-IP aane do. Browser ya `curl` se `/health`. Wahi YAML, naya cloud. Aakhir mein `az group delete --name rg-aks --yes --no-wait`, kyunki node aur load balancer paisa lete hain. Flags aur size ke naam badalte rehte hain, isliye `az aks create --help` se apna version dekh lo.

### [10:35 – 10:55] Scene 7: Recap aur Bridge
**[VISUAL: A card: "VM · Scale Sets · App Service · AKS · NSG · Blob · managed databases · Key Vault · Azure Monitor · ACR + AKS = same kubectl".]**

**(Voiceover):**
Recap: Azure ke core services, aur AKS par wahi Kubernetes. Ab Azure ka DevOps platform: Azure DevOps. Kahaani mein agla kadam: landlord ka ready-made head office.

---

# 📺 EPISODE 4: Azure DevOps

### [00:00 – 02:20] Scene 1: Ready-made Head Office (sirf kahaani)
**[VISUAL: The second landlord offers a ready-made head office with five rooms: a planning wall with cards, a vault, a conveyor, an inspection room, and a parts store. One card travels from the planning wall to a draft in the vault, to a review request, to the conveyor, to the parts store, to delivery in a hall; every step carries the card's number. The vault has the familiar lock on the master: a review, a linked card and a green conveyor light are required. The conveyor's sheet in the vault: when it wakes, which group of workbenches, its stations, the steps inside. To speak to the landlord, the conveyor carries a connection badge that is issued from a fresh signed note, with no long-lived key. The production door waits for a named "haan" and accepts only the master; the waiting holds no workbench. The key cabinet is linked to the landlord's safe, so no password is written on the sheet. A new head office gets no free workbench minutes at first, so you bring your own workbench from your laptop. Last, a comparison board: the landlord's head office, the vault with its built-in conveyor, the foreman's workshop; the same rooms and the same ideas, different signs.]**

**(Voiceover):**
Head office ke kamre hum pehle se jaante hain: vault, foreman ka workshop, aur vault ke andar ki conveyor. Doosra landlord ek poora ready-made head office deta hai, paanch kamron ke saath. Planning wall, jahan kaam ke cards lagte hain. Vault, jahan blueprints. Conveyor. Inspection ka kamra. Aur parts store, jahan taiyaar parts rakhe jaate hain. Ek card planning wall se chalta hai: vault mein draft, review request, conveyor, parts store, aur hall mein delivery, aur har kadam par card ka number saath. Vault par wahi master ka taala: review, ek juda hua card, aur conveyor ki hari batti zaroori. Conveyor ki sheet vault mein: kab jaage, kaun sa workbench group, stations, aur andar ke kadam. Landlord se baat karne ke liye conveyor ek connection badge le jaati hai, jo taazi signed chitthi se milta hai, koi lambi chaabi nahi. Production ka darwaza ek tay insaan ki "haan" ka intezaar karta hai aur sirf master ko andar aane deta hai, aur intezaar mein koi workbench nahi rukti. Key cabinet landlord ki tijori se juda hai, to sheet par koi password nahi. Naye head office ko shuru mein muft workbench minutes nahi milte, to aap apne laptop se apni workbench laate ho. Aur aakhir mein ek tulna ka board: landlord ka head office, vault ki apni conveyor, aur foreman ka workshop. Kamre aur vichar wahi, bas board alag. Ab asli naam.

### [02:20 – 02:55] Scene 2: Ab Asli Naam: Boards, Repos, Pipelines, Environments
**[VISUAL: A decoder card: the ready-made head office → Azure DevOps; planning wall → Boards (work items); vault → Repos; conveyor → Pipelines (`azure-pipelines.yml`); inspection room → Test Plans; parts store → Artifacts; the card's number in commits → `AB#123`; the lock on the master → branch policies; group of workbenches → an agent pool (`pool:`); stations and steps → `stages`, `jobs`, `steps`; the connection badge from a signed note → a service connection with workload identity federation; the production door → an environment with an approval check and a branch control; the key cabinet linked to the safe → a variable group linked to Key Vault; your own workbench → a self-hosted agent.]**

**(Voiceover):**
Ready-made head office hai Azure DevOps. Planning wall Boards, vault Repos, conveyor Pipelines, inspection Test Plans, aur parts store Artifacts. Master ka taala hai branch policy. Connection badge hai service connection, workload identity federation ke saath. Production ka darwaza hai environment par approval. Tijori se juda key cabinet hai Key Vault se juda variable group, aur apni workbench self-hosted agent.

### [02:55 – 03:30] Scene 3: Boards se Artifacts Tak
**[VISUAL: Five tiles: Boards, Repos, Pipelines, Test Plans, Artifacts. A work item card travels: Board card → branch → pull request → pipeline → artifact → deployment. Beside it, the tools from earlier sessions: GitHub, Jenkins, Actions.]**

**(Voiceover):**
Hum pehle se GitHub, Jenkins aur GitHub Actions dekh chuke hain. Azure DevOps ek hi jagah sab deta hai: Boards, jahan kaam track hota hai. Repos, jahan Git ka code rehta hai. Pipelines, yaani CI/CD. Test Plans, manual aur exploratory testing ke liye. Aur Artifacts, jahan packages rakhe jaate hain. Ek work item shuru se deploy tak traceable rehta hai.

### [03:30 – 04:30] Scene 4: Boards, Repos aur Branch Policies
**[VISUAL: A Kanban board with columns To Do, Doing, Done. A work item with an id. A repo with a branch policy on `main`: one reviewer, a linked work item, and a successful build required. A commit message "Fix room count. Fixes AB#123".]**

**(Voiceover):**
Boards mein epics, user stories aur tasks, Kanban ya Scrum ke saath. Repos mein Git, aur branch policies, jo wahi branch protection hai jo Session 16B mein GitHub par thi: `main` par seedha push band, pull request mein kam se kam ek review, aur build successful hona zaroori. Commit ya PR mein `AB#123` likho to wo work item se judta hai. Ye traceability audit mein kaam aati hai: kaun sa feature, kis code se, kis deploy se. Aur agar aapka code GitHub par hai, to Azure Pipelines GitHub ke repo ke saath bhi chalta hai. Code ka Azure Repos mein hona zaroori nahi.

### [04:30 – 05:30] Scene 5: YAML Pipeline: Stages, Jobs, Steps
**[VISUAL: An `azure-pipelines.yml` with `trigger`, `pool`, `stages`, `jobs`, `steps`. A mapping table to Jenkins and Actions: stage = stage, job = a block on one agent, step = `sh`, agent pool = agents, service connection = a credential.]**

**(Voiceover):**
Azure Pipelines mein pipeline YAML mein likhi jaati hai: `trigger` kab chalegi, `pool` kaun se agents, `stages`, har stage ke andar `jobs`, aur jobs ke andar `steps`. Jenkins se mila lo to: stage wahi, job ek agent par chalne wala block, step wahi `sh`. Azure se baat karne ke liye service connection, jo ek stored credential hai. Behtar hai ki wo workload identity federation se bane, yaani koi lambi umar wala secret nahi. Concept bilkul wahi jo Jenkins aur GitHub Actions mein tha. Sirf syntax alag hai, aur isliye ek baar seekha to teeno aate hain.

### [05:30 – 06:35] Scene 6: Environments, Approvals aur Secrets
**[VISUAL: A deployment job targeting an environment `prod`. The environment has an approval check from the on-call lead and a branch control. A variable group linked to Key Vault. A flow: Build stage → Deploy dev → approval → Deploy prod.]**

**(Voiceover):**
Deploy ke liye environments. Environment par approvals aur checks lagte hain: `prod` ke liye ek lead ki manzoori, ya sirf `main` branch se deploy. Ye wahi `input` step hai jo Jenkins mein tha, par yahan ye platform ka hissa hai aur kisi agent ko nahi rokta. Secrets ke liye variable groups, jo Key Vault se jode ja sakte hain, to password pipeline ke YAML ya Git mein nahi aata. Pipeline logs mein secrets mask hote hain, par masking ek parda hai, isliye unhe print mat karo. Artifacts mein build ka output ya package rakho, jise baad ke stages utha sakte hain, jaise Session 17 mein archive kiya tha.

### [06:35 – 10:50] Scene 7: Lab: Do Stage ki Pipeline
**[VISUAL: A free Azure DevOps organization with a project. A Python repo imported. `azure-pipelines.yml` with a Build stage (install, test, publish artifact) and a Deploy stage with `environment: dev`. The run shows two green stages. An approval check on `prod` makes the next stage wait.]**

**(Voiceover):**
Lab: free Azure DevOps organization aur ek project banao. Apna Python repo import karo, ya Atithi ka `rooms-service`. Phir `azure-pipelines.yml`:
```yaml
trigger: [ main ]
pool: { vmImage: ubuntu-latest }
stages:
  - stage: Build
    jobs:
      - job: build
        steps:
          - script: |
              pip install -r requirements.txt
              pytest -q
            displayName: Test
          - publish: $(System.DefaultWorkingDirectory)
            artifact: app
  - stage: DeployDev
    dependsOn: Build
    jobs:
      - deployment: dev
        environment: dev
        strategy:
          runOnce:
            deploy:
              steps:
                - script: echo "Deploying to dev"
```
Pipeline banao aur chalao. Phir ek `prod` environment banao, us par approval check lagao, aur ek teesra stage jodo. Dekho ki wo manzoori ka intezaar karta hai. Nayi organization ko shuru mein free hosted minutes nahi milte; pipeline `No hosted parallelism has been purchased or granted` se fail hoti hai, aur request ka purana form band ho chuka hai. Tab ek self-hosted agent apne laptop par chalao, jo free aur unlimited minutes deta hai, aur YAML mein `pool: name: Default` likho. Pehli run par pipeline ko pool aur environment ki permission dene wala Permit button dabana padta hai. `prod` par approval check lagao, aur akele learner ko apna hi approval dene ke liye branch policy mein creator ka vote count hone do. Aakhir mein pipeline ko ACR par image push karne wale step se jodne ki koshish karo, jo isi session ke Episode 3 se mil jaata hai.

### [10:50 – 11:35] Scene 8: Kab Azure DevOps, Kab Baaki
**[VISUAL: A decision table. Choose Azure DevOps: the company is on Microsoft tools, wants planning plus code plus pipelines in one place, or needs approvals and audit. Choose GitHub + Actions: open source, community, code already there. Choose Jenkins: special plugins, on-premise. A line: "same concepts".]**

**(Voiceover):**
Kab kaun sa platform? Agar company Microsoft ke tools par hai, aur planning, code aur pipeline ek hi jagah chahiye, to Azure DevOps theek hai. Agar code GitHub par hai aur community badi hai, to GitHub aur Actions. Agar bahut khaas plugins ya on-premise chahiye, to Jenkins. Teeno mein wahi concepts hain: repo, trigger, pipeline, stage, approval, credentials. Isliye naya tool aane par ghabrao mat. Ye table interview ke liye bhi kaam aati hai.

### [11:35 – 12:15] Scene 9: Recap aur Bridge
**[VISUAL: A card: "Boards · Repos + branch policy · Pipelines YAML · environments + approvals · variable group + Key Vault · Artifacts · same concepts as Jenkins and Actions".]**

**(Voiceover):**
Recap: Azure ki translation, uska dhancha, AKS, aur Azure DevOps. Atithi ke paas ab teen clouds ka gyaan hai, aur har tool ka ek ghar. Ab sab kuch ek saath jodte hain: capstone. Ek commit GitHub par jaata hai, webhook bajta hai, Jenkins build karta hai, ek image banti hai, aur ek guest ko serve karti hai. Agla session. Kahaani mein agla kadam: pehli grand opening.

---

# 📎 Student handout: Session 30 cheat sheet
*Not spoken. Shown on screen at the end, or given as a download.*

| Cheez | Yaad rakho |
|---|---|
| Translation | EC2 = VM; S3 = Blob; VPC = VNet; SG = NSG; EKS = AKS; ECR = ACR; Secrets Manager = Key Vault; CloudWatch = Azure Monitor |
| Farq column | Mapping lagbhag hai: limits, pricing, defaults check karo |
| Hierarchy | Tenant → management group → subscription → resource group → resource |
| Resource group | Ek project ka container; delete karo to sab delete |
| Naam aur tags | `rg-atithi-dev-cin`; `env`, `owner`, `cost-centre`; storage account ka naam unique, chhote akshar |
| Budget | Lab se pehle alert lagao |
| Entra ID | Users aur applications ki directory |
| RBAC | Role + scope + principal; scope chhota, role kam |
| Managed identity | Bina secret ki identity; service principal secret se bacho |
| Terraform | `azurerm` provider, `features {}`, state Blob mein |
| Compute | VM, Scale Sets, App Service, Container Apps, AKS, Functions |
| Network | VNet, NSG, Load Balancer (L4), Application Gateway (L7), private endpoint |
| Data | Blob, Files, Managed Disks; Azure SQL, PostgreSQL, Cosmos DB |
| Key Vault, Monitor | Secrets aur certificates; metrics, logs, alerts, action group |
| AKS | Control plane Azure ka; `az aks get-credentials`; `--attach-acr` |
| Azure DevOps | Boards, Repos, Pipelines, Test Plans, Artifacts |
| Branch policy | `main` par seedha push band; review aur build zaroori; `AB#123` |
| YAML pipeline | `trigger`, `pool`, `stages`, `jobs`, `steps`; environments par approval |
| Service connection | Workload identity federation; secret kam |
| Safai | `az group delete --yes --no-wait`; portal mein check |

**Kahaani se asli naam (notebook ke liye):**

| Kahaani | Asli naam |
|---|---|
| Doosra landlord | Microsoft Azure |
| Translation table ka "farq" column | Service differences (limits, pricing, defaults) |
| Company ki staff directory, accounts ke group | Tenant (Entra ID), management groups |
| Landlord ke saath account, project ka dabba | Subscription, resource group |
| Hall ke alag hisse | NIC, managed disk, public IP, NSG |
| Permission card: kya, kahan, kaun | RBAC role assignment: role, scope, principal |
| Bina chaabi ka hall badge, password wala staff ID | Managed identity, service principal |
| Landlord ke niyam, "mat lautao" taala | Azure Policy, resource lock |
| Serviced hall, festival season halls | App Service, VM Scale Sets |
| Ginne wala marshal, raasta padhne wala marshal | Load Balancer (L4), Application Gateway (L7) |
| Private darwaza | Private endpoint |
| Landlord ki tijori, meters aur CCTV | Key Vault, Azure Monitor |
| Landlord ka chalaya coordinator, uska catalogue | AKS, ACR |
| Ready-made head office | Azure DevOps |
| Planning wall, vault, conveyor, inspection, parts store | Boards, Repos, Pipelines, Test Plans, Artifacts |
| Master ka taala | Branch policy |
| Connection badge | Service connection (workload identity federation) |
| "Haan" wala production darwaza | Environment approval check |
| Tijori se juda key cabinet, apni workbench | Variable group linked to Key Vault, self-hosted agent |
