# 🎙️ 02a: TELEPROMPTER / READ-ALOUD SCRIPT: SESSION-08_aws-ec2-basics

*Extracted word-for-word from `02_script.md` by `tools/teleprompter/extract.py` (voiceover prose only; [VISUAL] directives, code fences and metadata removed; markdown stripped). If you edit spoken text, edit the script first, then re-run extraction. `teleprompter/` videos are built from this file.*

**Spoken words:** ~3,055 · **Episodes:** 4

---

# EPISODE 1: AWS Account

## Bhoola Hua Hall, Bada Bill (sirf kahaani)

Ab tak hum ek hall ke andar the: event team, taale, logbooks, parchiyan. Wo hall landlord se book hua tha, aur aaj hum us landlord se milte hain. Atithi landlord ke office mein account kholta hai. Ek student ne seekhne ke liye ek bahut bada hall book kiya, aur chhodna bhool gaya. Mahine ke ant mein bill aaya to hosh ud gaye. Isliye kuch bhi book karne se pehle teen kaam. Ek: jis owner ne landlord ke saath dastakhat kiye, uski chaabi ek tijori mein, aur tijori par ek doosra taala. Roz ka kaam owner nahi, Atithi ka staff karega, apne seemit badge ke saath. Do: deewar par ek meter, jo mahine ke budget ka assi percent hote hi ghanti bajaye. Teen: saaf samajh ki kya landlord sambhalega aur kya Atithi. Campus, buildings, floors aur soundproof deewarein landlord ki zimmedari hain. Hall ke andar event team ke updates, darwaze ke guard ki list, Atithi ke staff ke account, aur guests ka data, ye sab Atithi ki zimmedari. Ab asli naam.

## Ab Asli Naam: AWS Account, Root User aur MFA

Landlord AWS hai, Amazon Web Services, aur uska office aapka AWS account aur console. Owner root user hai: wahi email jisse aapne account banaya. Uske paas poora control hai, aur use kuch rok nahi sakta. Wo chaabi jitni kaam ki hai, utni hi khatarnaak. Isliye root par turant MFA lagao, yaani multi-factor authentication, ek authenticator app jo aapke phone par ek badalta hua code deta hai. Aur ek rule: root se roz ka kaam nahi karte. Roz ke kaam ke liye IAM user ya role, jo hum agle session mein detail se banayenge. Root ko sirf wo kaam do jo sirf root hi kar sakta hai, jaise account band karna. Root ki access keys, yaani code se AWS ko call karne wali keys, kabhi mat banao. Meter budget alert hai, aur zimmedari ka batwara shared responsibility model. Dono ab detail mein.

## Billing aur Free Tier

Account mein sabse pehle Billing mein Budgets. Ek mahine ka budget tay karo, aur jab wo assi percent tak pahunche to email aaye. Alert se pehle bhi, kharch ka naksha dekhne ke liye Cost Explorer hai. Har resource par Owner aur Purpose tag lagao, aur billing mein un tags ko cost allocation ke liye ek baar activate karo, taaki Cost Explorer mein dikhe ki kharch kiska hai. Free tier ke rules aaj kal badalte rehte hain: kuch accounts ko credits milte hain, kuch ko purane tareeke se kuch ghante ka free usage. Isliye course ka koi number mat maano, wahi padho jo aapke apne account ke billing page par likha hai. Ek aur baat: kuch cheezein sirf chalti rehne par paise leti hain, jaise running instance, ek Elastic IP jo kisi instance se juda nahi, ya badi EBS volumes. AWS ab public IPv4 address par bhi ghante ke hisaab se charge karta hai, aur rate pricing page par hai. Alert lagao, aur kaam khatam hote hi safai karo.

## Shared Responsibility: AWS ki ya Aapki?

Agar kuch toota to kiski zimmedari hai? AWS ki zimmedari hai data centers, bijli, physical servers aur hypervisor. Ise security of the cloud kehte hain. Aapki zimmedari hai instance ke andar aur uske aas paas ki cheezein: operating system aur uske updates, security group ke rules, IAM ke users, aur application ka data. Ise security in the cloud kehte hain. Ye batwara AWS khud shared responsibility model kehta hai. Isliye jis instance mein aapne Ubuntu rakha, uske security updates aapko chalane hain, AWS nahi chalayega. Aur jis security group mein poori duniya ke liye SSH khol diya, uska dosh AWS ka nahi. Aage RDS aur S3 mein ye line thodi upar khiskegi, kyunki wahan AWS zyada kaam sambhalta hai, par ye batwara hamesha rahega.

