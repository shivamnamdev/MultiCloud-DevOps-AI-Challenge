# ✍️ 02: SCRIPT — SESSION-08: AWS & EC2 Basics
### *DevOps with AI: Build, Ship, Fix — Original Hinglish Script (Faceless Production Edition)*
*Rules: 3s visual hook + promise + course story (Atithi Hotels) + hands-on lab in every episode + binge bridge. Topic map: `SYLLABUS_BLUEPRINT.md` (original wording). Story words: `ANALOGY_STORY.md` (version 2). Story scenes use story words only; real names come in a separate "Ab asli naam" scene; teaching and lab scenes use real names only.*

## 🎯 Production Metadata
- **Script ID:** `DEVOPS-S08`
- **Story version:** v2 (2026-12-03). AWS module roll-out.
- **Focus:** AWS account safety (root user, MFA, budget alert), Regions, Availability Zones and edge locations, launching an EC2 instance (AMI, instance type, key pair, security group), SSH, user data, instance metadata (IMDSv2), instance states and cost hygiene
- **Story position:** Zoom level 2, the landlord's campus. Atithi Hotels landlord ke saath account kholta hai aur apna pehla hall khud book karta hai.
- **Story words introduced:** landlord ka office (AWS account and console), owner jisne landlord ke saath dastakhat kiye (root user), doosra taala (MFA), meter aur budget ki ghanti (billing, budget alert), sheher (Region), campus (Availability Zone), pickup counters (edge locations), booked hall (EC2 instance), hall ka size aur kaam (instance type), set-up hall jiski photocopy ho sake (AMI), hall ke darwaze ki chaabi (key pair), hall ke darwaze ka guard (security group), booking ke tareeke (On-Demand, Savings Plan, Spot, Dedicated Host), pehli opening par di gayi parchi (user data), hall ke andar ka info board (instance metadata), hall band karna aur chhod dena (stop, terminate). Event team (OS), floor (physical server) aur soundproof walls (hypervisor) pehle se.
- **Lab project:** the first EC2 instance serves the Atithi booking page. The homepage content is the one-line page from Session 16; if students have not reached it, any one-line page works.
- **Cost rule for every lab:** the session ends with deleting what was created. Free-tier rules differ by account and date, so students read what their own billing page shows.
- **Episodes:**
  - Episode 1: AWS Account: Root, MFA, Billing Alert aur Shared Responsibility
  - Episode 2: Region, Availability Zone aur Edge
  - Episode 3: Pehla EC2 Instance: AMI, Instance Type, Key Pair aur Security Group
  - Episode 4: User Data, Metadata, Instance States aur Safai

---

# 📺 EPISODE 1: AWS Account

### [00:00 – 01:40] Scene 1: Bhoola Hua Hall, Bada Bill (sirf kahaani)
**[VISUAL: The landlord's city skyline. Atithi signs up at the landlord's office. A student books a huge ballroom-sized hall "just to try", walks away, and forgets it. A calendar flips through a month; a bill counter climbs. Then the right start: the owner's key goes into a vault with a second lock; daily staff get limited badges; a meter on the wall rings a bell at 80 percent of the monthly budget. Last, a hall cut in half: below the line, the landlord's campus, buildings, floors and soundproof walls; above it, the event team's updates, the door guard's list, Atithi's staff accounts and the guests' data.]**

**(Voiceover):**
Ab tak hum ek hall ke andar the: event team, taale, logbooks, parchiyan. Wo hall landlord se book hua tha, aur aaj hum us landlord se milte hain. Atithi landlord ke office mein account kholta hai. Ek student ne seekhne ke liye ek bahut bada hall book kiya, aur chhodna bhool gaya. Mahine ke ant mein bill aaya to hosh ud gaye. Isliye kuch bhi book karne se pehle teen kaam. Ek: jis owner ne landlord ke saath dastakhat kiye, uski chaabi ek tijori mein, aur tijori par ek doosra taala. Roz ka kaam owner nahi, Atithi ka staff karega, apne seemit badge ke saath. Do: deewar par ek meter, jo mahine ke budget ka assi percent hote hi ghanti bajaye. Teen: saaf samajh ki kya landlord sambhalega aur kya Atithi. Campus, buildings, floors aur soundproof deewarein landlord ki zimmedari hain. Hall ke andar event team ke updates, darwaze ke guard ki list, Atithi ke staff ke account, aur guests ka data, ye sab Atithi ki zimmedari. Ab asli naam.

