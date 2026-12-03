# 🎙️ 02a: TELEPROMPTER / READ-ALOUD SCRIPT: SESSION-27_terraform-foundations

*Extracted word-for-word from `02_script.md` by `tools/teleprompter/extract.py` (voiceover prose only; [VISUAL] directives, code fences and metadata removed; markdown stripped). If you edit spoken text, edit the script first, then re-run extraction. `teleprompter/` videos are built from this file.*

**Spoken words:** ~3,580 · **Episodes:** 4

---

# EPISODE 1: Console Clicking ka Ant

## "Staging Production Jaisa Kyun Nahi?" (sirf kahaani)

Atithi ke staging halls aur production halls haath se book hue the, landlord ke form bhar bhar ke, do alag logon ne, alag alag mahine mein. Ek door guard ki list mein ek niyam zyada hai, ek hall ka size chhota. Kharabi sirf production mein, aur koi nahi jaanta kyun. Is duniya ka ek hi jaadu hai: halls ki photocopy ho sakti hai. Par jab tak har baar koi insaan haath se form bharta hai, har copy thodi alag. Isliye head office ek master plan likhta hai: kaun se halls, kaun se passages, kaun se door guard. Landlord ka authorised builder plan padhta hai, aur pehle sirf dikhata hai ki kya hoga: kya book hoga, kya badlega, kya lautaya jaayega, aur kya lauta kar dobara book hoga. Us preview ko teen sawaalon se padho. Doosra insaan haan kahe, tabhi builder banata hai. Aur ek hukm mein sab wapas. Har kaam ke liye master plan zaroori nahi: ek din ka experiment haath se theek hai. Landlord ka apna plan format sirf usi landlord par chalta hai. Ek hi plan ki bhasha har landlord par, bas builder badalta hai. Ab asli naam.

## Ab Asli Naam: IaC, Terraform, Provider, Plan

Master plan hai Infrastructure as Code, yahan Terraform. Authorised builder hai provider. "Pehle dikhao" hai terraform plan, banwao apply, aur sab lautao destroy. Builder ko bulana hai terraform init. Aur landlord ka apna format hai CloudFormation.

## Infrastructure as Code

Staging aur production haath se, console mein click karke, alag logon ne banaye, to dono thode alag nikalte hain. Infrastructure as Code, IaC, ka matlab hai ki infrastructure code mein likha hota hai. Faayde: repeatable, kyunki wahi code wahi infrastructure banata hai. Reviewable, kyunki badlaav pull request mein dikhta hai. History, kyunki Git mein har badlaav darj hai. Aur hatana bhi ek command ka kaam. Terraform HashiCorp ka tool hai jo AWS, Azure, GCP, Kubernetes aur hazaaron providers ke saath chalta hai. Uska ek open source fork OpenTofu bhi hai, jo lagbhag wahi kaam karta hai, aur license ki wajah se kuch teams use chunti hain. Terraform declarative hai: aap likhte ho kya chahiye, wo tay karta hai kaise. Resources banane ke liye Terraform, aur server ke andar ki setup ke liye Ansible, jo Session 29 mein hai.

## Chaar Commands ka Workflow

Workflow chaar commands mein. terraform init providers ko download karta hai aur ek .terraform folder banata hai. terraform plan dikhata hai ki kya banega, badlega ya hatega, bina kuch kiye. terraform apply use asli mein lagu karta hai, aur ek baar "yes" poochta hai. terraform destroy sab hata deta hai. Plan sabse zaroori step hai. Usme + banega, ~ badlega, - hatega, aur -/+ ka matlab hatao aur dobara banao, aur uske saath "forces replacement" likha hota hai. Agar aap -/+ ya - par dhyaan na do, to production ka database bhi ja sakta hai. Isliye plan padhna ek kaushal hai, jise hum har lab mein abhyas karenge.

## Plan Padhna: Teen Sawaal

