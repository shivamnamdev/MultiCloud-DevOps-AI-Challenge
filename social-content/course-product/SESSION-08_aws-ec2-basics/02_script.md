# ✍️ 02: SCRIPT — SESSION-08: AWS & EC2 Basics
### *DevOps with AI: Build, Ship, Fix — Original Hinglish Script (Faceless Production Edition)*
*Rules (technical-first, 2026-12-11): open each episode on a real problem; problem → command or screen → read the result → next step; hands-on lab in every episode; binge bridge. No story or decoder scenes, no analogy beside commands. Results come from the runs recorded in `03_lab_guide.md` (real AWS in ap-south-1 for the instance, console wizard, SSH errors, metadata and cleanup; an emulator for some CLI listings). Root MFA, budgets and CloudShell were not tested.*

## 🎯 Production Metadata
- **Script ID:** `DEVOPS-S08`
- **Focus:** AWS account safety (root user, MFA, budget alert), Regions, Availability Zones and edge locations, launching an EC2 instance (AMI, instance type, key pair, security group), SSH, user data, instance metadata (IMDSv2), instance states and cost hygiene
- **Lab project:** the first EC2 instance serves the Atithi booking page. The homepage content is the one-line page from Session 16; if students have not reached it, any one-line page works.
- **Cost rule for every lab:** the session ends with deleting what was created. Free-tier rules differ by account and date, so students read what their own billing page shows.
- **Episodes:**
  - Episode 1: AWS Account: Root, MFA, Billing Alert aur Shared Responsibility
  - Episode 2: Region, Availability Zone aur Edge
  - Episode 3: Pehla EC2 Instance: AMI, Instance Type, Key Pair aur Security Group
  - Episode 4: User Data, Metadata, Instance States aur Safai

---

# 📺 EPISODE 1: AWS Account

### [00:00 – 00:30] Scene 1: Bhoola Hua Instance, Bada Bill
**[VISUAL: A billing page with a climbing number; an instance list with one large instance running for 29 days, name empty.]**

**(Voiceover):**
Kisi ne "bas try karne ke liye" ek bada instance chalaya aur band karna bhool gaya. Pata chala mahine ke ant mein, bill se. Cloud mein jo chal raha hai, uska paisa lagta hai. Isliye kuch bhi banane se pehle teen cheezein: account ko surakshit karo, kharch par alert lagao, aur ye samjho ki kis cheez ki zimmedari kiski hai.

### [00:30 – 01:10] Scene 2: Root User aur MFA
**[VISUAL: AWS sign-in page; the root security credentials page; "Assign MFA device".]**

**(Voiceover):**
Jis email se aapne AWS account banaya, wo root user hai. Uske paas poora control hai aur uski permissions aap ghata nahi sakte. Isliye pehla kaam: root par MFA, yaani multi-factor authentication, phone ke authenticator app se badalta hua code. Doosra niyam: root se roz ka kaam nahi. Uske liye IAM user ya role, jo agle session mein banayenge. Aur root ki access keys, yaani code se AWS call karne wali keys, kabhi mat banao.

### [01:10 – 01:55] Scene 3: Billing Alert aur Free Tier
**[VISUAL: Billing → Budgets → Create budget → monthly cost budget → email alert at 80%.]**

**(Voiceover):**
Billing mein Budgets kholo, ek monthly budget banao, aur assi percent par email alert. Cost Explorer dikhata hai paisa kahan gaya. Resources par `Owner` aur `Purpose` tag lagao, aur billing mein un tags ko cost allocation ke liye activate karo, tabhi kharch tag ke hisaab se dikhega. Free tier ke rules badalte rehte hain, to apne account ka billing page padho, kisi video ka number nahi. Aur dhyaan rahe: chalta instance, public IPv4 address aur padi hui EBS volume, teeno paise lete hain.

### [01:55 – 02:35] Scene 4: Shared Responsibility
**[VISUAL: A two-layer diagram. Lower: data centres, power, hardware, hypervisor (AWS). Upper: OS updates, security groups, IAM, data (you).]**

