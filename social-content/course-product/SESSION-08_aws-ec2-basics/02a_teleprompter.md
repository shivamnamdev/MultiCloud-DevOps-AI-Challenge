# 🎙️ 02a: TELEPROMPTER / READ-ALOUD SCRIPT: SESSION-08_aws-ec2-basics

*Extracted word-for-word from `02_script.md` by `tools/teleprompter/extract.py` (voiceover prose only; [VISUAL] directives, code fences and metadata removed; markdown stripped). If you edit spoken text, edit the script first, then re-run extraction. `teleprompter/` videos are built from this file.*

**Spoken words:** ~1,483 · **Episodes:** 4

---

# EPISODE 1: AWS Account

## Bhoola Hua Instance, Bada Bill

Kisi ne "bas try karne ke liye" ek bada instance chalaya aur band karna bhool gaya. Pata chala mahine ke ant mein, bill se. Cloud mein jo chal raha hai, uska paisa lagta hai. Isliye kuch bhi banane se pehle teen cheezein: account ko surakshit karo, kharch par alert lagao, aur ye samjho ki kis cheez ki zimmedari kiski hai.

## Root User aur MFA

Jis email se aapne AWS account banaya, wo root user hai. Uske paas poora control hai aur uski permissions aap ghata nahi sakte. Isliye pehla kaam: root par MFA, yaani multi-factor authentication, phone ke authenticator app se badalta hua code. Doosra niyam: root se roz ka kaam nahi. Uske liye IAM user ya role, jo agle session mein banayenge. Aur root ki access keys, yaani code se AWS call karne wali keys, kabhi mat banao.

## Billing Alert aur Free Tier

Billing mein Budgets kholo, ek monthly budget banao, aur assi percent par email alert. Cost Explorer dikhata hai paisa kahan gaya. Resources par Owner aur Purpose tag lagao, aur billing mein un tags ko cost allocation ke liye activate karo, tabhi kharch tag ke hisaab se dikhega. Free tier ke rules badalte rehte hain, to apne account ka billing page padho, kisi video ka number nahi. Aur dhyaan rahe: chalta instance, public IPv4 address aur padi hui EBS volume, teeno paise lete hain.

## Shared Responsibility

Kuch toota to kiski zimmedari? AWS ki: data centres, bijli, physical servers aur hypervisor. Ise security of the cloud kehte hain. Aapki: instance ka operating system aur uske updates, security group ke rules, IAM users aur aapka data. Ye security in the cloud hai. Aapne SSH poori duniya ke liye khol diya, to galti AWS ki nahi. RDS aur S3 jaisi services mein AWS zyada sambhalta hai, par aapka data aur access hamesha aapki zimmedari.

## Lab: Account Checklist

Lab. Paanch kaam: root par MFA, assi percent wala monthly budget, Cost Explorer chalu, ek Region tay karo aur console ke upar kone mein wahi confirm karo, aur account alias banao taaki sign-in URL yaad rahe. Har kadam ka note rakho, par account number screenshot mein chhupa do.

## Recap aur Bridge

Recap: root par MFA, root se roz ka kaam nahi, budget alert, aur shared responsibility. Agla sawaal: aapka server duniya mein kahan chalega, aur wo jagah band ho jaaye to? Agle episode mein.

---

# EPISODE 2: Region, Availability Zone aur Edge

## Mera Instance Gayab Ho Gaya

Kal instance banaya tha, aaj list khaali hai. Delete ho gaya? Aksar nahi. Console ke upar kone mein Region badla hua hai. Har Region ki cheezein alag hoti hain. Ye samajhna design ke liye bhi zaroori hai.

## Region, AZ aur Edge Location

Region ek bhaugolik ilaaka hai, jaise Mumbai, ap-south-1. Har Region mein kai Availability Zones: har AZ ek ya zyada data centres, apni bijli aur network ke saath, aur aapas mein tez links se jude. App ek hi AZ mein hai aur wo AZ gira, to app band. Do AZ mein hai to chalti reh sakti hai. High availability ki pehli seedhi yahi hai. Edge locations bahut saare shehron mein chhote points hain, jahan se CloudFront content user ke paas se deta hai.

## Region Kaise Chunein

Teen sawaal. Users kahan hain? Paas ka Region jaldi jawab deta hai. Kanoon kya kehta hai? Kuch data desh se bahar nahi ja sakta. Daam kya hai? Wahi instance type alag Region mein alag daam ka. Aur check karo ki jo service chahiye wo us Region mein hai. Seekhte waqt ek hi Region use karo.

## AWS CLI ki Chaar Aadatein

Pehli: get-caller-identity, yaani main kaun hoon aur kis account mein. Kuch ajeeb lage to sabse pehle ye. Root ka ARN dikhe to ruk jao. Doosri: --output se table, text ya json. Teesri: --query se jawab ka sirf zaroori hissa; iski bhasha JMESPath hai. Chauthi: profile, taaki test aur production ki keys alag rahein. Keys credentials file mein jaati hain, Git mein kabhi nahi.

## Lab: Regions aur AZs Dekho

Lab. Console mein Region badal kar dekho ki list badalti hai. Phir CloudShell kholo, browser ke andar ka terminal jisme AWS CLI pehle se hai. Regions ki list nikalo, phir apne Region ke AZs ginno. Ye output hamare practice emulator ka hai, apne account par khud chala kar milao. Laptop par CLI ke liye IAM user ki keys chahiye, wo agle session mein.

## Recap aur Bridge

Recap: Region, AZ, edge location aur CLI ki aadatein. Ab asli kaam: pehla EC2 instance.