Plan padhne ke liye teen sawaal. Ek: kya kuch hatega ya replace hoga? Do: kya koi aisi cheez badal rahi hai jise maine chhua hi nahi? Ye aksar drift ya kisi aur ke badlaav ka nishaan hota hai. Teen: neeche ka saransh, "Plan: x to add, y to change, z to destroy", kya mere andaaze se milta hai? Maan lo maine ek tag badla aur plan kehta hai "1 to add, 1 to destroy". To rukna, kyunki ek tag ki wajah se instance replace nahi hona chahiye. Aur production mein plan ko pull request mein padha jaata hai, aur apply tabhi hota hai jab ek doosra insaan haan kahe, jaise Session 17 se humne pipeline ke badlaav ke saath kiya.

## Terraform Kab Nahi, aur Dusre Raaste

Har kaam ke liye Terraform zaroori nahi. Ek din ka experiment ho, jise kal hatana hai, to console theek hai, jaise humne Session 8 mein kiya. Agar aap sirf AWS mein ho aur AWS ke saath gehra jodna chahte ho, to CloudFormation bhi ek raasta hai. Terraform tab chamakta hai jab kai clouds, kai teams, aur review ki zaroorat ho, jaise Atithi mein. Wahi HCL AWS, Azure aur GCP par chalti hai, bas provider badalta hai. Aur ek aur option: Terraform ko ek service par chalana, jo state, lock aur plan ke comment sambhalti hai. Hum pehle ye seekhenge ki ye sab haath se kaise chalta hai, kyunki tool badal jaate hain, par vichar wahi rehta hai.

## Lab: Bina Cloud ke Practice

Is session ka ticket, ATITHI-027. Mrs. Mehta kehti hain: "Agar kal poora setup dobara banana pade to ek hi din mein ho jaye, bilkul waisa hi." Done when: plan mein dus cheezein add hoti dikhein, apply ke baad dobara plan karo to koi badlaav na ho, galat size mana ho jaye, haath ka badlaav plan mein dikhe, aur destroy sab hata de. Ant mein handover note likhna aur usme saaf likhna ki state abhi sirf aapke laptop par hai.

Lab. Terraform ko official docs ke steps se install karo aur terraform version chalao. Bina cloud ke practice ke liye:

terraform init, terraform plan, terraform apply. File ban gayi. Ab content badlo aur plan padho: kya ~ dikha ya -/+? Ek aur step: file ko haath se hata do aur plan dobara chalao. Terraform kehega ki ek aur banani hai. Aakhir mein terraform destroy. Ye bina kisi risk ke poora workflow hai, aur plan padhne ki pehli practice.

## Recap aur Bridge

Recap: IaC, workflow aur plan padhna. Ab Terraform ki bhasha: HCL. Kahaani mein agla kadam: master plan ki bhasha, uske khaali khaane aur uske jawab.

---

# EPISODE 2: HCL

## Bees Line, Ek Hall (sirf kahaani)

Master plan ke ek panne par bees line, aur ek hall aur uska door guard taiyaar. Session 8 mein yahi kaam landlord ke form par das click se hua tha. Ab ye likha hua hai. Panne ke hisse. Kaun sa builder, aur uske kaun se editions maanne hain. Har item jo book karna hai, uski kism aur ek chhota naam. Khaali khaane, jaise hall ka size, har ek ki kism, ek note, aur ek jaanch jo list se bahar ka size mana kar de. Kisi khaane par "screen par mat dikhao" ka nishaan, par yaad rakho, value as-built map mein phir bhi likhi jaati hai. Plan ke apne chhote naam, jaise labels ka ek set jo har jagah lagta hai. Aur banne ke baad ke jawab, jaise hall ka road address. Copies do tarah se: number se, "aise do", ya naam se, ek har naam ke liye. Number wali list ke beech ki copy hatao, to baad ki saari copies khisak jaati hain. Plan mein faisla bhi likh sakte ho: "production mein bada hall, baaki mein chhota". Aur ek chhoti khidki, jahan plan ki ek line likh kar turant jawab dekho. Ab asli naam.

## Ab Asli Naam: Blocks of HCL

Builder aur uske editions hain terraform block aur required_providers. Book hone wala item hai resource. Khaali khaane hain variable, aur jaanch validation. "Screen par mat dikhao" hai sensitive. Chhote naam hain locals, aur jawab output. Number aur naam ki copies hain count aur for_each, aur scratch khidki terraform console.

## Bees Line, Ek Instance

