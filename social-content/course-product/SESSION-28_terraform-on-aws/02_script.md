# ✍️ 02: SCRIPT — SESSION-28: Terraform on AWS
### *DevOps with AI: Build, Ship, Fix — Original Hinglish Script (Faceless Production Edition)*
*Rules: 3s visual hook + promise + course story (Atithi Hotels) + hands-on lab in every episode + binge bridge. Topic map: `SYLLABUS_BLUEPRINT.md` (original wording). Story words: `ANALOGY_STORY.md` (version 2). Story scenes use story words only; real names come in a separate "Ab asli naam" scene; teaching and lab scenes use real names only.*

## 🎯 Production Metadata
- **Script ID:** `DEVOPS-S28`
- **Story version:** v2 (2026-12-03). Terraform and Ansible module roll-out.
- **Focus:** Remote state on S3 (versioning, encryption, public access block, native locking or DynamoDB, bootstrap, `-backend-config`, protecting the state bucket), splitting state by layer, modules (structure, inputs, outputs, validation, versioned sources), environments (separate folders and state, tfvars, accounts, `default_tags`), the 3-tier architecture (ALB, Auto Scaling, RDS with managed password), cost and blast radius, a Terraform pipeline (fmt, validate, scan, cost, plan on pull request, saved plan, approval, OIDC, separate plan and apply roles), drift detection, policy as code
- **Builds on:** Session 09 (roles, least privilege), Session 10 (launch template, Auto Scaling), Session 11 (ALB, security group chain), Session 12 (S3 versioning, public access block, lifecycle), Session 13 (RDS, managed password), Session 14 (VPC, subnets, NAT), Session 15 (budget alerts), Session 20 (OIDC, Trivy, required checks), Session 27 (the Terraform workflow, state, drift, lifecycle)
- **Story position:** Zoom level 2, the landlord's campus, run as a company. Atithi ke saare halls aur passages ek hi master plan se bante hain, plan ke standard chapters ke saath, aur ek saanjhe as-built map par taala lagta hai, taaki do log ek saath kabhi na banwayein.
- **Story words introduced:** warehouse mein rakha as-built map aur uska taala (remote state, state locking), map ke liye pehle warehouse (bootstrap), har parat ka alag map (state per layer), purani copy se map wapas (state version restore), plan ka standard chapter aur uske edition (module, version tag), har environment ka apna map, apne khaane, apna landlord account (environments, tfvars, accounts), sab par apne aap lagne wale label (`default_tags`), plan ki conveyor (Terraform pipeline), plan ki X-ray aur kharche ka andaaza (IaC scan, cost estimate), padhne wala badge aur banwane wala badge (plan role, apply role), raat ka haath-badlaav check (drift detection), plan ke niyam (policy as code). Master plan, authorised builder, as-built map, "pehle dikhao", "naam badla" note Session 27 se; passages, sets of passages, campus, marshal, dispatch desk, door guard, records office, landlord ki tijori, festival season halls, warehouse, taazi signed chitthi, badge desk, public-address board pichhle sessions se.
- **Lab project:** Atithi's Terraform state moved to S3 with a lock; the Session 27 network turned into a module called twice for dev and staging; the dev environment planned as ALB, Auto Scaling and RDS; and the CI pipeline for the Terraform code.
- **Cost rule (AWS):** NAT gateways, load balancers and RDS instances are billed by the hour. Plan first, apply only a small copy, and `terraform destroy` the same day. Set a budget alert before the lab (Session 15). Check the console after destroy for leftovers.
- **Episodes:**
  - Episode 1: Remote State aur Locking
  - Episode 2: Modules
  - Episode 3: Environments aur 3-Tier Architecture
  - Episode 4: Terraform Pipeline, Drift aur Guardrails

---

# 📺 EPISODE 1: Remote State aur Locking

### [00:00 – 02:15] Scene 1: Do Log, Ek Hi Waqt (sirf kahaani)
**[VISUAL: Two people at head office say "banao" at the same moment, each with an as-built map on their own laptop. Two copies of the same hall appear; one map overwrites the other. Then the map moves to the warehouse, in a box that keeps every older copy, is locked from the public, and is sealed. A lock on the map: while one person builds, the second is told "map par taala hai". The warehouse for the map is set up once by hand, because the plan cannot record the place where its own map lives. Then one giant map for everything is cut into three: passages, records, and the daily app halls; the app map only reads the answers of the passages map. A torn map: an older copy is taken out of the warehouse, and a fresh preview checks it; a preview that suddenly wants to "book everything" means stop. A key that breaks a stuck lock, used only when nobody is building.]**

**(Voiceover):**
Ab head office mein do log master plan sambhalte hain. Dono ne ek hi pal mein "banao" kaha, apne apne laptop ke as-built map ke saath. Ek hi hall ki do bookings ho gayi, ya ek map ne doosre ko mita diya. Laptop ka map akele kaam ke liye theek hai, team ke liye nahi. Isliye map warehouse mein jaata hai: ek aise box mein jo har purani copy sambhal kar rakhe, bahar walon ke liye band ho, aur sealed ho. Aur map par ek taala: jab ek insaan banwa raha hai, doosre ko jawab milta hai "map par taala hai". Ek sawaal: map ke liye warehouse bhi plan se bane, to us warehouse ka map kahan? Isliye ye warehouse ek baar haath se banta hai. Phir ek aur sabak: ek hi bada map, jisme sab kuch ho, har preview mein sab dikhata hai, aur ek galti sab ko chhoo sakti hai. Isliye teen map: passages, records, aur roz badalne wale app halls. App wala map sirf passages ke map ke jawab padhta hai. Aur agar kabhi map phat jaaye, to warehouse se pichhli copy nikalo, aur turant ek preview: agar preview achanak "sab kuch book karna hai" kahe, to ruk jao. Atka hua taala todne ki chaabi bhi hai, par sirf tab jab pakka ho ki koi banwa nahi raha. Ab asli naam.

