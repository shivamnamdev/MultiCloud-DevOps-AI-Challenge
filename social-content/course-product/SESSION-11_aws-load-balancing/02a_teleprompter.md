# 🎙️ 02a: TELEPROMPTER / READ-ALOUD SCRIPT: SESSION-11_aws-load-balancing

*Extracted word-for-word from `02_script.md` by `tools/teleprompter/extract.py` (voiceover prose only; [VISUAL] directives, code fences and metadata removed; markdown stripped). If you edit spoken text, edit the script first, then re-run extraction. `teleprompter/` videos are built from this file.*

**Spoken words:** ~3,200 · **Episodes:** 4

---

# EPISODE 1: Load Balancer kyun

## Main Gate ka Marshal (sirf kahaani)

Pichhle session mein Atithi ne festival season ke liye ek jaise kai halls book karna seekha. Ab maan lo bees halls khule hain. Guest kis hall mein jaaye? Ek hi darwaze par sau guests ki line hai. Isliye main gate par ek marshal khada hota hai. Uske teen kaam hain. Ek, guests ko halls mein baantna: baari baari se, ya us hall mein jahan sabse kam guests hain. Do, ek chhota messenger har hall se poochhta rehta hai, "kya aap khule ho?", aur jo jawab nahi deta, us tak guest nahi bheje jaate. Teen, guests ko sirf ek address pata hota hai, gate ka; peeche halls badalte, badhte aur ghat-te rehte hain. Kabhi ek guest ko ek hi hall par chipkana padta hai, kyunki uski kahaani usi hall mein rakhi hai. Par wo hall band hua, to kahaani gayi. Behtar hai ki koi hall guest ki kahaani apne paas na rakhe. Aur ek baat: hall ko lagta hai ki guest marshal ke saath aaya, isliye marshal ek chit mein guest ka asli address likh kar deta hai. Par chit koi guest khud bhi bana kar la sakta hai, isliye bharosa sirf marshal ki likhi chit par. Ab asli naam.

## Ab Asli Naam: Load Balancer ke Teen Kaam

Marshal load balancer hai. Uske teen kaam hain. Ek, load baantna, taaki koi ek instance overload na ho. Do, health check: wo har instance se ek chhoti request bhejta rehta hai, aur jo fail ho use traffic nahi bhejta. Teen, ek hi address: users ek hi naam par aate hain, aur peeche instances badalte, badhte aur ghat-te rehte hain. Isliye load balancer aur Auto Scaling hamesha saath chalte hain: ek instances ki ginti sambhalta hai aur doosra traffic ka raasta. AWS mein is service ka naam Elastic Load Balancing, ELB, hai, aur wo ek saath kai Availability Zones mein phailti hai.

## Baantne ke Tareeke aur Sticky Sessions

Load balancer requests ko kai tareekon se baant sakta hai. Baari baari se, yaani round robin. Ya us instance ko jisme sabse kam requests chal rahi hain. Kabhi kabhi ek user ko ek hi instance par chipkana padta hai, jaise jab uska session usi instance ki memory mein rakha ho. Ise sticky session kehte hain, aur ye ek cookie se hota hai. Par sticky sessions scaling ko mushkil banate hain: wo instance gaya to user ka session gaya. Behtar design: instance mein session mat rakho. Session ko database ya cache mein rakho, taaki koi bhi instance kisi bhi user ko sambhal sake. Session 10 mein humne ise stateless kaha tha.

## Client ka Asli IP: X-Forwarded-For

Ek chhoti par aham baat. Jab load balancer request ko instance tak bhejta hai, to instance ko request load balancer ke IP se aati dikhti hai, client se nahi. Isliye access log mein har request ka IP load balancer ka hi hota hai. Client ka asli IP load balancer ek header mein likh kar bhejta hai, jiska naam X-Forwarded-For hai. Nginx ya app ko wo header padhna aur log mein likhna sikhana padta hai. Ye security aur debugging dono ke liye zaroori hai, kyunki warna "koi bahut requests bhej raha hai" ka pata hi nahi chalta ki wo kaun hai. Ek aur dhyaan: ye header koi bhi client khud bhi bhej sakta hai, isliye usme bharosemand sirf wahi hissa maano jo aapke apne load balancer ne joda.

## Lab: Do Instances, Do Pages

Lab ki taiyaari. Do instances launch karo, alag alag AZs mein. User data wahi jo Session 8 mein tha, par page mein instance ka hostname:

