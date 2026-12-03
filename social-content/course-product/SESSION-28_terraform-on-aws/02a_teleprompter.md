# 🎙️ 02a: TELEPROMPTER / READ-ALOUD SCRIPT: SESSION-28_terraform-on-aws

*Extracted word-for-word from `02_script.md` by `tools/teleprompter/extract.py` (voiceover prose only; [VISUAL] directives, code fences and metadata removed; markdown stripped). If you edit spoken text, edit the script first, then re-run extraction. `teleprompter/` videos are built from this file.*

**Spoken words:** ~3,602 · **Episodes:** 4

---

# EPISODE 1: Remote State aur Locking

## Do Log, Ek Hi Waqt (sirf kahaani)

Ab head office mein do log master plan sambhalte hain. Dono ne ek hi pal mein "banao" kaha, apne apne laptop ke as-built map ke saath. Ek hi hall ki do bookings ho gayi, ya ek map ne doosre ko mita diya. Laptop ka map akele kaam ke liye theek hai, team ke liye nahi. Isliye map warehouse mein jaata hai: ek aise box mein jo har purani copy sambhal kar rakhe, bahar walon ke liye band ho, aur sealed ho. Aur map par ek taala: jab ek insaan banwa raha hai, doosre ko jawab milta hai "map par taala hai". Ek sawaal: map ke liye warehouse bhi plan se bane, to us warehouse ka map kahan? Isliye ye warehouse ek baar haath se banta hai. Phir ek aur sabak: ek hi bada map, jisme sab kuch ho, har preview mein sab dikhata hai, aur ek galti sab ko chhoo sakti hai. Isliye teen map: passages, records, aur roz badalne wale app halls. App wala map sirf passages ke map ke jawab padhta hai. Aur agar kabhi map phat jaaye, to warehouse se pichhli copy nikalo, aur turant ek preview: agar preview achanak "sab kuch book karna hai" kahe, to ruk jao. Atka hua taala todne ki chaabi bhi hai, par sirf tab jab pakka ho ki koi banwa nahi raha. Ab asli naam.

## Ab Asli Naam: Remote State, Lock, Bootstrap, Layers

Warehouse wala map hai S3 mein remote state, aur taala hai state locking. Haath se bana warehouse hai bootstrap, aur map le jaana init -migrate-state. Teen map hain layers ke hisaab se alag state. Purani copy hai S3 ka object version, aur taala todna force-unlock.

## Local State Team ke Liye Nahi

Do engineers ne ek hi samay terraform apply chalaya, apne apne laptop ki state ke saath. Dono ne alag cheezein banayi, ya ek ne doosre ki state overwrite kar di. Ab asli duniya aur kisi ki state mein mel nahi. Local state ek akele project ke liye theek hai, team ke liye nahi. Iska hal: state ko ek shared jagah rakho, jise sab padhein, aur jis par ek hi samay mein ek hi apply chale. Isko remote state aur locking kehte hain.

## S3 Backend aur Lock

AWS par aam tareeka S3 bucket hai. Backend block mein bucket, key, region aur encrypt = true. Bucket par versioning on, taaki state ki purani copy mil sake, Block Public Access on, aur default encryption, jo Session 12 ke saare niyam hain. Lock ka matlab hai ki ek hi samay ek apply chalega. Purane setups mein iske liye DynamoDB table lagti thi. Terraform 1.10 aur uske baad ke versions S3 ka apna lock file option, use_lockfile = true, dete hain, aur DynamoDB wala tareeka ab purana, yaani deprecated, maana jaata hai, jo abhi chalta hai par chetavani deta hai. Apne version ke docs dekh kar sahi option chuno. Ek chhota jaal: backend block mein variables nahi chalte, isliye alag alag environments ke liye -backend-config file se values do.

## Pehle Bucket, Phir Terraform

Ek sawaal: state ke liye bucket Terraform se banaye, to us bucket ki state kahan? Ye chicken-and-egg hai. Aam hal: bucket ko ek baar, ek chhote bootstrap project se, ya AWS CLI se banao, aur uski apni chhoti state ek surakshit jagah rakho. Phir asli project mein backend block likho aur terraform init -migrate-state chalao, jo local state ko bucket mein le jaata hai. Bucket ko sambhal kar rakho: usme sirf wahi role likh sake jo Terraform chalata hai, aws:SecureTransport ka Deny rule lagao, purane versions ka lifecycle rule rakho, aur access logs on. State hi sabse keemti file hai, kyunki usme maujooda infrastructure ki poori kahani hai.

