# ✍️ 02: SCRIPT — SESSION-11: AWS Load Balancing
### *DevOps with AI: Build, Ship, Fix — Original Hinglish Script (Faceless Production Edition)*
*Rules: 3s visual hook + promise + course story (Atithi Hotels) + hands-on lab in every episode + binge bridge. Topic map: `SYLLABUS_BLUEPRINT.md` (original wording). Story words: `ANALOGY_STORY.md` (version 2). Story scenes use story words only; real names come in a separate "Ab asli naam" scene; teaching and lab scenes use real names only.*

## 🎯 Production Metadata
- **Script ID:** `DEVOPS-S11`
- **Story version:** v2 (2026-12-03). AWS module roll-out.
- **Focus:** Why load balancers, ALB vs NLB, listeners and rules, target groups and health checks, TLS termination and ACM, Route 53 hosted zone and alias record, client IP (`X-Forwarded-For`), ALB with Auto Scaling, security group chain, troubleshooting 502, 503 and 504
- **Builds on:** Session 08 (user data, security groups), Session 10 (AMI, launch template, Auto Scaling Group)
- **Story position:** Zoom level 2, the landlord's campus. Atithi ke passages ke main gate par ek marshal khada hota hai, jo guests ko sirf unhi halls ki taraf bhejta hai jo "we are open" kehte hain.
- **Story words introduced:** marshal (load balancer), "kya aap khule ho?" wala messenger (health check), marshal ki list (target group), marshal ki suchi (listener and rules), letter kholne wala vs sealed parcel aage badhane wala marshal (ALB vs NLB), guest ke asli address wali chit (`X-Forwarded-For`), sealed envelope aur uski mohar (TLS, ACM certificate), directory aur naamon ka register (Route 53, hosted zone), guards ki zanjeer (security group chain), dus guests pehle (canary). Hall (EC2 instance), door guard (security group), campus (AZ), festival season (scaling) pehle se.
- **Lab project:** the Atithi booking page served by two EC2 instances behind one load balancer, then by an Auto Scaling Group behind the same load balancer.
- **Cost rule:** an Application Load Balancer is billed by the hour while it exists. Every lab ends with deleting the load balancer, target group, ASG and instances.
- **Episodes:**
  - Episode 1: Load Balancer kyun
  - Episode 2: ALB vs NLB
  - Episode 3: Target Groups, Health Checks, TLS aur Route 53
  - Episode 4: ALB + ASG aur Debugging

---

# 📺 EPISODE 1: Load Balancer kyun