Bees line ki ek file, aur ek EC2 instance aur ek security group taiyaar. Session 8 mein humne wahi launch form ke das click kiye the. Ab wo likha hua hai. Terraform ki bhasha HCL hai, jo JSON se zyada padhne layak aur YAML se zyada saaf hai. Aaj hum uske chaar building blocks seekhte hain: provider, resource, variable aur output. Aur teen aur chhoti cheezein jo roz kaam aati hain: locals, count aur for_each.

## Provider aur Resource

terraform block mein Terraform ka version aur required providers, aur unke version constraints, jaise ~> 5.0, jiska matlab 5 ke andar ke naye versions, par agle major version nahi. Provider docs mein dekho ki aapke time par kaun sa major version chalta hai: AWS provider ab 6 par hai, aur ye lab 5 aur 6 dono par chala. provider "aws" mein region jaise settings. Credentials code mein nahi, kabhi nahi. Wo environment variables, ek profile, ya ek IAM role se aate hain, jaise Session 9 mein. resource block ka format: resource "TYPE" "NAME" { ... }, jaise resource "aws_instance" "web". Type batata hai kya banana hai, name sirf Terraform ke andar ka label, aur andar arguments, jaise instance_type. Doosre resource ka reference aise: aws_security_group.web.id.

## Variable, Local aur Output

Variable code ke inputs hain. Har variable ka type, description aur kabhi default. validation block galat input pakadta hai, jaise instance type ki list se bahar. sensitive = true log aur plan mein value chhupata hai, par ek dhyaan: wo state mein phir bhi hoti hai, jo hum agle episode mein dekhenge. Values terraform.tfvars file, -var flag, ya TF_VAR_naam environment variable se aati hain. Locals code ke andar ke naam hain, jaise saari tags ek jagah. Output wo cheezein jo apply ke baad dikhani hain, jaise public IP, aur terraform output se baad mein bhi mil jaati hain. Aur Session 14 yaad rakho: cidrsubnet("10.0.0.0/16", 8, 1) ek function hai jo 10.0.1.0/24 nikaal deta hai, to subnet ka hisaab Terraform khud karta hai.

## count aur for_each

Ek hi cheez kai baar chahiye ho to count ya for_each. count = 2 do copy banata hai, aur count.index se har ek ka number. for_each = toset(var.ports) ek ek value ke liye ek copy banata hai, aur har ek ka naam us value se bandh jaata hai. Fark ye hai ki count mein list ke beech ki cheez hatao, to uske baad ki saari cheezein ek number khisak jaati hain. Plan mein un par badlaav dikhta hai, aur jis field ko badalne se resource dobara banta hai, wo hatkar dobara bhi banta hai. for_each mein sirf wohi hatega jo aapne hataya. Isliye aksar for_each behtar hai. Aur ek aur function: merge(local.tags, { Name = "web" }) do maps ko jod deta hai.

## Expression aur Condition

Code mein thodi soch bhi likhi jaati hai. Condition: var.env == "prod" ? "t3.medium" : "t3.micro", yaani production mein bada, baaki mein chhota. for expression: ek list se naya map banana, jaise subnet ke naam se unka ID. Aur functions: cidrsubnet, merge, lookup, length, format. In sab ko aazmane ke liye terraform console: ek chhoti shell jahan aap expression likhkar turant jawab dekhte ho, jaise cidrsubnet("10.0.0.0/16", 8, 2) ka jawab 10.0.2.0/24. Seedha niyam: expression ko saral rakho. Agar ek line samajhne mein ek minute lage, to use locals mein todo ya naam do, kyunki ye bhi code hai jise koi aur review karega.

## Lab: Instance aur Security Group

Lab. Teen file banao: main.tf, variables.tf, outputs.tf. Provider aur region ek variable se. Ek aws_security_group: port 22 sirf aapke IP se, jo ek variable ho, aur port 80 sabse. Ek aws_instance jo us security group se jude, chhota size, aur tags merge se. Ubuntu ka latest AMI ek data source se dhoondho. terraform fmt, validate, plan, aur plan ko teen sawaalon se padho. Phir apply, aur output mein public IP se SSH karo. Credentials ke liye AWS_PROFILE ya environment, code mein nahi. Aakhir mein terraform destroy aur console mein check karo ki instance aur security group dono gaye.