## Lab: Account ki Checklist

Lab: apne account par ye checklist poori karo. Ek: root user par MFA. Do: ek monthly budget banao jo assi percent par email bheje. Teen: Cost Explorer chalu karo. Chaar: ek Region chuno jisme aap kaam karoge, aur har console page ke upar kone mein wahi dikh raha hai ye confirm karo. Paanch: account ka ek alias banao, taaki login URL yaad rakhna aasaan ho. Ye dus minute ka kaam hai. Har kadam ka screenshot apni notebook mein rakho. Ye aapko bade bill aur bade risk, dono se bachata hai.

## Recap aur Bridge

Recap: root par MFA, roz ka kaam root se nahi, root ki keys kabhi nahi, budget alert, aur shared responsibility. Ab sawaal: AWS ke data centers kahan kahan hain, aur ye aapke design ko kaise badalta hai? Agle episode mein. Kahaani mein agla kadam: landlord ka sheher, uske alag alag campus, aur ek campus mein baadh.

---

# EPISODE 2: Region, Availability Zone aur Edge

## Ek Campus mein Baadh (sirf kahaani)

Landlord ke kai sheher hain. Har sheher mein kai alag campus, har ek ki apni bijli aur apna intezaam, aur sheher ke andar tez private sadkon se jude hue. Maan lo Atithi ke saare halls ek hi campus mein hain, aur us campus mein baadh aa gayi. Poora business band. Agar Atithi ne ek hall doosre campus mein bhi book kiya hota, to wo chalta rehta. Landlord ke paas ek aur cheez hai: bahut saare shehron mein chhote pickup counters, jahan se guests brochure apne ghar ke paas se le lete hain. Aur sheher kaise chunein? Teen sawaal: guests kitne paas hain, kanoon kya kehta hai, aur kiraya kitna hai. Ek sheher ki booking doosre sheher ke office mein dikhti bhi nahi. Ab asli naam.

## Ab Asli Naam: Region, Availability Zone aur Edge Location

Sheher Region hai, jaise Mumbai ya Frankfurt. Har Region mein kai Availability Zones hote hain: har AZ ek ya zyada data centers hai, apni bijli aur apne network ke saath, aur Region ke andar tez, kam latency wale links se juda. Ek AZ gira to doosra chalta rehta hai. Isliye app ko do AZs mein chalane se wo ek AZ ke girne par bhi zinda rehti hai. Isi ko high availability ki pehli seedhi kehte hain. Edge locations chhote points hain jo bahut saare shehron mein hain. Wo CloudFront jaisi services ke liye kaam aate hain, jo content ko user ke paas se deti hain, aur jinhe hum S3 ke session mein dekhenge. Aur ek zaroori baat: ek Region ki cheezein doosre Region mein nahi dikhtin. Har Region apne aap mein alag hai.

## Region Chunne ke Teen Sawaal

Region chunna sirf doori ka sawaal nahi. Teen sawaal poochho. Ek, users kitne paas hain? Kareeb ka Region jawab jaldi deta hai. Do, kanoon kya kehta hai? Kuch data ko apne desh ke andar hi rakhna hota hai. Teen, daam kya hai? Wahi instance type alag Regions mein alag daam par milta hai. Aur ek chhoti baat: har nayi service har Region mein ek saath nahi aati. Seekhne ke liye ek hi Region mein kaam karo, taaki cheezein bikhri na rahein. Ek aam galti: instance ek Region mein banaya, aur doosre Region ka console khol kar dhoondh rahe ho, aur lagta hai ki gayab ho gaya.

## AWS CLI ki Chhoti Adatein

AWS CLI ki chaar chhoti adatein roz kaam aati hain. Pehli: aws sts get-caller-identity. Ye batata hai ki aap abhi kaun ho aur kis account mein. Jab bhi koi command ajeeb chale, pehle ye chalao. Doosri: --output. Wahi jawab table, text ya json mein dekh sakte ho. Teesri: --query, jo jawab mein se sirf wo hissa chunta hai jo aapko chahiye, jaise "Regions[].RegionName". Is chhoti bhasha ka naam JMESPath hai, aur Session 7 ka boto3 isi jawab ko Python mein dictionary bana kar deta hai. Chauthi: profile. aws configure --profile atithi ek alag naam se alag keys rakhta hai, aur command ke saath --profile atithi ya export AWS_PROFILE=atithi lagane se wahi use hoti hain. Isse test aur production ke accounts aapas mein nahi milte.