## Ek Badi State Nahi: Layers mein Todo

Ek hi state mein poora infrastructure rakhoge, to har plan sab kuch dekhega, aur ek galat badlaav sab ko chhoo sakta hai. Isliye layers: network, data aur app ki alag state. Network kam badalta hai, data aur bhi kam, app roz. App wali layer network ke outputs padh sakti hai, jaise terraform_remote_state data source se, ya ek shared parameter store se. Isse ek galti ka daayra, yaani blast radius, chhota rehta hai. App ka apply database ko chhue hi nahi. Aur plan chhote aur tez rehte hain. Seedha rule: jo cheezein alag raftaar se badalti hain, unki state alag.

## State Bigad Gayi to

Kabhi state hi bigad jaati hai: koi apply beech mein toot gaya, ya kisi ne state rm galat chala diya. Bucket mein versioning isi din ke liye hai. Pehle dekho ki bucket ki purani versions kaun si hain. Kisi bhi bade kaam, jaise state mv ya import, se pehle terraform state pull > backup.json se ek copy le lo. Bigad jaaye to pichhla theek version wapas rakho, aur turant terraform plan chalao: agar plan saaf aaye, ya sirf wahi badlaav dikhe jo aap jaante ho, to state theek hai. Agar plan mein achanak "sab kuch banana hai" dikhe, to ruko, kyunki Terraform apne resources bhool gaya hai, aur apply karna sab kuch doguna bana dega. Lock atke to force-unlock, sirf tab jab pakka ho ki koi apply nahi chal raha.

## Lab: State ko S3 mein Bhejo

Is session ka ticket, ATITHI-028. Mrs. Mehta kehti hain: "Dev aur staging ek jaise hone chahiye, aur koi ek galti se poora setup na bigaad de." Done when: state S3 mein ho aur do apply ek saath chalne par doosra lock ki wajah se ruke, ek module do environments banaye, galat input pehle hi pakda jaaye, aur pull request mein khula SSH rok diya jaaye. Ant mein handover note likhna: kya hourly paisa leta hai aur kya jaanch abhi nahi hui.

Lab:

Dhyaan: us-east-1 mein LocationConstraint nahi dete. Phir backend block jodo aur terraform init -migrate-state. aws s3 ls s3://YOUR-STATE-BUCKET/ se state dekho. Do terminals mein ek saath terraform apply try karo, aur dekho ki doosre ko "state locked" ka error milta hai. Lock atak jaaye to terraform force-unlock sirf tab, jab pakka ho ki koi apply chal nahi raha. Aakhir mein bucket ka version history kholkar dekho ki state ki purani copy kaise wapas milti hai.

## Recap aur Bridge

Recap: remote state, lock, aur layers. Ab code ko dohrane se bachate hain: modules. Kahaani mein agla kadam: plan ke standard chapters aur unke editions.

---

# EPISODE 2: Modules

## Teen Folder, Ek Hi Panna (sirf kahaani)

Dev, staging aur production, teen folder, aur teeno mein wahi do sau line ka passages wala plan, thode se farq ke saath. Ek niyam badalna ho to teen jagah badlaav, aur ek jagah chhoot jaata hai, aur wahi aage chal kar "staging production jaisa kyun nahi" ban jaata hai. Isliye plan ka ek standard chapter. Usme khaali khaane, panne, jawab, aur ek chhota note ki kaise use karna hai. Har folder ab us chapter ko bulata hai, apne khaane bhar ke. Chapter teen jagah se aa sakta hai: bagal ka folder, vault ki ek shelf edition ki mohar ke saath, ya chapters ka ek public catalogue. Chapter ke cover par niyam: khaane kam, har khaane ki kism aur jaanch, jaise galat likha address range wahin mana. Chapter ke andar builder ka naam nahi, labels bahar se, ek chapter ek kaam, aur edition ki mohar. Naya edition pehle dev par, phir staging, phir production. Aur chapter ke andar kisi panne ka naam badla, to uska apna "naam badla" note chahiye, warna har environment ka preview lauta kar dobara book karna dikhata hai. Ab asli naam.

