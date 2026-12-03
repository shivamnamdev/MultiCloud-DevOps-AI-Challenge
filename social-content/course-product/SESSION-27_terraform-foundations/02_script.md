# ✍️ 02: SCRIPT — SESSION-27: Terraform Foundations
### *DevOps with AI: Build, Ship, Fix — Original Hinglish Script (Faceless Production Edition)*
*Rules: 3s visual hook + promise + course story (Atithi Hotels) + hands-on lab in every episode + binge bridge. Topic map: `SYLLABUS_BLUEPRINT.md` (original wording). Story words: `ANALOGY_STORY.md` (version 2). Story scenes use story words only; real names come in a separate "Ab asli naam" scene; teaching and lab scenes use real names only.*

## 🎯 Production Metadata
- **Script ID:** `DEVOPS-S27`
- **Story version:** v2 (2026-12-03). Terraform and Ansible module roll-out.
- **Focus:** Infrastructure as Code (why, and where Terraform and OpenTofu sit), the workflow (`init`, `plan`, `apply`, `destroy`) and how to read a plan, HCL (blocks, providers and version constraints, resources, variables with types and validation, locals, outputs, `count` and `for_each`, functions such as `cidrsubnet`), credentials kept out of code, state (mapping, secrets, lock file, drift, `state` commands, `import`, `moved`), dependencies (implicit, `depends_on`), data sources, `lifecycle`, a safe working habit, the Session 14 public subnet built from code
- **Builds on:** Session 01 (the "halls can be photocopied" rule), Session 08 (EC2, security group), Session 09 (credentials, roles), Session 10 (AMI), Session 12 (S3), Session 14 (VPC, subnets, CIDR, route tables, internet gateway), Session 16 and 20 (review by pull request, state files and secrets must not enter Git)
- **Story position:** Zoom level 2, the landlord's campus, seen from head office. Atithi ab haath se halls book karna band karta hai. Halls aur passages ka **master plan** ek document mein likhta hai, landlord ke authorised builder se kehta hai "pehle sirf badlaav dikhao", phir banwata hai, aur ek **as-built map** rakhta hai ki asli mein kya bana.
- **Story words introduced:** master plan (Terraform code), authorised builder (provider), "pehle dikhao" (plan), banwao (apply), sab lautao (destroy), plan ke khaali khaane aur unki jaanch (variables, validation), plan ke andar ke chhote naam (locals), banne ke baad ke jawab (outputs), number se copies, naam se copies (`count`, `for_each`), as-built map (state), haath ka badlaav (drift), purane hall ko plan mein laana (import), naam badalne ka note (`moved`), banane ka kram (dependency graph), chhupi nirbharta (`depends_on`), "jo pehle se hai use dekho" (data source), plan par taale (`lifecycle`). Hall, passages, set of passages, main gate, direction boards, door guard, landlord, photocopy rule pichhle sessions se.
- **Lab project:** a local file the plan creates and destroys safely, then an EC2 instance and a security group from code, then the Session 14 public subnet (VPC, subnet, internet gateway, route table, security group, instance) written once and rebuilt on demand.
- **Cost rule (AWS):** every lab that creates real resources ends with `terraform destroy`, and a check in the console that nothing is left. Do not leave an Elastic IP, NAT gateway or instance behind. Never put credentials in the code or in Git.
- **Episodes:**
  - Episode 1: Console Clicking ka Ant: IaC aur Workflow
  - Episode 2: HCL: Terraform ki Bhasha
  - Episode 3: State aur Drift
  - Episode 4: Dependencies aur Safe Workflow

---

# 📺 EPISODE 1: Console Clicking ka Ant