## Recap aur Bridge

Recap: HCL ke blocks. Ab ek chhupi hui cheez: Terraform ko kaise pata hai ki usne kya banaya hai? Iska jawab state hai. Kahaani mein agla kadam: as-built map, aur haath ka badlaav.

---

# EPISODE 3: State aur Drift

## Builder ko Kaise Yaad Hai (sirf kahaani)

Builder ne ek hall banaya. Dobara "banao" kaho, to doosra hall kyun nahi banta? Kyunki builder ek as-built map rakhta hai. Usme likha hai ki plan ka har item asli duniya ki kaun si booking hai. Preview banate waqt builder plan, map aur asli duniya, teeno ko milata hai. Isliye map builder ki yaadashta hai. Par isme khatre bhi hain. Ek: map mein password saaf likha ho sakta hai, chahe khaane par "screen par mat dikhao" laga ho. Do: map kho gaya, to builder bhool jaata hai ki kya banaya tha, aur sab dobara book karne chalta hai. Teen: do log ek saath banwayein, to map phat sakta hai. Phir haath ka badlaav: kisi ne landlord ke office jaakar door guard ki list badal di. Agla preview dikhata hai ki builder use wapas plan jaisa kar dega. Ya to haath ka badlaav mitao, ya use review ke saath plan mein likho. Ek purana hall jo haath se book hua tha, uske booking number se plan mein laaya ja sakta hai, aur uske baad preview mein kuch badlaav nahi dikhna chahiye. Plan mein kisi item ka naam badla, to builder use lauta kar naya book karega, jab tak ek "naam badla" note na ho. Map ko kabhi haath se mat likho. Aur map ko key cabinet ki tarah rakho: laptop se door, taale mein, kam haathon mein. Ab asli naam.

## Ab Asli Naam: State, Drift, Import, moved

As-built map hai state file, terraform.tfstate. Haath ka badlaav hai drift. Purana hall plan mein laana hai import, aur "naam badla" note hai moved block. Map ko key cabinet ki tarah rakhna hai remote backend, jo agle session mein hai.

## Terraform ko Kaise Pata

Aapne ek instance banaya. Dobara terraform apply karte ho, to wo doosra instance kyun nahi banata? Kyunki Terraform ek state file rakhta hai. Usme likha hai ki code ka har resource asli duniya ki kaun si cheez hai: aws_instance.web ka matlab i-0abc.... Plan chalate waqt Terraform code, state aur asli duniya teeno ko milata hai. Isliye state Terraform ki yaadashta hai, aur use samajhna sabse zaroori cheezon mein se ek hai.

## State ke Khatre

State teen kaam karti hai: code aur asli resources ka mapping, dependencies ki jaankari, aur performance. Par khatre bhi hain. Ek: state mein sensitive values, jaise database ka password, plain text mein ho sakti hain, chahe aapne sensitive = true likha ho. Isliye state ko Git mein kabhi commit mat karo, jaise Session 20 ka secrets wala sabak. Do: state kho jaye to Terraform bhool jaata hai ki kya banaya tha, aur dobara sab banane ki koshish karega. Teen: do log ek saath apply karein to state bigad sakti hai. Isliye team ke saath state ko remote backend mein, versioning aur locking ke saath rakhte hain, jo agle session mein hai.

## Drift

Agar koi console mein jaakar resource badal de, to asli duniya aur state alag ho jaate hain. Isko drift kehte hain. terraform plan ise pakad leta hai: wo dikhata hai ki wapas code jaisa kar dega. Ab do raaste. Agar console wala badlaav galat tha, to apply use mita dega. Agar sahi tha, to code ko badlo, pull request se, aur phir apply. Seedha niyam: jo cheez Terraform se bani hai, use console se mat badlo. Kabhi emergency mein badalna pade, to turant code mein wahi badlaav likho. Nahi to agle apply par wo badlaav chupchap mit jaayega, aur kisi ko pata bhi nahi chalega kyun.

## State ke Commands aur Import