**(Voiceover):**
Kuch toota to kiski zimmedari? AWS ki: data centres, bijli, physical servers aur hypervisor. Ise security of the cloud kehte hain. Aapki: instance ka operating system aur uske updates, security group ke rules, IAM users aur aapka data. Ye security in the cloud hai. Aapne SSH poori duniya ke liye khol diya, to galti AWS ki nahi. RDS aur S3 jaisi services mein AWS zyada sambhalta hai, par aapka data aur access hamesha aapki zimmedari.

### [02:35 – 05:05] Scene 5: Lab: Account Checklist
**[VISUAL: A checklist with ticks: MFA on root, budget alert, Cost Explorer, Region, account alias.]**

**(Voiceover):**
Lab. Paanch kaam: root par MFA, assi percent wala monthly budget, Cost Explorer chalu, ek Region tay karo aur console ke upar kone mein wahi confirm karo, aur account alias banao taaki sign-in URL yaad rahe. Har kadam ka note rakho, par account number screenshot mein chhupa do.

### [05:05 – 05:20] Scene 6: Recap aur Bridge
**[VISUAL: A card: "root + MFA · no root keys · budget alert · shared responsibility". Then a world map with Regions.]**

**(Voiceover):**
Recap: root par MFA, root se roz ka kaam nahi, budget alert, aur shared responsibility. Agla sawaal: aapka server duniya mein kahan chalega, aur wo jagah band ho jaaye to? Agle episode mein.

---

# 📺 EPISODE 2: Region, Availability Zone aur Edge

### [00:00 – 00:20] Scene 1: Mera Instance Gayab Ho Gaya
**[VISUAL: Console showing "No instances"; the cursor moves to the Region selector, which shows a different Region.]**

**(Voiceover):**
Kal instance banaya tha, aaj list khaali hai. Delete ho gaya? Aksar nahi. Console ke upar kone mein Region badla hua hai. Har Region ki cheezein alag hoti hain. Ye samajhna design ke liye bhi zaroori hai.

### [00:20 – 01:05] Scene 2: Region, AZ aur Edge Location
**[VISUAL: A world map; Mumbai zooms into `ap-south-1a`, `1b`, `1c`; many small edge location dots.]**

**(Voiceover):**
Region ek bhaugolik ilaaka hai, jaise Mumbai, `ap-south-1`. Har Region mein kai Availability Zones: har AZ ek ya zyada data centres, apni bijli aur network ke saath, aur aapas mein tez links se jude. App ek hi AZ mein hai aur wo AZ gira, to app band. Do AZ mein hai to chalti reh sakti hai. High availability ki pehli seedhi yahi hai. Edge locations bahut saare shehron mein chhote points hain, jahan se CloudFront content user ke paas se deta hai.

### [01:05 – 01:35] Scene 3: Region Kaise Chunein
**[VISUAL: Three checks: latency, law, price. A small fourth note: service availability.]**

**(Voiceover):**
Teen sawaal. Users kahan hain? Paas ka Region jaldi jawab deta hai. Kanoon kya kehta hai? Kuch data desh se bahar nahi ja sakta. Daam kya hai? Wahi instance type alag Region mein alag daam ka. Aur check karo ki jo service chahiye wo us Region mein hai. Seekhte waqt ek hi Region use karo.

### [01:35 – 02:10] Scene 4: AWS CLI ki Chaar Aadatein
**[VISUAL: Terminal.]**
```text
$ aws sts get-caller-identity
$ aws ec2 describe-regions --query "Regions[].RegionName" --output text
$ aws configure --profile atithi
$ export AWS_PROFILE=atithi
```

**(Voiceover):**
Pehli: `get-caller-identity`, yaani main kaun hoon aur kis account mein. Kuch ajeeb lage to sabse pehle ye. Root ka ARN dikhe to ruk jao. Doosri: `--output` se table, text ya json. Teesri: `--query` se jawab ka sirf zaroori hissa; iski bhasha JMESPath hai. Chauthi: profile, taaki test aur production ki keys alag rahein. Keys `credentials` file mein jaati hain, Git mein kabhi nahi.