## Ab Asli Naam: Module, Inputs, Outputs, Source, Version

Standard chapter hai module, uske khaane input variables, aur jawab outputs. Bulana hai module block aur source. Teen jagah hain local path, Git source ?ref= ke saath, aur Terraform Registry. Edition ki mohar hai Git tag, aur andar ka "naam badla" note module ke andar moved block.

## Copy-Paste ka Jungle

Dev, staging aur production, teen environments, aur teen jagah wahi 200 line ka network code, thode se farq ke saath. Ek rule badalna ho to teen jagah edit, aur ek jagah chhoot jaata hai. Module Terraform ka function hai: ek baar likho, aur alag alag inputs ke saath baar baar bulao.

## Module ka Dhancha

Module ek folder hai jisme .tf files hoti hain: variables.tf mein inputs, main.tf mein resources, outputs.tf mein jo bahar dena hai, aur ek README. Caller use aise bulata hai: module "network" { source = "../../modules/network" name = "dev" cidr = "10.10.0.0/16" }. Module ke outputs ko module.network.public_subnet_ids se padhte hain. Source teen jagah se aa sakta hai: local folder, Git repo git::https://...?ref=v1.2.0, ya Terraform Registry, jahan version likhte hain. Bane banaye registry modules kaam ke hote hain, par unhe use karne se pehle padh lo, aur version pin karo, kyunki ek hi main branch par bharosa Session 20 ke action pin wala khatra hai.

## Achhe Module ke Niyam

Module ke niyam. Inputs kam rakho, aur sirf wahi expose karo jo caller ko badalna hai. Har variable ka type aur description. validation block se galat input pakdo, jaise CIDR ka format, can(cidrhost(var.cidr, 0)). Module ke andar provider configure mat karo, caller karta hai. Tags bahar se pass karo. Module ko Git tag se version do, jaise v1.2.0, aur pull request ke saath badlo, taaki ek badlaav teen environments ko ek saath na tode. Ek module ek kaam kare: network, ya alb, ya database, sab ek mein nahi. Aur over-engineering se bacho: jo pattern do baar dohraya gaya wahi module banane layak hai. Pehle se banaye gaye bade, sab kuch karne wale module aksar utne hi ulajhe hote hain jitne unhe hatana mushkil.

## Module ko Badalna, Safely

Module badalte waqt do khatre. Ek: module ke andar ka koi resource rename kar do, to har environment ka plan "hatao aur banao" dikhata hai. Iska hal wahi moved block jo Session 27 mein dekha, bas ab module ke andar. Do: ek naya version ek saath teen environments par gira, aur teeno toot gaye. Isliye upgrade ka kram: pehle dev, plan padho, apply karo, dekho. Phir staging. Phir prod. Har environment apna version pin karta hai, aur module ka naya version ek pull request ke saath aata hai jisme do line ka changelog ho: kya badla, aur kya moved ho sakta hai. Isse module ek aisi cheez ban jaati hai jis par sab bharosa karte hain.

## Lab: Network Module

Lab. Session 27 ke public subnet ka code modules/network mein le jao. Inputs: name, cidr, public_subnet_count, aur outputs: vpc_id, public_subnet_ids. Subnet ke CIDR cidrsubnet se nikalo. Ek validation lagao jo galat CIDR par rok de. Root mein module ko do baar bulao: ek dev aur ek staging, alag CIDR ke saath, jo overlap nahi karte, Session 14 ka niyam. terraform init modules ko load karta hai, phir plan. Dekho ki ek hi code se do alag VPCs ban rahe hain. Phir cidr mein galat value do aur dekho ki validation rok deta hai. NAT gateway abhi mat jodo, kyunki wo hourly paisa leta hai. Aakhir mein destroy.

## Recap aur Bridge

Recap: modules. Ab ek bada sawaal: dev ki galti prod par kaise na pade, aur poora 3-tier architecture ek code se. Kahaani mein agla kadam: har environment ka apna map, aur teen parton wala setup.

---

# EPISODE 3: Environments aur 3-Tier

## Dev ka Dhakka Production Par (sirf kahaani)