State ko dekhne ke liye terraform state list aur terraform state show aws_instance.web. terraform plan -refresh-only sirf state ko asli duniya ke hisaab se update dikhata hai, bina kuch badle. Ek purani cheez, jo haath se bani thi, ab code mein laani ho, to import: ek import block jisme to aur asli id, ya purani command terraform import. Import ke baad plan mein koi badlaav nahi dikhna chahiye, nahi to code asli cheez se milta nahi. Ek aur jaal: kisi resource ka naam badal do, to Terraform use hatakar naya banayega. Isse bachne ke liye moved block ya terraform state mv. State ko haath se edit mat karo, aur state rm jaisi commands bahut sochkar.

## Secret ko State se Door Rakho

State mein secret ka sabse aam raasta database ka password hai. Agar code mein password = "..." likha, to wo state mein plain text mein jaayega, aur sensitive = true sirf screen par chhupata hai. Do behtar raaste. Ek: cloud ka managed password option, jaise RDS ka, jisme password Secrets Manager mein khud banta hai aur Terraform ke paas kabhi aata hi nahi. Do: password ko ek secret store mein rakho aur code mein sirf uska naam. Aur ek aur niyam: state ko credentials jaisa sensitive samjho, yaani use ek remote backend mein, encryption aur kam logon ki pahunch ke saath rakho. Jo secret kabhi state mein gaya, use badal do.

## Lab: State Dekho aur Drift Banao

Lab. Pichhle lab ka instance dobara banao. terraform state list, aur terraform state show aws_instance.web. terraform.tfstate ko sirf padho, haath se edit mat karo, aur dekho ki usme kya kya likha hai: ID, AMI, IP, aur agar koi password variable ho to wo bhi. Ab console mein jaakar instance ka ek tag badal do, aur terraform plan chalao: drift dikhega. apply se wapas code jaisa hoga. Phir resource ka local name badlo, web se app, aur plan padho: ek destroy aur ek create, 1 to add, 1 to destroy. Ek moved block lagao aur plan phir dekho: ab koi replace nahi. Repo ke .gitignore mein .tfstate, .tfstate.* aur .terraform/ daalo, aur .terraform.lock.hcl commit karo, taaki provider versions tay rahein.

## Recap aur Bridge

Recap: state, drift, import aur moved. Ab dependencies, data sources, aur ek surakshit tareeke se kaam karna. Kahaani mein agla kadam: banane ka kram, aur plan par taale.

---

# EPISODE 4: Dependencies aur Safe Workflow

## Pehle Kaun, Phir Kaun (sirf kahaani)

Hall se pehle set of passages chahiye, aur usse pehle passages ka network. Builder ye kram plan se khud samajh leta hai: jab ek item doosre ka naam leta hai, to ek zanjeer ban jaati hai. Banana baayein se daayein, lautana ulta. Jo do item ek doosre par nirbhar nahi, wo saath saath bante hain. Kabhi ek kadi plan mein dikhti nahi, jaise "hall kaam shuru karne se pehle uske duty badge par permission letter lag jaaye". Aisi kadi haath se likhni padti hai. Ek "dekho, banao mat" wali line bhi hoti hai: jo pehle se maujud hai, jaise sabse naya photocopy ke liye taiyaar hall, use sirf dekho, apna mat banao. Aur plan par taale. "Is item ko kabhi galti se mat lautana", records office ke liye. "Naya pehle banao, purana baad mein." "Is khaane ka badlaav nazarandaaz karo, ise koi aur badalta hai." Phir surakshit aadatein: plan ko saaf karo aur jaancho, preview ko review karo, wahi preview banwao jo review hua, kabhi sirf ek kona mat banwao, builder ka edition pin karo, har item par maalik aur kaam ka label, aur plan mein koi password nahi. Aur aakhir mein Session 14 ka public set of passages: main gate, direction board, door guard aur ek hall, ek hi baar mein bana aur ulte kram mein wapas. Ab asli naam.

## Ab Asli Naam: Dependencies, Data Sources, lifecycle, Habits

Plan se bani zanjeer hai dependency graph, aur haath se likhi kadi depends_on. "Dekho, banao mat" hai data source. Taale hain lifecycle: prevent_destroy, create_before_destroy, ignore_changes. Review wala preview hi banwana hai plan -out, aur ek kona banwana -target. Aur passages ka poora set hai VPC, subnet, internet gateway, route table, security group aur instance.