## Lab: Regions aur AZs Khud Dekho

Lab. Console ke upar kone mein Region ka chunav dekho, aur ek do baar badal kar dekho ki page badal jaata hai. Ab command line se. Sabse aasaan tareeka hai AWS CloudShell: console mein ek chhota terminal-icon hai, jo browser ke andar ek terminal kholta hai, aur wahan AWS ke tool pehle se lage hain, aur aapke login ke saath chalte hain. Wahan aws ec2 describe-regions --query "Regions[].RegionName" --output text chalao: Regions ki list. Phir aws ec2 describe-availability-zones --region ap-south-1 --query "AvailabilityZones[].ZoneName": Mumbai ke AZs. Gino kitne hain. Agar apne laptop se chalana chahte ho to AWS CLI install karke aws configure chalana hoga, jisme IAM user ki keys lagti hain. Wo keys hum agle session mein banayenge. Root ki keys kabhi nahi. Ye jaankari tab kaam aayegi jab hum load balancer aur Auto Scaling lagayenge.

## Recap aur Bridge

Recap: Region, Availability Zone aur edge location. Ab asli kaam: pehla EC2 instance. Kahaani mein agla kadam: Atithi apna pehla hall khud book karta hai.

---

# EPISODE 3: Pehla EC2 Instance

## Pehla Hall Book Karna (sirf kahaani)

Atithi apna pehla hall khud book karta hai. Booking form mein paanch faisle hain. Ek: hall par naam ki parchi, aur kiska hai. Do: kaun sa set-up hall photocopy karna hai, jisme kisi event company ki team pehle se briefed hai. Teen: hall ka size, ek chhote meeting room se ballroom tak, aur uska kaam: aam hall, bahut saari working teams wala, lambi tables wala, ya storage wala. Chaar: hall ke darwaze ki chaabi, jo counter par sirf ek baar milti hai. Paanch: darwaze par ek guard, jiske paas list hai. Back door, number 22, sirf aapke apne address se. Public door, number 80, sabke liye. Jo darwaza list mein nahi, wo band. Aur guard yaad rakhta hai ki kaun bahar gaya, isliye uska jawab wapas andar aane deta hai. Booking ke tareeke bhi alag hain: ghante ke hisaab se; lambe vaade par kam kiraya; landlord ke khaali pade halls badi chhoot par, jo wo do minute ki notice par wapas le sakta hai; ya ek poora floor sirf aapke liye. Ab asli naam.

## Ab Asli Naam: EC2, AMI, Instance Type, Key Pair aur Security Group

EC2, yaani Elastic Compute Cloud, AWS ki wo service hai jisse aap ek virtual server lete ho: ek EC2 instance. Ek button dabao aur kuch minute mein ek Linux machine aapke saamne hoti hai, bilkul waisi jisse aap pichhle sessions mein khelte aaye ho. Launch form ke paanch faisle. Ek, naam aur tags: ek Name aur ek Owner, taaki baad mein pata chale ki ye instance kiska hai. Do, AMI, yaani Amazon Machine Image: operating system aur setup ki ek image jisse instance banta hai, jaise Ubuntu ya Amazon Linux. Teen, instance type, jaise t3.micro. Naam ko ek line mein padho: t family hai, 3 generation hai, aur micro size hai. Isse CPU aur RAM tay hoti hai. Chaar, key pair, jisse aap SSH se login karoge. Paanch, network aur security group, jo instance ka virtual firewall hai. Seekhne ke liye wo type chuno jis par console khud "free tier eligible" likhta hai. Ek jodi ka dhyaan: AMI ki architecture aur instance type ki architecture milni chahiye. t3 x86 hai aur t4g ARM (Graviton). ARM wali AMI ko t3.micro par chalane ki koshish karo to error aata hai; humne emulator mein yahi dekha.

## Security Group: Instance ka Firewall