Kisi ne socha ye dev ke halls hain, aur kaha "sab lautao". Builder production ka map padh raha tha. Aise haadse tab hote hain jab environments alag nahi hote. Isliye har environment ka apna map, apne bhare khaane, aur aksar landlord ke saath apna alag account. Desk par label jo batata hai ki abhi kaun sa environment hai, aur har item par maalik aur environment ka label apne aap. Ab pichhle saare sessions ek jagah: teen parton wala setup. Guest passages ke main gate par marshal tak aata hai, aur marshal do campus ke road-facing sets of passages mein khada hai. Peeche, back passages mein festival season wale halls, jo dispatch desk se courier bahar bhejte hain. Aur unke peeche, apne back passages mein, records office. Door guards ki zanjeer: sadak se marshal, marshal se halls, halls se records office, aur kuch nahi. Records office ki chaabi landlord ki tijori mein, kabhi as-built map mein nahi, aur do taale taaki galti se lautaya na jaaye. Kharche ka board: dev mein ek dispatch desk aur akela records office; production mein har campus mein dispatch desk aur ek standby records office. Aur plan sirf halls ka nahi: expo coordinator bhi plan mein likha ja sakta hai. Doosre landlord par plan ki bhasha wahi, bas items ke naam badalte hain. Ab asli naam.

## Ab Asli Naam: Environments, 3-Tier, Managed Password

Har environment ka apna map, khaane aur account hain alag state, tfvars aur AWS accounts. Apne aap lagne wale label hain default_tags. Teen parton ka setup hai ALB, Auto Scaling Group aur RDS, public aur private subnets mein. Tijori wali chaabi hai manage_master_user_password, aur do taale deletion_protection aur prevent_destroy.

## Dev ka Destroy, Production Par

Ek engineer ne socha wo dev mein hai, terraform destroy chalaya, aur wo production tha. Aise haadse isliye hote hain ki environments ek doosre se alag nahi hote. Achhi setup mein har environment ki apni state, apne variables, aur aksar apna alag AWS account hota hai. Aur terminal ka prompt environment ka naam dikhaye, jaise Session 23 mein kubectl ke context ke saath tay hua tha.

## Environments ke Tareeke

Teen tareeke. Ek: alag folders, envs/dev aur envs/prod, har ek ka apna backend key aur terraform.tfvars, aur sab wahi modules bulate hain. Do: workspaces, ek hi code se kai states, par galat workspace mein kaam karna bahut aasaan hai, isliye bade setup ke liye mat chuno. Teen: alag AWS accounts, jahan har account ka apna role hota hai, aur provider assume_role se uske andar jaata hai. Account sabse surakshit hai, kyunki ek ki galti doosre ko chhoo nahi sakti, aur bill bhi alag. Shuruaat ke liye alag folders aur tfvars saaf raasta hai. Aur provider mein default_tags laga do, taaki har resource par Env aur Owner apne aap aaye.

## 3-Tier Architecture

Ab AWS ke saare sessions ek jagah. 3-tier architecture. Web tier: ALB, public subnets mein, do Availability Zones mein. App tier: Auto Scaling Group private subnets mein, Session 10 ke launch template ke saath, aur bahar jaane ke liye NAT gateway. Database tier: RDS, Session 13 ka, private database subnets mein. Security groups ki zanjeer, Session 11 ki tarah: internet se ALB, ALB se app, app se database, aur kisi par seedha nahi. Chaar modules: network, alb, compute, database. Is design mein ek AZ gira to doosra sambhal leta hai, aur database kabhi seedha internet se nahi dikhta.

## Database ka Password aur Kharcha

Database module mein do cheezein dhyaan se. Password: manage_master_user_password = true, taaki password Secrets Manager mein ban jaaye aur Terraform ki state mein na aaye, jaise Session 13 aur Session 27 mein tay hua. Aur suraksha: deletion_protection = true aur lifecycle { prevent_destroy = true }, taaki ek galat plan database ko na hata de. Kharcha: dev mein single-AZ aur chhota instance, production mein multi_az = true aur bada, aur ye farq ek variable se tay ho. NAT gateway ghante ka kharcha hai, aur har AZ mein ek lagane se high availability milti hai par bill bhi doguna. Dev mein ek, production mein har AZ mein ek. Ye faisle tfvars mein dikhne chahiye, taaki review mein sab dekh sakein.