Is session ka ticket, ATITHI-011. Mrs. Mehta kehti hain: "Guests ko ek hi address pata ho, aur ek server kharab ho jaye to guests ko pata na chale." Done when: load balancer active ho aur das requests do instances mein paanch paanch baantein, instances sirf load balancer se hi sunein, ek instance ka nginx band karo to kuch der baad saari requests doosre se aayein, aur group use badal de. Ant mein handover note likhna aur ye bhi ki kuch second ke liye 502 dikh sakta hai.

Security group mein 80 kholo. Dono ke public address do alag tabs mein kholo: do alag naam dikhne chahiye. Agle episodes mein inhi ke aage load balancer lagayenge. Abhi in dono ko chalta rehne do.

## Recap aur Bridge

Recap: load balancer kya karta hai, kyun, aur client ka asli IP kahan milta hai. Ab AWS ke options: ALB aur NLB, aur kab kaun. Kahaani mein agla kadam: do tarah ke marshal.

---

# EPISODE 2: ALB vs NLB

## Do Tarah ke Marshal (sirf kahaani)

Marshal do tarah ke hote hain. Pehla har guest ka letter kholta hai, padhta hai ki guest kahan jaana chahta hai, bookings, photos ya admin, aur use sahi halls ke set tak bhejta hai. Uske paas ek numbered suchi hai: upar se neeche padhta hai, jo pehli line mile wahi chalti hai, aur sabse neeche ek line baaki sabko sambhalti hai. Doosra marshal kuch nahi kholta. Wo sealed parcels ko bahut tez aage badhata hai, aur har campus mein uska ek pakka address plate hota hai, jise guest apni list mein likh sakte hain. Aur dono ka kiraya lagta hai: jitne ghante khade rahe, aur jitni baat-cheet sambhali. Ek marshal ke paas paanch lines sasti padti hain, paanch alag marshal mehnge, par ek line ki galti paanchon par asar karti hai. Ab asli naam.

## Ab Asli Naam: Application Load Balancer