Security group instance ka virtual firewall hai, rules ki ek list. Inbound rules batate hain ki andar kaun aa sakta hai. SSH ke liye port 22, jo sirf aapke apne IP ke liye kholo. Console mein ek option hai "My IP", use chuno, poori duniya ke liye nahi. Web ke liye 80 ya 443 sabke liye khola ja sakta hai. Jo port list mein nahi hai, wo by default band hai. Outbound rules by default sab kuch bahar jaane dete hain. Aur security group stateful hai. Jo request andar aane di, uska jawab bahar jaane ke liye alag rule nahi likhna padta. Security group us connection ko yaad rakhta hai.

## EC2 ke Pricing Models

Instance ka size jaise tay hota hai, waise hi paise dene ke tareeke bhi alag hain. On-Demand: jab chaho chalao, jab chaho band karo, aur sirf us samay ka paisa do. Seekhne aur naye kaam ke liye yahi theek hai. Savings Plan ya Reserved: aap ek ya teen saal ka vaada karte ho, aur daam kam ho jaata hai. Ye tab sahi hai jab aapko pakka pata ho ki instance hamesha chalega. Spot: AWS ki khaali padi capacity, badi chhoot par. Par AWS kabhi bhi use wapas le sakta hai, do minute ki notice par. To Spot un kaamon ke liye hai jo beech mein rukne par bhi kharab nahi hote. Aur Dedicated Host mein ek poora physical server sirf aapka hota hai, jo kuch kanooni ya license ki zaroorat mein kaam aata hai. Instance type ki family bhi dekho: t kabhi kabhi tez chalne wale chhote kaam ke liye, m aam kaam ke liye, c zyada CPU ke liye, r zyada memory ke liye. Seekhne mein t family kaafi hai.

## Lab: Launch aur SSH

Lab. Ek Ubuntu ya Amazon Linux instance launch karo. Naam atithi-web-1, tag Owner mein apna naam. Key pair banao, aur .pem file download hogi. Wo key sirf ek hi baar milti hai, use surakshit rakho. Laptop par chmod 400 atithi-key.pem, warna SSH khud mana kar dega. Security group mein 22 sirf My IP ke liye. Instance Running hote hi public IPv4 address copy karo aur ssh -i atithi-key.pem ubuntu@IP chalao. Amazon Linux par user ka naam ec2-user hota hai. Andar pahunch kar uname -a aur df -h chalao. Ye wahi Linux hai jise Session 3 se Session 5B tak aapne seekha, bas ab ye AWS ke data center mein chal raha hai. Aapne abhi cloud mein ek asli server banaya.

## Recap aur Bridge

Recap: AMI, instance type, key pair, security group aur SSH. Ab is instance par kaam: bina haath lagaye setup, aur sabse zaroori, safai. Kahaani mein agla kadam: har naye hall ki pehli opening par event team ko ek likhi hui parchi.

---

# EPISODE 4: User Data, Metadata aur Safai

## Har Hall mein Wahi Setup? (sirf kahaani)

Ek hall haath se set up karna theek hai. Par dus halls? Pagalpan. Isliye landlord ek suvidha deta hai: hall ki pehli opening par event team ko ek likhi hui parchi de do. Team use ek baar padh kar hall khud taiyaar kar deti hai, aapke andar aaye bina. Hall ke andar deewar par ek chhota info board bhi hai. Wo sirf hall ke andar walon ko jawab deta hai, aur pehle ek taaza token maangta hai. Us board par hall ki apni jaankari hai, aur hall ka duty badge bhi, isliye us tak pahunch sambhal kar deni chahiye. Aur hall ki teen haalat samjho. Khula hall ka kiraya lagta hai. Thodi der ke liye band kiya, to hall ka kiraya ruk jaata hai, par us se jude storeroom ka chalta rehta hai, aur dobara kholne par hall ka sadak wala address badal jaata hai. Aur booking chhod di, to hall hamesha ke liye gaya. Ab asli naam.

## Ab Asli Naam: User Data aur IMDSv2

Pehli opening wali parchi user data hai: ek shell script jo instance ke pehle boot par root ke taur par chalti hai.