## Cluster bhi Code, aur Doosre Clouds bhi

Terraform sirf VPC aur instances ke liye nahi. Session 24 ka Kubernetes cluster bhi code ban sakta hai: AWS ka EKS, GCP ka GKE, Azure ka AKS, har ek ek module mein. Aur cluster ke upar ke kaam, jaise Session 26 ka monitoring stack, Helm provider se. Dhyaan: cluster banana aur cluster ke andar cheezein lagana alag state mein rakho, kyunki jab cluster hi gir jaaye, to uske andar ke resources ke plan bhi toot jaate hain. Aur cloud badalne par HCL wahi rehti hai, par resources ke naam badal jaate hain: aws_vpc ki jagah google_compute_network. Isliye multi-cloud ka matlab "ek code sab jagah" nahi, "ek tareeka sab jagah" hai. Azure ke session mein ye saaf dikhega.

## Lab: Dev Environment ka Plan

Lab. envs/dev folder mein chaar modules jodo: network, alb, compute aur database. Variables terraform.tfvars se do: chhote sizes, multi_az = false, ek NAT. Backend key dev/terraform.tfstate. Sabse pehle sirf terraform plan chalao, aur padho: kitne resources banenge, aur kaun se. Teen sawaal wahi Session 27 ke: kya kuch hatega, kuch anjaana badlega, ginti andaaze se milti hai? Aaj plan ko samajhna hi asli maksad hai. Agar poora apply karna chaho, to pehle Session 15 ka budget alert lagao, sabse chhote sizes lo, aur kaam ke turant baad terraform destroy, kyunki NAT gateway, ALB aur RDS teeno ghante ke hisaab se chalte hain. Destroy ke baad console mein check karo ki kuch bacha nahi.

## Recap aur Bridge

Recap: environments aur 3-tier architecture. Ab Terraform ko pipeline mein lagate hain: scan, cost aur safe apply. Kahaani mein agla kadam: master plan ki conveyor, aur do alag badge.

---

# EPISODE 4: Terraform Pipeline

## Laptop se Banwana? (sirf kahaani)

Production ko apne laptop se banwana, owner ki master keys ke saath? Na review, na nishaan, aur keys laptop par. Behtar: master plan ki bhi apni conveyor, vault mein. Saaf karo aur jaancho. Plan ka X-ray, jo khula darwaza ya bina seal ka storeroom pakad le. Mahine ke kharche ka andaaza. Preview review request par dikhe, chief architect dekhe, aur master mein milne ke baad ek tay insaan ki "haan" par conveyor wahi preview banwaye jo review hua tha. Koi key nahi: conveyor landlord ki badge desk par ek taazi signed chitthi dikhati hai. Do badge. Ek sirf padhne ka, har review request ke preview ke liye. Doosra banwane ka, sirf master ke liye, approval ke baad, taaki bahar ki copy se aayi request use kabhi na le paaye. Har raat conveyor ek preview sirf haath ke badlaav dhoondhne ke liye banati hai, aur kuch mile to public-address board par bolti hai. Plan ke niyam bhi likhe hain: koi warehouse public nahi, har item par maalik aur environment ka label. Aur wapas jaana: vault mein sudhaar entry se purana plan wapas aata hai, par jo records office lautaya ja chuka, wo apne data ke saath wapas nahi aata. Isliye pehle photograph. Ab asli naam.

## Ab Asli Naam: Pipeline, Scans, OIDC Roles, Drift, Policy

Plan ki conveyor hai Terraform pipeline. Plan ka X-ray hai IaC scan, aur kharche ka andaaza Infracost. Do badge hain alag tf-plan aur tf-apply roles, OIDC ke saath. Raat ka preview hai plan -detailed-exitcode. Plan ke niyam hain policy as code. Aur sudhaar entry hai git revert.

## Apply Apne Laptop Se?

Production mein apply apne laptop se, admin keys ke saath? Ye risky hai, aur baad mein trace karna mushkil. Behtar: Terraform ki bhi apni pipeline. Pull request par plan chalta hai aur uska natija comment mein dikhta hai. Reviewer review karta hai. Merge ke baad, approval ke saath, apply. Session 17 se 20 ke saare vichar yahan wapas aate hain: review, required check, secret ka sahi upyog.