### [02:10 – 04:40] Scene 5: Lab: Regions aur AZs Dekho
**[VISUAL: Console Region selector, then CloudShell with the two commands.]**
```text
$ aws ec2 describe-availability-zones --region ap-south-1 \
    --query "AvailabilityZones[].ZoneName"
[ "ap-south-1a", "ap-south-1b", "ap-south-1c" ]
```

**(Voiceover):**
Lab. Console mein Region badal kar dekho ki list badalti hai. Phir CloudShell kholo, browser ke andar ka terminal jisme AWS CLI pehle se hai. Regions ki list nikalo, phir apne Region ke AZs ginno. Ye output hamare practice emulator ka hai, apne account par khud chala kar milao. Laptop par CLI ke liye IAM user ki keys chahiye, wo agle session mein.

### [04:40 – 04:50] Scene 6: Recap aur Bridge
**[VISUAL: A card: "Region → AZ → edge · latency, law, price · check the Region first". Then the "Launch instance" button.]**

**(Voiceover):**
Recap: Region, AZ, edge location aur CLI ki aadatein. Ab asli kaam: pehla EC2 instance.

---

# 📺 EPISODE 3: Pehla EC2 Instance

### [00:00 – 00:15] Scene 1: Ticket: Server Aaj Chahiye
**[VISUAL: The ticket, then the EC2 launch wizard with its sections.]**

**(Voiceover):**
EC2, Elastic Compute Cloud, se kuch minute mein ek virtual server milta hai. Launch form chhota lagta hai, par do defaults aapko pareshan kar sakte hain. Har section dhyaan se bharte hain.

### [00:15 – 00:55] Scene 2: AMI, Instance Type aur Key Pair
**[VISUAL: Wizard: Name and tags, AMI (Amazon Linux preselected), instance type `t3.micro`, key pair dialog.]**

**(Voiceover):**
Naam aur tags: `Name` aur `Owner`. AMI, Amazon Machine Image, matlab operating system ki image. Dhyaan: console mein pehle se Amazon Linux chuna hota hai. Ubuntu chahiye to badlo, kyunki login user alag hai: Ubuntu par `ubuntu`, Amazon Linux par `ec2-user`. Instance type `t3.micro`: `t` family, `3` generation, `micro` size. AMI aur type ka architecture milna chahiye: `t3` x86 hai, `t4g` ARM. Key pair ka dialog Launch se pehle poora karo; private key sirf ek baar download hoti hai.

### [00:55 – 01:25] Scene 3: Security Group
**[VISUAL: Inbound rules: SSH 22 from My IP, HTTP 80 from 0.0.0.0/0. A red cross over "SSH from Anywhere".]**

**(Voiceover):**
Security group instance ka virtual firewall hai. Inbound mein jo likha hai wahi andar aata hai, baaki sab band. Doosra default yahi hai: SSH ka source "Anywhere" chuna hota hai. Use "My IP" karo. HTTP 80 sabke liye theek hai. Aur security group stateful hai: andar aane di hui request ka jawab apne aap bahar jaata hai.

### [01:25 – 02:00] Scene 4: Paise Dene ke Tareeke
**[VISUAL: On-Demand, Savings Plan / Reserved, Spot, Dedicated Host; family letters t, m, c, r.]**

**(Voiceover):**
On-Demand: jab chalao tab ka paisa, seekhne ke liye yahi. Savings Plan ya Reserved: ek ya teen saal ka commitment, daam kam. Spot: khaali capacity badi chhoot par, par AWS do minute ke notice par wapas le sakta hai, to sirf wo kaam jo beech mein ruk sake. Dedicated Host: poora physical server aapka, license ya compliance ke liye. Families: `t` chhota burst wala kaam, `m` aam, `c` CPU, `r` memory.

### [02:00 – 04:30] Scene 5: Lab: Launch aur SSH
**[VISUAL: Instance "Running"; terminal.]**
```text
$ chmod 400 atithi-key.pem
$ ssh -i atithi-key.pem ubuntu@<PUBLIC_IP>
ubuntu@ip-...:~$ uname -a
ubuntu@ip-...:~$ df -h /
```