### [01:40 – 03:05] Scene 2: Ab Asli Naam: AWS Account, Root User aur MFA
**[VISUAL: A decoder card: landlord → AWS (Amazon Web Services); landlord's office → the AWS account and console; the owner who signed → the root user (the sign-up email); the second lock → MFA; daily staff with limited badges → IAM users and roles (Session 9); the meter and its bell → a budget alert; who handles what → the shared responsibility model; booking a hall → launching an EC2 instance. Then the root user in a vault with an authenticator-app code on the door.]**

**(Voiceover):**
Landlord AWS hai, Amazon Web Services, aur uska office aapka AWS account aur console. Owner root user hai: wahi email jisse aapne account banaya. Uske paas poora control hai, aur use kuch rok nahi sakta. Wo chaabi jitni kaam ki hai, utni hi khatarnaak. Isliye root par turant MFA lagao, yaani multi-factor authentication, ek authenticator app jo aapke phone par ek badalta hua code deta hai. Aur ek rule: root se roz ka kaam nahi karte. Roz ke kaam ke liye IAM user ya role, jo hum agle session mein detail se banayenge. Root ko sirf wo kaam do jo sirf root hi kar sakta hai, jaise account band karna. Root ki access keys, yaani code se AWS ko call karne wali keys, kabhi mat banao. Meter budget alert hai, aur zimmedari ka batwara shared responsibility model. Dono ab detail mein.

### [03:05 – 04:45] Scene 3: Billing aur Free Tier
**[VISUAL: The AWS Billing console. Budgets → "Create budget" → monthly cost budget → an email alert at 80% of the amount. A free-tier usage page with progress bars. A side card: "read your own account's terms".]**

**(Voiceover):**
Account mein sabse pehle Billing mein Budgets. Ek mahine ka budget tay karo, aur jab wo assi percent tak pahunche to email aaye. Alert se pehle bhi, kharch ka naksha dekhne ke liye Cost Explorer hai. Har resource par `Owner` aur `Purpose` tag lagao, aur billing mein un tags ko cost allocation ke liye ek baar activate karo, taaki Cost Explorer mein dikhe ki kharch kiska hai. Free tier ke rules aaj kal badalte rehte hain: kuch accounts ko credits milte hain, kuch ko purane tareeke se kuch ghante ka free usage. Isliye course ka koi number mat maano, wahi padho jo aapke apne account ke billing page par likha hai. Ek aur baat: kuch cheezein sirf chalti rehne par paise leti hain, jaise running instance, ek Elastic IP jo kisi instance se juda nahi, ya badi EBS volumes. AWS ab public IPv4 address par bhi ghante ke hisaab se charge karta hai, aur rate pricing page par hai. Alert lagao, aur kaam khatam hote hi safai karo.

### [04:45 – 06:00] Scene 4: Shared Responsibility: AWS ki ya Aapki?
**[VISUAL: An EC2 instance cut in half horizontally. Below the line, in AWS's colour: data centers, power, physical servers, the hypervisor. Above the line, in the customer's colour: the operating system and its updates, security group rules, IAM users, the application's data. A caption: "security OF the cloud / security IN the cloud".]**

**(Voiceover):**
Agar kuch toota to kiski zimmedari hai? AWS ki zimmedari hai data centers, bijli, physical servers aur hypervisor. Ise security of the cloud kehte hain. Aapki zimmedari hai instance ke andar aur uske aas paas ki cheezein: operating system aur uske updates, security group ke rules, IAM ke users, aur application ka data. Ise security in the cloud kehte hain. Ye batwara AWS khud shared responsibility model kehta hai. Isliye jis instance mein aapne Ubuntu rakha, uske security updates aapko chalane hain, AWS nahi chalayega. Aur jis security group mein poori duniya ke liye SSH khol diya, uska dosh AWS ka nahi. Aage RDS aur S3 mein ye line thodi upar khiskegi, kyunki wahan AWS zyada kaam sambhalta hai, par ye batwara hamesha rahega.

### [06:00 – 08:55] Scene 5: Lab: Account ki Checklist
**[VISUAL: A checklist with ticks appearing one by one: MFA on root, budget alert created, Cost Explorer on, Region selected, account alias set. A browser tab showing the account alias in the sign-in URL.]**

**(Voiceover):**
Lab: apne account par ye checklist poori karo. Ek: root user par MFA. Do: ek monthly budget banao jo assi percent par email bheje. Teen: Cost Explorer chalu karo. Chaar: ek Region chuno jisme aap kaam karoge, aur har console page ke upar kone mein wahi dikh raha hai ye confirm karo. Paanch: account ka ek alias banao, taaki login URL yaad rakhna aasaan ho. Ye dus minute ka kaam hai. Har kadam ka screenshot apni notebook mein rakho. Ye aapko bade bill aur bade risk, dono se bachata hai.

### [08:55 – 09:30] Scene 6: Recap aur Bridge
**[VISUAL: A card: "Root + MFA · no daily root use · no root keys · budget alert · shared responsibility · clean up". Then a teaser frame from the story: a map of a city with several separate campuses, one of them flooding.]**

**(Voiceover):**
Recap: root par MFA, roz ka kaam root se nahi, root ki keys kabhi nahi, budget alert, aur shared responsibility. Ab sawaal: AWS ke data centers kahan kahan hain, aur ye aapke design ko kaise badalta hai? Agle episode mein. Kahaani mein agla kadam: landlord ka sheher, uske alag alag campus, aur ek campus mein baadh.

---

# 📺 EPISODE 2: Region, Availability Zone aur Edge

### [00:00 – 01:15] Scene 1: Ek Campus mein Baadh (sirf kahaani)
**[VISUAL: A map of the landlord's city with three separate campuses, each with its own power plant, joined by fast private roads. One campus floods and goes dark; an Atithi hall there shows "closed". Another Atithi hall, in a second campus of the same city, keeps its lights on and shows "open". Zoom out: many cities, and small pickup counters in even more cities where guests collect a brochure close to home. Three scales: distance from guests, the law, the rent.]**

**(Voiceover):**
Landlord ke kai sheher hain. Har sheher mein kai alag campus, har ek ki apni bijli aur apna intezaam, aur sheher ke andar tez private sadkon se jude hue. Maan lo Atithi ke saare halls ek hi campus mein hain, aur us campus mein baadh aa gayi. Poora business band. Agar Atithi ne ek hall doosre campus mein bhi book kiya hota, to wo chalta rehta. Landlord ke paas ek aur cheez hai: bahut saare shehron mein chhote pickup counters, jahan se guests brochure apne ghar ke paas se le lete hain. Aur sheher kaise chunein? Teen sawaal: guests kitne paas hain, kanoon kya kehta hai, aur kiraya kitna hai. Ek sheher ki booking doosre sheher ke office mein dikhti bhi nahi. Ab asli naam.

### [01:15 – 04:35] Scene 2: Ab Asli Naam: Region, Availability Zone aur Edge Location
**[VISUAL: A decoder card: city → Region; separate campus with its own power → Availability Zone (one or more data centers); fast private roads → low-latency links between AZs; pickup counter → edge location (CloudFront); a booking not visible in another city's office → resources are per Region. Then a world map: one Region, Mumbai, zooms in to AZs `ap-south-1a`, `1b`, `1c`; many smaller dots labelled edge locations.]**

**(Voiceover):**
Sheher Region hai, jaise Mumbai ya Frankfurt. Har Region mein kai Availability Zones hote hain: har AZ ek ya zyada data centers hai, apni bijli aur apne network ke saath, aur Region ke andar tez, kam latency wale links se juda. Ek AZ gira to doosra chalta rehta hai. Isliye app ko do AZs mein chalane se wo ek AZ ke girne par bhi zinda rehti hai. Isi ko high availability ki pehli seedhi kehte hain. Edge locations chhote points hain jo bahut saare shehron mein hain. Wo CloudFront jaisi services ke liye kaam aate hain, jo content ko user ke paas se deti hain, aur jinhe hum S3 ke session mein dekhenge. Aur ek zaroori baat: ek Region ki cheezein doosre Region mein nahi dikhtin. Har Region apne aap mein alag hai.

### [04:35 – 05:40] Scene 3: Region Chunne ke Teen Sawaal
**[VISUAL: Three scales. Latency: distance from users. Law: data must stay in one country. Price: the same instance type costs different amounts in different Regions. A fourth small icon: "not every new service is in every Region".]**

**(Voiceover):**
Region chunna sirf doori ka sawaal nahi. Teen sawaal poochho. Ek, users kitne paas hain? Kareeb ka Region jawab jaldi deta hai. Do, kanoon kya kehta hai? Kuch data ko apne desh ke andar hi rakhna hota hai. Teen, daam kya hai? Wahi instance type alag Regions mein alag daam par milta hai. Aur ek chhoti baat: har nayi service har Region mein ek saath nahi aati. Seekhne ke liye ek hi Region mein kaam karo, taaki cheezein bikhri na rahein. Ek aam galti: instance ek Region mein banaya, aur doosre Region ka console khol kar dhoondh rahe ho, aur lagta hai ki gayab ho gaya.

### [05:40 – 06:55] Scene 4: AWS CLI ki Chhoti Adatein
**[VISUAL: Terminal: `aws sts get-caller-identity`, `aws ec2 describe-instances --output table`, `aws ec2 describe-regions --query "Regions[].RegionName" --output text`, `aws configure --profile atithi`, `aws s3 ls --profile atithi`, `export AWS_PROFILE=atithi`. A note: `--query` uses JMESPath.]**

**(Voiceover):**
AWS CLI ki chaar chhoti adatein roz kaam aati hain. Pehli: `aws sts get-caller-identity`. Ye batata hai ki aap abhi kaun ho aur kis account mein. Jab bhi koi command ajeeb chale, pehle ye chalao. Doosri: `--output`. Wahi jawab table, text ya json mein dekh sakte ho. Teesri: `--query`, jo jawab mein se sirf wo hissa chunta hai jo aapko chahiye, jaise `"Regions[].RegionName"`. Is chhoti bhasha ka naam JMESPath hai, aur Session 7 ka boto3 isi jawab ko Python mein dictionary bana kar deta hai. Chauthi: profile. `aws configure --profile atithi` ek alag naam se alag keys rakhta hai, aur command ke saath `--profile atithi` ya `export AWS_PROFILE=atithi` lagane se wahi use hoti hain. Isse test aur production ke accounts aapas mein nahi milte.

### [06:55 – 10:15] Scene 5: Lab: Regions aur AZs Khud Dekho
**[VISUAL: The console's Region selector at the top right. Then the CloudShell icon; a terminal opens inside the browser. Commands: `aws ec2 describe-regions --query "Regions[].RegionName" --output text`, `aws ec2 describe-availability-zones --region ap-south-1 --query "AvailabilityZones[].ZoneName"`.]**

**(Voiceover):**
Lab. Console ke upar kone mein Region ka chunav dekho, aur ek do baar badal kar dekho ki page badal jaata hai. Ab command line se. Sabse aasaan tareeka hai AWS CloudShell: console mein ek chhota terminal-icon hai, jo browser ke andar ek terminal kholta hai, aur wahan AWS ke tool pehle se lage hain, aur aapke login ke saath chalte hain. Wahan `aws ec2 describe-regions --query "Regions[].RegionName" --output text` chalao: Regions ki list. Phir `aws ec2 describe-availability-zones --region ap-south-1 --query "AvailabilityZones[].ZoneName"`: Mumbai ke AZs. Gino kitne hain. Agar apne laptop se chalana chahte ho to AWS CLI install karke `aws configure` chalana hoga, jisme IAM user ki keys lagti hain. Wo keys hum agle session mein banayenge. Root ki keys kabhi nahi. Ye jaankari tab kaam aayegi jab hum load balancer aur Auto Scaling lagayenge.

### [10:15 – 10:35] Scene 6: Recap aur Bridge
**[VISUAL: A card: "Region → AZs → edge · choose for users, law, price · one Region at a time". Then a teaser frame from the story: the landlord's booking form for a hall, with a door key on the counter.]**

**(Voiceover):**
Recap: Region, Availability Zone aur edge location. Ab asli kaam: pehla EC2 instance. Kahaani mein agla kadam: Atithi apna pehla hall khud book karta hai.

---

# 📺 EPISODE 3: Pehla EC2 Instance

### [00:00 – 01:45] Scene 1: Pehla Hall Book Karna (sirf kahaani)
**[VISUAL: The landlord's booking form with five boxes. A name slip for the hall and the owner's name. A catalogue of set-up halls ready to photocopy, each with its event company already briefed. Hall sizes from a meeting room for ten to a ballroom, and purposes: general, many working teams, long tables, storage. A door key handed over once at the counter. A guard at the hall's door with a list: "door 22: only from your own address", "door 80: everyone". The guard remembers who went out, so their reply comes back in. Then four booking cards: by the hour; a long commitment at a lower rent; spare halls at a big discount that the landlord can take back with two minutes' notice; a whole floor only for you.]**

**(Voiceover):**
Atithi apna pehla hall khud book karta hai. Booking form mein paanch faisle hain. Ek: hall par naam ki parchi, aur kiska hai. Do: kaun sa set-up hall photocopy karna hai, jisme kisi event company ki team pehle se briefed hai. Teen: hall ka size, ek chhote meeting room se ballroom tak, aur uska kaam: aam hall, bahut saari working teams wala, lambi tables wala, ya storage wala. Chaar: hall ke darwaze ki chaabi, jo counter par sirf ek baar milti hai. Paanch: darwaze par ek guard, jiske paas list hai. Back door, number 22, sirf aapke apne address se. Public door, number 80, sabke liye. Jo darwaza list mein nahi, wo band. Aur guard yaad rakhta hai ki kaun bahar gaya, isliye uska jawab wapas andar aane deta hai. Booking ke tareeke bhi alag hain: ghante ke hisaab se; lambe vaade par kam kiraya; landlord ke khaali pade halls badi chhoot par, jo wo do minute ki notice par wapas le sakta hai; ya ek poora floor sirf aapke liye. Ab asli naam.

### [01:45 – 03:40] Scene 2: Ab Asli Naam: EC2, AMI, Instance Type, Key Pair aur Security Group
**[VISUAL: A decoder card: booked hall → EC2 instance; name slip → `Name` and `Owner` tags; set-up hall to photocopy → AMI (Amazon Machine Image); hall size and purpose → instance type (`t3.micro`: family `t`, generation `3`, size `micro`); door key → key pair (`.pem`); door guard → security group; booking terms → On-Demand, Savings Plan or Reserved, Spot, Dedicated Host; a whole floor → a physical server. Then the EC2 launch wizard with five sections highlighted in turn.]**

**(Voiceover):**
EC2, yaani Elastic Compute Cloud, AWS ki wo service hai jisse aap ek virtual server lete ho: ek EC2 instance. Ek button dabao aur kuch minute mein ek Linux machine aapke saamne hoti hai, bilkul waisi jisse aap pichhle sessions mein khelte aaye ho. Launch form ke paanch faisle. Ek, naam aur tags: ek `Name` aur ek `Owner`, taaki baad mein pata chale ki ye instance kiska hai. Do, AMI, yaani Amazon Machine Image: operating system aur setup ki ek image jisse instance banta hai, jaise Ubuntu ya Amazon Linux. Teen, instance type, jaise `t3.micro`. Naam ko ek line mein padho: `t` family hai, `3` generation hai, aur `micro` size hai. Isse CPU aur RAM tay hoti hai. Chaar, key pair, jisse aap SSH se login karoge. Paanch, network aur security group, jo instance ka virtual firewall hai. Seekhne ke liye wo type chuno jis par console khud "free tier eligible" likhta hai. Ek jodi ka dhyaan: AMI ki architecture aur instance type ki architecture milni chahiye. `t3` x86 hai aur `t4g` ARM (Graviton). ARM wali AMI ko `t3.micro` par chalane ki koshish karo to error aata hai; humne emulator mein yahi dekha.

### [03:40 – 04:45] Scene 3: Security Group: Instance ka Firewall
**[VISUAL: A security group with an inbound list: SSH port 22 from "My IP" only, HTTP port 80 from `0.0.0.0/0`. A red cross on "SSH from 0.0.0.0/0". An arrow shows a request going in and the reply coming out automatically.]**

**(Voiceover):**
Security group instance ka virtual firewall hai, rules ki ek list. Inbound rules batate hain ki andar kaun aa sakta hai. SSH ke liye port 22, jo sirf aapke apne IP ke liye kholo. Console mein ek option hai "My IP", use chuno, poori duniya ke liye nahi. Web ke liye 80 ya 443 sabke liye khola ja sakta hai. Jo port list mein nahi hai, wo by default band hai. Outbound rules by default sab kuch bahar jaane dete hain. Aur security group stateful hai. Jo request andar aane di, uska jawab bahar jaane ke liye alag rule nahi likhna padta. Security group us connection ko yaad rakhta hai.

### [04:45 – 06:30] Scene 4: EC2 ke Pricing Models
**[VISUAL: Four cards: On-Demand (pay by the second or hour, leave any time), Savings Plan or Reserved (commit for one or three years, lower price), Spot (spare capacity at a big discount, but AWS can take it back with two minutes' notice), Dedicated Host (a whole physical server for you). Beside the cards, family tags: `t` burstable, `m` general, `c` compute, `r` memory.]**

**(Voiceover):**
Instance ka size jaise tay hota hai, waise hi paise dene ke tareeke bhi alag hain. On-Demand: jab chaho chalao, jab chaho band karo, aur sirf us samay ka paisa do. Seekhne aur naye kaam ke liye yahi theek hai. Savings Plan ya Reserved: aap ek ya teen saal ka vaada karte ho, aur daam kam ho jaata hai. Ye tab sahi hai jab aapko pakka pata ho ki instance hamesha chalega. Spot: AWS ki khaali padi capacity, badi chhoot par. Par AWS kabhi bhi use wapas le sakta hai, do minute ki notice par. To Spot un kaamon ke liye hai jo beech mein rukne par bhi kharab nahi hote. Aur Dedicated Host mein ek poora physical server sirf aapka hota hai, jo kuch kanooni ya license ki zaroorat mein kaam aata hai. Instance type ki family bhi dekho: `t` kabhi kabhi tez chalne wale chhote kaam ke liye, `m` aam kaam ke liye, `c` zyada CPU ke liye, `r` zyada memory ke liye. Seekhne mein `t` family kaafi hai.

### [06:30 – 09:40] Scene 5: Lab: Launch aur SSH
**[VISUAL: The final launch screen → instance state "Running" → copy the public IPv4 address → terminal: `chmod 400 atithi-key.pem`, `ssh -i atithi-key.pem ubuntu@<IP>`; inside: `uname -a`, `df -h`.]**

**(Voiceover):**
Lab. Ek Ubuntu ya Amazon Linux instance launch karo. Naam `atithi-web-1`, tag Owner mein apna naam. Key pair banao, aur `.pem` file download hogi. Wo key sirf ek hi baar milti hai, use surakshit rakho. Laptop par `chmod 400 atithi-key.pem`, warna SSH khud mana kar dega. Security group mein 22 sirf My IP ke liye. Instance Running hote hi public IPv4 address copy karo aur `ssh -i atithi-key.pem ubuntu@IP` chalao. Amazon Linux par user ka naam `ec2-user` hota hai. Andar pahunch kar `uname -a` aur `df -h` chalao. Ye wahi Linux hai jise Session 3 se Session 5B tak aapne seekha, bas ab ye AWS ke data center mein chal raha hai. Aapne abhi cloud mein ek asli server banaya.

### [09:40 – 10:05] Scene 6: Recap aur Bridge
**[VISUAL: A card: "AMI · instance type · key pair · security group · SSH". Then a teaser frame from the story: the tenth identical hall being set up by hand, and a slip handed to the event team at the hall's first opening.]**

**(Voiceover):**
Recap: AMI, instance type, key pair, security group aur SSH. Ab is instance par kaam: bina haath lagaye setup, aur sabse zaroori, safai. Kahaani mein agla kadam: har naye hall ki pehli opening par event team ko ek likhi hui parchi.

---

# 📺 EPISODE 4: User Data, Metadata aur Safai

### [00:00 – 01:35] Scene 1: Har Hall mein Wahi Setup? (sirf kahaani)
**[VISUAL: One of Atithi's staff setting up the tenth identical hall by hand, sleepy. Then a slip handed to the event team at the hall's first opening; the team follows it and the hall is ready on its own. Inside the hall, a small info board on the wall that answers only people inside the hall, and only after they show a fresh token; it also holds the hall's duty badge. Then three signs: "open" (paying), "closed for now" (storeroom still paid, a new street address when it reopens), "booking released".]**

**(Voiceover):**
Ek hall haath se set up karna theek hai. Par dus halls? Pagalpan. Isliye landlord ek suvidha deta hai: hall ki pehli opening par event team ko ek likhi hui parchi de do. Team use ek baar padh kar hall khud taiyaar kar deti hai, aapke andar aaye bina. Hall ke andar deewar par ek chhota info board bhi hai. Wo sirf hall ke andar walon ko jawab deta hai, aur pehle ek taaza token maangta hai. Us board par hall ki apni jaankari hai, aur hall ka duty badge bhi, isliye us tak pahunch sambhal kar deni chahiye. Aur hall ki teen haalat samjho. Khula hall ka kiraya lagta hai. Thodi der ke liye band kiya, to hall ka kiraya ruk jaata hai, par us se jude storeroom ka chalta rehta hai, aur dobara kholne par hall ka sadak wala address badal jaata hai. Aur booking chhod di, to hall hamesha ke liye gaya. Ab asli naam.

### [01:35 – 03:20] Scene 2: Ab Asli Naam: User Data aur IMDSv2
**[VISUAL: A decoder card: the slip at the first opening → user data (runs once, as root, at first boot); the info board inside the hall → the instance metadata service at `169.254.169.254`; the fresh token → IMDSv2's session token; the duty badge on the board → the IAM role's temporary credentials; closed for now → stopped; storeroom still paid → the EBS volume; a new street address → a new public IP after start; booking released → terminated. Then the launch form's Advanced section with a user-data script box, and the two-step metadata call: `TOKEN=$(curl -s -X PUT "http://169.254.169.254/latest/api/token" -H "X-aws-ec2-metadata-token-ttl-seconds: 60")` then `curl -s -H "X-aws-ec2-metadata-token: $TOKEN" http://169.254.169.254/latest/meta-data/instance-id`.]**

**(Voiceover):**
Pehli opening wali parchi user data hai: ek shell script jo instance ke pehle boot par root ke taur par chalti hai.
```bash
#!/bin/bash
apt-get update -y
apt-get install -y nginx
echo "<h1>Atithi Hotels: Book Now</h1><p>Served by $(hostname)</p>" > /var/www/html/index.html
```
Ye Ubuntu ke liye hai. Amazon Linux par `apt-get` ki jagah `dnf` aur nginx ka apna package chalega. Do cheezein yaad rakho. Ye script by default sirf pehle boot par chalti hai. Aur uska output `/var/log/cloud-init-output.log` mein milta hai, jahan galti dhoondhni ho to wahin jao. Isse har naya instance khud taiyaar hota hai, aur ye wahi soch hai jo aage Auto Scaling aur infrastructure as code mein baar baar dikhegi. Info board instance metadata service hai, jo instance ke andar se hi ek khaas address, `169.254.169.254`, par milti hai. Naye tareeke, IMDSv2, mein pehle `PUT` se ek chhota token maangte ho, phir us token ke saath poochte ho, jaise instance-id. Isi service se instance ko diye gaye IAM role ke temporary credentials bhi milte hain, isliye us address tak ki pahunch sambhal kar deni chahiye.

### [03:20 – 04:25] Scene 3: Stop, Terminate aur Paisa
**[VISUAL: A state diagram: Pending → Running → Stopping → Stopped → Terminated. A billing bar under each: compute is charged while Running; the EBS volume is charged while Stopped; nothing at Terminated except any volumes that were kept. A public IP that changes on stop and start.]**

**(Voiceover):**
Instance ki haalat samjho. Running mein compute ka paisa lagta hai. Stop karne par instance band ho jaata hai aur compute ka paisa ruk jaata hai, par us se judi EBS volume ka paisa chalta rehta hai. Terminate yaani instance hamesha ke liye gaya, aur by default uski root volume bhi. Ek baat aur: instance ka public IP, jo by default milta hai, stop aur start ke baad badal jaata hai. Pakka address chahiye to Elastic IP lena padta hai, aur wo bhi paise leta hai. Isliye test ke baad stop nahi, terminate karo. Aur phir dekho ki koi volume ya Elastic IP bacha to nahi.

### [04:25 – 05:55] Scene 4: SSH Na Chale to: Teen Error, Teen Layer
**[VISUAL: Three error cards in a row, each on the layer where the connection stopped: `Connection timed out` (the packet never got an answer: security group, IP, or route), `Permission denied (publickey)` (reached sshd, but the key or user name is wrong), `Connection refused` (reached the instance, but nothing listens on port 22). A fourth card: `WARNING: UNPROTECTED PRIVATE KEY FILE!`.]**

**(Voiceover):**
SSH na chale to error ka text hi aapko sahi jagah bhejta hai. Pehla: `Connection timed out`. Packet ko jawab hi nahi mila. Raaste mein kuch roka hua hai: security group mein 22 nahi hai, ya aapka IP badal gaya hai aur My IP wala rule purana hai, ya aapne galat public IP daala. Doosra: `Permission denied (publickey)`. Aap `sshd` tak pahunche, par key ya user ka naam galat hai. Galat `.pem`, galat user, jaise Ubuntu par `ubuntu` aur Amazon Linux par `ec2-user`, ya `-i` bhoolna. Teesra: `Connection refused`. Instance tak pahunche, security group ne roka bhi nahi, par port 22 par koi sun hi nahi raha: `ssh` service andar band hai. Aur ek chautha: `UNPROTECTED PRIVATE KEY FILE`. Matlab `.pem` ke permissions khule hain, `chmod 400` lagao. Ye wahi layer-by-layer soch hai jo Session 5 mein thi: kaun si layer tak pahunche aur kahan ruke.

### [05:55 – 10:05] Scene 5: Lab: Web Server wala Instance aur Safai
**[VISUAL: A new instance launched with the user-data script; security group now allows port 80 from anywhere. After two or three minutes the browser opens `http://PUBLIC_IP` and shows the Atithi page. Then Terminate, and the Volumes and Elastic IPs pages showing nothing left over.]**

**(Voiceover):**
Is lab ka ticket, ATITHI-008. Mrs. Mehta kehti hain: "Pehla server aaj hi live ho jaye. Bas ek simple page dikhna chahiye, aur sirf meri team andar ja sake." Done when: browser mein page dikhe, SSH sirf aapke apne IP se chale, aur har cheez par tag lagi ho. Lab. Ek naya instance launch karo, naam `atithi-web-2`. Advanced mein user data ke andar upar wali script daalo. Security group mein 22 My IP ke liye aur 80 sabke liye. Do teen minute baad browser mein `http://PUBLIC_IP` kholo: Atithi ka page, aur neeche instance ka hostname. Dhyaan rahe, browser kabhi kabhi `https` jodne ki koshish karta hai. Ye abhi sirf `http` par chalega. Agar na dikhe to teen jagah dekho. Pehla, instance Running hai aur status checks poore hue? Doosra, security group mein 80 hai? Teesra, `cloud-init-output.log`, jo SSH karke padho. Ye wahi tareeka hai jo Session 5 mein tha, andar se bahar. Kaam khatam hote hi dono instances ko terminate karo, aur EC2 ke Volumes aur Elastic IPs ke pages par dekho ki kuch bacha to nahi. Ab handover note likho: kya banaya, kaise pahunchenge, kitna kharcha, kaise undo karte hain, aur known gaps. Yahan gaps ye hain: ek hi server hai, sirf `http` hai, aur setup haath se kiya gaya hai. Ye gaps aage ke sessions bharenge.

### [10:05 – 10:40] Scene 6: Recap aur Bridge
**[VISUAL: A card: "user data · IMDSv2 · stop ≠ terminate · clean up after every lab". Then a teaser frame from the story: Atithi's staff at the landlord's office, each with a permission letter, and the owner's key locked in the vault.]**

**(Voiceover):**
Recap: user data se apne aap setup, IMDSv2, instance ki haalat aur safai. Ab ek bada sawaal: account mein aap akele ho, par Atithi mein kai log kaam karenge. AWS account mein kaun kya kar sakta hai? Agla session isi ke baare mein hai: IAM. Kahaani mein agla kadam: landlord ke office mein Atithi ka staff, unke permission letters, aur duty badges.

---

# 📎 Student handout: Session 08 cheat sheet
*Not spoken. Shown on screen at the end, or given as a download.*

| Cheez | Yaad rakho |
|---|---|
| Root user | MFA lagao, roz ka kaam nahi, access keys kabhi nahi |
| Billing | Budget banao, 80% par email alert, free tier ke rules apne account par padho |
| Shared responsibility | AWS: data centers, hardware, hypervisor. Aap: OS updates, security groups, IAM, data |
| Region | Ek Region ki cheezein doosre mein nahi dikhtin |
| Availability Zone | Region ke andar alag data center(s), alag bijli |
| Instance type | `t3.micro`: family `t`, generation `3`, size `micro` |
| AMI | Image jisse instance banta hai; architecture instance type se milni chahiye |
| Key pair | `.pem` ek hi baar milti hai; `chmod 400` |
| SSH | `ssh -i key.pem ubuntu@IP` (Amazon Linux: `ec2-user`) |
| Security group | Inbound: jo likha hai wahi. SSH sirf My IP. Stateful |
| Pricing | On-Demand, Savings Plan / Reserved, Spot (2 minute notice), Dedicated Host |
| User data | Pehle boot par, root ke taur par; log: `/var/log/cloud-init-output.log` |
| Metadata (IMDSv2) | Pehle token (PUT), phir `X-aws-ec2-metadata-token` header ke saath GET |
| Stop | Compute ka paisa band, EBS ka chalu; public IP badalta hai |
| Terminate | Instance aur by default root volume khatm; Elastic IP aur volumes khud check karo |

**Kahaani se asli naam (notebook ke liye):**

| Kahaani | Asli naam |
|---|---|
| Landlord, landlord ka office | AWS, AWS account aur console |
| Owner jisne dastakhat kiye, doosra taala | Root user, MFA |
| Meter aur budget ki ghanti | Billing, budget alert |
| Kaun kya sambhalega | Shared responsibility model |
| Sheher, campus | Region, Availability Zone |
| Pickup counters | Edge locations |
| Booked hall | EC2 instance |
| Hall par naam ki parchi | Tags (`Name`, `Owner`) |
| Set-up hall jiski photocopy ho sake | AMI |
| Hall ka size aur kaam | Instance type |
| Darwaze ki chaabi | Key pair (`.pem`) |
| Darwaze ka guard | Security group |
| Ghante ke hisaab se / lamba vaada / khaali hall chhoot par / poora floor | On-Demand / Savings Plan, Reserved / Spot / Dedicated Host |
| Pehli opening par parchi | User data |
| Hall ke andar ka info board, taaza token | Instance metadata, IMDSv2 token |
| Thodi der band / booking chhod di | Stop / terminate |