### [00:00 – 01:55] Scene 1: "Staging Production Jaisa Kyun Nahi?" (sirf kahaani)
**[VISUAL: Two sets of halls and passages booked months apart by two people, each filling the landlord's forms by hand. One door guard has an extra rule; one hall is a smaller size. A fault appears only in production. Then the new way: a master plan document on the drawing table at head office; the landlord's authorised builder reads it. First the builder shows a preview: "+ book", "~ change in place", "- release", "-/+ release and book again (forces replacement)". Three questions written beside the preview. Only after a second person says yes does the builder build. One command later, everything is released. Side picture: for a one-day trial, booking by hand is fine; a landlord's own plan format works only with that landlord; one plan language works with every landlord, only the builder changes.]**

**(Voiceover):**
Atithi ke staging halls aur production halls haath se book hue the, landlord ke form bhar bhar ke, do alag logon ne, alag alag mahine mein. Ek door guard ki list mein ek niyam zyada hai, ek hall ka size chhota. Kharabi sirf production mein, aur koi nahi jaanta kyun. Is duniya ka ek hi jaadu hai: halls ki photocopy ho sakti hai. Par jab tak har baar koi insaan haath se form bharta hai, har copy thodi alag. Isliye head office ek master plan likhta hai: kaun se halls, kaun se passages, kaun se door guard. Landlord ka authorised builder plan padhta hai, aur pehle sirf dikhata hai ki kya hoga: kya book hoga, kya badlega, kya lautaya jaayega, aur kya lauta kar dobara book hoga. Us preview ko teen sawaalon se padho. Doosra insaan haan kahe, tabhi builder banata hai. Aur ek hukm mein sab wapas. Har kaam ke liye master plan zaroori nahi: ek din ka experiment haath se theek hai. Landlord ka apna plan format sirf usi landlord par chalta hai. Ek hi plan ki bhasha har landlord par, bas builder badalta hai. Ab asli naam.

### [01:55 – 02:15] Scene 2: Ab Asli Naam: IaC, Terraform, Provider, Plan
**[VISUAL: A decoder card: the master plan → Infrastructure as Code, here Terraform (or OpenTofu) files in HCL; the authorised builder → a provider (`aws`, `azurerm`, `google`); "show me first" → `terraform plan`; build → `terraform apply`; release everything → `terraform destroy`; "+ / ~ / - / -/+" → create, update in place, destroy, replace; the landlord's own format → CloudFormation (AWS only); fetching the builder → `terraform init`.]**

**(Voiceover):**
Master plan hai Infrastructure as Code, yahan Terraform. Authorised builder hai provider. "Pehle dikhao" hai `terraform plan`, banwao `apply`, aur sab lautao `destroy`. Builder ko bulana hai `terraform init`. Aur landlord ka apna format hai CloudFormation.

### [02:15 – 03:40] Scene 3: Infrastructure as Code
**[VISUAL: A list of benefits: repeatable, reviewable by pull request, history in Git, fast, self-documenting, easy to destroy. A map of tools: Terraform and OpenTofu (create resources across clouds), CloudFormation (AWS only), Ansible (configure what is inside a server).]**

**(Voiceover):**
Staging aur production haath se, console mein click karke, alag logon ne banaye, to dono thode alag nikalte hain. Infrastructure as Code, IaC, ka matlab hai ki infrastructure code mein likha hota hai. Faayde: repeatable, kyunki wahi code wahi infrastructure banata hai. Reviewable, kyunki badlaav pull request mein dikhta hai. History, kyunki Git mein har badlaav darj hai. Aur hatana bhi ek command ka kaam. Terraform HashiCorp ka tool hai jo AWS, Azure, GCP, Kubernetes aur hazaaron providers ke saath chalta hai. Uska ek open source fork OpenTofu bhi hai, jo lagbhag wahi kaam karta hai, aur license ki wajah se kuch teams use chunti hain. Terraform declarative hai: aap likhte ho kya chahiye, wo tay karta hai kaise. Resources banane ke liye Terraform, aur server ke andar ki setup ke liye Ansible, jo Session 29 mein hai.

### [03:40 – 04:45] Scene 4: Chaar Commands ka Workflow
**[VISUAL: A cycle: write the code → `terraform init` → `terraform plan` → `terraform apply` → `terraform destroy`. A plan showing `+ create`, `~ update in-place`, `- destroy`, and `-/+ destroy and then create replacement`.]**

**(Voiceover):**
Workflow chaar commands mein. `terraform init` providers ko download karta hai aur ek `.terraform` folder banata hai. `terraform plan` dikhata hai ki kya banega, badlega ya hatega, bina kuch kiye. `terraform apply` use asli mein lagu karta hai, aur ek baar "yes" poochta hai. `terraform destroy` sab hata deta hai. Plan sabse zaroori step hai. Usme `+` banega, `~` badlega, `-` hatega, aur `-/+` ka matlab hatao aur dobara banao, aur uske saath "forces replacement" likha hota hai. Agar aap `-/+` ya `-` par dhyaan na do, to production ka database bhi ja sakta hai. Isliye plan padhna ek kaushal hai, jise hum har lab mein abhyas karenge.

### [04:45 – 05:55] Scene 5: Plan Padhna: Teen Sawaal
**[VISUAL: A plan with highlighted lines. Three questions beside it. 1: "What is being destroyed or replaced?" 2: "Is anything changing that I did not touch?" 3: "Do the numbers at the bottom (add, change, destroy) match what I expected?" A red box on `Plan: 1 to add, 0 to change, 1 to destroy`.]**

**(Voiceover):**
Plan padhne ke liye teen sawaal. Ek: kya kuch hatega ya replace hoga? Do: kya koi aisi cheez badal rahi hai jise maine chhua hi nahi? Ye aksar drift ya kisi aur ke badlaav ka nishaan hota hai. Teen: neeche ka saransh, "Plan: x to add, y to change, z to destroy", kya mere andaaze se milta hai? Maan lo maine ek tag badla aur plan kehta hai "1 to add, 1 to destroy". To rukna, kyunki ek tag ki wajah se instance replace nahi hona chahiye. Aur production mein plan ko pull request mein padha jaata hai, aur apply tabhi hota hai jab ek doosra insaan haan kahe, jaise Session 17 se humne pipeline ke badlaav ke saath kiya.

### [05:55 – 07:05] Scene 6: Terraform Kab Nahi, aur Dusre Raaste
**[VISUAL: A decision card. Small, one-off, learning → console is fine. AWS only and deep integration → CloudFormation. Many clouds, many teams, reviewable → Terraform or OpenTofu. A remote run service shown as an option.]**

**(Voiceover):**
Har kaam ke liye Terraform zaroori nahi. Ek din ka experiment ho, jise kal hatana hai, to console theek hai, jaise humne Session 8 mein kiya. Agar aap sirf AWS mein ho aur AWS ke saath gehra jodna chahte ho, to CloudFormation bhi ek raasta hai. Terraform tab chamakta hai jab kai clouds, kai teams, aur review ki zaroorat ho, jaise Atithi mein. Wahi HCL AWS, Azure aur GCP par chalti hai, bas provider badalta hai. Aur ek aur option: Terraform ko ek service par chalana, jo state, lock aur plan ke comment sambhalti hai. Hum pehle ye seekhenge ki ye sab haath se kaise chalta hai, kyunki tool badal jaate hain, par vichar wahi rehta hai.

### [07:05 – 10:50] Scene 7: Lab: Bina Cloud ke Practice
**[VISUAL: `terraform version`. A `main.tf` using the `local` provider that writes `hello.txt`. `init`, `plan`, `apply`, then a change of content and a second plan with `~ update` or `-/+`, then `destroy`.]**

**(Voiceover):**
Is session ka ticket, ATITHI-027. Mrs. Mehta kehti hain: "Agar kal poora setup dobara banana pade to ek hi din mein ho jaye, bilkul waisa hi." Done when: plan mein dus cheezein add hoti dikhein, apply ke baad dobara plan karo to koi badlaav na ho, galat size mana ho jaye, haath ka badlaav plan mein dikhe, aur destroy sab hata de. Ant mein handover note likhna aur usme saaf likhna ki state abhi sirf aapke laptop par hai.

Lab. Terraform ko official docs ke steps se install karo aur `terraform version` chalao. Bina cloud ke practice ke liye:
```hcl
resource "local_file" "hello" {
  filename = "${path.module}/hello.txt"
  content  = "Hello, Atithi"
}
```
`terraform init`, `terraform plan`, `terraform apply`. File ban gayi. Ab content badlo aur `plan` padho: kya `~` dikha ya `-/+`? Ek aur step: file ko haath se hata do aur `plan` dobara chalao. Terraform kehega ki ek aur banani hai. Aakhir mein `terraform destroy`. Ye bina kisi risk ke poora workflow hai, aur plan padhne ki pehli practice.

### [10:50 – 11:10] Scene 8: Recap aur Bridge
**[VISUAL: A card: "IaC = repeatable, reviewable, versioned · init / plan / apply / destroy · plan symbols + ~ - -/+ · three questions before every apply".]**

**(Voiceover):**
Recap: IaC, workflow aur plan padhna. Ab Terraform ki bhasha: HCL. Kahaani mein agla kadam: master plan ki bhasha, uske khaali khaane aur uske jawab.

---

# 📺 EPISODE 2: HCL

### [00:00 – 01:55] Scene 1: Bees Line, Ek Hall (sirf kahaani)
**[VISUAL: A twenty-line page of the master plan that books one hall and its door guard; after building, the landlord's screen shows both, labelled "atithi-web". The page has parts: which builder and which of its editions to accept; each item to book, with a kind and a short name; blanks to fill (hall size), each with a type, a note and a check that refuses a size not on the list; a "hide on screen" mark that still writes the value in the as-built map; the plan's own short names (a set of labels used everywhere); answers printed after building (the hall's road address). Copies: "two of these" by number, or one per name ("22", "80"). A warning: remove the middle copy of a numbered list and every later copy shifts. A choice written in the plan: "production mein bada hall, baaki mein chhota". A small scratch window to try a line of the plan and see the answer at once.]**

**(Voiceover):**
Master plan ke ek panne par bees line, aur ek hall aur uska door guard taiyaar. Session 8 mein yahi kaam landlord ke form par das click se hua tha. Ab ye likha hua hai. Panne ke hisse. Kaun sa builder, aur uske kaun se editions maanne hain. Har item jo book karna hai, uski kism aur ek chhota naam. Khaali khaane, jaise hall ka size, har ek ki kism, ek note, aur ek jaanch jo list se bahar ka size mana kar de. Kisi khaane par "screen par mat dikhao" ka nishaan, par yaad rakho, value as-built map mein phir bhi likhi jaati hai. Plan ke apne chhote naam, jaise labels ka ek set jo har jagah lagta hai. Aur banne ke baad ke jawab, jaise hall ka road address. Copies do tarah se: number se, "aise do", ya naam se, ek har naam ke liye. Number wali list ke beech ki copy hatao, to baad ki saari copies khisak jaati hain. Plan mein faisla bhi likh sakte ho: "production mein bada hall, baaki mein chhota". Aur ek chhoti khidki, jahan plan ki ek line likh kar turant jawab dekho. Ab asli naam.

### [01:55 – 02:25] Scene 2: Ab Asli Naam: Blocks of HCL
**[VISUAL: A decoder card: the builder and its editions → the `terraform` block, `required_providers`, version constraint `~>`; an item to book → a `resource "TYPE" "NAME"` block; blanks to fill → `variable` with `type`, `description`, `default`, `validation`; "hide on screen" → `sensitive = true` (still stored in state); the plan's short names → `locals`; answers after building → `output`; copies by number / by name → `count` / `for_each`; the choice → a conditional expression; the scratch window → `terraform console`.]**

**(Voiceover):**
Builder aur uske editions hain `terraform` block aur `required_providers`. Book hone wala item hai `resource`. Khaali khaane hain `variable`, aur jaanch `validation`. "Screen par mat dikhao" hai `sensitive`. Chhote naam hain `locals`, aur jawab `output`. Number aur naam ki copies hain `count` aur `for_each`, aur scratch khidki `terraform console`.

### [02:25 – 03:10] Scene 3: Bees Line, Ek Instance
**[VISUAL: A twenty-line Terraform file creating a security group and an instance. After `apply`, the AWS console shows both, tagged `Name: atithi-web`.]**

**(Voiceover):**
Bees line ki ek file, aur ek EC2 instance aur ek security group taiyaar. Session 8 mein humne wahi launch form ke das click kiye the. Ab wo likha hua hai. Terraform ki bhasha HCL hai, jo JSON se zyada padhne layak aur YAML se zyada saaf hai. Aaj hum uske chaar building blocks seekhte hain: provider, resource, variable aur output. Aur teen aur chhoti cheezein jo roz kaam aati hain: locals, count aur for_each.

### [03:10 – 04:25] Scene 4: Provider aur Resource
**[VISUAL: A `terraform` block with `required_version` and `required_providers` (aws, version constraint). A `provider "aws" { region = var.region }`. A `resource "aws_instance" "web"` with its parts labelled: block type, resource type, local name, arguments.]**

**(Voiceover):**
`terraform` block mein Terraform ka version aur required providers, aur unke version constraints, jaise `~> 5.0`, jiska matlab 5 ke andar ke naye versions, par agle major version nahi. Provider docs mein dekho ki aapke time par kaun sa major version chalta hai: AWS provider ab 6 par hai, aur ye lab 5 aur 6 dono par chala. `provider "aws"` mein region jaise settings. Credentials code mein nahi, kabhi nahi. Wo environment variables, ek profile, ya ek IAM role se aate hain, jaise Session 9 mein. `resource` block ka format: `resource "TYPE" "NAME" { ... }`, jaise `resource "aws_instance" "web"`. Type batata hai kya banana hai, name sirf Terraform ke andar ka label, aur andar arguments, jaise `instance_type`. Doosre resource ka reference aise: `aws_security_group.web.id`.

### [04:25 – 05:40] Scene 5: Variable, Local aur Output
**[VISUAL: `variable "instance_type" { type = string  default = "t3.micro"  description = "Instance size" }`. A `validation` block rejecting a bad value. `locals { tags = { Owner = "atithi", Env = var.env } }`. `output "public_ip" { value = aws_instance.web.public_ip }`. A `sensitive = true` variable.]**

**(Voiceover):**
Variable code ke inputs hain. Har variable ka `type`, `description` aur kabhi `default`. `validation` block galat input pakadta hai, jaise instance type ki list se bahar. `sensitive = true` log aur plan mein value chhupata hai, par ek dhyaan: wo state mein phir bhi hoti hai, jo hum agle episode mein dekhenge. Values `terraform.tfvars` file, `-var` flag, ya `TF_VAR_naam` environment variable se aati hain. Locals code ke andar ke naam hain, jaise saari tags ek jagah. Output wo cheezein jo apply ke baad dikhani hain, jaise public IP, aur `terraform output` se baad mein bhi mil jaati hain. Aur Session 14 yaad rakho: `cidrsubnet("10.0.0.0/16", 8, 1)` ek function hai jo `10.0.1.0/24` nikaal deta hai, to subnet ka hisaab Terraform khud karta hai.

### [05:40 – 06:55] Scene 6: count aur for_each
**[VISUAL: Three security group rules written by hand versus one block with `for_each = toset(var.ports)`. A subnet list built with `count = 2`. A warning: removing the middle item of a `count` list shifts everything after it, while `for_each` keeps the names.]**

**(Voiceover):**
Ek hi cheez kai baar chahiye ho to count ya for_each. `count = 2` do copy banata hai, aur `count.index` se har ek ka number. `for_each = toset(var.ports)` ek ek value ke liye ek copy banata hai, aur har ek ka naam us value se bandh jaata hai. Fark ye hai ki `count` mein list ke beech ki cheez hatao, to uske baad ki saari cheezein ek number khisak jaati hain. Plan mein un par badlaav dikhta hai, aur jis field ko badalne se resource dobara banta hai, wo hatkar dobara bhi banta hai. `for_each` mein sirf wohi hatega jo aapne hataya. Isliye aksar for_each behtar hai. Aur ek aur function: `merge(local.tags, { Name = "web" })` do maps ko jod deta hai.

### [06:55 – 07:55] Scene 7: Expression aur Condition
**[VISUAL: A conditional `instance_type = var.env == "prod" ? "t3.medium" : "t3.micro"`. A `for` expression building a map of subnet names to IDs. `terraform console` evaluating `cidrsubnet("10.0.0.0/16", 8, 2)` and printing `10.0.2.0/24`.]**

**(Voiceover):**
Code mein thodi soch bhi likhi jaati hai. Condition: `var.env == "prod" ? "t3.medium" : "t3.micro"`, yaani production mein bada, baaki mein chhota. `for` expression: ek list se naya map banana, jaise subnet ke naam se unka ID. Aur functions: `cidrsubnet`, `merge`, `lookup`, `length`, `format`. In sab ko aazmane ke liye `terraform console`: ek chhoti shell jahan aap expression likhkar turant jawab dekhte ho, jaise `cidrsubnet("10.0.0.0/16", 8, 2)` ka jawab `10.0.2.0/24`. Seedha niyam: expression ko saral rakho. Agar ek line samajhne mein ek minute lage, to use locals mein todo ya naam do, kyunki ye bhi code hai jise koi aur review karega.

### [07:55 – 10:55] Scene 8: Lab: Instance aur Security Group
**[VISUAL: A project with `main.tf`, `variables.tf`, `outputs.tf`, `terraform.tfvars`. A data source for the latest Ubuntu AMI, an `aws_security_group` allowing port 22 from my IP and port 80 from anywhere, and an `aws_instance`. `plan`, `apply`, the public IP in the output, `curl` or SSH, then `destroy`.]**

**(Voiceover):**
Lab. Teen file banao: `main.tf`, `variables.tf`, `outputs.tf`. Provider aur region ek variable se. Ek `aws_security_group`: port 22 sirf aapke IP se, jo ek variable ho, aur port 80 sabse. Ek `aws_instance` jo us security group se jude, chhota size, aur tags `merge` se. Ubuntu ka latest AMI ek data source se dhoondho. `terraform fmt`, `validate`, `plan`, aur plan ko teen sawaalon se padho. Phir `apply`, aur output mein public IP se SSH karo. Credentials ke liye `AWS_PROFILE` ya environment, code mein nahi. Aakhir mein `terraform destroy` aur console mein check karo ki instance aur security group dono gaye.

### [10:55 – 11:15] Scene 9: Recap aur Bridge
**[VISUAL: A card: "provider · resource TYPE NAME · variable (type, validation, sensitive) · local · output · count vs for_each · credentials from env or role, never code".]**

**(Voiceover):**
Recap: HCL ke blocks. Ab ek chhupi hui cheez: Terraform ko kaise pata hai ki usne kya banaya hai? Iska jawab state hai. Kahaani mein agla kadam: as-built map, aur haath ka badlaav.

---

# 📺 EPISODE 3: State aur Drift

### [00:00 – 02:15] Scene 1: Builder ko Kaise Yaad Hai (sirf kahaani)
**[VISUAL: The master plan on the left, the real halls on the right, and the as-built map in the middle linking each item of the plan to a real booking number. Building twice changes nothing: "No changes". Three dangers: the map writes a password in plain words, even one marked "hide on screen"; a lost map makes the builder forget its halls and try to book everything again; two people building at once tear the map. Someone changes a door guard's list by hand at the landlord's office; the next preview shows the builder will put it back. Two answers: undo the hand change, or write it into the plan by review. An old hall booked by hand is brought into the plan by its booking number; the preview should then show nothing to change. An item renamed in the plan would be released and booked again, unless a "naam badla" note is added. A sign: "map ko haath se mat likho". Last, the map kept like a key cabinet: off the laptop, locked, few hands.]**

**(Voiceover):**
Builder ne ek hall banaya. Dobara "banao" kaho, to doosra hall kyun nahi banta? Kyunki builder ek as-built map rakhta hai. Usme likha hai ki plan ka har item asli duniya ki kaun si booking hai. Preview banate waqt builder plan, map aur asli duniya, teeno ko milata hai. Isliye map builder ki yaadashta hai. Par isme khatre bhi hain. Ek: map mein password saaf likha ho sakta hai, chahe khaane par "screen par mat dikhao" laga ho. Do: map kho gaya, to builder bhool jaata hai ki kya banaya tha, aur sab dobara book karne chalta hai. Teen: do log ek saath banwayein, to map phat sakta hai. Phir haath ka badlaav: kisi ne landlord ke office jaakar door guard ki list badal di. Agla preview dikhata hai ki builder use wapas plan jaisa kar dega. Ya to haath ka badlaav mitao, ya use review ke saath plan mein likho. Ek purana hall jo haath se book hua tha, uske booking number se plan mein laaya ja sakta hai, aur uske baad preview mein kuch badlaav nahi dikhna chahiye. Plan mein kisi item ka naam badla, to builder use lauta kar naya book karega, jab tak ek "naam badla" note na ho. Map ko kabhi haath se mat likho. Aur map ko key cabinet ki tarah rakho: laptop se door, taale mein, kam haathon mein. Ab asli naam.

### [02:15 – 02:40] Scene 2: Ab Asli Naam: State, Drift, Import, moved
**[VISUAL: A decoder card: the as-built map → the state file `terraform.tfstate`; a plan item to a booking number → resource address to real ID (`aws_instance.web` → `i-0abc...`); password in plain words → secrets stored in state; lost map → lost state; torn map → concurrent applies without locking; the hand change → drift; "put it back" → `terraform apply`; bringing an old hall in → `import` block or `terraform import`; the "naam badla" note → a `moved` block or `terraform state mv`; keeping it like a key cabinet → a remote backend with encryption and access control (Session 28).]**

**(Voiceover):**
As-built map hai state file, `terraform.tfstate`. Haath ka badlaav hai drift. Purana hall plan mein laana hai `import`, aur "naam badla" note hai `moved` block. Map ko key cabinet ki tarah rakhna hai remote backend, jo agle session mein hai.

### [02:40 – 03:25] Scene 3: Terraform ko Kaise Pata
**[VISUAL: The code on the left, real resources on the right, and a file `terraform.tfstate` in the middle mapping each resource block to a real ID. A second `apply` shows "No changes".]**

**(Voiceover):**
Aapne ek instance banaya. Dobara `terraform apply` karte ho, to wo doosra instance kyun nahi banata? Kyunki Terraform ek state file rakhta hai. Usme likha hai ki code ka har resource asli duniya ki kaun si cheez hai: `aws_instance.web` ka matlab `i-0abc...`. Plan chalate waqt Terraform code, state aur asli duniya teeno ko milata hai. Isliye state Terraform ki yaadashta hai, aur use samajhna sabse zaroori cheezon mein se ek hai.

### [03:25 – 04:30] Scene 4: State ke Khatre
**[VISUAL: Three jobs of state: mapping, dependency metadata, performance. Three dangers: secrets in plain text inside the file, a lost file means Terraform forgets its resources, two people applying at the same time corrupt it.]**

**(Voiceover):**
State teen kaam karti hai: code aur asli resources ka mapping, dependencies ki jaankari, aur performance. Par khatre bhi hain. Ek: state mein sensitive values, jaise database ka password, plain text mein ho sakti hain, chahe aapne `sensitive = true` likha ho. Isliye state ko Git mein kabhi commit mat karo, jaise Session 20 ka secrets wala sabak. Do: state kho jaye to Terraform bhool jaata hai ki kya banaya tha, aur dobara sab banane ki koshish karega. Teen: do log ek saath apply karein to state bigad sakti hai. Isliye team ke saath state ko remote backend mein, versioning aur locking ke saath rakhte hain, jo agle session mein hai.

### [04:30 – 05:35] Scene 5: Drift
**[VISUAL: An engineer changes a security group rule in the console. `terraform plan` shows `~ update in-place` for the rule. A choice: bring the code back as truth with `apply`, or update the code to match the change.]**

**(Voiceover):**
Agar koi console mein jaakar resource badal de, to asli duniya aur state alag ho jaate hain. Isko drift kehte hain. `terraform plan` ise pakad leta hai: wo dikhata hai ki wapas code jaisa kar dega. Ab do raaste. Agar console wala badlaav galat tha, to `apply` use mita dega. Agar sahi tha, to code ko badlo, pull request se, aur phir apply. Seedha niyam: jo cheez Terraform se bani hai, use console se mat badlo. Kabhi emergency mein badalna pade, to turant code mein wahi badlaav likho. Nahi to agle apply par wo badlaav chupchap mit jaayega, aur kisi ko pata bhi nahi chalega kyun.

### [05:35 – 06:45] Scene 6: State ke Commands aur Import
**[VISUAL: Commands. `terraform state list`, `terraform state show aws_instance.web`, `terraform plan -refresh-only`, `terraform state mv`, `terraform state rm`. An `import { to = aws_s3_bucket.photos  id = "atithi-photos-123" }` block. A `moved { from = aws_instance.web  to = aws_instance.app }` block.]**

**(Voiceover):**
State ko dekhne ke liye `terraform state list` aur `terraform state show aws_instance.web`. `terraform plan -refresh-only` sirf state ko asli duniya ke hisaab se update dikhata hai, bina kuch badle. Ek purani cheez, jo haath se bani thi, ab code mein laani ho, to import: ek `import` block jisme `to` aur asli `id`, ya purani command `terraform import`. Import ke baad plan mein koi badlaav nahi dikhna chahiye, nahi to code asli cheez se milta nahi. Ek aur jaal: kisi resource ka naam badal do, to Terraform use hatakar naya banayega. Isse bachne ke liye `moved` block ya `terraform state mv`. State ko haath se edit mat karo, aur `state rm` jaisi commands bahut sochkar.

### [06:45 – 07:50] Scene 7: Secret ko State se Door Rakho
**[VISUAL: A database definition with a `password` argument in plain text that appears in the state file. Two safer paths: the cloud's managed password option that never passes through the plan, and a reference to a secret read at run time. A caution on `sensitive = true`: hides output, not the state.]**

**(Voiceover):**
State mein secret ka sabse aam raasta database ka password hai. Agar code mein `password = "..."` likha, to wo state mein plain text mein jaayega, aur `sensitive = true` sirf screen par chhupata hai. Do behtar raaste. Ek: cloud ka managed password option, jaise RDS ka, jisme password Secrets Manager mein khud banta hai aur Terraform ke paas kabhi aata hi nahi. Do: password ko ek secret store mein rakho aur code mein sirf uska naam. Aur ek aur niyam: state ko credentials jaisa sensitive samjho, yaani use ek remote backend mein, encryption aur kam logon ki pahunch ke saath rakho. Jo secret kabhi state mein gaya, use badal do.

### [07:50 – 11:00] Scene 8: Lab: State Dekho aur Drift Banao
**[VISUAL: After `apply`, `terraform state list`, `terraform state show`. A tag changed by hand in the console. `terraform plan` shows the drift. `.gitignore` with `*.tfstate`, `*.tfstate.*`, `.terraform/`. `.terraform.lock.hcl` committed.]**

**(Voiceover):**
Lab. Pichhle lab ka instance dobara banao. `terraform state list`, aur `terraform state show aws_instance.web`. `terraform.tfstate` ko sirf padho, haath se edit mat karo, aur dekho ki usme kya kya likha hai: ID, AMI, IP, aur agar koi password variable ho to wo bhi. Ab console mein jaakar instance ka ek tag badal do, aur `terraform plan` chalao: drift dikhega. `apply` se wapas code jaisa hoga. Phir resource ka local name badlo, `web` se `app`, aur plan padho: ek destroy aur ek create, `1 to add, 1 to destroy`. Ek `moved` block lagao aur plan phir dekho: ab koi replace nahi. Repo ke `.gitignore` mein `*.tfstate`, `*.tfstate.*` aur `.terraform/` daalo, aur `.terraform.lock.hcl` commit karo, taaki provider versions tay rahein.

### [11:00 – 11:20] Scene 9: Recap aur Bridge
**[VISUAL: A card: "state = mapping + secrets · never in Git · drift: console change shows up in plan · import brings old resources in · rename needs `moved` · lock file in Git".]**

**(Voiceover):**
Recap: state, drift, import aur moved. Ab dependencies, data sources, aur ek surakshit tareeke se kaam karna. Kahaani mein agla kadam: banane ka kram, aur plan par taale.

---

# 📺 EPISODE 4: Dependencies aur Safe Workflow

### [00:00 – 02:15] Scene 1: Pehle Kaun, Phir Kaun (sirf kahaani)
**[VISUAL: A chain drawn by the builder from the plan itself: the network of passages → a set of passages → a door guard → a hall. Building runs left to right, releasing runs right to left; two items that do not need each other are built side by side. One link that the plan cannot see ("the hall's duty badge must carry its letter before the hall starts work") is written down by hand. A "dekho, banao mat" line: look up something that already exists, such as the newest set-up hall ready to photocopy, without owning it. Locks in the plan: "is item ko kabhi galti se mat lautana" (the records office), "naya pehle banao, purana baad mein", "is khaane ke badlaav ko nazarandaaz karo, koi aur badalta hai". Safe habits on a card: tidy and check the plan, review the preview, build exactly the preview that was reviewed, never build just one corner, pin the builder's edition, label every item with owner and purpose, no passwords in the plan. Then the Session 14 public set of passages, with its main gate, direction board, door guard and one hall, built in one go and released in reverse.]**

**(Voiceover):**
Hall se pehle set of passages chahiye, aur usse pehle passages ka network. Builder ye kram plan se khud samajh leta hai: jab ek item doosre ka naam leta hai, to ek zanjeer ban jaati hai. Banana baayein se daayein, lautana ulta. Jo do item ek doosre par nirbhar nahi, wo saath saath bante hain. Kabhi ek kadi plan mein dikhti nahi, jaise "hall kaam shuru karne se pehle uske duty badge par permission letter lag jaaye". Aisi kadi haath se likhni padti hai. Ek "dekho, banao mat" wali line bhi hoti hai: jo pehle se maujud hai, jaise sabse naya photocopy ke liye taiyaar hall, use sirf dekho, apna mat banao. Aur plan par taale. "Is item ko kabhi galti se mat lautana", records office ke liye. "Naya pehle banao, purana baad mein." "Is khaane ka badlaav nazarandaaz karo, ise koi aur badalta hai." Phir surakshit aadatein: plan ko saaf karo aur jaancho, preview ko review karo, wahi preview banwao jo review hua, kabhi sirf ek kona mat banwao, builder ka edition pin karo, har item par maalik aur kaam ka label, aur plan mein koi password nahi. Aur aakhir mein Session 14 ka public set of passages: main gate, direction board, door guard aur ek hall, ek hi baar mein bana aur ulte kram mein wapas. Ab asli naam.

### [02:15 – 02:45] Scene 2: Ab Asli Naam: Dependencies, Data Sources, lifecycle, Habits
**[VISUAL: A decoder card: the chain from the plan → the dependency graph built from references; a link written by hand → `depends_on`; "dekho, banao mat" → a `data` source; never release by accident → `lifecycle { prevent_destroy = true }`; new first, old after → `create_before_destroy`; ignore a field someone else changes → `ignore_changes`; tidy and check → `terraform fmt`, `validate`; build exactly the reviewed preview → `plan -out` then `apply` that file; never one corner → avoid `-target`; the passages, set of passages, main gate, direction board, door guard, hall → VPC, subnet, internet gateway, route table, security group, EC2 instance.]**

**(Voiceover):**
Plan se bani zanjeer hai dependency graph, aur haath se likhi kadi `depends_on`. "Dekho, banao mat" hai data source. Taale hain `lifecycle`: `prevent_destroy`, `create_before_destroy`, `ignore_changes`. Review wala preview hi banwana hai `plan -out`, aur ek kona banwana `-target`. Aur passages ka poora set hai VPC, subnet, internet gateway, route table, security group aur instance.

### [02:45 – 03:40] Scene 3: Dependency Graph
**[VISUAL: A graph: VPC → subnet → security group → instance. Terraform creates from left to right and destroys in reverse. Two independent branches built side by side.]**

**(Voiceover):**
Instance banane se pehle subnet chahiye, aur subnet se pehle VPC. Terraform ye order khud tay karta hai, kyunki jab aap ek resource ka reference doosre mein dete ho, wo ek dependency graph banata hai. Aapko "pehle ye, phir wo" likhna nahi padta. Jo cheezein ek doosre par nirbhar nahi, wo ek saath banti hain, to apply tez hota hai. Aur hatate waqt ulta kram chalta hai: pehle instance, phir subnet, phir VPC. Ye Session 14 ka wahi kram hai jo cleanup mein hum haath se likhte the.

### [03:40 – 04:35] Scene 4: Implicit, Explicit aur Data Source
**[VISUAL: `subnet_id = aws_subnet.public.id` (implicit). `depends_on = [aws_iam_role_policy.app]` (explicit). A data source `data "aws_vpc" "default" { default = true }` reading an existing item, and a note "resource creates and owns; data only reads".]**

**(Voiceover):**
Reference dene se implicit dependency banti hai: `subnet_id = aws_subnet.public.id`. Kabhi dependency code mein dikhti nahi, jaise IAM policy attach hone ke baad hi instance ka kaam shuru ho, to `depends_on` explicit likhte hain. Data source pehle se maujud cheez ki jaankari padhta hai, use banata nahi: `data "aws_vpc" "default"` default VPC dhoondhta hai, aur `data "aws_ami"` Session 10 ka latest AMI. Resource banata aur sambhalta hai, data source sirf padhta hai. Ye dono mix mat karo, aur data source mein filter itna saaf rakho ki ek hi jawab aaye.

### [04:35 – 05:35] Scene 5: lifecycle
**[VISUAL: A resource with `lifecycle { prevent_destroy = true }` and a plan that refuses. Other options: `create_before_destroy`, `ignore_changes = [tags]`, `replace_triggered_by`. A database icon marked "never by accident".]**

**(Voiceover):**
Kuch resources galti se bhi nahi hatne chahiye, jaise database. Unke `lifecycle` block mein `prevent_destroy = true`: ab `terraform destroy` ya replace wala koi bhi plan error dega. `create_before_destroy` naya pehle banata hai aur purana baad mein hatata hai, jo tab kaam aata hai jab downtime nahi chahiye. `ignore_changes` un fields ko chhod deta hai jinhe koi aur badalta hai, jaise Auto Scaling ki desired count. Ye niyam bhi code hain, isliye pull request mein dikhte hain. Aur ek aur: Terraform ko apply karne wale role ko bhi sirf zaroori ijaazat do, Session 9 ka least privilege.

### [05:35 – 06:40] Scene 6: Surakshit Workflow ki Aadatein
**[VISUAL: A checklist: `terraform fmt`, `terraform validate`, plan reviewed in a pull request, `plan -out` then `apply` of that exact plan, avoid `-target`, pin provider and Terraform versions, tags on everything, no secrets in code.]**

**(Voiceover):**
Surakshit workflow ki aadatein. `terraform fmt` code saaf karta hai, `terraform validate` galtiyan pakadta hai. Plan ko pull request mein review karo. Production mein `terraform plan -out=tfplan` aur phir `terraform apply tfplan`, taaki jo review hua wahi lage. `-target` se bacho, kyunki wo state ko adhoora bana sakta hai. `-auto-approve` sirf pipeline mein, jahan pehle se review ho chuka ho. Provider aur Terraform ke versions pin karo. Har resource par tags, jaise `Owner`, `Env` aur `Project`, taaki cost aur maalik pata chale. Aur secrets code mein nahi: database password ke liye, jaise Session 13 mein, Secrets Manager ka managed option, taaki password state mein bhi na ho.

### [06:40 – 10:00] Scene 7: Lab: Session 14 ka Public Subnet, Code Mein
**[VISUAL: A project with a VPC, a public subnet from `cidrsubnet`, an internet gateway, a route table with `0.0.0.0/0 → igw` and an association, a security group, and an EC2 instance. `terraform graph | dot -Tpng` showing the dependency picture. `plan`, `apply`, SSH, then `destroy` removing things in reverse.]**

**(Voiceover):**
Lab. Session 14 ka public subnet ab code mein likho. `aws_vpc`, `10.0.0.0/16`. Ek public subnet, `cidrsubnet(aws_vpc.main.cidr_block, 8, 1)`. Internet gateway. Route table jisme `0.0.0.0/0` gateway ki taraf jaaye, aur use subnet se `aws_route_table_association` se jodo. Ek security group, aur ek instance jisme public IP ho. Sab kuch references se jodo, aur tags `merge` se. `terraform fmt`, `validate`, `plan`: saat se das resources dikhne chahiye, kyunki security group ke har rule ko alag resource banao to das. Ek hi `apply`. Agar `graphviz` hai to `terraform graph | dot -Tpng > graph.png` se dependency ki tasveer dekho. Phir SSH karo. Aakhir mein `terraform destroy`: dekho ki cheezein ulte kram mein hatti hain. Ye wahi network hai jo Session 14 mein das se zyada click mein bana tha. Ab ek command mein banta aur hatta hai.

### [10:00 – 10:30] Scene 8: Recap aur Bridge
**[VISUAL: A card: "references = dependencies · depends_on when hidden · data reads, resource owns · lifecycle prevent_destroy · plan -out then apply that plan · tags, pins, no secrets in code".]**

**(Voiceover):**
Recap: Terraform ki neev. Ab code ko team ke liye taiyaar karte hain: modules, ek shared remote state jis par lock ho, aur Atithi ka poora AWS network ek hi code se. Agle session mein. Kahaani mein agla kadam: plan ke standard chapter, aur as-built map par taala.

---

# 📎 Student handout: Session 27 cheat sheet
*Not spoken. Shown on screen at the end, or given as a download.*

| Cheez | Yaad rakho |
|---|---|
| IaC | Repeatable, reviewable, versioned, ek command mein banao aur hatao |
| Terraform / OpenTofu | Banane ke liye; andar ki setup ke liye Ansible |
| Workflow | `init`, `plan`, `apply`, `destroy` |
| Plan symbols | `+` banega, `~` badlega, `-` hatega, `-/+` replace |
| Plan ke teen sawaal | Kya hatega? Kuch anjaana badla? Ginti andaaze se milti hai? |
| Provider | `required_providers`, version constraint `~>`; credentials env, profile ya role |
| Resource | `resource "TYPE" "NAME"`; reference `type.name.attr` |
| Variable | `type`, `description`, `default`, `validation`, `sensitive`; tfvars, `-var`, `TF_VAR_` |
| Locals, outputs | Code ke andar ke naam; apply ke baad ke jawab |
| count vs for_each | `count` mein beech ka hatana sab khiskata hai; `for_each` naam se bandha |
| State | Mapping + secrets; Git mein nahi; lost = bhool gaya |
| Drift | Console badlaav plan mein dikhta hai; code mein likho ya apply se mitao |
| State commands | `state list`, `state show`, `plan -refresh-only`, `state mv`, `import`, `moved` |
| Lock file | `.terraform.lock.hcl` commit karo |
| Dependencies | Reference = implicit; `depends_on` = explicit; data source sirf padhta hai |
| lifecycle | `prevent_destroy`, `create_before_destroy`, `ignore_changes` |
| Workflow aadatein | `fmt`, `validate`, `plan -out`, no `-target`, pins, tags, secrets bahar |
| Safai | `terraform destroy`, console mein check |

**Kahaani se asli naam (notebook ke liye):**

| Kahaani | Asli naam |
|---|---|
| Master plan | Terraform code (HCL) |
| Authorised builder, use bulana | Provider, `terraform init` |
| "Pehle dikhao", banwao, sab lautao | `plan`, `apply`, `destroy` |
| Landlord ka apna format | CloudFormation |
| Khaali khaane, unki jaanch, "screen par mat dikhao" | `variable`, `validation`, `sensitive` |
| Plan ke chhote naam, banne ke baad ke jawab | `locals`, `output` |
| Number se copies, naam se copies | `count`, `for_each` |
| Scratch khidki | `terraform console` |
| As-built map | State file |
| Haath ka badlaav | Drift |
| Purana hall plan mein laana, "naam badla" note | `import`, `moved` |
| Plan se bani zanjeer, haath se likhi kadi | Dependency graph, `depends_on` |
| "Dekho, banao mat" | Data source |
| Plan par taale | `lifecycle` |
| Passages ka network, set of passages, main gate, direction board, door guard, hall | VPC, subnet, internet gateway, route table, security group, EC2 instance |