**(Voiceover):**
Lab. Ubuntu instance, naam `atithi-web-1`, tag Owner mein apna naam, `t3.micro`, nayi key pair, aur security group mein 22 sirf My IP se. Running hote hi public IPv4 copy karo. `chmod 400`, warna SSH key ko mana kar dega. Login karke `uname -a` aur `df -h`. Ye wahi Linux hai jo aapne ab tak seekha, bas AWS ke data centre mein.

### [04:30 – 04:45] Scene 6: Recap aur Bridge
**[VISUAL: A card: "AMI · type · key pair · security group · My IP". Then ten identical instances being configured by hand.]**

**(Voiceover):**
Recap: AMI, instance type, key pair, security group aur SSH. Ek server haath se set up ho gaya. Das hue to? Aur band kiye bina bill kaise rukega? Agle episode mein.

---

# 📺 EPISODE 4: User Data, Metadata aur Safai

### [00:00 – 00:20] Scene 1: Page Ki Jagah "Welcome to nginx"
**[VISUAL: Browser showing the default nginx welcome page instead of the booking page.]**

**(Voiceover):**
Instance launch kiya, setup script di, aur browser mein apne page ki jagah nginx ka default page. Humare saath yahi hua. Script ki aakhri line galat save hui thi. Is episode mein user data, use kaise jaanchein, aur kaam ke baad safai.

### [00:20 – 00:55] Scene 2: User Data
**[VISUAL: Advanced details → user data box.]**
```bash
#!/bin/bash
apt-get update -y
apt-get install -y nginx
echo "<h1>Atithi Hotels: Book Now</h1><p>Served by $(hostname)</p>" > /var/www/html/index.html
```
```text
$ aws ec2 describe-instance-attribute --instance-id <ID> --attribute userData \
    --query UserData.Value --output text | base64 -d
$ sudo less /var/log/cloud-init-output.log
```

**(Voiceover):**
User data ek script hai jo pehle boot par root ban kar chalti hai. Ye Ubuntu wali hai; Amazon Linux par `dnf` lagega. Sabse zaroori baat: sirf pehle boot par. Baad mein user data badalne se dobara nahi chalegi; server par haath se theek karo ya naya instance banao. Page galat ho to nginx ko dosh dene se pehle saved user data wapas padho, aur `cloud-init-output.log` dekho.

### [00:55 – 01:30] Scene 3: Instance Metadata: IMDSv2
**[VISUAL: Terminal on the instance; 401 without a token.]**
```text
$ curl -s -o /dev/null -w '%{http_code}\n' http://169.254.169.254/latest/meta-data/instance-id
401
$ TOKEN=$(curl -s -X PUT http://169.254.169.254/latest/api/token \
    -H "X-aws-ec2-metadata-token-ttl-seconds: 60")
$ curl -s -H "X-aws-ec2-metadata-token: $TOKEN" http://169.254.169.254/latest/meta-data/instance-id
i-...
```

**(Voiceover):**
Instance apne baare mein ek khaas address se pooch sakta hai: `169.254.169.254`. IMDSv2 mein pehle `PUT` se token, phir token ke saath `GET`. Bina token 401, aur token ke saath jawab. Launch ke Advanced mein metadata version "V2 only" chuno. Instance ko IAM role mila ho to uske temporary credentials bhi yahin se milte hain, isliye is raaste ko halke mein mat lo.

### [01:30 – 02:00] Scene 4: Stop, Terminate aur Paisa
**[VISUAL: State diagram: pending → running → stopped → terminated, with what bills in each.]**

**(Voiceover):**
Stop: compute ka paisa band, par EBS volume ka chalu. Start karoge to public IP naya milega; humne yahi dekha. Pakka address chahiye to Elastic IP, jo instance na ho tab bhi paise leta hai, to kaam khatam hote hi release karo. Terminate: instance hamesha ke liye gaya, aur default setting mein root volume bhi. Lab ke baad stop nahi, terminate.

