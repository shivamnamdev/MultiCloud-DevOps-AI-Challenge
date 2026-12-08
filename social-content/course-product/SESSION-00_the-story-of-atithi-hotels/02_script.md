# ✍️ 02: SCRIPT — SESSION-00: The Story of Atithi Hotels (Course Map)
### *DevOps with AI: Build, Ship, Fix — Original Hinglish Script (Faceless Production Edition)*
*Rules: 3s visual hook + promise + course story (Atithi Hotels) + an activity in every episode + binge bridge. Topic map: `SYLLABUS_BLUEPRINT.md` (original wording). Story words: `ANALOGY_STORY.md`.*

## 🎯 Production Metadata
- **Script ID:** `DEVOPS-S00`
- **Focus:** Program kickoff. The tutorial trap, the course promise, the whole course as one story (one guest's visit told as a story, then decoded into real names; three zoom levels; where each of the 36 sessions sits), then Day 0 setup and commitment tasks
- **Journey source:** Follows the flow of `LESSON-00_program-kickoff` (hook, promise, the picture, course architecture, multi-cloud and AI, setup, commitment tasks, bridge to Session 01), rewritten for this 33-session course. Its salary figures, batch details, live-cohort claims and third-party names are not carried over.
- **Story position:** All three zoom levels. Ye session poori kahaani ek baar shuru se ant tak sunata hai.
- **Story version:** rewritten on 2026-12-02 in the **version 2 wording** (`../../../ANALOGY_STORY.md`, pilot session): hall = VM, event team = operating system, event = our application, stall = container. The author's rule: the analogy never changes how things really work. The guest's visit now follows the real order (DNS once, then the road; Book Now is a second request; monitoring watches from the side), and the story is told first, then decoded in a separate scene.
- **Story words previewed:** guest, Atithi's staff, event, hall, event team, landlord, campus, passages, main gate, marshal, door guard, stall, records office, warehouse, control room, head office, blueprint, vault, foreman, conveyor, expo coordinator, master plan, setup crew, assistant
- **Client layer (added 2026-11-25):** Mrs. Mehta (client) ke chhe needs aur ticket + handover note ka tareeka. Draft aur reasoning: `../../../CLIENT_BRIEF_DRAFT.md`. Story words sirf client ki awaaz mein; tickets aur handover notes seedhi technical bhasha mein.
- **Note:** Yahan koi tool nahi sikhaya jaata. Har story word ka asli technical naam saath mein bola jaata hai, aur detail apne session mein aati hai.
- **Episodes:**
  - Episode 1: Tutorial Trap aur Ek Guest ki Yatra
  - Episode 2: Ek Hall aur Kiraye ka Campus: Linux aur Cloud
  - Episode 3: Head Office: Design se Guest tak
  - Episode 4: Document se Campus, Naye Landlord, aur Aapka Day 0 (Task-001, Task-002)

---

# 📺 EPISODE 1: Tutorial Trap aur Ek Guest ki Yatra

### [00:00 – 00:55] Scene 1: Tutorials Dekhe, Phir Bhi Blank
**[VISUAL: A browser history full of "DevOps tutorial for beginners" thumbnails. A phone rings: "Interview call". One question fills the screen: "Traffic 100 guna badh gaya aur website slow hai. Aap sabse pehle kahan dekhoge?" A cursor blinks in an empty answer box.]**

**(Voiceover):**
Aapne mahino se DevOps ke tutorials dekhe hain. EC2 banana aata hai, Docker ka command yaad hai. Phir interview mein ek sawaal aata hai: "Production mein traffic sau guna badh gaya aur website slow hai. Aap sabse pehle kahan dekhoge?" Aur dimaag khaali. Problem aap mein nahi hai. Problem seekhne ke tareeke mein hai: aapne tools alag alag seekhe, par kisi ne ye nahi dikhaya ki wo sab ek saath kaise chalte hain. Ye session wahi poori tasveer dikhata hai, aur batata hai ki agle 33 sessions mein hum kahan se kahan jaayenge.

### [00:55 – 04:20] Scene 2: Bees Tools ya Ek Kahaani?
**[VISUAL: A messy pile of tool logos: Linux, AWS, Git, Jenkins, Docker, Kubernetes, Terraform, Ansible, Prometheus. The logos fade out completely and one hand-drawn picture takes their place: a hotel company's signboard "Atithi Hotels", a rented hall inside a landlord's building, an event going on in the hall, and guests walking in. No tool names on screen.]**

**(Voiceover):**
DevOps seekhne mein sabse badi dikkat ye hai ki sab kuch alag alag tools ka dher lagta hai. Linux alag, AWS alag, Docker alag, Kubernetes alag. Yaad to ho jaate hain, par judte nahi. Isliye is course mein ek hi kahaani chalegi. Aur pehle hum kahaani poori sunenge, bina kisi tool ke naam ke. Asli naam uske baad aayenge. Aap ek hotel company chala rahe ho: Atithi Hotels. Atithi Devo Bhava, yaani guest sabse pehle. Atithi Hotels ki apni imaarat nahi hai. Wo ek landlord ki building mein hall kiraye par leti hai, us hall mein apna event chalati hai, aur guests us event mein aakar service lete hain. Is kahaani mein do tarah ke log abhi yaad rakho. Guest, jo aata hai, service leta hai aur chala jaata hai. Aur Atithi ka staff, yaani aap aur aapki team, jo halls book karte ho aur event chalate ho. Guest ko kabhi staff ka ID card nahi milta. Ek teesri team bhi hai, jo hall ke andar kaam karti hai, par uski baat agle episode mein.

**[VISUAL: A phone screen: a WhatsApp message from "Mrs. Mehta, Owner, Atithi Hotels". The six lines of her message appear one by one. At the end the screen zooms out to a guest standing outside the landlord's campus, phone in hand.]**

**(Voiceover):**
Aur is kahaani mein ek client bhi hai: Mrs. Mehta, Atithi Hotels ki owner. Wo techie nahi hain. Unka message aaya hai: "Hamari booking website ek purane computer par chalti hai. Sale wale din site baith jaati hai aur guests phone kaat dete hain. Mujhe bas ye chahiye. Sale wale din bhi site chalni chahiye. Koi booking kabhi gum na ho. Bill mere haath se bahar na jaye. Sirf meri team andar aaye, aur guest ka data safe rahe. Naya feature jaldi aaye, par site tootay nahi. Aur guest ko problem dikhne se pehle mujhe pata chal jaye." Ye chhe maangein, aur poora course inhi chhe ko poora karne ki yatra hai. Aap woh engineer ho jise Mrs. Mehta ne hire kiya hai. Par pehli maang hi dekho: sale wale din bhi site chalni chahiye. Ye tab tak nahi hoga, jab tak aapko ye na pata ho ki ek guest ke aane par asal mein hota kya hai. To chalo, ek guest ke saath chalte hain.

### [04:20 – 06:55] Scene 3: Ek Guest ka Raasta (sirf kahaani)
**[VISUAL: Story pictures only, no tool names. A guest with a phone. A directory page with "Atithi Hotels" and an address, which the guest jots on a sticky note and keeps. Public roads and junctions. The main gate of Atithi's passages. A marshal pointing to one open hall. A guard at the hall door with a list, one door open. Inside the hall an event is on, and a stall serves the guest. Behind the stall, a records office and a warehouse. Then the guest taps "Book Now": the same road, gate, marshal, guard and stall light up again, but the directory stays dark. "Booking Confirmed". On the side, a control room with screens, connected by a dotted line, not on the road.]**

**(Voiceover):**
Ek guest apne phone par Atithi Hotels ka event kholta hai. Sabse pehle wo directory se hotel ka pata poochta hai. Pata milta hai, aur wo use kuch der ke liye yaad rakh leta hai, isliye agli baar poochna nahi padta. Phir wo public sadkon aur chauraahon se guzarta hai, aur Atithi ke passages ke main gate par pahunchta hai. Gate par ek marshal khada hai, jo use us hall ki taraf bhejta hai jo khula hai aur jawab de raha hai. Hall ke darwaze par ek guard apni list dekhta hai. Hall ke kai darwaze hain, par guests ke liye sirf ek khula hai, aur guard use usi darwaze se andar aane deta hai. Hall ke andar Atithi ka event chal raha hai, aur ek stall guest ko serve karta hai: kamre, daam, photos. Stall apne paas kuch jama nahi rakhta. Bookings ka record peeche ke records office mein hai, aur photos warehouse mein. Stall wahan se laata hai, aur jawab usi raaste se guest tak wapas jaata hai. Ab guest "Book Now" dabata hai. Ye ek nayi request hai, aur raasta wahi hai: gate, marshal, guard, stall. Directory dobara nahi poochni padti, pata yaad hai. Stall booking ko records office mein likh deta hai, aur guest ke phone par aata hai "Booking Confirmed". Ye sab do second mein. Aur is poore dauran ek control room screens par sab kuch dekhta rehta hai. Control room guest ke raaste ka hissa nahi hai. Guest wahan se nahi guzarta. Wo bas ek taraf baith kar nazar rakhta hai.

### [06:55 – 09:00] Scene 4: Ab Asli Naam
**[VISUAL: The same picture from scene 3. One by one, each story word flips like a card to its real name: directory → DNS (with a small "cached" tag), roads and junctions → internet, routers, main gate → internet gateway, marshal → load balancer, hall → VM (virtual server), guard → security group, open door → port 443, event → our application, stall → container, records office → database, warehouse → object storage, control room → monitoring. Then the interview question from scene 1 returns, with an arrow path: monitoring → load balancer → servers and containers → database.]**

**(Voiceover):**
Ye hotel ki kahaani thi. Ab isi kahaani ko asli naam se padhte hain, ek ek karke. Directory DNS hai. Wo naam ko address mein badalta hai, aur uska jawab kuch der yaad rakha jaata hai, jise cache kehte hain. Isliye DNS har click par nahi poocha jaata. Sadkein aur chauraahe internet aur routers hain. Passages ka main gate internet gateway hai, poore network ka ek. Marshal load balancer hai, jo sirf un servers ko request bhejta hai jo health check ka jawab de rahe hain. Hall ek VM hai, yaani ek virtual server. Darwaze ka guard security group hai, aur wo ek khula darwaza port 443 hai. Event hamari application hai, aur stall container, jiske andar application chalti hai. Records office database hai, aur warehouse object storage. Control room monitoring hai, jo poore system ko bahar se dekhta hai, request ke raaste mein nahi aata. Aur "Book Now" dabaana ek doosri request hai: wahi raasta, par DNS dobara nahi. Ab wahi interview ka sawaal dobara suno: traffic sau guna badh gaya aur website slow hai, kahan dekhoge? Jawab ab aasaan hai: pehle monitoring ki screens, phir load balancer, phir servers aur containers, phir database. Aapko pata hai request kahan kahan se guzarti hai, to aapko pata hai kahan dhoondhna hai.

### [09:00 – 10:20] Scene 5: Vaada aur Shart
**[VISUAL: A card: "36 sessions + 1 optional bonus · 4 episodes each · a lab in every episode · one capstone". Under it two columns: "Course ka vaada" and "Aapki shart". A stamp at the bottom: "Proof of work, not just watching".]**

**(Voiceover):**
Ab saaf baat, pehle hi din. Is course ka vaada: 36 sessions aur ek optional bonus, GitOps, har session mein chaar episodes, aur har episode mein ek lab jo aap apne haath se karoge. Linux se shuru karke cloud, CI/CD, containers, Kubernetes, infrastructure as code aur AI tak. Aur ant mein ek capstone, jahan aap ye poori yatra khud banate ho. Aur aapki shart: sirf dekhna nahi. Hotel chalana kitaab padh kar nahi aata, hotel chala kar aata hai. Har lab karo, jo toote use theek karo, aur apna kaam GitHub par rakho, taaki aapke paas dikhane ke liye saboot ho, sirf certificate nahi. Main kisi package ya naukri ka vaada nahi karunga. Vaada sirf itna hai: jo ye sab karega, wo us interview ke sawaal par blank nahi hoga.

### [10:20 – 12:00] Scene 6: Activity, Recap aur Bridge
**[VISUAL: A blank sheet of paper. Eight boxes are drawn in two rows of four and numbered, a story word in each, with three empty lines below: "real name", "session", "one command". The first box carries a small note: "asked once, then remembered". Then the filled sample from `diagrams/my-devops-map-sample.png` appears for a few seconds, stamped "Sample: this is how it looks at the end". Then three zoom rings appear over the Atithi Hotels picture: "1 Inside one hall", "2 The landlord's campus", "3 Head office".]**

**(Voiceover):**
Pehli activity: ek kaagaz lo aur aath dabbe banao. Har dabbe mein aaj sirf story word likho: directory, sadkein, main gate, marshal, guard, stall, records office aur warehouse, control room. Pehle dabbe par chhota sa note: ek baar poocha, phir yaad rakha. Har dabbe ke neeche teen line khaali chhodo: asli naam, kis session mein seekha, aur ek command jo aapne khud chalayi. Screen par ek bhara hua namuna hai. Wo course ke ant ka hai, aaj ka nahi. Aaj sirf story words. Jaise jaise course aage badhega, aap ye lines bharte jaoge, aur ant mein ye ek kaagaz aapka poora DevOps ka naksha hoga, jiski photo aapke portfolio mein jaayegi. Recap: ek guest, ek raasta, aur aap wo insaan jo har jagah banata hai. Ab ye sab kis kram mein seekhenge? Hum Atithi Hotels ko teen zoom levels par dekhenge. Pehla: ek hall ke andar. Doosra: landlord ka poora campus. Teesra: head office. Agle episode mein pehle do levels, yaani Linux aur cloud.

---

# 📺 EPISODE 2: Ek Hall aur Kiraye ka Campus

### [00:00 – 03:00] Scene 1: Raat Do Baje ka Phone, aur Shaadi ka Hall
**[VISUAL: Pitch dark bedroom. A phone lights up and buzzes on a bedside table: 2:07 AM, WhatsApp from "Mrs. Mehta": "Site nahi khul rahi!! Kal sale hai". Freeze. Caption: "Wajah? Is episode mein." Hard cut to daylight: a crowded Indian wedding banquet hall, lights and flower decoration, a "Booked: Sharma Family" board at the entrance.]**

**(Voiceover):**
Raat ke do baj kar saat minute. Phone bajta hai. Mrs. Mehta: "Site nahi khul rahi. Kal sale hai." Ye phone ek din aapke paas bhi aayega. Is episode mein aap jaanoge ki us raat site kyon giri, aur aapne wajah kaise dhoondhi. Par pehle ek seedha sawaal: ye site chal kahan rahi hai?

Ghar mein shaadi hai. Kya koi shaadi ke liye apna banquet hall banwata hai? Zameen, deewarein, generator, AC, guard, aur shaadi ke baad saal bhar khaali? Koi nahi. Aap hall book karte ho, kaam khatam, chaabi wapas. Aur hall ke saath ek team aati hai: bijli, AC, safai, aur ek manager jiske paas har kamre ki chaabi hai. Hall wale kehte hain: "Hamare panel ki teen companies mein se ek chuno." Har company ka apna tareeka.

Mrs. Mehta ki site abhi office ke kone mein rakhe ek purane computer par chalti hai. Yani apna hall khud banwaya hua. Naya tareeka: teen bade landlords ne bade shehron mein tayaar campus bana rakhe hain: buildings, floors, aur har floor par halls. Atithi ghante ke hisaab se ek hall leta hai. Kaun si building, kaun sa floor, ye landlord tay karta hai, aur usi floor par doosri companies ke halls bhi hain, beech mein soundproof deewarein. Aur is duniya ka ek jaadui rule: tayaar hall ki minutes mein photocopy ho sakti hai. Shaadi ke hall ki nahi hoti. Software ki hoti hai.

**[VISUAL: The banquet hall cutaway turns into the landlord's campus and gets real labels: own building → on-premises (the old office computer), three landlords → AWS, Azure, GCP; building → server rack; floor → physical server; hall → VM; soundproof walls → hypervisor; the hall's team → operating system; the panel of companies → Linux distributions.]**

**(Voiceover):**
Ab asli naam. Apna hall banwana on-premises hai, aur kiraye ka hall cloud. Landlord AWS, Azure aur GCP hain. Building server rack hai, floor ek physical server, hall ek VM, yaani virtual machine, aur soundproof deewar hypervisor. Hall ki team operating system hai, hamare course mein Linux, aur panel ki alag companies Linux ki alag distributions: Ubuntu, Amazon Linux, Rocky. Session 1 isi faisle par hai: apna banwana ya kiraye par lena.

### [03:00 – 07:40] Scene 2: Zoom Level 1: Raat Do Baje, Ek Hall ke Andar
**[VISUAL: Story pictures only, no tool names, a clock in the corner ticking from 2:08 to 2:25. The duty manager at home opens a laptop; a small back door of the hall opens with a personal key. Inside: an instruction desk with a written note. A list of running work with token numbers, Atithi's event missing from it. A locked cabinet: "Manager only"; a register where the duty manager signs before borrowing the master key. A red slip: "jagah nahi bachi". A storeroom gauge at 100%. A big almari with folders inside folders; one folder labelled "logbooks" bulging, months of logbooks stacked to the ceiling. A three-ring lock on that folder. Logbooks bundled and tied, the gauge dropping to 40%. The phone shows "Site chal gayi 🙏".]**

**(Voiceover):**
Wapas raat ke do baje. Aap Atithi ke duty manager ho. Laptop kholte ho. Hall tak jaana nahi padta: hall ka ek peechla darwaza hai jo sirf aapki apni chaabi se khulta hai, aur aap ghar baithe andar pahunchte ho. Andar ek instruction desk hai. Yahan aap hall ki team ko likh kar batate ho ki kya karna hai, aur team use core control office tak le jaati hai, jo bijli, storeroom aur saari machinery sambhalta hai. Machine ko aap kabhi seedha haath nahi lagate.

Pehla sawaal: "Abhi kaun kaun se kaam chal rahe hain?" Team list deti hai, har kaam ke saath ek token number. Atithi ka event list mein hai hi nahi. Event band pada hai. Aap kehte ho: "Dobara shuru karo." Team mana kar deti hai: "Ye sirf hamara manager kar sakta hai." Aap is team ke member nahi ho, aap Atithi ke duty manager ho. Aapko manager ki master key udhaar lene ki ijazat hai, par har baar register mein likha jaata hai: kisne, kab, kya kiya. Master key se event shuru hota hai, aur do second mein phir gir jaata hai. Ek chhoti si parchi: "Jagah nahi bachi."

Imagine karo. Do baj kar baarah minute. Site band, phone par teen missed calls, aur ek parchi jo kehti hai, jagah nahi hai. Kahan gayi jagah?

Storeroom ka meter: sau pratishat bhara. Team ke paas ek badi almari hai, folders ke andar folders, sabse andar kaagaz. Kaunsa folder sabse bhaari? Logbook wala. Event har guest ki har request logbook mein likhta hai. Achhi aadat. Par purani logbooks kisi ne kabhi baandh kar archive hi nahi ki, aur mahino ki logbooks poora storeroom kha gayi. Us folder par teen ring wala taala bhi hai: maalik, uska department, aur baaki sab. Baaki sab ko padhne ki bhi ijazat nahi, isliye ye bhi master key se khulta hai.

Purani logbooks baandh kar archive. Storeroom chaalees pratishat. Event shuru. Do baj kar pachchees minute, Mrs. Mehta ka message: "Site chal gayi."

Ab socho, aapne kiya kya. Koi jaadu nahi. Bas teen sawaal, isi kram mein: kaun sa kaam chal raha hai, storeroom kitna bhara hai, aur logbook mein kya likha hai. Jo ye round raat do baje bhi kar le, wahi asli duty manager hai.

**[VISUAL: The same night replayed fast, each story picture flipping to its real name and a command in a terminal: back door + own key → SSH + key pair; instruction desk → shell; core control office → kernel; running work + token number → processes + PID (`ps`, `top`); manager + master key → root; duty manager + register → sudo user + sudo log; "event dobara shuru karo" → `sudo systemctl restart`; "jagah nahi bachi" → `No space left on device`; storeroom meter → disk (`df -h`); almari → filesystem starting at `/`; logbook folder → `/var/log` (`du`); three-ring lock → permissions (owner, group, others); bundling old logbooks → `logrotate`. Caption: "Linux · Sessions 3 to 5, and 5B".]**

**(Voiceover):**
Ab wahi raat, asli naam ke saath. Peechla darwaza SSH, aapki chaabi SSH key. Desk shell, control office kernel. Chalte kaam processes, token number PID. Manager root, aur aap sudo user, jiska har kaam log hota hai. Event dobara shuru karna systemctl restart. Wo parchi asli error thi: No space left on device. Storeroom disk, almari filesystem jo slash se shuru hoti hai, logbook folder slash var slash log, teen ring wala taala permissions, aur logbooks baandhna logrotate. Ye poori raat Sessions 3 se 5 aur 5B mein aap khud haath se karoge.

### [07:40 – 08:45] Scene 3: Taaki Ye Raat Dobara Na Aaye
**[VISUAL: Next morning. The duty manager writes a slip: "Har ghante storeroom dekho. 80% se upar? Purani logbooks archive karo, mujhe message karo." A wall clock runs the slip every hour. Then the map shows twenty lit halls instead of one, and an operations officer with a phone calls the landlord's office. Caption: "Bash · Session 6, Python · Session 7".]**

**(Voiceover):**
Agli subah aap wo karte ho jo har achha engineer karta hai: wahi galti dobara na ho. Ek parchi: har ghante storeroom dekho, assi pratishat se upar ho to purani logbooks archive karo aur mujhe message karo. Parchi deewar ki ghadi par lag jaati hai. Ye Bash script aur cron hai, Session 6. Par jab halls bees ho jaayein, parchi kam padti hai. Tab ek operations officer chahiye jo saare halls par ek saath kaam kare aur seedha landlord ke office ko phone laga sake. Ye Python hai, aur wo phone line AWS ki library, Session 7. Bees halls? Haan. Kyunki asli imtihaan raat do baje nahi, kal subah das baje hai.

### [08:45 – 13:50] Scene 4: Zoom Level 2: Sale Wala Din, Landlord ka Campus
**[VISUAL: Story pictures only. Mrs. Mehta's message: "TV ad chalega. Sale kal subah 10 baje." Last year's flashback: one hall, a crowd at the door, a "site down" sign at 10:02. Then the camera pulls back to the landlord's city: two campuses on separate power lines; halls of different sizes and kinds; one perfectly set-up hall being photocopied; at 9:55 two halls lit, at 10:05 eight, by afternoon back to two; a marshal at the main gate sending guests only to halls that wave "open"; a records office run by the landlord's people with a standby copy in the other campus; a warehouse with endless shelves; a storeroom attached to each hall (the same storeroom from last night); Atithi's private passages joining halls on different floors, some passages reaching the road gate and some only inside; a guard at each hall door and another at each passage entrance; the landlord's office where an intern's badge says "sirf dekh sakte ho"; meters, an alarm at 9:50, a freelancer who arrives when a bell rings for a new photo. Ends at 10:00: crowds flow in, a counter of bookings rises, Mrs. Mehta asleep with her phone face down.]**

**(Voiceover):**
Mrs. Mehta ka agla message: "Kal TV par ad chalega. Sale subah das baje." Aur pichhla saal yaad hai: ek hall, das baj kar do minute, darwaze par bheed, site band. Is baar landlord ka poora campus chahiye, aur har cheez ek sawaal se aayegi.

Kahan? Guests Bharat mein hain, to paas wala shehar, jaise Mumbai. Us shehar mein landlord ke kai campus hain, har ek ki apni bijli. Sale ke din ek campus ki bijli gayi to? Isliye halls do campus mein. Kaisa hall? Das logon ka meeting room ya ballroom, aur kaam ke hisaab se kism. Jitna chahiye, utna hi kiraya.

Ab sabse bada sawaal: das baje bees hall haath se set karoge? Nahi. Ek hall poori tarah tayaar karo aur uski photocopy rakh lo. Landlord ko rule do: bheed badhe to isi photocopy se aur halls, kam ho to wapas. Paune das baje do hall, das baj kar paanch par aath, dopahar mein phir do. Aur main gate par ek marshal, jo guest ko sirf us hall mein bhejta hai jo keh raha hai, "main khula hoon".

Mrs. Mehta ki doosri maang: koi booking gum na ho. Halls to aate jaate rahenge. Jo hall dopahar ko wapas gaya, uske andar likhi booking bhi gayi? Isliye bookings hall mein nahi, ek records office mein, jise landlord ke professionals chalate hain: roz copy, aur doosre campus mein standby. Photos ek kabhi na bharne wale warehouse mein. Aur har hall ka apna storeroom. Haan, wahi jo kal raat bhar gaya tha.

Suraksha: Atithi ke saare halls private passages se jude hain, chahe kisi bhi floor par hon. Kuch passages sadak ke gate tak jaate hain, records office wale sirf andar, isliye guest wahan pahunch hi nahi sakta. Do guard: ek hall ke darwaze par, ek passages ke pravesh par. Aur halls book kaun kare? Landlord ke office mein Atithi ka staff, har ek ke paas permission letter. Naya intern sirf dekh sakta hai, kyunki sale ke din ek galat click saare halls wapas kar sakta hai. Ye staff hall ke andar wali team se bilkul alag log hain.

Aur problem guest se pehle kaise dikhe? Landlord ke meter har hall ki bheed naapte hain, aur paune das baje alarm aapka phone bajata hai. Ek freelancer bhi hai: warehouse mein nayi photo aayi, ghanti baji, wo aaya, photo ka chhota version banaya, chala gaya. Paisa sirf kaam ka.

Das baje. Ad chala. Guests aaye, halls badhe, ek bhi booking gum nahi hui. Aur sale wali raat pehli baar Mrs. Mehta chain se soyi.

**[VISUAL: The same city with real names. City → region (Mumbai = ap-south-1), campus → Availability Zone, hall → EC2 instance, size and kind → instance type, set-up hall photocopy → AMI, "more halls when busy" rule → Auto Scaling, marshal → load balancer + health check, records office → RDS (backups, Multi-AZ standby), warehouse → S3, storeroom → EBS, passages → VPC, road-facing / inside passages → public / private subnet, two guards → security group / network ACL, Atithi staff + permission letters → IAM users + policies, meters and alarm → CloudWatch, freelancer → Lambda. Caption: "AWS · Sessions 8 to 15".]**

**(Voiceover):**
Ab asli naam, Sessions 8 se 15 mein AWS ke saath. Shehar region, Mumbai ap-south-1. Campus availability zone. Hall EC2 instance, size aur kism instance type. Photocopy AMI, bheed wala rule Auto Scaling, marshal load balancer jo health check se dekhta hai. Records office RDS, warehouse S3, storeroom EBS, wahi disk jo raat ko bhari thi. Passages VPC, ek software network, koi jagah nahi, public aur private subnet ke saath. Do guard security group aur network ACL. Staff aur permission letters IAM, meter aur alarm CloudWatch, freelancer Lambda.

### [13:50 – 14:50] Scene 5: Activity aur Bridge
**[VISUAL: The eight-box sheet from episode 1. Boxes 3, 4, 5 and 7 get a small "level 2" tag; a note near box 5 says "this guard stands at the hall's door". Then the 2:07 AM phone from the opening, now showing "Site chal gayi".]**

**(Voiceover):**
Activity: apna aath dabbon wala kaagaz nikalo. Campus wale chaar dabbon par "level 2" likho: main gate, marshal, guard, aur records office aur warehouse. Aur kaagaz ke peeche raat ke teen sawaal likh lo: kaun sa kaam chal raha hai, storeroom kitna bhara hai, logbook mein kya likha hai. Ye aapka pehla troubleshooting round hai. Ab ek sawaal jo raat se khula hai. Aapne event dobara shuru kiya, par wo event, Atithi ki booking service, banaya kisne? Aur kal naya feature aayega, to wo bees halls tak ek saath kaise pahunchega, bina site giraye? Jawab head office mein hai. Agle episode mein.

---

# 📺 EPISODE 3: Head Office: Design se Guest tak

### [00:00 – 00:40] Scene 1: Gyarah Baje Badla, Gyarah Das par Har Hotel Mein
**[VISUAL: A clock at 11:00. A designer at head office changes one line in a design. The clock moves to 11:10 and the new service is live in every hall on a map. Nobody is carrying anything. Text: "Who delivered it?"]**

**(Voiceover):**
Subah gyarah baje head office mein ek designer ne ek service ka design badla. Gyarah bajkar das minute par wo badlaav har hall ke event mein chal raha tha. Kisi ne kuch uthaya nahi, kisi ne raat bhar jaag kar deploy nahi kiya. Ye kaise hua? Head office mein chaar cheezein hain jo ye karti hain, aur course ka sabse bada hissa, sessions 16 se 26, yahin hai.

### [00:40 – 02:05] Scene 2: Vault aur Workshop
**[VISUAL: A vault of design registers with drafts and review stamps. A bell rings; a foreman starts a conveyor with stations: fabricate, inspect, pack, deliver. An inspector and an X-ray machine sit on the conveyor. Caption: "Git and GitHub · Session 16, Jenkins · Sessions 17 to 19, GitHub Actions and DevSecOps · Session 20".]**

**(Voiceover):**
Pehli cheez: design. Hamari services ke design code hain. Har badlaav ek register mein tareekh aur dastakhat ke saath likha jaata hai, yaani Git. Naya idea ek alag draft par banta hai, yaani branch, aur chief architect ke review ke baad hi master mein judta hai, yaani pull request. Saare designs ek central vault mein rehte hain, yaani GitHub. Doosri cheez: workshop. Jaise hi vault mein naya revision aata hai, ek ghanti bajti hai aur workshop ka foreman ek conveyor chalu karta hai: banao, jaancho, pack karo, pahunchao. Foreman Jenkins hai, aur conveyor pipeline. Jaanch conveyor ke andar hi hoti hai: ek inspector design ko dekhta hai aur ek X-ray tayaar maal ko, taaki kharab cheez workshop se bahar hi na jaaye. Ye DevSecOps hai. Aur GitHub Actions wahi conveyor hai, bas seedha vault ke andar bana hua.

### [02:05 – 04:00] Scene 3: Event ke Stalls
**[VISUAL: Story pictures only. A hall with an event on, and a row of identical stalls, each in its own cordoned space with its own equipment and stock, plugged into the hall's power sockets. The same stall design appears in another hall in another city. A broken stall is not repaired or carried away: it is cleared, and an identical new one is set up from the supplier's catalogue. Labels: stall design, set-up sheet, supplier's catalogue, serving window.]**

**(Voiceover):**
Teesri cheez sabse mazedaar hai. Event ke andar hamari har service ek alag stall mein chalti hai. Kisi expo ya shaadi ka stall socho: uska apna saaman, apna stock, apni setting. Wo kisi bhi hall mein lag jaata hai, hall ki bijli se judta hai, event team ke niyam maanta hai, aur har jagah bilkul ek jaisa chalta hai. Har stall apni ghiri hui jagah mein kaam karta hai, isliye ek stall doosre ka stock nahi dekh sakta. Stall ke paas apna generator nahi hota, wo hall ki bijli leta hai, isiliye wo halka hai aur seconds mein lag jaata hai. Har stall ek master design se banta hai, ek set-up sheet ke hisaab se, aur saare designs supplier ke catalogue mein rakhe hote hain. Aur stall ko kabhi uthakar doosre hall mein nahi le jaate. Kharab ho jaaye, to hata do, aur catalogue se bilkul wahi naya laga do.

**[VISUAL: The labels flip to real names: stall → container, hall's power → host kernel, stall design → image, set-up sheet → Dockerfile, supplier's catalogue → registry, serving window → port. Caption: "Docker · Sessions 21 and 22".]**

**(Voiceover):**
Ab asli naam: stall container hai, jo host ka kernel use karta hai, isiliye VM se halka hai. Design image, set-up sheet Dockerfile, catalogue registry, aur serving window port. Laptop aur server par wahi image, to "mere laptop par chal raha tha" wali ladai khatam.

### [04:00 – 05:35] Scene 4: Expo Coordinator aur Control Room
**[VISUAL: Story pictures only. An expo coordinator's desk with a standing order on the wall: "5 coffee stalls, always". On a map of halls, one stall breaks down and an identical new one is set up from the catalogue in a free stall space. A queue grows and two more stalls appear. Many small stalls, each with one job, together make up the event. Then a control room with a wall of live screens, an inspector reading meters, and an alarm desk calling a duty manager.]**

**(Voiceover):**
Jab stalls sau se zyada ho jaate hain, to unhe haath se sambhalna namumkin hai. Chauthi cheez: ek expo coordinator. Aap use ye nahi bolte ki "hall saat mein ek stall lagao". Aap ek standing order dete ho: "coffee ke paanch stalls hamesha chalte rehne chahiye". Coordinator khud dekhta hai ki kis hall mein stall ki jagah khaali hai. Ek stall kharab hua, to use theek nahi kiya jaata, catalogue se naya stall lag jaata hai. Queue badhi, to aur stalls khul jaate hain. Bahut saare chhote stalls, har ek ka ek hi kaam, milkar poora event chalate hain. Aur in sab par nazar rakhne ke liye control room: ek inspector jo har meter padhta hai, ek alarm desk jo sahi duty manager ko phone karta hai, aur live screens ki ek deewar.

**[VISUAL: Real names appear. Caption: "Kubernetes · Sessions 23 to 25, Prometheus and Grafana · Session 26".]**

**(Voiceover):**
Ab asli naam: coordinator Kubernetes hai, standing order Deployment, hall node, stall ki jagah Pod, aur ek-kaam wale stalls microservices. Inspector Prometheus, alarm desk Alertmanager, aur screens Grafana.

### [05:35 – 06:25] Scene 5: Activity aur Bridge
**[VISUAL: The eight-box sheet. Box 6 gets a "stall · level 3" tag and box 8 "control room · level 3". Beside it, a phone screen of a food-delivery app with three arrows pointing to "search", "cart", "payment".]**

**(Voiceover):**
Activity: apne kaagaz par dabba chhah aur dabba aath ke upar "level 3" likho. Phir koi bhi app socho jo aap roz use karte ho, aur andaaza lagao ki uske event mein kaun se teen stalls ho sakte hain, jaise search, cart aur payment. Bas naam likho, sahi galat ki chinta mat karo. Ab ek aakhri sawaal: ye poora campus, itne halls, passages aur gate, kya hum har baar haath se book karenge? Nahi. Agle episode mein campus ek document se banta hai.

---

# 📺 EPISODE 4: Document se Campus, Naye Landlord, aur Aapka Day 0

### [00:00 – 01:45] Scene 1: Naya Sheher, Das Minute
**[VISUAL: A map with a new city pin. A master plan document is handed to a contractor; a timer runs to 10:00 and a complete campus rises. Then a crew enters each hall by the back door with checklists, briefs the event team, sets the hall up identically and leaves. A line at the bottom links five icons in order. Caption: "Terraform · Sessions 27 and 28, Ansible · Session 29".]**

**(Voiceover):**
Atithi Hotels ek naye sheher mein khulna chahta hai. Purane tareeke se: console mein ek ek cheez par click, ghanton ka kaam, aur har baar thoda alag. Naye tareeke se: poore campus ka master plan ek document mein likha hai. Ye Terraform hai. Pehle aap poochhte ho "kya kya badlega, dikhao", phir contractor wahi banata hai jo likha hai, aur ek register mein darj hota hai ki asal mein kya bana. Das minute mein halls, passages aur gate khade, har baar bilkul ek jaise. Par Terraform sirf halls aur passages deta hai. Hall ke andar event team ko brief karne aur har hall ko ek jaisa tayaar karne ke liye ek setup crew aata hai, checklist lekar. Wo peechle darwaze se andar jaata hai, kaam karta hai, aur chala jaata hai, peeche koi nahi rukta. Ye Ansible hai, aur wo peechla darwaza SSH. Ab paanchon ko ek line mein yaad rakho: Terraform campus banata hai, Ansible halls tayaar karta hai, Jenkins naye stalls pahunchata hai, Kubernetes unhe chalta rakhta hai, aur Prometheus sab par nazar rakhta hai.

### [01:45 – 04:05] Scene 2: Doosra Landlord, Assistant aur Grand Opening
**[VISUAL: A second landlord's skyline appears beside the first; a translation table maps names across them. Then an assistant beside each team: handed a clear brief, then a small ring of keys, then seated in the control room at night beside a service hatch in the wall. Finally the eight-box map with a real tool name under every box, and a ribbon being cut. Caption: "Azure · Session 30, AI · Sessions 2, 32 and 33, Capstone · Session 31".]**

**(Voiceover):**
Is course ki do khaas baatein. Pehli: ek se zyada landlord. Session 30 mein Atithi ek doosre landlord ke saath bhi kaam shuru karta hai, Azure, aur labs mein Google Cloud bhi aata hai. Halls aur passages wahi hain, bas naam alag, aur ek translation table se kaam chal jaata hai. Isiliye ise multi-cloud kehte hain: aap kisi ek landlord ko nahi, hotel chalana seekhte ho. Doosri: poore course mein aapke saath ek assistant baitha hai, AI. Wo bahut padha-likha aur bahut tez hai, par uska har kaam aap jaanchte ho. Session 2 mein aap use saaf brief dena seekhte ho. Session 32 mein ek stall har guest ke sawaal par ek baahar ke expert ko phone karta hai. Session 33 mein assistant control room mein raat ki duty leta hai, aur aap deewar mein ek service hatch lagate ho jisse wo hotel ke auzaar safely use kar sake. Wo hatch MCP server hai. Aur session 31 grand opening hai: ek designer design badalta hai, vault ki ghanti bajti hai, foreman banata aur jaanchta hai, catalogue mein naya stall design aata hai, coordinator purane stalls ko ek ek karke naye se badalta hai, aur ek guest serve hota hai. Uske baad ek optional bonus, 31B, jahan ek supervisor campus par rehkar sab theek rakhta hai: GitOps. Wahi aath dabbe, par is baar har dabbe ke peeche ki cheez aapne banayi hai.

### [04:05 – 06:40] Scene 3: Ye Course Kaise Chalega
**[VISUAL: A study card: "Every session: 4 episodes · a lab in each · two opening questions". Then a notebook page with two columns: "Story word" and "Real name".]**

**(Voiceover):**
Course ka tareeka seedha hai. Har session mein chaar episodes, aur har episode mein ek lab, kyunki DevOps dekh kar nahi, kar ke aata hai. Har session do sawaalon se shuru hoga: hum kis zoom level par hain, aur ye tool kis dard ko door karta hai. Aur ek imaandar baat: kahaani sirf ye batati hai ki tool kyun hai aur kahan baithta hai. Wo kabhi ye nahi badlegi ki cheezein asal mein kaise aur kis kram mein chalti hain. Aur har session mein pehle kahaani aayegi, phir alag se asli naam. Commands, YAML aur numbers hum seedhe asli roop mein seekhenge. Ek notebook rakho, pehle page par do column banao, "story word" aur "asli naam", aur aaj ke shabd likh daalo: guest, Atithi ka staff, landlord, campus, hall, event team, event, stall, passages, conveyor, expo coordinator, control room. Ye page har session ke saath badhega.

**[VISUAL: A ticket card slides in: "TICKET ATITHI-001: Why rent, where to rent, and the bill in sight. Client asks · Constraints · Deliver · Done when". Below it a "Handover note" card with lines: Built, Reach it, Cost, Undo, Known gaps.]**

**(Voiceover):**
Aur ek cheez jo asli engineer ki tarah kaam karwayegi. Mrs. Mehta ki chhe maangein aapke saamne tickets ban kar aayengi. Har ticket mein pehle client ki maang, phir shartein, phir aapko kya deliver karna hai, aur ant mein "Done when": kuch checks, jo commands se pass hone chahiye. Aur har ticket ke baad ek handover note: aapne kya banaya, kaise pahunchenge, kitna kharcha, kaise undo karenge, aur abhi kya kami hai. Ye note hi aapko tutorial dekhne wale se kaam deliver karne wala engineer banata hai. Ek zaroori baat: ticket aur handover note mein story ke shabd nahi hote. Wahan seedhi technical bhasha hoti hai, kyunki client ko wahi chahiye.

### [06:40 – 08:00] Scene 4: Task-002: Day 0 ka Setup
**[VISUAL: A checklist ticking item by item. Cloud: "Google Cloud free trial", "AWS free tier", "Billing alert ON". Accounts: "GitHub", "Docker Hub". Laptop: "VS Code", "Git", "SSH client", "AI assistant in VS Code". A meter icon with an alarm bell beside the billing line.]**

**(Voiceover):**
Session 1 se pehle aapka saaman tayaar hona chahiye. Ye Task-002 hai. Pehle landlords ke saath account kholo: Google Cloud ka free trial, jo naye account ko 90 din ke liye 300 dollar ka credit deta hai, aur AWS ka free tier. Free offers ke rules badalte rehte hain, isliye account banate waqt official page zaroor padh lo. Aur pehle hi din billing alert lagao, kyunki kiraye ka hall khaali pada ho tab bhi meter chalta rehta hai. Phir vault aur catalogue ke account: GitHub, jahan aapka code rahega, aur Docker Hub, jahan aapke stall designs, yaani images, rahenge. Aur apne laptop par: VS Code, Git, ek SSH client, yaani Windows par MobaXterm ya built-in terminal, aur VS Code mein ek AI assistant. Abhi kuch launch nahi karna hai. Sirf account aur tools tayaar rakhne hain.

### [08:00 – 09:30] Scene 5: Task-001, Recap aur Bridge
**[VISUAL: A LinkedIn post being typed: "Day 0: I'm starting…". Then the Atithi Hotels picture with its three zoom rings (inside one hall, the landlord's campus, head office) and the road running through it. Text: "Build · Ship · Fix". The picture fades to an empty plot of land with a "For sale" board and a skyline in the distance.]**

**(Voiceover):**
Aur ab Task-001: apna faisla public karo. LinkedIn par apne shabdon mein likho ki aap ye course aaj shuru kar rahe ho, kya kya seekhoge, aur kab tak khatam karoge. Jab aap sabke saamne bol dete ho, to beech mein chhodna mushkil ho jaata hai, aur aapka har lab us post ka agla saboot banta hai. Recap, poori kahaani ek saans mein. Ek guest, ek raasta, aath dabbe. Teen zoom levels: ek hall ke andar event team, yaani Linux; landlord ka campus, yaani cloud; aur head office jahan design, conveyor, stalls, expo coordinator aur control room hain. Campus document se banta hai, landlord badal sakte hain, aur ek assistant hamesha saath hai. Course ka naam yaad rakho: Build, Ship, Fix. Banao, pahunchao, aur toote to theek karo. Dono tasks poore karo, aur phir Atithi Hotels ka pehla faisla: apni building banayein ya hall kiraye par lein? Session 1 mein milte hain.

---

# 📝 DAY 0 TASKS (student handout)

## Task-001: Public commitment post
Write it in your own words. A starting template:

```markdown
Day 0: I'm starting "DevOps with AI: Build, Ship, Fix" today.

Over the next [number] weeks I'll work through 36 sessions (plus one optional bonus) with a hands-on lab in every episode:
- Linux, Bash and Python for automation
- AWS, with Azure and Google Cloud alongside
- Git, GitHub, Jenkins and GitHub Actions
- Docker, Kubernetes, Prometheus and Grafana
- Terraform and Ansible
- AI as a co-programmer, from prompts to agents

I'll post each lab I finish as proof of work. My goal: [your own goal] by [month, year].

#DevOps #Cloud #Kubernetes #Docker #Terraform #LearningInPublic
```

## Task-002: Setup checklist
**Cloud accounts**
- [ ] Google Cloud free trial activated (read the current terms on the official page)
- [ ] AWS account created (read the current free tier terms on the official page)
- [ ] Billing alert or budget set on every cloud account, on day one

**Other accounts**
- [ ] GitHub
- [ ] Docker Hub

**On your laptop**
- [ ] VS Code
- [ ] Git, then `git --version`, `git config --global user.name "Your Name"`, `git config --global user.email "you@example.com"`
- [ ] An SSH client (MobaXterm on Windows, or the built-in terminal)
- [ ] An AI assistant enabled in VS Code

**Paper**
- [ ] My DevOps map: eight boxes with the story word in each, three empty lines under each (episode 1; a filled sample is `diagrams/my-devops-map-sample.png`)
- [ ] Notebook page with two columns: story word, real name (episode 4)
- [ ] Client sheet: Mrs. Mehta's six needs (below); write the session number next to each as you deliver it

## Client sheet: Mrs. Mehta's six needs
Copy this into your notebook. Next to each need, write the session number when you have delivered it.

| # | What Mrs. Mehta says | The real term | Delivered in session |
|---|---|---|---|
| 1 | The site must work on sale day too. | Scaling, load balancing, high availability | |
| 2 | No booking may ever be lost. | Database backups, snapshots, persistent storage | |
| 3 | The bill must not get out of hand. | Budgets, tagging, cleanup, right-sizing | |
| 4 | Only my team gets in; guest data stays safe. | IAM, SSH keys, security groups, secrets | |
| 5 | New features fast, without breaking the site. | Git, CI/CD, containers, GitOps | |
| 6 | I must hear about a problem before the guest sees it. | Monitoring, alerts, logs | |

## Ticket and handover note (used from Session 1 on; the first one that needs a cloud account is Session 8)
Every ticket has: **Client asks, Constraints, Deliver, Done when** (checks you run with commands). After the lab you write a **handover note**:

```
Ticket:
Built:
Reach it:
Cost while running:
Undo:
Known gaps:
Next ticket:
```