### [00:00 – 02:00] Scene 1: Main Gate ka Marshal (sirf kahaani)
**[VISUAL: Atithi now has several identical halls. At the main gate of Atithi's passages, a hundred guests queue at one door. A marshal arrives with a clipboard and points guests to the halls: one after another, or to the hall with the fewest guests. A small messenger keeps asking each hall "kya aap khule ho?"; a hall that does not answer is skipped. Guests only know one address, the gate's, while halls change behind it. One guest is glued to one hall because their story is kept there; when that hall closes, the story is lost. The marshal passes each hall a small chit with the guest's real address; a mischievous guest tries to slip in a fake chit.]**

**(Voiceover):**
Pichhle session mein Atithi ne festival season ke liye ek jaise kai halls book karna seekha. Ab maan lo bees halls khule hain. Guest kis hall mein jaaye? Ek hi darwaze par sau guests ki line hai. Isliye main gate par ek marshal khada hota hai. Uske teen kaam hain. Ek, guests ko halls mein baantna: baari baari se, ya us hall mein jahan sabse kam guests hain. Do, ek chhota messenger har hall se poochhta rehta hai, "kya aap khule ho?", aur jo jawab nahi deta, us tak guest nahi bheje jaate. Teen, guests ko sirf ek address pata hota hai, gate ka; peeche halls badalte, badhte aur ghat-te rehte hain. Kabhi ek guest ko ek hi hall par chipkana padta hai, kyunki uski kahaani usi hall mein rakhi hai. Par wo hall band hua, to kahaani gayi. Behtar hai ki koi hall guest ki kahaani apne paas na rakhe. Aur ek baat: hall ko lagta hai ki guest marshal ke saath aaya, isliye marshal ek chit mein guest ka asli address likh kar deta hai. Par chit koi guest khud bhi bana kar la sakta hai, isliye bharosa sirf marshal ki likhi chit par. Ab asli naam.

### [02:00 – 03:00] Scene 2: Ab Asli Naam: Load Balancer ke Teen Kaam
**[VISUAL: A decoder card: marshal → load balancer (Elastic Load Balancing, ELB); spreading guests → load distribution (round robin, least outstanding requests); the messenger → health checks; one address at the gate → the load balancer's DNS name; glued to one hall → sticky sessions (a cookie); no story kept in a hall → stateless app; the chit with the real address → the `X-Forwarded-For` header; many halls → EC2 instances in several AZs.]**

**(Voiceover):**
Marshal load balancer hai. Uske teen kaam hain. Ek, load baantna, taaki koi ek instance overload na ho. Do, health check: wo har instance se ek chhoti request bhejta rehta hai, aur jo fail ho use traffic nahi bhejta. Teen, ek hi address: users ek hi naam par aate hain, aur peeche instances badalte, badhte aur ghat-te rehte hain. Isliye load balancer aur Auto Scaling hamesha saath chalte hain: ek instances ki ginti sambhalta hai aur doosra traffic ka raasta. AWS mein is service ka naam Elastic Load Balancing, ELB, hai, aur wo ek saath kai Availability Zones mein phailti hai.

### [03:00 – 04:05] Scene 3: Baantne ke Tareeke aur Sticky Sessions
**[VISUAL: Round-robin arrows cycling A → B → C. A second pattern: send to the instance with the fewest open requests. Then a user's requests pinned to instance B with a cookie icon: "sticky session". A warning beside it: "makes scaling harder".]**

**(Voiceover):**
Load balancer requests ko kai tareekon se baant sakta hai. Baari baari se, yaani round robin. Ya us instance ko jisme sabse kam requests chal rahi hain. Kabhi kabhi ek user ko ek hi instance par chipkana padta hai, jaise jab uska session usi instance ki memory mein rakha ho. Ise sticky session kehte hain, aur ye ek cookie se hota hai. Par sticky sessions scaling ko mushkil banate hain: wo instance gaya to user ka session gaya. Behtar design: instance mein session mat rakho. Session ko database ya cache mein rakho, taaki koi bhi instance kisi bhi user ko sambhal sake. Session 10 mein humne ise stateless kaha tha.

### [04:05 – 05:20] Scene 4: Client ka Asli IP: X-Forwarded-For
**[VISUAL: A client's request arriving at the ALB from `203.0.113.7`; the ALB forwards it to an instance, and on the request a new header appears: `X-Forwarded-For: 203.0.113.7`. An nginx access log line that shows the ALB's private IP instead of the client's. An arrow from the header into the log format.]**

**(Voiceover):**
Ek chhoti par aham baat. Jab load balancer request ko instance tak bhejta hai, to instance ko request load balancer ke IP se aati dikhti hai, client se nahi. Isliye access log mein har request ka IP load balancer ka hi hota hai. Client ka asli IP load balancer ek header mein likh kar bhejta hai, jiska naam `X-Forwarded-For` hai. Nginx ya app ko wo header padhna aur log mein likhna sikhana padta hai. Ye security aur debugging dono ke liye zaroori hai, kyunki warna "koi bahut requests bhej raha hai" ka pata hi nahi chalta ki wo kaun hai. Ek aur dhyaan: ye header koi bhi client khud bhi bhej sakta hai, isliye usme bharosemand sirf wahi hissa maano jo aapke apne load balancer ne joda.

### [05:20 – 09:00] Scene 5: Lab: Do Instances, Do Pages
**[VISUAL: Two instances in two different AZs launched with user data that writes the hostname into the page. Security group with port 80 open. Two browser tabs show two different hostnames.]**

**(Voiceover):**
Lab ki taiyaari. Do instances launch karo, alag alag AZs mein. User data wahi jo Session 8 mein tha, par page mein instance ka hostname:

Is session ka ticket, ATITHI-011. Mrs. Mehta kehti hain: "Guests ko ek hi address pata ho, aur ek server kharab ho jaye to guests ko pata na chale." Done when: load balancer active ho aur das requests do instances mein paanch paanch baantein, instances sirf load balancer se hi sunein, ek instance ka nginx band karo to kuch der baad saari requests doosre se aayein, aur group use badal de. Ant mein handover note likhna aur ye bhi ki kuch second ke liye 502 dikh sakta hai.
```bash
#!/bin/bash
apt-get update -y
apt-get install -y nginx
echo "<h1>Atithi Hotels: Book Now</h1><p>Served by $(hostname)</p>" > /var/www/html/index.html
```
Security group mein 80 kholo. Dono ke public address do alag tabs mein kholo: do alag naam dikhne chahiye. Agle episodes mein inhi ke aage load balancer lagayenge. Abhi in dono ko chalta rehne do.

### [09:00 – 09:20] Scene 6: Recap aur Bridge
**[VISUAL: A card: "distribute · health check · one address · stateless instances · X-Forwarded-For". Then a teaser frame from the story: two marshals, one opening each letter to read it, one passing sealed parcels at speed.]**

**(Voiceover):**
Recap: load balancer kya karta hai, kyun, aur client ka asli IP kahan milta hai. Ab AWS ke options: ALB aur NLB, aur kab kaun. Kahaani mein agla kadam: do tarah ke marshal.

---

# 📺 EPISODE 2: ALB vs NLB

### [00:00 – 01:20] Scene 1: Do Tarah ke Marshal (sirf kahaani)
**[VISUAL: Two marshals at the gate. The first opens each guest's letter, reads where it should go ("bookings", "photos", "admin") and sends it to the right set of halls, checking a numbered list where the first matching line wins and a last line catches everything else. The second never opens anything: sealed parcels pass at great speed, and he has a fixed address plate in each campus. Above the gate, a rent meter with two parts: hours standing, and how much traffic passed.]**

**(Voiceover):**
Marshal do tarah ke hote hain. Pehla har guest ka letter kholta hai, padhta hai ki guest kahan jaana chahta hai, bookings, photos ya admin, aur use sahi halls ke set tak bhejta hai. Uske paas ek numbered suchi hai: upar se neeche padhta hai, jo pehli line mile wahi chalti hai, aur sabse neeche ek line baaki sabko sambhalti hai. Doosra marshal kuch nahi kholta. Wo sealed parcels ko bahut tez aage badhata hai, aur har campus mein uska ek pakka address plate hota hai, jise guest apni list mein likh sakte hain. Aur dono ka kiraya lagta hai: jitne ghante khade rahe, aur jitni baat-cheet sambhali. Ek marshal ke paas paanch lines sasti padti hain, paanch alag marshal mehnge, par ek line ki galti paanchon par asar karti hai. Ab asli naam.

### [01:20 – 02:20] Scene 2: Ab Asli Naam: Application Load Balancer
**[VISUAL: A decoder card: the marshal who opens the letter → Application Load Balancer (ALB, layer 7); the sealed-parcel marshal → Network Load Balancer (NLB, layer 4); the numbered list → listener rules (first match wins, default rule last); the set of halls → a target group; the fixed plate per campus → a static IP per AZ; rent meter → hourly charge + LCU (capacity units). Then an ALB diagram: path `/api/*` → API instances, path `/photos/*` → photo instances, host `admin.atithi.example` → admin instances; HTTP, HTTPS, WebSocket, gRPC icons.]**

**(Voiceover):**
Letter kholne wala marshal Application Load Balancer, ALB, hai. Wo OSI ki layer 7 par kaam karta hai, yaani HTTP aur HTTPS samajhta hai. Wo request ka path, host naam, header ya query dekhkar routing karta hai. Jaise `/api/*` booking ki API wale instances ko, `/photos/*` photo wale instances ko, aur `admin.atithi.example` admin wale instances ko. Ek hi ALB ke peeche kai alag services chal sakti hain, isliye microservices aur containers ke liye ALB natural choice hai. Wo WebSocket aur HTTP/2 jaise naye tareeke bhi sambhalta hai. Aur wo apne aap kai AZs mein cross-zone baantta hai.

### [02:20 – 03:30] Scene 3: Network Load Balancer aur Baaki
**[VISUAL: An NLB diagram labelled layer 4: TCP, UDP, TLS passing at very high speed, with a static IP per AZ. Two greyed cards at the side: Gateway Load Balancer (for inspection appliances) and Classic Load Balancer (legacy).]**

**(Voiceover):**
Network Load Balancer, NLB, request ke andar nahi dekhta. Wo layer 4 par TCP aur UDP ko bahut tez, bahut kam deri ke saath forward karta hai. Har AZ ke liye ek static IP mil sakta hai, jo tab kaam aata hai jab client ko firewall mein ek fixed address likhna ho. Aur wo client ka asli IP instance tak le jaata hai. Gateway Load Balancer ek aur prakaar hai, jo security appliances, jaise inspection wale firewalls, ke liye hai. Classic Load Balancer purana hai aur naye kaam ke liye nahi chuna jaata. Seedha niyam: web aur HTTP ke liye ALB. Bahut tez ya non-HTTP traffic ke liye, ya fixed address ke liye, NLB.

### [03:30 – 04:25] Scene 4: Listener aur Rules
**[VISUAL: An ALB with a numbered list. "Listener: port 443 (HTTPS)". Under it, rules in order: 1 if path is `/api/*` forward to api-tg; 2 if host is `admin...` forward to admin-tg; default: forward to web-tg. A card: "first matching rule wins, the default catches the rest".]**

**(Voiceover):**
Listener batata hai load balancer kaun se port par sunega, jaise 80 ya 443. Listener ke andar rules: pehla rule, agar path `/api/` se shuru ho to API wale target group ko. Doosra rule, agar host admin ka ho to admin ko. Aur ek default rule, jo baaki sabko sambhalta hai. Rules ko ek tay kram mein dekha jaata hai, pehla jo milta hai wahi chalta hai, isliye kram ka dhyaan rakho. Ye wahi `case` ka tareeka hai jo Session 6 mein dekha tha: ek lambi `if` ki chain ki jagah saaf suchi.

### [04:25 – 05:35] Scene 5: Load Balancer ka Kharch: Ek ya Kai?
**[VISUAL: A bill with two lines: an hourly charge and a charge for capacity used (LCU). Left: five ALBs for five small services, five hourly charges. Right: one ALB with five rules, one hourly charge. A note: "path rules save money, but one rule mistake affects every service".]**

**(Voiceover):**
Load balancer ka bhi bill aata hai: ek hissa ghante ka, jab tak wo bana hua hai, aur ek hissa is par ki kitni capacity use hui, jise LCU kehte hain. Isliye agar Atithi ki paanch chhoti services hain, aur aap har ek ke liye alag ALB bana do, to paanch ghante ke charge lagte hain. Ek ALB ke paanch rules sasta padta hai. Par iske apne sauda hain: ek rule ki galti paanchon services ko hila sakti hai. Isliye bade ya alag teams ke liye kabhi kabhi alag ALB hi theek hota hai. Ek aur jaankari: jis load balancer ka koi target nahi bacha, wo bhi bill banata hai. Isliye lab ke baad hamesha use hatao.

### [05:35 – 08:40] Scene 6: Lab: Faisla Karo (Kagaz par)
**[VISUAL: A quiz card with six scenarios. Each is dragged to ALB or NLB with a one-line reason: "path-based routing", "game server over UDP", "client allow-lists a fixed address", "regular website with HTTP routing", "huge TCP throughput, no HTTP inspection needed", "WebSocket chat app".]**

**(Voiceover):**
Lab (kagaz par). Chhe situations ke liye tay karo ALB ya NLB. Path ke hisaab se routing: ALB. UDP par game server: NLB. Client ko ek fixed address chahiye: NLB. Normal website ke liye HTTP routing: ALB. Bahut zyada TCP traffic, HTTP samajhne ki zaroorat nahi: NLB. WebSocket wala chat app: ALB. Har jawab ke saath ek line likho ki kyun. Ye "kyun" hi interview mein poochha jaata hai, aur asli design meeting mein bhi. Ek ulta sawaal bhi socho: ALB ke saath fixed address chahiye to? Uske aage NLB ya Global Accelerator naam ki service lagti hai. Abhi bas ye yaad rakho ki jawab maujood hai.

### [08:40 – 09:00] Scene 7: Recap aur Bridge
**[VISUAL: A card: "ALB: layer 7 · NLB: layer 4 · listener + rules · default rule · first match wins". Then a teaser frame from the story: a messenger asking a hall "kya aap khule ho?", and a sealed envelope opened at the gate.]**

**(Voiceover):**
Recap: ALB aur NLB, listener aur rules. Ab andar ke hisse: target group, health check, HTTPS, aur domain ka naam. Kahaani mein agla kadam: marshal ka messenger, sealed envelope, aur directory.

---

# 📺 EPISODE 3: Target Groups, Health Checks, TLS aur Route 53

### [00:00 – 02:00] Scene 1: Messenger, Sealed Envelope aur Directory (sirf kahaani)
**[VISUAL: The marshal's list of halls. A small messenger visits each hall every few seconds with a card: "Kya aap khule ho?". Two halls stamp "yes"; one stays silent twice in a row and is greyed out; later it answers three times and comes back. Then a guest's sealed envelope arrives at the gate; the marshal shows a stamped seal from a trusted office and opens it at the gate. A sign at the plain entrance: "use the sealed entrance". Then the directory: a register of names for atithi.example, kept by four directory offices; one entry points to the marshal by name, and follows the marshal even when his address changes.]**

**(Voiceover):**
Marshal ke paas halls ki ek list hai. Ek chhota messenger har kuch second mein har hall se poochhta hai: "kya aap khule ho?" Jo hall do baar lagataar jawab na de, wo list mein grey ho jaata hai, aur jab wo phir kuch baar jawab de, to wapas aa jaata hai. Achha jawab sirf "haan" nahi hota: hall ye bhi dekhta hai ki records office se baat ho rahi hai ya nahi. Par sawaal itna bhaari bhi na ho ki khud messenger hi bojh ban jaaye. Ab guest ki baat-cheet. Guest aur marshal ke beech baat ek sealed envelope mein hoti hai. Marshal ke paas ek bharosemand daftar ki di hui mohar hai, jisse guest ko pata chalta hai ki ye sach mein Atithi ka gate hai, aur envelope gate par hi khulta hai. Jo guest bina envelope ke aaye, use sealed entrance ki taraf bhej diya jaata hai. Aur guest gate tak pahunchta kaise hai? Directory se. Atithi ke naam ka ek register hai, jise chaar directory offices sambhalte hain. Usme ek entry marshal ki taraf ishaara karti hai, naam se, aur marshal ka address badle to bhi wo entry sahi jagah le jaati hai. Ab asli naam.

### [02:00 – 03:35] Scene 2: Ab Asli Naam: Target Group, Health Check, TLS aur Route 53
**[VISUAL: A decoder card: the marshal's list of halls → target group; the messenger → health check (path `/health`, interval, thresholds); greyed out / back → unhealthy / healthy; the sealed envelope → TLS (HTTPS); the stamped seal from a trusted office → a certificate from AWS Certificate Manager (ACM); opened at the gate → TLS termination at the ALB; "use the sealed entrance" → redirect 80 → 443; the directory → DNS, Route 53; the register of names → a hosted zone; four directory offices → four name servers; an entry that follows the marshal → an alias A record. Then a target group card: targets (instances, IPs, Lambda), port 80, health check settings.]**

**(Voiceover):**
Marshal ki list target group hai: instances, IP addresses ya Lambda functions ka wo set jise load balancer traffic bhejta hai. Messenger health check hai. Usme aap path dete ho, jaise `/health`, interval, aur kitni baar lagataar fail ya pass hone par target unhealthy ya healthy maana jaye. Console mein iske default dikhte hain, unhe dekh kar hi tay karo. Achha health endpoint sirf "200 OK" nahi deta. Wo ye bhi dekhta hai ki zaroori hisse, jaise database ka connection, kaam kar rahe hain. Par ise bhaari mat banao: agar har health check ek lamba kaam kare, to khud health check load ban jaata hai. Aur agar saare targets ek saath unhealthy dikhein, to ALB sabko phir se traffic bhejne lagta hai, kyunki sab band hone se behtar hai ki kuch to kaam kare. Sealed envelope TLS hai, mohar ACM ka certificate, aur directory DNS, jo AWS mein Route 53 hai. Teeno ab detail mein.

### [03:35 – 04:50] Scene 3: TLS aur ACM Certificate
**[VISUAL: A browser with a padlock connects over HTTPS to the ALB. The ALB holds a certificate from ACM and terminates TLS. Behind it, traffic goes to the instances over HTTP (or HTTPS again). A listener card: port 80 → redirect to 443.]**

**(Voiceover):**
HTTPS ke liye certificate chahiye. Browser aur ALB ke beech baat TLS se encrypt hoti hai. AWS Certificate Manager, ACM, mein aap certificate le sakte ho, aur ALB ke 443 wale listener par laga sakte ho. Isse TLS termination kehte hain: TLS ALB par khatam hota hai, aur peeche instances ko ya to seedha HTTP ya naye setup mein phir HTTPS bheja jaata hai. Port 80 par ek listener rakho jo browser ko 443 par redirect kare, taaki koi bina encryption ke na reh jaaye. Certificate ek domain ke naam par hota hai, aur ACM ye pakka karne ke liye DNS validation maangta hai, yaani aapko dikhana padta hai ki wo domain aapka hai. Isliye is hisse ko tabhi chalao jab aapke paas apna domain ho.

### [04:50 – 06:50] Scene 4: Domain ka Naam: Route 53
**[VISUAL: A browser address bar with `www.atithi.example`. The Route 53 console: a hosted zone with four name servers, and a records list: `www` alias A record pointing to the ALB's DNS name, and a record at the top name `atithi.example`. A red cross on "CNAME at the zone apex". The registrar page with the four name servers pasted in.]**

**(Voiceover):**
Ab tak users ko ALB ka lamba sa DNS naam dena padta tha. Asli users ko `www.atithi.example` chahiye. Naam se IP address ka kaam DNS karta hai, aur AWS ki DNS service Route 53 hai. Domain registrar se milta hai. Route 53 mein ek hosted zone banate ho, yaani us domain ke records ka register. Zone aapko chaar name servers deta hai, aur registrar ko batana padta hai ki ab ye chaar is domain ke liye jawab denge. Phir ALB ke liye ek alias record: type A, target aapka ALB. Alias isliye ki ALB ke IP badalte rehte hain, aur Route 53 unhe khud follow karta hai. CNAME bhi ek naam ko doosre naam se jod sakta hai, par zone ke sabse upar wale naam, yaani `atithi.example`, par CNAME ban hi nahi sakta, aur Route 53 AWS ke resources ki alias queries ka charge nahi leta. Isliye ALB, CloudFront aur S3 website ke liye alias. Route 53 mein routing policy bhi hoti hai: simple, weighted, latency, failover, aur health check bhi. Lab, agar apna domain hai: `www` ke liye A alias banao, target mein ALB chuno, aur `dig www.atithi.example` ya `nslookup` se jawab dekho. Domain nahi hai to ALB ka DNS naam kaafi hai.

### [06:50 – 07:50] Scene 5: Health Check Fail Hone par Kya Dekhein
**[VISUAL: A target in the target group's Targets tab with a status and a reason column: `Target.FailedHealthChecks`, `Target.Timeout`, `Request timed out`. A short decision board: "timeout → security group or port", "wrong code → app or path", "connection refused → service not listening".]**

**(Voiceover):**
Health check fail ho to console mein target ke saamne ek wajah likhi hoti hai. Usse seedha sahi jagah jao. Timeout aaye, to health check instance tak pahuncha hi nahi: instance ke security group ne load balancer ko roka, ya port galat hai. Galat status code aaye, jaise 404 jab 200 chahiye tha, to ya to path galat hai ya app ne jawab galat diya. Connection refused aaye, to instance mil gaya par us port par koi service sun hi nahi rahi. Ye wahi layer-by-layer soch hai jo Session 5 aur Session 8 mein thi: kaun si layer tak pahunche aur kahan ruke.

### [07:50 – 10:55] Scene 6: Lab: ALB Banao
**[VISUAL: Console: create target group `web-tg` (HTTP 80, health path `/`), register the two instances. Create an internet-facing ALB in two AZs with a security group that allows 80 from anywhere. Listener 80 forwards to `web-tg`. The ALB's DNS name opens in the browser; refreshing alternates the two hostnames. Then `sudo systemctl stop nginx` on one instance; its target turns unhealthy.]**

**(Voiceover):**
Lab. Pehle target group `web-tg`: protocol HTTP, port 80, health check path `/`, aur Episode 1 ke do instances register karo. Phir ek Application Load Balancer banao: internet-facing, do alag AZs ke subnets, aur uska apna naya security group jisme 80 duniya ke liye khula ho. Listener 80 ko `web-tg` par forward karo. Provisioning ke baad ALB ka DNS naam browser mein kholo, aur baar baar refresh karo: instance ka hostname badalta dikhega. Ab ek instance par `sudo systemctl stop nginx` chalao. Kuch der mein uska target unhealthy dikhega, aur saari requests sirf doosre instance ko jaayengi. Phir nginx wapas chalu karo aur dekho ki target phir healthy ho jaata hai.

### [10:55 – 11:20] Scene 7: Recap aur Bridge
**[VISUAL: A card: "target group · health check path · reasons column · ACM certificate · redirect 80 → 443 · Route 53 alias". Then a teaser frame from the story: the marshal with halls that book themselves behind him, across two campuses.]**

**(Voiceover):**
Recap: target group, health check, HTTPS, aur Route 53 ka alias record. Ab sab ko jodte hain: load balancer ke peeche Auto Scaling Group, aur jab sab toote to kya dekhein. Kahaani mein agla kadam: marshal ke peeche apne aap badhte aur theek hote halls.

---

# 📺 EPISODE 4: ALB + ASG aur Debugging

### [00:00 – 01:35] Scene 1: Khud Theek, Khud Badhne Wala Intezaam (sirf kahaani)
**[VISUAL: The marshal at the gate, and behind him halls that book themselves, spread over two campuses. One hall falls sick; the marshal greys it out and tells the booking arrangement, which releases it and books a fresh one. Guests already inside a closing hall are allowed to finish. A chain of guards: the marshal's guard lets every guest in; each hall's guard lets in only those sent by the marshal's guard; a stranger walking straight to a hall's door bounces off. Last, a new version of the hall: the marshal sends only ten guests out of a hundred to it first.]**

**(Voiceover):**
Ab Atithi wo intezaam banata hai jo badi companies chalati hain. Gate par marshal, aur uske peeche apne aap book hone wale halls, do campus mein. Ek hall bimar ho jaaye, to marshal use list mein grey karta hai aur booking ke intezaam ko batata hai, jo us hall ko chhod kar naya book kar deta hai. Jo guests us hall ke andar pehle se hain, unhe kaam poora karne diya jaata hai, phir hall jaata hai. Guards ki ek zanjeer bhi hai. Marshal ka guard har guest ko andar aane deta hai. Par har hall ka guard sirf unhe andar aane deta hai jinhe marshal ke guard ne bheja ho. Koi seedha hall ke darwaze par aaye, to wapas. Aur jab hall ka naya version aaye, to marshal pehle sau mein se sirf dus guests ko naye hall ki taraf bhejta hai. Sab theek raha to aur, warna ek pal mein sab wapas purane par. Ab asli naam.

### [01:35 – 02:40] Scene 2: Ab Asli Naam: ALB + ASG aur Security Group Chain
**[VISUAL: A decoder card: halls that book themselves → an Auto Scaling Group attached to the target group; telling the booking arrangement → ASG health check type ELB; finishing guests inside → deregistration delay; the marshal's guard → the ALB's security group (80/443 from anywhere); each hall's guard → the instances' security group (80 only from the ALB's security group); ten guests first → weighted target groups, a canary release. Then a chain: internet → ALB SG → instance SG; a direct internet arrow to an instance bounces off.]**

**(Voiceover):**
Apne aap book hone wale halls Auto Scaling Group hain, aur guards ki zanjeer security groups ki chain. Ek achha pattern: ALB ke security group mein 80 aur 443 poori duniya ke liye kholo. Instances ke security group mein port 80 sirf ALB ke security group se allow karo. Yahan source mein IP range nahi, balki ALB ka security group likho. Isse instances seedha internet se nahi, sirf load balancer ke raaste se hi milte hain. Ye defence in depth ka seedha udaharan hai, aur isse instances ke public IP ki zaroorat bhi kam ho jaati hai. Session 14 mein hum instances ko private subnet mein rakhne tak ye soch le jayenge.

### [02:40 – 03:50] Scene 3: ASG ko Target Group se Jodna
**[VISUAL: ASG settings: attach to target group `web-tg`; health check type changed from EC2 to ELB; grace period 300 seconds. A diagram: the ALB marks an instance unhealthy → ASG terminates and replaces it. Another card: "deregistration delay: in-flight requests finish before an instance leaves".]**

**(Voiceover):**
ASG ko target group se attach karo. Ab ek zaroori setting: health check type ko EC2 se ELB karo. EC2 type tabhi instance badalta hai jab instance khud fail ho jaye. ELB type tab bhi badalta hai jab load balancer use unhealthy dekhe, chahe instance chal raha ho par site na chal rahi ho. Saath mein ek grace period do, taaki naye instance ko boot hone ka samay mile, aur wo turant unhealthy na maana jaye. Aur jab instance hataya jaata hai, to load balancer pehle chal rahi requests ko khatam hone deta hai. Isko deregistration delay kehte hain, jo by default kuch minute hota hai. Isse user ki request beech mein nahi kat-ti.

### [03:50 – 05:10] Scene 4: Gadbad ho to: 502, 503, 504
**[VISUAL: Three error stamps. 502 Bad Gateway: a target replied with something the ALB could not use, or closed the connection. 503 Service Unavailable: no registered targets to send the request to. 504 Gateway Timeout: a target did not answer in time. Under each, the first place to look.]**

**(Voiceover):**
Load balancer ke error numbers samjho, kyunki wahi raasta dikhate hain. 502: ALB ko target se aisa jawab mila jo wo samajh nahi paya, ya target ne beech mein connection band kar diya. App ke logs dekho, aur ye ki app crash to nahi hui. 503: ALB ke paas bhejne ke liye koi registered healthy target hi nahi hai. Target group khaali to nahi, ya ASG ne kuch register kiya hi nahi? 504: target ne samay par jawab nahi diya. App dheema hai, ya security group beech mein hai, ya ALB ka idle timeout app ke kaam se chhota hai. Pehle target group mein health dekho, phir security groups, phir app ke logs. Aur ALB ka apna access log, jo ek S3 bucket mein likha ja sakta hai, har request ka nateeja aur wajah dikhata hai.

### [05:10 – 06:20] Scene 5: Naya Version Dheere Dheere: Weighted Target Groups
**[VISUAL: An ALB rule with two target groups: `web-v1` getting 90 percent of requests and `web-v2` 10 percent. A dial moves the split to 50/50, then 0/100. A red "rollback" arrow turns it back in one step. A graph of error rate for the 10 percent group.]**

**(Voiceover):**
ALB ek aur kaam kar sakta hai: ek rule ke andar do target groups ko alag alag hissa de sakta hai. Maan lo booking page ka naya version `web-v2` taiyaar hai. Pehle sirf dus percent requests use do, nabbe purane ko. Agar naye ke errors nahi badhe, to pachaas, phir sau. Aur agar kuch bigde, to ek hi badlaav mein sab wapas purane par. Isko canary release kehte hain: ek chhoti tukdi pehle. Aage Jenkins aur Kubernetes ke sessions mein hum yahi sochenge, par yahan ye ALB ki taakat dikhne ka sabse saaf udaharan hai. Aur isse yaad aata hai ki ALB ka kaam sirf baantna nahi, deploy ko surakshit banana bhi hai.

### [06:20 – 09:45] Scene 6: Lab: Instance Todo aur Dekho
**[VISUAL: Create a launch template from `atithi-web-v1`, an ASG with min 2, max 4, attached to `web-tg`, health check type ELB. One instance is terminated manually. The Activity tab shows "Launching a new EC2 instance". The target group returns from 1 to 2 healthy. Then cleanup: delete the ASG, the ALB, the target group, the AMI and its snapshot.]**

**(Voiceover):**
Lab. Session 10 ke AMI se ek launch template aur ek ASG banao: minimum 2, maximum 4, `web-tg` se attached, health check type ELB. Episode 1 ke do haath se banaye instances ko ab target group se hata do aur terminate kar do. Ab ASG ke naye instances dikhenge, aur ALB ka DNS naam kholne par page chalega. Ek instance ko haath se terminate karo, aur dekho ki ASG naya bana deta hai, aur target group mein healthy count wapas do ho jaata hai. Phir ek instance par nginx band karke dekho ki ALB use unhealthy maanta hai, aur ASG, jiska health check type ELB hai, use badal deta hai. Aakhir mein safai ka kram: ASG, phir ALB, phir target group, phir AMI aur uska snapshot. ALB ghante ke hisaab se chalta hai, isliye ise sabse pehle mat bhoolna.

### [09:45 – 10:30] Scene 7: Recap aur Bridge
**[VISUAL: A card: "ALB → ASG · SG chain · health check type ELB · grace period · 502 / 503 / 504". Then a teaser frame from the story: the landlord's endless warehouse, rows of labelled boxes stretching to the horizon, and a display window with brochures.]**

**(Voiceover):**
Recap: ek highly available web architecture: ALB, Auto Scaling, security groups ki chain, aur error numbers. Par booking site ki photos aur brochures ke liye EC2 ki EBS volume mehngi aur seemit hai. Agla session S3 ka hai: object storage, jahan files internet ke paimane par rakhi jaati hain, server par nahi. Aur cleanup: ALB aur ASG delete karna na bhoolna. Kahaani mein agla kadam: landlord ka anant warehouse, aur uski display window.

---

# 📎 Student handout: Session 11 cheat sheet
*Not spoken. Shown on screen at the end, or given as a download.*

| Cheez | Yaad rakho |
|---|---|
| Load balancer ke kaam | Baantna, health check, ek address |
| ALB | Layer 7, HTTP aur HTTPS, path, host, header ke hisaab se rules |
| NLB | Layer 4, TCP, UDP, TLS; tez; har AZ ke liye static IP |
| Listener | Port aur protocol; rules ek kram mein, pehla match jeetta hai, default sabse neeche |
| Target group | Instances, IP ya Lambda; health check path, interval, thresholds |
| Health fail wajah | Timeout (SG ya port), galat code (app ya path), refused (service nahi sun rahi) |
| TLS | ACM certificate ALB par; 80 se 443 par redirect; DNS validation ke liye domain |
| Route 53 | Hosted zone = domain ke records; ALB ke liye alias A record; CNAME zone ke top naam par nahi; alias queries free; registrar mein 4 name servers jodo |
| Client ka asli IP | `X-Forwarded-For` header |
| SG chain | ALB: 80/443 sabko. Instances: 80 sirf ALB ke SG se |
| ASG + ALB | Target group se attach, health check type ELB, grace period |
| 502 | Target ka jawab samajh nahi aaya, ya connection band |
| 503 | Koi registered healthy target nahi |
| 504 | Target ne samay par jawab nahi diya |
| Safai | ASG, ALB, target group, AMI + snapshot, volumes |

**Kahaani se asli naam (notebook ke liye):**

| Kahaani | Asli naam |
|---|---|
| Main gate ka marshal | Load balancer (ELB) |
| Letter kholne wala / sealed parcel wala marshal | ALB (layer 7) / NLB (layer 4) |
| Marshal ki numbered suchi | Listener aur rules |
| Marshal ki halls ki list | Target group |
| "Kya aap khule ho?" wala messenger | Health check |
| Ek hall par chipka guest | Sticky session |
| Guest ke asli address wali chit | `X-Forwarded-For` |
| Sealed envelope, bharosemand mohar | TLS, ACM certificate |
| Directory, naamon ka register, chaar offices | Route 53, hosted zone, name servers |
| Marshal ki taraf naam se entry | Alias A record |
| Guards ki zanjeer | Security group chain (ALB SG → instance SG) |
| Andar wale guests ko kaam poora karne dena | Deregistration delay |
| Pehle dus guests naye hall par | Weighted target groups (canary) |