## Pipeline ke Stages

Pull request par ye stages. terraform fmt -check. terraform validate. Ek linter, jaise tflint. Security scan, jaise Checkov ya Trivy, jo khula hua security group ya bina encryption wala disk pakadte hain. Cost estimate, jaise Infracost, jo plan ka mahine ka kharcha batata hai. Aur terraform plan -out=tfplan, jiska saransh pull request mein dikhta hai. Merge ke baad apply tfplan, ek environment approval ke saath, aur wahi saved plan, taaki jo review hua wahi lage. Aur ek chhoti baat: plan dikhane wala role state aur resources padh sake, par kuch badal na sake. Apply wala role alag, aur sirf wahi ijaazat jo code ko chahiye.

## Pipeline ko Key Nahi, IAM Role

Pipeline ko AWS keys kyun dein? Session 20 ka OIDC yahan seedha kaam aata hai: workflow GitHub se ek identity token maangta hai, AWS role ki trust policy dekhta hai, aur chhoti umar ke credentials deta hai. Do role rakho. tf-plan: pull request se, sirf padhne ki ijaazat. tf-apply: sirf main branch se, ek environment approval ke baad, aur trust policy ki sub shart mein repo aur branch likha ho. Is tarah ek khula hua pull request, chahe fork se ho, apply wala role kabhi nahi le sakta. Aur Terraform ka provider "aws" bas region aur assume_role jaisi cheezein jaanta hai, koi key nahi.

## Drift aur Guardrails

Apply ke baad bhi kaam khatam nahi. Roz raat ek scheduled workflow terraform plan -detailed-exitcode chalaye. Exit code 0 matlab koi badlaav nahi. 1 matlab plan mein hi error. 2 matlab drift mila, aur tab Session 15 ke SNS ya chat mein alert, ki kisi ne console mein kuch badla. Phir tay karo: code mein likho ya mita do. Policy as code, jaise OPA ya Sentinel ya Checkov ke custom rules, aise niyam lagu karte hain: "koi bhi bucket public nahi", "har resource par Owner aur Env tag". Aur state ke bucket aur apply role ko sabse kam logon ke haath mein rakho. Ye sab milkar infrastructure ko wahi anushasan dete hain jo Session 17 se humne code ko diya.

## Wapas Kaise Jaayein

Application ka rollback aasaan tha: kubectl rollout undo. Terraform ka rollback kya hai? Pull request ko revert karo, aur pipeline purani halat ka plan banakar apply kar degi. Par ye har cheez ke liye nahi chalta. Jo cheez hat chuki ho, jaise ek database ya ek bucket ka data, wo revert se wapas nahi aati, kyunki Terraform sirf naya khaali bana dega. Isliye teen aadatein. Ek: critical resources par prevent_destroy. Do: unke liye backup aur snapshot, jaise Session 10 aur 13 mein, apply se pehle. Teen: bade badlaav chhote tukdon mein, kyunki ek chhota plan padhna aur wapas lena dono aasaan hain. Aur jab plan "replace" dikhaye, to ek aur baar poocho: kya is cheez ka data hai?

## Lab: Terraform ki CI

Lab. GitHub repo mein ek workflow jo pull request par ye chalaye:

Action versions ko pin karo: @PINNED-VERSION ki jagah tay version ya SHA likho, jaise Session 20 mein. Ab apne Terraform code mein SSH ko 0.0.0.0/0 par khol kar push karo, aur dekho ki scan fail hota hai. Rule ko apne IP tak seemit karo aur pass karao. Is check ko required status check banao, jaise Session 19 ke branch protection mein. Agar AWS hai, to OIDC ke role ke saath ek plan step jodo.

## Recap aur Bridge

Recap: Terraform ka poora production workflow. Ab infrastructure ban gaya, par har server ke andar abhi kuch set nahi: users, packages, services, settings. Un sabko ek jaisa set karne ke liye ek tool chahiye, jo har server par jaakar likhe hue kadmon ke hisaab se kaam kare, aur dobara chalane par kuch na bigaade. Agla session: Ansible. Kahaani mein agla kadam: setup crew, aur uski checklist.