### [02:15 – 02:40] Scene 2: Ab Asli Naam: Remote State, Lock, Bootstrap, Layers
**[VISUAL: A decoder card: the map in the warehouse → remote state in an S3 bucket (versioning, Block Public Access, encryption); the lock → state locking (`use_lockfile = true`, or the older DynamoDB table); the warehouse set up by hand → bootstrapping the state bucket; moving the laptop map → `terraform init -migrate-state`; three maps → state split by layer (`network`, `data`, `app`); reading another map's answers → `terraform_remote_state` or a parameter store; an older copy → an S3 object version; breaking a stuck lock → `terraform force-unlock`.]**

**(Voiceover):**
Warehouse wala map hai S3 mein remote state, aur taala hai state locking. Haath se bana warehouse hai bootstrap, aur map le jaana `init -migrate-state`. Teen map hain layers ke hisaab se alag state. Purani copy hai S3 ka object version, aur taala todna `force-unlock`.

### [02:40 – 03:30] Scene 3: Local State Team ke Liye Nahi
**[VISUAL: Two engineers run `terraform apply` from their laptops at the same time, each with its own local state. Duplicate resources appear, and one overwrites the other's state. A red collision.]**

**(Voiceover):**
Do engineers ne ek hi samay `terraform apply` chalaya, apne apne laptop ki state ke saath. Dono ne alag cheezein banayi, ya ek ne doosre ki state overwrite kar di. Ab asli duniya aur kisi ki state mein mel nahi. Local state ek akele project ke liye theek hai, team ke liye nahi. Iska hal: state ko ek shared jagah rakho, jise sab padhein, aur jis par ek hi samay mein ek hi apply chale. Isko remote state aur locking kehte hain.

### [03:30 – 04:45] Scene 4: S3 Backend aur Lock
**[VISUAL: A backend block: `backend "s3" { bucket = "atithi-tfstate", key = "network/terraform.tfstate", region = "ap-south-1", encrypt = true, use_lockfile = true }`. A bucket labelled versioning, encryption, public access block. Beside it, an older setup with a DynamoDB table for the lock, marked legacy.]**

**(Voiceover):**
AWS par aam tareeka S3 bucket hai. Backend block mein `bucket`, `key`, `region` aur `encrypt = true`. Bucket par versioning on, taaki state ki purani copy mil sake, Block Public Access on, aur default encryption, jo Session 12 ke saare niyam hain. Lock ka matlab hai ki ek hi samay ek apply chalega. Purane setups mein iske liye DynamoDB table lagti thi. Terraform 1.10 aur uske baad ke versions S3 ka apna lock file option, `use_lockfile = true`, dete hain, aur DynamoDB wala tareeka ab purana, yaani deprecated, maana jaata hai, jo abhi chalta hai par chetavani deta hai. Apne version ke docs dekh kar sahi option chuno. Ek chhota jaal: backend block mein variables nahi chalte, isliye alag alag environments ke liye `-backend-config` file se values do.

### [04:45 – 05:50] Scene 5: Pehle Bucket, Phir Terraform
**[VISUAL: A chicken-and-egg diagram: "the state bucket must exist before Terraform can use it". A small bootstrap step creates the bucket once; the main project then runs `terraform init -migrate-state`.]**

**(Voiceover):**
Ek sawaal: state ke liye bucket Terraform se banaye, to us bucket ki state kahan? Ye chicken-and-egg hai. Aam hal: bucket ko ek baar, ek chhote bootstrap project se, ya AWS CLI se banao, aur uski apni chhoti state ek surakshit jagah rakho. Phir asli project mein backend block likho aur `terraform init -migrate-state` chalao, jo local state ko bucket mein le jaata hai. Bucket ko sambhal kar rakho: usme sirf wahi role likh sake jo Terraform chalata hai, `aws:SecureTransport` ka Deny rule lagao, purane versions ka lifecycle rule rakho, aur access logs on. State hi sabse keemti file hai, kyunki usme maujooda infrastructure ki poori kahani hai.

### [05:50 – 06:50] Scene 6: Ek Badi State Nahi: Layers mein Todo
**[VISUAL: One huge state for everything, a typo in the web code putting the database at risk. Next: three states: `network`, `data`, `app`. Arrows show `app` reading outputs from `network` and `data`.]**

**(Voiceover):**
Ek hi state mein poora infrastructure rakhoge, to har plan sab kuch dekhega, aur ek galat badlaav sab ko chhoo sakta hai. Isliye layers: network, data aur app ki alag state. Network kam badalta hai, data aur bhi kam, app roz. App wali layer network ke outputs padh sakti hai, jaise `terraform_remote_state` data source se, ya ek shared parameter store se. Isse ek galti ka daayra, yaani blast radius, chhota rehta hai. App ka apply database ko chhue hi nahi. Aur plan chhote aur tez rehte hain. Seedha rule: jo cheezein alag raftaar se badalti hain, unki state alag.

### [06:50 – 08:10] Scene 7: State Bigad Gayi to
**[VISUAL: A bad apply corrupts the state. The bucket's version history lists earlier copies. A command `terraform state pull > backup.json` taken before risky work. A restore by copying an earlier version back, then `terraform plan` to verify.]**

**(Voiceover):**
Kabhi state hi bigad jaati hai: koi apply beech mein toot gaya, ya kisi ne `state rm` galat chala diya. Bucket mein versioning isi din ke liye hai. Pehle dekho ki bucket ki purani versions kaun si hain. Kisi bhi bade kaam, jaise `state mv` ya import, se pehle `terraform state pull > backup.json` se ek copy le lo. Bigad jaaye to pichhla theek version wapas rakho, aur turant `terraform plan` chalao: agar plan saaf aaye, ya sirf wahi badlaav dikhe jo aap jaante ho, to state theek hai. Agar plan mein achanak "sab kuch banana hai" dikhe, to ruko, kyunki Terraform apne resources bhool gaya hai, aur apply karna sab kuch doguna bana dega. Lock atke to `force-unlock`, sirf tab jab pakka ho ki koi apply nahi chal raha.

### [08:10 – 12:00] Scene 8: Lab: State ko S3 mein Bhejo
**[VISUAL: AWS CLI creating the bucket, enabling versioning, public access block, default encryption. A backend block added. `terraform init -migrate-state`. `aws s3 ls s3://BUCKET/network/`. Two terminals run `terraform apply` at once and the second is told the state is locked.]**

**(Voiceover):**
Is session ka ticket, ATITHI-028. Mrs. Mehta kehti hain: "Dev aur staging ek jaise hone chahiye, aur koi ek galti se poora setup na bigaad de." Done when: state S3 mein ho aur do apply ek saath chalne par doosra lock ki wajah se ruke, ek module do environments banaye, galat input pehle hi pakda jaaye, aur pull request mein khula SSH rok diya jaaye. Ant mein handover note likhna: kya hourly paisa leta hai aur kya jaanch abhi nahi hui.

Lab:
```bash
aws s3api create-bucket --bucket YOUR-STATE-BUCKET --region YOUR_REGION \
  --create-bucket-configuration LocationConstraint=YOUR_REGION
aws s3api put-bucket-versioning --bucket YOUR-STATE-BUCKET --versioning-configuration Status=Enabled
aws s3api put-public-access-block --bucket YOUR-STATE-BUCKET \
  --public-access-block-configuration BlockPublicAcls=true,IgnorePublicAcls=true,BlockPublicPolicy=true,RestrictPublicBuckets=true
```
Dhyaan: us-east-1 mein `LocationConstraint` nahi dete. Phir backend block jodo aur `terraform init -migrate-state`. `aws s3 ls s3://YOUR-STATE-BUCKET/` se state dekho. Do terminals mein ek saath `terraform apply` try karo, aur dekho ki doosre ko "state locked" ka error milta hai. Lock atak jaaye to `terraform force-unlock` sirf tab, jab pakka ho ki koi apply chal nahi raha. Aakhir mein bucket ka version history kholkar dekho ki state ki purani copy kaise wapas milti hai.

### [12:00 – 12:20] Scene 9: Recap aur Bridge
**[VISUAL: A card: "remote state in S3 · versioned, encrypted, private · lock (native or DynamoDB) · bootstrap once · -backend-config · split state by layer · protect the state bucket".]**

**(Voiceover):**
Recap: remote state, lock, aur layers. Ab code ko dohrane se bachate hain: modules. Kahaani mein agla kadam: plan ke standard chapters aur unke editions.

---

# 📺 EPISODE 2: Modules

### [00:00 – 01:50] Scene 1: Teen Folder, Ek Hi Panna (sirf kahaani)
**[VISUAL: Three folders (dev, staging, production), each holding the same two hundred lines of the passages plan with tiny differences. A change needs three edits, and one is missed; that folder later becomes "staging production jaisa kyun nahi". Then a standard chapter of the plan: its blanks to fill, its pages, its answers, and a short note on how to use it. Each folder now calls the chapter with its own blanks filled. Chapters come from three places: a folder next door, a vault shelf with an edition stamp, or a public catalogue of chapters. Rules on the chapter's cover: few blanks, each with a type and a check (a check refuses a badly written address range), no builder named inside, labels passed in, one job per chapter, edition stamps. An upgrade goes dev first, then staging, then production. A renamed page inside the chapter needs its own "naam badla" note, or every environment's preview shows release-and-rebook.]**

**(Voiceover):**
Dev, staging aur production, teen folder, aur teeno mein wahi do sau line ka passages wala plan, thode se farq ke saath. Ek niyam badalna ho to teen jagah badlaav, aur ek jagah chhoot jaata hai, aur wahi aage chal kar "staging production jaisa kyun nahi" ban jaata hai. Isliye plan ka ek standard chapter. Usme khaali khaane, panne, jawab, aur ek chhota note ki kaise use karna hai. Har folder ab us chapter ko bulata hai, apne khaane bhar ke. Chapter teen jagah se aa sakta hai: bagal ka folder, vault ki ek shelf edition ki mohar ke saath, ya chapters ka ek public catalogue. Chapter ke cover par niyam: khaane kam, har khaane ki kism aur jaanch, jaise galat likha address range wahin mana. Chapter ke andar builder ka naam nahi, labels bahar se, ek chapter ek kaam, aur edition ki mohar. Naya edition pehle dev par, phir staging, phir production. Aur chapter ke andar kisi panne ka naam badla, to uska apna "naam badla" note chahiye, warna har environment ka preview lauta kar dobara book karna dikhata hai. Ab asli naam.

### [01:50 – 02:20] Scene 2: Ab Asli Naam: Module, Inputs, Outputs, Source, Version
**[VISUAL: A decoder card: the standard chapter → a module (a folder of `.tf` files); its blanks → input variables; its answers → outputs; calling it → a `module` block with `source`; folder next door / vault shelf with an edition / public catalogue → a local path / a Git source with `?ref=v1.2.0` / the Terraform Registry with `version`; the check on the address range → a `validation` block; no builder inside → no provider configuration in the module; edition stamp → a Git tag; dev → staging → production → staged module upgrades; the "naam badla" note inside → a `moved` block inside the module.]**

**(Voiceover):**
Standard chapter hai module, uske khaane input variables, aur jawab outputs. Bulana hai `module` block aur `source`. Teen jagah hain local path, Git source `?ref=` ke saath, aur Terraform Registry. Edition ki mohar hai Git tag, aur andar ka "naam badla" note module ke andar `moved` block.

### [02:20 – 02:50] Scene 3: Copy-Paste ka Jungle
**[VISUAL: Three folders (dev, staging, prod) each holding the same two hundred lines of network code with tiny differences. A change request needs three edits and one is missed.]**

**(Voiceover):**
Dev, staging aur production, teen environments, aur teen jagah wahi 200 line ka network code, thode se farq ke saath. Ek rule badalna ho to teen jagah edit, aur ek jagah chhoot jaata hai. Module Terraform ka function hai: ek baar likho, aur alag alag inputs ke saath baar baar bulao.

### [02:50 – 03:50] Scene 4: Module ka Dhancha
**[VISUAL: A folder `modules/network/` with `main.tf`, `variables.tf`, `outputs.tf`, `README.md`. A caller: `module "network" { source = "../../modules/network"  name = "dev"  cidr = "10.10.0.0/16" }` and `module.network.public_subnet_ids` used elsewhere.]**

**(Voiceover):**
Module ek folder hai jisme `.tf` files hoti hain: `variables.tf` mein inputs, `main.tf` mein resources, `outputs.tf` mein jo bahar dena hai, aur ek README. Caller use aise bulata hai: `module "network" { source = "../../modules/network"  name = "dev"  cidr = "10.10.0.0/16" }`. Module ke outputs ko `module.network.public_subnet_ids` se padhte hain. Source teen jagah se aa sakta hai: local folder, Git repo `git::https://...?ref=v1.2.0`, ya Terraform Registry, jahan `version` likhte hain. Bane banaye registry modules kaam ke hote hain, par unhe use karne se pehle padh lo, aur version pin karo, kyunki ek hi `main` branch par bharosa Session 20 ke action pin wala khatra hai.

### [03:50 – 05:05] Scene 5: Achhe Module ke Niyam
**[VISUAL: A checklist: few inputs, types and descriptions, `validation` blocks, outputs for what callers need, no provider configuration inside, tags passed in, version tags in Git, a README with an example. A warning: "only make a module after the pattern repeats twice".]**

**(Voiceover):**
Module ke niyam. Inputs kam rakho, aur sirf wahi expose karo jo caller ko badalna hai. Har variable ka type aur description. `validation` block se galat input pakdo, jaise CIDR ka format, `can(cidrhost(var.cidr, 0))`. Module ke andar provider configure mat karo, caller karta hai. Tags bahar se pass karo. Module ko Git tag se version do, jaise `v1.2.0`, aur pull request ke saath badlo, taaki ek badlaav teen environments ko ek saath na tode. Ek module ek kaam kare: network, ya alb, ya database, sab ek mein nahi. Aur over-engineering se bacho: jo pattern do baar dohraya gaya wahi module banane layak hai. Pehle se banaye gaye bade, sab kuch karne wale module aksar utne hi ulajhe hote hain jitne unhe hatana mushkil.

### [05:05 – 06:15] Scene 6: Module ko Badalna, Safely
**[VISUAL: A module upgraded from `v1.2.0` to `v1.3.0` in dev first, plan reviewed, then staging, then prod. A plan showing `-/+` caused by a renamed resource inside the module, fixed by a `moved` block inside the module.]**

**(Voiceover):**
Module badalte waqt do khatre. Ek: module ke andar ka koi resource rename kar do, to har environment ka plan "hatao aur banao" dikhata hai. Iska hal wahi `moved` block jo Session 27 mein dekha, bas ab module ke andar. Do: ek naya version ek saath teen environments par gira, aur teeno toot gaye. Isliye upgrade ka kram: pehle dev, plan padho, apply karo, dekho. Phir staging. Phir prod. Har environment apna version pin karta hai, aur module ka naya version ek pull request ke saath aata hai jisme do line ka changelog ho: kya badla, aur kya `moved` ho sakta hai. Isse module ek aisi cheez ban jaati hai jis par sab bharosa karte hain.

### [06:15 – 09:20] Scene 7: Lab: Network Module
**[VISUAL: The previous session's network code moved into `modules/network`. A root `main.tf` calls it twice: `dev` with `10.10.0.0/16` and `staging` with `10.20.0.0/16`. `terraform init` loads modules; `plan` shows two sets of resources; outputs show subnet IDs.]**

**(Voiceover):**
Lab. Session 27 ke public subnet ka code `modules/network` mein le jao. Inputs: `name`, `cidr`, `public_subnet_count`, aur outputs: `vpc_id`, `public_subnet_ids`. Subnet ke CIDR `cidrsubnet` se nikalo. Ek `validation` lagao jo galat CIDR par rok de. Root mein module ko do baar bulao: ek `dev` aur ek `staging`, alag CIDR ke saath, jo overlap nahi karte, Session 14 ka niyam. `terraform init` modules ko load karta hai, phir `plan`. Dekho ki ek hi code se do alag VPCs ban rahe hain. Phir `cidr` mein galat value do aur dekho ki validation rok deta hai. NAT gateway abhi mat jodo, kyunki wo hourly paisa leta hai. Aakhir mein `destroy`.

### [09:20 – 09:40] Scene 8: Recap aur Bridge
**[VISUAL: A card: "module = folder with inputs and outputs · small, one job · validate inputs · version with Git tags · upgrade dev → staging → prod · moved blocks inside modules".]**

**(Voiceover):**
Recap: modules. Ab ek bada sawaal: dev ki galti prod par kaise na pade, aur poora 3-tier architecture ek code se. Kahaani mein agla kadam: har environment ka apna map, aur teen parton wala setup.

---

# 📺 EPISODE 3: Environments aur 3-Tier

### [00:00 – 02:10] Scene 1: Dev ka Dhakka Production Par (sirf kahaani)
**[VISUAL: Someone says "sab lautao" believing it is the dev halls; the builder is reading the production map. Safeguards: each environment has its own map, its own filled blanks, often its own account with the landlord; a label on the desk shows which environment is in use; every item gets owner and environment labels automatically. Then the three-part setup from every earlier session: guests reach the marshal at the main gate of the passages, the marshal stands across road-facing sets of passages in two campuses; behind it, festival-season halls in back passages, sending couriers out through the dispatch desk; behind them, the records office in its own back passages. A chain of door guards: road to marshal, marshal to halls, halls to records office, nothing else. The records office's key lives in the landlord's safe, never in the as-built map; two locks stop it being released by mistake. A cost board: dev has one dispatch desk and a single records office; production has one dispatch desk per campus and a standby records office. Finally the expo coordinator itself written in the plan, and the same plan language used with other landlords, where only the names of the items change.]**

**(Voiceover):**
Kisi ne socha ye dev ke halls hain, aur kaha "sab lautao". Builder production ka map padh raha tha. Aise haadse tab hote hain jab environments alag nahi hote. Isliye har environment ka apna map, apne bhare khaane, aur aksar landlord ke saath apna alag account. Desk par label jo batata hai ki abhi kaun sa environment hai, aur har item par maalik aur environment ka label apne aap. Ab pichhle saare sessions ek jagah: teen parton wala setup. Guest passages ke main gate par marshal tak aata hai, aur marshal do campus ke road-facing sets of passages mein khada hai. Peeche, back passages mein festival season wale halls, jo dispatch desk se courier bahar bhejte hain. Aur unke peeche, apne back passages mein, records office. Door guards ki zanjeer: sadak se marshal, marshal se halls, halls se records office, aur kuch nahi. Records office ki chaabi landlord ki tijori mein, kabhi as-built map mein nahi, aur do taale taaki galti se lautaya na jaaye. Kharche ka board: dev mein ek dispatch desk aur akela records office; production mein har campus mein dispatch desk aur ek standby records office. Aur plan sirf halls ka nahi: expo coordinator bhi plan mein likha ja sakta hai. Doosre landlord par plan ki bhasha wahi, bas items ke naam badalte hain. Ab asli naam.

### [02:10 – 02:40] Scene 2: Ab Asli Naam: Environments, 3-Tier, Managed Password
**[VISUAL: A decoder card: each environment's own map, blanks and account → separate state, `terraform.tfvars` and AWS accounts (`assume_role`); the label on the desk → a prompt that shows the environment; automatic labels → `default_tags`; marshal across road-facing sets of passages in two campuses → an ALB in public subnets in two AZs; festival-season halls in back passages → an Auto Scaling Group in private subnets; the dispatch desk → a NAT gateway; the records office → RDS in database subnets; the door guard chain → security groups referencing security groups; the key in the landlord's safe → `manage_master_user_password` (Secrets Manager); two locks → `deletion_protection` and `prevent_destroy`; a standby records office → `multi_az`; the coordinator in the plan → an EKS, GKE or AKS module; other landlords → other providers.]**

**(Voiceover):**
Har environment ka apna map, khaane aur account hain alag state, tfvars aur AWS accounts. Apne aap lagne wale label hain `default_tags`. Teen parton ka setup hai ALB, Auto Scaling Group aur RDS, public aur private subnets mein. Tijori wali chaabi hai `manage_master_user_password`, aur do taale `deletion_protection` aur `prevent_destroy`.

### [02:40 – 03:20] Scene 3: Dev ka Destroy, Production Par
**[VISUAL: An engineer runs `terraform destroy` believing they are in dev, but the working folder or the credentials point at prod. A cascade of deletions. Safeguards appear: separate state, separate account, a prompt that shows the environment.]**

**(Voiceover):**
Ek engineer ne socha wo dev mein hai, `terraform destroy` chalaya, aur wo production tha. Aise haadse isliye hote hain ki environments ek doosre se alag nahi hote. Achhi setup mein har environment ki apni state, apne variables, aur aksar apna alag AWS account hota hai. Aur terminal ka prompt environment ka naam dikhaye, jaise Session 23 mein kubectl ke context ke saath tay hua tha.

### [03:20 – 04:25] Scene 4: Environments ke Tareeke
**[VISUAL: Three options. 1: separate folders per environment (`envs/dev`, `envs/prod`) each with its own backend key and `terraform.tfvars`. 2: workspaces, one code and many states. 3: separate AWS accounts, each with its own role. A badge on option 1 as a good start and option 3 as the safest.]**

**(Voiceover):**
Teen tareeke. Ek: alag folders, `envs/dev` aur `envs/prod`, har ek ka apna backend key aur `terraform.tfvars`, aur sab wahi modules bulate hain. Do: workspaces, ek hi code se kai states, par galat workspace mein kaam karna bahut aasaan hai, isliye bade setup ke liye mat chuno. Teen: alag AWS accounts, jahan har account ka apna role hota hai, aur provider `assume_role` se uske andar jaata hai. Account sabse surakshit hai, kyunki ek ki galti doosre ko chhoo nahi sakti, aur bill bhi alag. Shuruaat ke liye alag folders aur tfvars saaf raasta hai. Aur provider mein `default_tags` laga do, taaki har resource par Env aur Owner apne aap aaye.

### [04:25 – 05:25] Scene 5: 3-Tier Architecture
**[VISUAL: Guests → ALB in public subnets across two AZs → Auto Scaling Group of app instances in private subnets → RDS in database subnets. NAT gateway for outbound. The security group chain: internet to ALB, ALB to app, app to database. Four modules labelled `network`, `alb`, `compute`, `database`.]**

**(Voiceover):**
Ab AWS ke saare sessions ek jagah. 3-tier architecture. Web tier: ALB, public subnets mein, do Availability Zones mein. App tier: Auto Scaling Group private subnets mein, Session 10 ke launch template ke saath, aur bahar jaane ke liye NAT gateway. Database tier: RDS, Session 13 ka, private database subnets mein. Security groups ki zanjeer, Session 11 ki tarah: internet se ALB, ALB se app, app se database, aur kisi par seedha nahi. Chaar modules: `network`, `alb`, `compute`, `database`. Is design mein ek AZ gira to doosra sambhal leta hai, aur database kabhi seedha internet se nahi dikhta.

### [05:25 – 06:35] Scene 6: Database ka Password aur Kharcha
**[VISUAL: An `aws_db_instance` with `manage_master_user_password = true`, `multi_az = var.multi_az`, `deletion_protection = true`, `lifecycle { prevent_destroy = true }`. A cost bar: dev single-AZ and small, prod multi-AZ and larger. A NAT gateway per AZ shown as a cost line.]**

**(Voiceover):**
Database module mein do cheezein dhyaan se. Password: `manage_master_user_password = true`, taaki password Secrets Manager mein ban jaaye aur Terraform ki state mein na aaye, jaise Session 13 aur Session 27 mein tay hua. Aur suraksha: `deletion_protection = true` aur `lifecycle { prevent_destroy = true }`, taaki ek galat plan database ko na hata de. Kharcha: dev mein single-AZ aur chhota instance, production mein `multi_az = true` aur bada, aur ye farq ek variable se tay ho. NAT gateway ghante ka kharcha hai, aur har AZ mein ek lagane se high availability milti hai par bill bhi doguna. Dev mein ek, production mein har AZ mein ek. Ye faisle tfvars mein dikhne chahiye, taaki review mein sab dekh sakein.

### [06:35 – 07:45] Scene 7: Cluster bhi Code, aur Doosre Clouds bhi
**[VISUAL: The same HCL with different providers. A block `provider "aws"` building an EKS cluster module, a `provider "google"` building a GKE cluster, a `provider "azurerm"` building an AKS cluster, and a `provider "kubernetes"` or `helm` installing the monitoring stack on top.]**

**(Voiceover):**
Terraform sirf VPC aur instances ke liye nahi. Session 24 ka Kubernetes cluster bhi code ban sakta hai: AWS ka EKS, GCP ka GKE, Azure ka AKS, har ek ek module mein. Aur cluster ke upar ke kaam, jaise Session 26 ka monitoring stack, Helm provider se. Dhyaan: cluster banana aur cluster ke andar cheezein lagana alag state mein rakho, kyunki jab cluster hi gir jaaye, to uske andar ke resources ke plan bhi toot jaate hain. Aur cloud badalne par HCL wahi rehti hai, par resources ke naam badal jaate hain: `aws_vpc` ki jagah `google_compute_network`. Isliye multi-cloud ka matlab "ek code sab jagah" nahi, "ek tareeka sab jagah" hai. Azure ke session mein ye saaf dikhega.

### [07:45 – 10:55] Scene 8: Lab: Dev Environment ka Plan
**[VISUAL: `envs/dev/main.tf` composing four modules; `terraform.tfvars` setting sizes; `terraform plan` summarising how many resources would be added; a budget banner and a note "plan only today".]**

**(Voiceover):**
Lab. `envs/dev` folder mein chaar modules jodo: network, alb, compute aur database. Variables `terraform.tfvars` se do: chhote sizes, `multi_az = false`, ek NAT. Backend key `dev/terraform.tfstate`. Sabse pehle sirf `terraform plan` chalao, aur padho: kitne resources banenge, aur kaun se. Teen sawaal wahi Session 27 ke: kya kuch hatega, kuch anjaana badlega, ginti andaaze se milti hai? Aaj plan ko samajhna hi asli maksad hai. Agar poora apply karna chaho, to pehle Session 15 ka budget alert lagao, sabse chhote sizes lo, aur kaam ke turant baad `terraform destroy`, kyunki NAT gateway, ALB aur RDS teeno ghante ke hisaab se chalte hain. Destroy ke baad console mein check karo ki kuch bacha nahi.

### [10:55 – 11:15] Scene 9: Recap aur Bridge
**[VISUAL: A card: "one folder, one state, one tfvars per environment · accounts for safety · 3-tier = ALB → ASG → RDS · managed password · prevent_destroy · cost choices live in tfvars".]**

**(Voiceover):**
Recap: environments aur 3-tier architecture. Ab Terraform ko pipeline mein lagate hain: scan, cost aur safe apply. Kahaani mein agla kadam: master plan ki conveyor, aur do alag badge.

---

# 📺 EPISODE 4: Terraform Pipeline

### [00:00 – 02:00] Scene 1: Laptop se Banwana? (sirf kahaani)
**[VISUAL: Someone builds production from a laptop with the owner's master keys; a list of risks: no review, no trace, master keys on a laptop. Then the master plan gets its own conveyor in the vault: tidy and check; an X-ray of the plan that catches an open door or an unsealed storeroom; a cost estimate per month; the preview posted on the review request; the chief architect reviews; after joining the master and a named "haan", the conveyor builds exactly the reviewed preview. No keys: the conveyor shows a fresh signed note at the landlord's badge desk. Two badges: a read-only badge for previews from any review request, and a build badge only for the master after approval, so a request from an outside copy can never get it. Every night the conveyor makes a preview just to look for hand changes and, if it finds one, speaks on the public-address board. Plan rules: "koi warehouse public nahi", "har item par maalik aur environment ka label". Going back: a correction entry in the vault brings the old plan back, but a released records office does not come back with its data; photographs first.]**

**(Voiceover):**
Production ko apne laptop se banwana, owner ki master keys ke saath? Na review, na nishaan, aur keys laptop par. Behtar: master plan ki bhi apni conveyor, vault mein. Saaf karo aur jaancho. Plan ka X-ray, jo khula darwaza ya bina seal ka storeroom pakad le. Mahine ke kharche ka andaaza. Preview review request par dikhe, chief architect dekhe, aur master mein milne ke baad ek tay insaan ki "haan" par conveyor wahi preview banwaye jo review hua tha. Koi key nahi: conveyor landlord ki badge desk par ek taazi signed chitthi dikhati hai. Do badge. Ek sirf padhne ka, har review request ke preview ke liye. Doosra banwane ka, sirf master ke liye, approval ke baad, taaki bahar ki copy se aayi request use kabhi na le paaye. Har raat conveyor ek preview sirf haath ke badlaav dhoondhne ke liye banati hai, aur kuch mile to public-address board par bolti hai. Plan ke niyam bhi likhe hain: koi warehouse public nahi, har item par maalik aur environment ka label. Aur wapas jaana: vault mein sudhaar entry se purana plan wapas aata hai, par jo records office lautaya ja chuka, wo apne data ke saath wapas nahi aata. Isliye pehle photograph. Ab asli naam.

### [02:00 – 02:30] Scene 2: Ab Asli Naam: Pipeline, Scans, OIDC Roles, Drift, Policy
**[VISUAL: A decoder card: the plan's conveyor → a CI/CD pipeline for Terraform (GitHub Actions); tidy and check → `fmt -check`, `validate`, tflint; the X-ray of the plan → an IaC security scan (Checkov, Trivy config); the cost estimate → Infracost; the preview on the review request → `plan -out` posted on the pull request; building exactly the reviewed preview → `apply tfplan` under an environment approval; the signed note at the badge desk → OIDC and AWS STS; read-only badge / build badge → separate `tf-plan` and `tf-apply` roles with a `sub` condition; the nightly look → `plan -detailed-exitcode` on a schedule; the public-address board → SNS or chat; plan rules → policy as code (OPA, Sentinel, Checkov custom rules); a correction entry → `git revert`; photographs first → snapshots and backups before risky applies.]**

**(Voiceover):**
Plan ki conveyor hai Terraform pipeline. Plan ka X-ray hai IaC scan, aur kharche ka andaaza Infracost. Do badge hain alag `tf-plan` aur `tf-apply` roles, OIDC ke saath. Raat ka preview hai `plan -detailed-exitcode`. Plan ke niyam hain policy as code. Aur sudhaar entry hai `git revert`.

### [02:30 – 03:10] Scene 3: Apply Apne Laptop Se?
**[VISUAL: An engineer applies to production from a laptop using admin keys. A risk list pops up: no review, no trace, keys on a laptop. Then a pipeline with a plan comment on the pull request and an approval gate.]**

**(Voiceover):**
Production mein apply apne laptop se, admin keys ke saath? Ye risky hai, aur baad mein trace karna mushkil. Behtar: Terraform ki bhi apni pipeline. Pull request par plan chalta hai aur uska natija comment mein dikhta hai. Reviewer review karta hai. Merge ke baad, approval ke saath, apply. Session 17 se 20 ke saare vichar yahan wapas aate hain: review, required check, secret ka sahi upyog.

### [03:10 – 04:15] Scene 4: Pipeline ke Stages
**[VISUAL: A flow. Pull request → `fmt -check` → `validate` → lint → security scan (Checkov or Trivy config) → cost estimate (Infracost) → `plan -out` posted on the pull request → human review → merge → `apply` of the saved plan under an environment approval.]**

**(Voiceover):**
Pull request par ye stages. `terraform fmt -check`. `terraform validate`. Ek linter, jaise tflint. Security scan, jaise Checkov ya Trivy, jo khula hua security group ya bina encryption wala disk pakadte hain. Cost estimate, jaise Infracost, jo plan ka mahine ka kharcha batata hai. Aur `terraform plan -out=tfplan`, jiska saransh pull request mein dikhta hai. Merge ke baad `apply tfplan`, ek environment approval ke saath, aur wahi saved plan, taaki jo review hua wahi lage. Aur ek chhoti baat: plan dikhane wala role state aur resources padh sake, par kuch badal na sake. Apply wala role alag, aur sirf wahi ijaazat jo code ko chahiye.

### [04:15 – 05:15] Scene 5: Pipeline ko Key Nahi, IAM Role
**[VISUAL: GitHub Actions asks for an identity token, AWS issues short credentials for a role `tf-plan` on pull requests and `tf-apply` only on the `main` branch under an environment. A trust policy with a `sub` condition on repo and branch.]**

**(Voiceover):**
Pipeline ko AWS keys kyun dein? Session 20 ka OIDC yahan seedha kaam aata hai: workflow GitHub se ek identity token maangta hai, AWS role ki trust policy dekhta hai, aur chhoti umar ke credentials deta hai. Do role rakho. `tf-plan`: pull request se, sirf padhne ki ijaazat. `tf-apply`: sirf `main` branch se, ek environment approval ke baad, aur trust policy ki `sub` shart mein repo aur branch likha ho. Is tarah ek khula hua pull request, chahe fork se ho, apply wala role kabhi nahi le sakta. Aur Terraform ka `provider "aws"` bas region aur `assume_role` jaisi cheezein jaanta hai, koi key nahi.

### [05:15 – 06:25] Scene 6: Drift aur Guardrails
**[VISUAL: A scheduled workflow running `terraform plan -detailed-exitcode` every night. Exit code 0 no changes, 1 error, 2 changes found, which posts "drift detected" to an SNS topic. A policy-as-code panel with two rules: "no public bucket", "every resource has Owner and Env".]**

**(Voiceover):**
Apply ke baad bhi kaam khatam nahi. Roz raat ek scheduled workflow `terraform plan -detailed-exitcode` chalaye. Exit code 0 matlab koi badlaav nahi. 1 matlab plan mein hi error. 2 matlab drift mila, aur tab Session 15 ke SNS ya chat mein alert, ki kisi ne console mein kuch badla. Phir tay karo: code mein likho ya mita do. Policy as code, jaise OPA ya Sentinel ya Checkov ke custom rules, aise niyam lagu karte hain: "koi bhi bucket public nahi", "har resource par Owner aur Env tag". Aur state ke bucket aur apply role ko sabse kam logon ke haath mein rakho. Ye sab milkar infrastructure ko wahi anushasan dete hain jo Session 17 se humne code ko diya.

### [06:25 – 07:35] Scene 7: Wapas Kaise Jaayein
**[VISUAL: A pull request reverted with `git revert`, the pipeline planning the previous state and applying it. Beside it, a list of things that cannot be rolled back by reverting: deleted databases, destroyed data, rotated secrets. A line: "snapshots first".]**

**(Voiceover):**
Application ka rollback aasaan tha: `kubectl rollout undo`. Terraform ka rollback kya hai? Pull request ko revert karo, aur pipeline purani halat ka plan banakar apply kar degi. Par ye har cheez ke liye nahi chalta. Jo cheez hat chuki ho, jaise ek database ya ek bucket ka data, wo revert se wapas nahi aati, kyunki Terraform sirf naya khaali bana dega. Isliye teen aadatein. Ek: critical resources par `prevent_destroy`. Do: unke liye backup aur snapshot, jaise Session 10 aur 13 mein, apply se pehle. Teen: bade badlaav chhote tukdon mein, kyunki ek chhota plan padhna aur wapas lena dono aasaan hain. Aur jab plan "replace" dikhaye, to ek aur baar poocho: kya is cheez ka data hai?

### [07:35 – 10:50] Scene 8: Lab: Terraform ki CI
**[VISUAL: A workflow with steps: checkout, `hashicorp/setup-terraform`, `terraform fmt -check -recursive`, `terraform init -backend=false`, `terraform validate`, a Trivy config scan. A security group with SSH open to `0.0.0.0/0` makes the scan fail; the fix makes it pass.]**

**(Voiceover):**
Lab. GitHub repo mein ek workflow jo pull request par ye chalaye:
```yaml
- uses: actions/checkout@v7
- uses: hashicorp/setup-terraform@v4
- run: terraform fmt -check -recursive
- run: terraform init -backend=false
- run: terraform validate
- uses: aquasecurity/trivy-action@PINNED-VERSION
  with: { scan-type: config, severity: 'HIGH,CRITICAL', exit-code: '1' }
```
Action versions ko pin karo: `@PINNED-VERSION` ki jagah tay version ya SHA likho, jaise Session 20 mein. Ab apne Terraform code mein SSH ko `0.0.0.0/0` par khol kar push karo, aur dekho ki scan fail hota hai. Rule ko apne IP tak seemit karo aur pass karao. Is check ko required status check banao, jaise Session 19 ke branch protection mein. Agar AWS hai, to OIDC ke role ke saath ek `plan` step jodo.

### [10:50 – 11:30] Scene 9: Recap aur Bridge
**[VISUAL: A card: "plan on the pull request · scans and cost · saved plan, approved apply · OIDC with separate plan and apply roles · nightly drift check · policy as code".]**

**(Voiceover):**
Recap: Terraform ka poora production workflow. Ab infrastructure ban gaya, par har server ke andar abhi kuch set nahi: users, packages, services, settings. Un sabko ek jaisa set karne ke liye ek tool chahiye, jo har server par jaakar likhe hue kadmon ke hisaab se kaam kare, aur dobara chalane par kuch na bigaade. Agla session: Ansible. Kahaani mein agla kadam: setup crew, aur uski checklist.

---

# 📎 Student handout: Session 28 cheat sheet
*Not spoken. Shown on screen at the end, or given as a download.*

| Cheez | Yaad rakho |
|---|---|
| Remote state | S3 bucket: versioning, encryption, Block Public Access |
| Lock | `use_lockfile = true` (naye versions) ya DynamoDB (purana); version ke docs dekho |
| Bootstrap | Bucket pehle ek baar alag banao; `terraform init -migrate-state` |
| Backend aur variables | Backend block mein variables nahi; `-backend-config` |
| State bucket ki suraksha | Kam access, TLS-only policy, lifecycle, logs |
| Layers | `network`, `data`, `app` ki alag state; blast radius chhota |
| Module | `variables.tf`, `main.tf`, `outputs.tf`, README; source local, Git `?ref=`, registry `version` |
| Module niyam | Kam inputs, `validation`, provider andar nahi, tags bahar se, ek kaam |
| Module upgrade | dev → staging → prod; `moved` block andar |
| Environments | Alag folders + tfvars + backend key; accounts sabse surakshit; workspaces se savdhan |
| `default_tags` | Provider mein; Env aur Owner har resource par |
| 3-tier | ALB (public) → ASG (private) → RDS (private DB subnets); SG zanjeer |
| RDS password | `manage_master_user_password`; `deletion_protection`; `prevent_destroy` |
| Kharcha | NAT, ALB, RDS ghante ka; dev mein ek NAT; plan pehle |
| Pipeline | `fmt`, `validate`, lint, scan, cost, `plan -out`, approval, `apply tfplan` |
| OIDC | `tf-plan` (read) aur `tf-apply` (sirf `main`, approval); trust policy `sub` |
| Drift | Raat ko `plan -detailed-exitcode`: 0, 1, 2 |
| Policy as code | OPA, Sentinel, Checkov: public bucket nahi, tags zaroori |
| Safai | `terraform destroy`, console check, budget alert |

**Kahaani se asli naam (notebook ke liye):**

| Kahaani | Asli naam |
|---|---|
| Warehouse mein as-built map, uska taala | Remote state in S3, state locking |
| Map ke liye pehle warehouse | Bootstrapping the state bucket |
| Har parat ka alag map | State split by layer |
| Purani copy se map wapas, atka taala todna | S3 object version, `force-unlock` |
| Plan ka standard chapter, uske khaane aur jawab | Module, input variables, outputs |
| Chapter ki edition mohar | Git tag (`?ref=v1.2.0`) |
| Har environment ka map, khaane, account | Separate state, tfvars, AWS accounts |
| Apne aap lagne wale label | `default_tags` |
| Marshal, festival season halls, dispatch desk, records office | ALB, Auto Scaling Group, NAT gateway, RDS |
| Tijori wali chaabi, do taale, standby office | Managed master password, deletion protection + `prevent_destroy`, Multi-AZ |
| Plan ki conveyor | Terraform CI/CD pipeline |
| Plan ka X-ray, kharche ka andaaza | IaC scan (Checkov, Trivy), Infracost |
| Padhne wala badge, banwane wala badge | `tf-plan` role, `tf-apply` role (OIDC) |
| Raat ka haath-badlaav check | Scheduled `plan -detailed-exitcode` |
| Plan ke niyam | Policy as code |
| Sudhaar entry, pehle photograph | `git revert`, snapshots before apply |