Ye Ubuntu ke liye hai. Amazon Linux par apt-get ki jagah dnf aur nginx ka apna package chalega. Do cheezein yaad rakho. Ye script by default sirf pehle boot par chalti hai. Aur uska output /var/log/cloud-init-output.log mein milta hai, jahan galti dhoondhni ho to wahin jao. Isse har naya instance khud taiyaar hota hai, aur ye wahi soch hai jo aage Auto Scaling aur infrastructure as code mein baar baar dikhegi. Info board instance metadata service hai, jo instance ke andar se hi ek khaas address, 169.254.169.254, par milti hai. Naye tareeke, IMDSv2, mein pehle PUT se ek chhota token maangte ho, phir us token ke saath poochte ho, jaise instance-id. Isi service se instance ko diye gaye IAM role ke temporary credentials bhi milte hain, isliye us address tak ki pahunch sambhal kar deni chahiye.

## Stop, Terminate aur Paisa

Instance ki haalat samjho. Running mein compute ka paisa lagta hai. Stop karne par instance band ho jaata hai aur compute ka paisa ruk jaata hai, par us se judi EBS volume ka paisa chalta rehta hai. Terminate yaani instance hamesha ke liye gaya, aur by default uski root volume bhi. Ek baat aur: instance ka public IP, jo by default milta hai, stop aur start ke baad badal jaata hai. Pakka address chahiye to Elastic IP lena padta hai, aur wo bhi paise leta hai. Isliye test ke baad stop nahi, terminate karo. Aur phir dekho ki koi volume ya Elastic IP bacha to nahi.

## SSH Na Chale to: Teen Error, Teen Layer

SSH na chale to error ka text hi aapko sahi jagah bhejta hai. Pehla: Connection timed out. Packet ko jawab hi nahi mila. Raaste mein kuch roka hua hai: security group mein 22 nahi hai, ya aapka IP badal gaya hai aur My IP wala rule purana hai, ya aapne galat public IP daala. Doosra: Permission denied (publickey). Aap sshd tak pahunche, par key ya user ka naam galat hai. Galat .pem, galat user, jaise Ubuntu par ubuntu aur Amazon Linux par ec2-user, ya -i bhoolna. Teesra: Connection refused. Instance tak pahunche, security group ne roka bhi nahi, par port 22 par koi sun hi nahi raha: ssh service andar band hai. Aur ek chautha: UNPROTECTED PRIVATE KEY FILE. Matlab .pem ke permissions khule hain, chmod 400 lagao. Ye wahi layer-by-layer soch hai jo Session 5 mein thi: kaun si layer tak pahunche aur kahan ruke.

## Lab: Web Server wala Instance aur Safai

Is lab ka ticket, ATITHI-008. Mrs. Mehta kehti hain: "Pehla server aaj hi live ho jaye. Bas ek simple page dikhna chahiye, aur sirf meri team andar ja sake." Done when: browser mein page dikhe, SSH sirf aapke apne IP se chale, aur har cheez par tag lagi ho. Lab. Ek naya instance launch karo, naam atithi-web-2. Advanced mein user data ke andar upar wali script daalo. Security group mein 22 My IP ke liye aur 80 sabke liye. Do teen minute baad browser mein http://PUBLIC_IP kholo: Atithi ka page, aur neeche instance ka hostname. Dhyaan rahe, browser kabhi kabhi https jodne ki koshish karta hai. Ye abhi sirf http par chalega. Agar na dikhe to teen jagah dekho. Pehla, instance Running hai aur status checks poore hue? Doosra, security group mein 80 hai? Teesra, cloud-init-output.log, jo SSH karke padho. Ye wahi tareeka hai jo Session 5 mein tha, andar se bahar. Kaam khatam hote hi dono instances ko terminate karo, aur EC2 ke Volumes aur Elastic IPs ke pages par dekho ki kuch bacha to nahi. Ab handover note likho: kya banaya, kaise pahunchenge, kitna kharcha, kaise undo karte hain, aur known gaps. Yahan gaps ye hain: ek hi server hai, sirf http hai, aur setup haath se kiya gaya hai. Ye gaps aage ke sessions bharenge.

## Recap aur Bridge

Recap: user data se apne aap setup, IMDSv2, instance ki haalat aur safai. Ab ek bada sawaal: account mein aap akele ho, par Atithi mein kai log kaam karenge. AWS account mein kaun kya kar sakta hai? Agla session isi ke baare mein hai: IAM. Kahaani mein agla kadam: landlord ke office mein Atithi ka staff, unke permission letters, aur duty badges.