## Dependency Graph

Instance banane se pehle subnet chahiye, aur subnet se pehle VPC. Terraform ye order khud tay karta hai, kyunki jab aap ek resource ka reference doosre mein dete ho, wo ek dependency graph banata hai. Aapko "pehle ye, phir wo" likhna nahi padta. Jo cheezein ek doosre par nirbhar nahi, wo ek saath banti hain, to apply tez hota hai. Aur hatate waqt ulta kram chalta hai: pehle instance, phir subnet, phir VPC. Ye Session 14 ka wahi kram hai jo cleanup mein hum haath se likhte the.

## Implicit, Explicit aur Data Source

Reference dene se implicit dependency banti hai: subnet_id = aws_subnet.public.id. Kabhi dependency code mein dikhti nahi, jaise IAM policy attach hone ke baad hi instance ka kaam shuru ho, to depends_on explicit likhte hain. Data source pehle se maujud cheez ki jaankari padhta hai, use banata nahi: data "aws_vpc" "default" default VPC dhoondhta hai, aur data "aws_ami" Session 10 ka latest AMI. Resource banata aur sambhalta hai, data source sirf padhta hai. Ye dono mix mat karo, aur data source mein filter itna saaf rakho ki ek hi jawab aaye.

## lifecycle

Kuch resources galti se bhi nahi hatne chahiye, jaise database. Unke lifecycle block mein prevent_destroy = true: ab terraform destroy ya replace wala koi bhi plan error dega. create_before_destroy naya pehle banata hai aur purana baad mein hatata hai, jo tab kaam aata hai jab downtime nahi chahiye. ignore_changes un fields ko chhod deta hai jinhe koi aur badalta hai, jaise Auto Scaling ki desired count. Ye niyam bhi code hain, isliye pull request mein dikhte hain. Aur ek aur: Terraform ko apply karne wale role ko bhi sirf zaroori ijaazat do, Session 9 ka least privilege.

## Surakshit Workflow ki Aadatein

Surakshit workflow ki aadatein. terraform fmt code saaf karta hai, terraform validate galtiyan pakadta hai. Plan ko pull request mein review karo. Production mein terraform plan -out=tfplan aur phir terraform apply tfplan, taaki jo review hua wahi lage. -target se bacho, kyunki wo state ko adhoora bana sakta hai. -auto-approve sirf pipeline mein, jahan pehle se review ho chuka ho. Provider aur Terraform ke versions pin karo. Har resource par tags, jaise Owner, Env aur Project, taaki cost aur maalik pata chale. Aur secrets code mein nahi: database password ke liye, jaise Session 13 mein, Secrets Manager ka managed option, taaki password state mein bhi na ho.

## Lab: Session 14 ka Public Subnet, Code Mein

Lab. Session 14 ka public subnet ab code mein likho. aws_vpc, 10.0.0.0/16. Ek public subnet, cidrsubnet(aws_vpc.main.cidr_block, 8, 1). Internet gateway. Route table jisme 0.0.0.0/0 gateway ki taraf jaaye, aur use subnet se aws_route_table_association se jodo. Ek security group, aur ek instance jisme public IP ho. Sab kuch references se jodo, aur tags merge se. terraform fmt, validate, plan: saat se das resources dikhne chahiye, kyunki security group ke har rule ko alag resource banao to das. Ek hi apply. Agar graphviz hai to terraform graph | dot -Tpng > graph.png se dependency ki tasveer dekho. Phir SSH karo. Aakhir mein terraform destroy: dekho ki cheezein ulte kram mein hatti hain. Ye wahi network hai jo Session 14 mein das se zyada click mein bana tha. Ab ek command mein banta aur hatta hai.

## Recap aur Bridge

Recap: Terraform ki neev. Ab code ko team ke liye taiyaar karte hain: modules, ek shared remote state jis par lock ho, aur Atithi ka poora AWS network ek hi code se. Agle session mein. Kahaani mein agla kadam: plan ke standard chapter, aur as-built map par taala.