### [02:00 – 02:40] Scene 5: SSH Na Chale to
**[VISUAL: Four real error messages.]**
```text
Connection timed out / Operation timed out
Permission denied (publickey)
Connection refused
WARNING: UNPROTECTED PRIVATE KEY FILE!
```

**(Voiceover):**
Error ka text batata hai kahan dekhna hai. Timed out: jawab hi nahi aaya; security group, galat IP, ya public address hai hi nahi. Permission denied: server tak pahunche, par key ya user galat. Refused: machine ne jawab diya, par us port par koi sun nahi raha. Aur unprotected key: `chmod 400`. Web ke liye bhi yahi farq: nginx band kiya to port 80 par refused, aur security group mein jo port nahi, wahan request latakti rahi.

### [02:40 – 05:10] Scene 6: Lab: Web Server aur Safai
**[VISUAL: New instance with user data; browser shows the Atithi page; terminate; empty Volumes and Elastic IPs pages.]**

**(Voiceover):**
Is session ka ticket, ATITHI-008. Mrs. Mehta kehti hain: "Pehla server aaj hi live ho jaye. Bas ek simple page dikhna chahiye, aur sirf meri team andar ja sake." Done when: browser mein page dikhe, SSH sirf aapke apne IP se chale, aur har cheez par tag lagi ho.

Lab. `atithi-web-2`, Ubuntu, upar wali user data, 22 sirf My IP, 80 sabke liye, metadata V2 only. Browser mein `http://PUBLIC_IP` kholo, `https` nahi. Humare real run mein page instance running hone ke lagbhag 36 second baad aa gaya. Phir dono instances terminate karo, security group aur key pair alag se delete karo, aur Volumes, Elastic IPs aur Snapshots dekho. Handover note mein gaps likho: ek hi server, sirf HTTP, haath se setup.

### [05:10 – 05:25] Scene 7: Recap aur Bridge
**[VISUAL: A card: "user data: first boot only · IMDSv2 · stop ≠ terminate · check leftovers". Then an access-denied message.]**

**(Voiceover):**
Recap: user data, IMDSv2, instance states, error padhna aur safai. Ab tak account mein aap akele the. Team mein das log aayein to kaun kya kar sakta hai? Agle session mein IAM.

---

# 📎 Student handout: Session 08 cheat sheet
*Not spoken. Shown on screen at the end, or given as a download.*

| Cheez | Yaad rakho |
|---|---|
| Root user | MFA lagao, roz ka kaam nahi, access keys kabhi nahi |
| Billing | Budget banao, 80% par email alert, free tier ke rules apne account par padho |
| Shared responsibility | AWS: data centres, hardware, hypervisor. Aap: OS updates, security groups, IAM, data |
| Region | Ek Region ki cheezein doosre mein nahi dikhtin |
| Availability Zone | Region ke andar alag data centre(s), alag bijli |
| Main kaun hoon | `aws sts get-caller-identity` |
| Instance type | `t3.micro`: family `t`, generation `3`, size `micro` |
| AMI | Architecture instance type se milni chahiye; console default Amazon Linux |
| Key pair | `.pem` ek hi baar milti hai; `chmod 400` |
| SSH | `ssh -i key.pem ubuntu@IP` (Amazon Linux: `ec2-user`) |
| Security group | Inbound: jo likha hai wahi. SSH sirf My IP. Stateful |
| Pricing | On-Demand, Savings Plan / Reserved, Spot (2 minute notice), Dedicated Host |
| User data | Sirf pehle boot par, root ke taur par; log: `/var/log/cloud-init-output.log` |
| Metadata (IMDSv2) | Pehle token (PUT), phir `X-aws-ec2-metadata-token` header ke saath GET |
| SSH errors | timed out: raasta band · permission denied: key/user · refused: koi sun nahi raha |
| Stop | Compute ka paisa band, EBS ka chalu; public IP badalta hai |
| Terminate | Instance aur by default root volume khatm; Elastic IP, security group, key pair khud check karo |