Letter kholne wala marshal Application Load Balancer, ALB, hai. Wo OSI ki layer 7 par kaam karta hai, yaani HTTP aur HTTPS samajhta hai. Wo request ka path, host naam, header ya query dekhkar routing karta hai. Jaise /api/* booking ki API wale instances ko, /photos/* photo wale instances ko, aur admin.atithi.example admin wale instances ko. Ek hi ALB ke peeche kai alag services chal sakti hain, isliye microservices aur containers ke liye ALB natural choice hai. Wo WebSocket aur HTTP/2 jaise naye tareeke bhi sambhalta hai. Aur wo apne aap kai AZs mein cross-zone baantta hai.

## Network Load Balancer aur Baaki

Network Load Balancer, NLB, request ke andar nahi dekhta. Wo layer 4 par TCP aur UDP ko bahut tez, bahut kam deri ke saath forward karta hai. Har AZ ke liye ek static IP mil sakta hai, jo tab kaam aata hai jab client ko firewall mein ek fixed address likhna ho. Aur wo client ka asli IP instance tak le jaata hai. Gateway Load Balancer ek aur prakaar hai, jo security appliances, jaise inspection wale firewalls, ke liye hai. Classic Load Balancer purana hai aur naye kaam ke liye nahi chuna jaata. Seedha niyam: web aur HTTP ke liye ALB. Bahut tez ya non-HTTP traffic ke liye, ya fixed address ke liye, NLB.

## Listener aur Rules

Listener batata hai load balancer kaun se port par sunega, jaise 80 ya 443. Listener ke andar rules: pehla rule, agar path /api/ se shuru ho to API wale target group ko. Doosra rule, agar host admin ka ho to admin ko. Aur ek default rule, jo baaki sabko sambhalta hai. Rules ko ek tay kram mein dekha jaata hai, pehla jo milta hai wahi chalta hai, isliye kram ka dhyaan rakho. Ye wahi case ka tareeka hai jo Session 6 mein dekha tha: ek lambi if ki chain ki jagah saaf suchi.

## Load Balancer ka Kharch: Ek ya Kai?

Load balancer ka bhi bill aata hai: ek hissa ghante ka, jab tak wo bana hua hai, aur ek hissa is par ki kitni capacity use hui, jise LCU kehte hain. Isliye agar Atithi ki paanch chhoti services hain, aur aap har ek ke liye alag ALB bana do, to paanch ghante ke charge lagte hain. Ek ALB ke paanch rules sasta padta hai. Par iske apne sauda hain: ek rule ki galti paanchon services ko hila sakti hai. Isliye bade ya alag teams ke liye kabhi kabhi alag ALB hi theek hota hai. Ek aur jaankari: jis load balancer ka koi target nahi bacha, wo bhi bill banata hai. Isliye lab ke baad hamesha use hatao.

## Lab: Faisla Karo (Kagaz par)

Lab (kagaz par). Chhe situations ke liye tay karo ALB ya NLB. Path ke hisaab se routing: ALB. UDP par game server: NLB. Client ko ek fixed address chahiye: NLB. Normal website ke liye HTTP routing: ALB. Bahut zyada TCP traffic, HTTP samajhne ki zaroorat nahi: NLB. WebSocket wala chat app: ALB. Har jawab ke saath ek line likho ki kyun. Ye "kyun" hi interview mein poochha jaata hai, aur asli design meeting mein bhi. Ek ulta sawaal bhi socho: ALB ke saath fixed address chahiye to? Uske aage NLB ya Global Accelerator naam ki service lagti hai. Abhi bas ye yaad rakho ki jawab maujood hai.

## Recap aur Bridge

Recap: ALB aur NLB, listener aur rules. Ab andar ke hisse: target group, health check, HTTPS, aur domain ka naam. Kahaani mein agla kadam: marshal ka messenger, sealed envelope, aur directory.

---

# EPISODE 3: Target Groups, Health Checks, TLS aur Route 53

## Messenger, Sealed Envelope aur Directory (sirf kahaani)

Marshal ke paas halls ki ek list hai. Ek chhota messenger har kuch second mein har hall se poochhta hai: "kya aap khule ho?" Jo hall do baar lagataar jawab na de, wo list mein grey ho jaata hai, aur jab wo phir kuch baar jawab de, to wapas aa jaata hai. Achha jawab sirf "haan" nahi hota: hall ye bhi dekhta hai ki records office se baat ho rahi hai ya nahi. Par sawaal itna bhaari bhi na ho ki khud messenger hi bojh ban jaaye. Ab guest ki baat-cheet. Guest aur marshal ke beech baat ek sealed envelope mein hoti hai. Marshal ke paas ek bharosemand daftar ki di hui mohar hai, jisse guest ko pata chalta hai ki ye sach mein Atithi ka gate hai, aur envelope gate par hi khulta hai. Jo guest bina envelope ke aaye, use sealed entrance ki taraf bhej diya jaata hai. Aur guest gate tak pahunchta kaise hai? Directory se. Atithi ke naam ka ek register hai, jise chaar directory offices sambhalte hain. Usme ek entry marshal ki taraf ishaara karti hai, naam se, aur marshal ka address badle to bhi wo entry sahi jagah le jaati hai. Ab asli naam.

## Ab Asli Naam: Target Group, Health Check, TLS aur Route 53

Marshal ki list target group hai: instances, IP addresses ya Lambda functions ka wo set jise load balancer traffic bhejta hai. Messenger health check hai. Usme aap path dete ho, jaise /health, interval, aur kitni baar lagataar fail ya pass hone par target unhealthy ya healthy maana jaye. Console mein iske default dikhte hain, unhe dekh kar hi tay karo. Achha health endpoint sirf "200 OK" nahi deta. Wo ye bhi dekhta hai ki zaroori hisse, jaise database ka connection, kaam kar rahe hain. Par ise bhaari mat banao: agar har health check ek lamba kaam kare, to khud health check load ban jaata hai. Aur agar saare targets ek saath unhealthy dikhein, to ALB sabko phir se traffic bhejne lagta hai, kyunki sab band hone se behtar hai ki kuch to kaam kare. Sealed envelope TLS hai, mohar ACM ka certificate, aur directory DNS, jo AWS mein Route 53 hai. Teeno ab detail mein.

## TLS aur ACM Certificate

HTTPS ke liye certificate chahiye. Browser aur ALB ke beech baat TLS se encrypt hoti hai. AWS Certificate Manager, ACM, mein aap certificate le sakte ho, aur ALB ke 443 wale listener par laga sakte ho. Isse TLS termination kehte hain: TLS ALB par khatam hota hai, aur peeche instances ko ya to seedha HTTP ya naye setup mein phir HTTPS bheja jaata hai. Port 80 par ek listener rakho jo browser ko 443 par redirect kare, taaki koi bina encryption ke na reh jaaye. Certificate ek domain ke naam par hota hai, aur ACM ye pakka karne ke liye DNS validation maangta hai, yaani aapko dikhana padta hai ki wo domain aapka hai. Isliye is hisse ko tabhi chalao jab aapke paas apna domain ho.

## Domain ka Naam: Route 53

Ab tak users ko ALB ka lamba sa DNS naam dena padta tha. Asli users ko www.atithi.example chahiye. Naam se IP address ka kaam DNS karta hai, aur AWS ki DNS service Route 53 hai. Domain registrar se milta hai. Route 53 mein ek hosted zone banate ho, yaani us domain ke records ka register. Zone aapko chaar name servers deta hai, aur registrar ko batana padta hai ki ab ye chaar is domain ke liye jawab denge. Phir ALB ke liye ek alias record: type A, target aapka ALB. Alias isliye ki ALB ke IP badalte rehte hain, aur Route 53 unhe khud follow karta hai. CNAME bhi ek naam ko doosre naam se jod sakta hai, par zone ke sabse upar wale naam, yaani atithi.example, par CNAME ban hi nahi sakta, aur Route 53 AWS ke resources ki alias queries ka charge nahi leta. Isliye ALB, CloudFront aur S3 website ke liye alias. Route 53 mein routing policy bhi hoti hai: simple, weighted, latency, failover, aur health check bhi. Lab, agar apna domain hai: www ke liye A alias banao, target mein ALB chuno, aur dig www.atithi.example ya nslookup se jawab dekho. Domain nahi hai to ALB ka DNS naam kaafi hai.

## Health Check Fail Hone par Kya Dekhein

Health check fail ho to console mein target ke saamne ek wajah likhi hoti hai. Usse seedha sahi jagah jao. Timeout aaye, to health check instance tak pahuncha hi nahi: instance ke security group ne load balancer ko roka, ya port galat hai. Galat status code aaye, jaise 404 jab 200 chahiye tha, to ya to path galat hai ya app ne jawab galat diya. Connection refused aaye, to instance mil gaya par us port par koi service sun hi nahi rahi. Ye wahi layer-by-layer soch hai jo Session 5 aur Session 8 mein thi: kaun si layer tak pahunche aur kahan ruke.

## Lab: ALB Banao

Lab. Pehle target group web-tg: protocol HTTP, port 80, health check path /, aur Episode 1 ke do instances register karo. Phir ek Application Load Balancer banao: internet-facing, do alag AZs ke subnets, aur uska apna naya security group jisme 80 duniya ke liye khula ho. Listener 80 ko web-tg par forward karo. Provisioning ke baad ALB ka DNS naam browser mein kholo, aur baar baar refresh karo: instance ka hostname badalta dikhega. Ab ek instance par sudo systemctl stop nginx chalao. Kuch der mein uska target unhealthy dikhega, aur saari requests sirf doosre instance ko jaayengi. Phir nginx wapas chalu karo aur dekho ki target phir healthy ho jaata hai.

## Recap aur Bridge

Recap: target group, health check, HTTPS, aur Route 53 ka alias record. Ab sab ko jodte hain: load balancer ke peeche Auto Scaling Group, aur jab sab toote to kya dekhein. Kahaani mein agla kadam: marshal ke peeche apne aap badhte aur theek hote halls.

---

# EPISODE 4: ALB + ASG aur Debugging

## Khud Theek, Khud Badhne Wala Intezaam (sirf kahaani)

Ab Atithi wo intezaam banata hai jo badi companies chalati hain. Gate par marshal, aur uske peeche apne aap book hone wale halls, do campus mein. Ek hall bimar ho jaaye, to marshal use list mein grey karta hai aur booking ke intezaam ko batata hai, jo us hall ko chhod kar naya book kar deta hai. Jo guests us hall ke andar pehle se hain, unhe kaam poora karne diya jaata hai, phir hall jaata hai. Guards ki ek zanjeer bhi hai. Marshal ka guard har guest ko andar aane deta hai. Par har hall ka guard sirf unhe andar aane deta hai jinhe marshal ke guard ne bheja ho. Koi seedha hall ke darwaze par aaye, to wapas. Aur jab hall ka naya version aaye, to marshal pehle sau mein se sirf dus guests ko naye hall ki taraf bhejta hai. Sab theek raha to aur, warna ek pal mein sab wapas purane par. Ab asli naam.

## Ab Asli Naam: ALB + ASG aur Security Group Chain

Apne aap book hone wale halls Auto Scaling Group hain, aur guards ki zanjeer security groups ki chain. Ek achha pattern: ALB ke security group mein 80 aur 443 poori duniya ke liye kholo. Instances ke security group mein port 80 sirf ALB ke security group se allow karo. Yahan source mein IP range nahi, balki ALB ka security group likho. Isse instances seedha internet se nahi, sirf load balancer ke raaste se hi milte hain. Ye defence in depth ka seedha udaharan hai, aur isse instances ke public IP ki zaroorat bhi kam ho jaati hai. Session 14 mein hum instances ko private subnet mein rakhne tak ye soch le jayenge.

## ASG ko Target Group se Jodna

ASG ko target group se attach karo. Ab ek zaroori setting: health check type ko EC2 se ELB karo. EC2 type tabhi instance badalta hai jab instance khud fail ho jaye. ELB type tab bhi badalta hai jab load balancer use unhealthy dekhe, chahe instance chal raha ho par site na chal rahi ho. Saath mein ek grace period do, taaki naye instance ko boot hone ka samay mile, aur wo turant unhealthy na maana jaye. Aur jab instance hataya jaata hai, to load balancer pehle chal rahi requests ko khatam hone deta hai. Isko deregistration delay kehte hain, jo by default kuch minute hota hai. Isse user ki request beech mein nahi kat-ti.

## Gadbad ho to: 502, 503, 504

Load balancer ke error numbers samjho, kyunki wahi raasta dikhate hain. 502: ALB ko target se aisa jawab mila jo wo samajh nahi paya, ya target ne beech mein connection band kar diya. App ke logs dekho, aur ye ki app crash to nahi hui. 503: ALB ke paas bhejne ke liye koi registered healthy target hi nahi hai. Target group khaali to nahi, ya ASG ne kuch register kiya hi nahi? 504: target ne samay par jawab nahi diya. App dheema hai, ya security group beech mein hai, ya ALB ka idle timeout app ke kaam se chhota hai. Pehle target group mein health dekho, phir security groups, phir app ke logs. Aur ALB ka apna access log, jo ek S3 bucket mein likha ja sakta hai, har request ka nateeja aur wajah dikhata hai.

## Naya Version Dheere Dheere: Weighted Target Groups

ALB ek aur kaam kar sakta hai: ek rule ke andar do target groups ko alag alag hissa de sakta hai. Maan lo booking page ka naya version web-v2 taiyaar hai. Pehle sirf dus percent requests use do, nabbe purane ko. Agar naye ke errors nahi badhe, to pachaas, phir sau. Aur agar kuch bigde, to ek hi badlaav mein sab wapas purane par. Isko canary release kehte hain: ek chhoti tukdi pehle. Aage Jenkins aur Kubernetes ke sessions mein hum yahi sochenge, par yahan ye ALB ki taakat dikhne ka sabse saaf udaharan hai. Aur isse yaad aata hai ki ALB ka kaam sirf baantna nahi, deploy ko surakshit banana bhi hai.

## Lab: Instance Todo aur Dekho

Lab. Session 10 ke AMI se ek launch template aur ek ASG banao: minimum 2, maximum 4, web-tg se attached, health check type ELB. Episode 1 ke do haath se banaye instances ko ab target group se hata do aur terminate kar do. Ab ASG ke naye instances dikhenge, aur ALB ka DNS naam kholne par page chalega. Ek instance ko haath se terminate karo, aur dekho ki ASG naya bana deta hai, aur target group mein healthy count wapas do ho jaata hai. Phir ek instance par nginx band karke dekho ki ALB use unhealthy maanta hai, aur ASG, jiska health check type ELB hai, use badal deta hai. Aakhir mein safai ka kram: ASG, phir ALB, phir target group, phir AMI aur uska snapshot. ALB ghante ke hisaab se chalta hai, isliye ise sabse pehle mat bhoolna.

## Recap aur Bridge

Recap: ek highly available web architecture: ALB, Auto Scaling, security groups ki chain, aur error numbers. Par booking site ki photos aur brochures ke liye EC2 ki EBS volume mehngi aur seemit hai. Agla session S3 ka hai: object storage, jahan files internet ke paimane par rakhi jaati hain, server par nahi. Aur cleanup: ALB aur ASG delete karna na bhoolna. Kahaani mein agla kadam: landlord ka anant warehouse, aur uski display window.