---

# EPISODE 3: Pehla EC2 Instance

## Ticket: Server Aaj Chahiye

EC2, Elastic Compute Cloud, se kuch minute mein ek virtual server milta hai. Launch form chhota lagta hai, par do defaults aapko pareshan kar sakte hain. Har section dhyaan se bharte hain.

## AMI, Instance Type aur Key Pair

Naam aur tags: Name aur Owner. AMI, Amazon Machine Image, matlab operating system ki image. Dhyaan: console mein pehle se Amazon Linux chuna hota hai. Ubuntu chahiye to badlo, kyunki login user alag hai: Ubuntu par ubuntu, Amazon Linux par ec2-user. Instance type t3.micro: t family, 3 generation, micro size. AMI aur type ka architecture milna chahiye: t3 x86 hai, t4g ARM. Key pair ka dialog Launch se pehle poora karo; private key sirf ek baar download hoti hai.

## Security Group

Security group instance ka virtual firewall hai. Inbound mein jo likha hai wahi andar aata hai, baaki sab band. Doosra default yahi hai: SSH ka source "Anywhere" chuna hota hai. Use "My IP" karo. HTTP 80 sabke liye theek hai. Aur security group stateful hai: andar aane di hui request ka jawab apne aap bahar jaata hai.

## Paise Dene ke Tareeke

On-Demand: jab chalao tab ka paisa, seekhne ke liye yahi. Savings Plan ya Reserved: ek ya teen saal ka commitment, daam kam. Spot: khaali capacity badi chhoot par, par AWS do minute ke notice par wapas le sakta hai, to sirf wo kaam jo beech mein ruk sake. Dedicated Host: poora physical server aapka, license ya compliance ke liye. Families: t chhota burst wala kaam, m aam, c CPU, r memory.

## Lab: Launch aur SSH

Lab. Ubuntu instance, naam atithi-web-1, tag Owner mein apna naam, t3.micro, nayi key pair, aur security group mein 22 sirf My IP se. Running hote hi public IPv4 copy karo. chmod 400, warna SSH key ko mana kar dega. Login karke uname -a aur df -h. Ye wahi Linux hai jo aapne ab tak seekha, bas AWS ke data centre mein.

## Recap aur Bridge

Recap: AMI, instance type, key pair, security group aur SSH. Ek server haath se set up ho gaya. Das hue to? Aur band kiye bina bill kaise rukega? Agle episode mein.

---

# EPISODE 4: User Data, Metadata aur Safai

## Page Ki Jagah "Welcome to nginx"

Instance launch kiya, setup script di, aur browser mein apne page ki jagah nginx ka default page. Humare saath yahi hua. Script ki aakhri line galat save hui thi. Is episode mein user data, use kaise jaanchein, aur kaam ke baad safai.

## User Data

User data ek script hai jo pehle boot par root ban kar chalti hai. Ye Ubuntu wali hai; Amazon Linux par dnf lagega. Sabse zaroori baat: sirf pehle boot par. Baad mein user data badalne se dobara nahi chalegi; server par haath se theek karo ya naya instance banao. Page galat ho to nginx ko dosh dene se pehle saved user data wapas padho, aur cloud-init-output.log dekho.

## Instance Metadata: IMDSv2

Instance apne baare mein ek khaas address se pooch sakta hai: 169.254.169.254. IMDSv2 mein pehle PUT se token, phir token ke saath GET. Bina token 401, aur token ke saath jawab. Launch ke Advanced mein metadata version "V2 only" chuno. Instance ko IAM role mila ho to uske temporary credentials bhi yahin se milte hain, isliye is raaste ko halke mein mat lo.

## Stop, Terminate aur Paisa

Stop: compute ka paisa band, par EBS volume ka chalu. Start karoge to public IP naya milega; humne yahi dekha. Pakka address chahiye to Elastic IP, jo instance na ho tab bhi paise leta hai, to kaam khatam hote hi release karo. Terminate: instance hamesha ke liye gaya, aur default setting mein root volume bhi. Lab ke baad stop nahi, terminate.

## SSH Na Chale to

Error ka text batata hai kahan dekhna hai. Timed out: jawab hi nahi aaya; security group, galat IP, ya public address hai hi nahi. Permission denied: server tak pahunche, par key ya user galat. Refused: machine ne jawab diya, par us port par koi sun nahi raha. Aur unprotected key: chmod 400. Web ke liye bhi yahi farq: nginx band kiya to port 80 par refused, aur security group mein jo port nahi, wahan request latakti rahi.

## Lab: Web Server aur Safai

Is session ka ticket, ATITHI-008. Mrs. Mehta kehti hain: "Pehla server aaj hi live ho jaye. Bas ek simple page dikhna chahiye, aur sirf meri team andar ja sake." Done when: browser mein page dikhe, SSH sirf aapke apne IP se chale, aur har cheez par tag lagi ho.

Lab. atithi-web-2, Ubuntu, upar wali user data, 22 sirf My IP, 80 sabke liye, metadata V2 only. Browser mein http://PUBLIC_IP kholo, https nahi. Humare real run mein page instance running hone ke lagbhag 36 second baad aa gaya. Phir dono instances terminate karo, security group aur key pair alag se delete karo, aur Volumes, Elastic IPs aur Snapshots dekho. Handover note mein gaps likho: ek hi server, sirf HTTP, haath se setup.

## Recap aur Bridge

Recap: user data, IMDSv2, instance states, error padhna aur safai. Ab tak account mein aap akele the. Team mein das log aayein to kaun kya kar sakta hai? Agle session mein IAM.
