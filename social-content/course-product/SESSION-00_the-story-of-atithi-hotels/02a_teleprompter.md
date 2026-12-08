# 🎙️ 02a: TELEPROMPTER / READ-ALOUD SCRIPT: SESSION-00_the-story-of-atithi-hotels

*Extracted word-for-word from `02_script.md` by `tools/teleprompter/extract.py` (voiceover prose only; [VISUAL] directives, code fences and metadata removed; markdown stripped). If you edit spoken text, edit the script first, then re-run extraction. `teleprompter/` videos are built from this file.*

**Spoken words:** ~4,289 · **Episodes:** 4

---

# EPISODE 1: Tutorial Trap aur Ek Guest ki Yatra

## Tutorials Dekhe, Phir Bhi Blank

Aapne mahino se DevOps ke tutorials dekhe hain. EC2 banana aata hai, Docker ka command yaad hai. Phir interview mein ek sawaal aata hai: "Production mein traffic sau guna badh gaya aur website slow hai. Aap sabse pehle kahan dekhoge?" Aur dimaag khaali. Problem aap mein nahi hai. Problem seekhne ke tareeke mein hai: aapne tools alag alag seekhe, par kisi ne ye nahi dikhaya ki wo sab ek saath kaise chalte hain. Ye session wahi poori tasveer dikhata hai, aur batata hai ki agle 33 sessions mein hum kahan se kahan jaayenge.

## Bees Tools ya Ek Kahaani?

DevOps seekhne mein sabse badi dikkat ye hai ki sab kuch alag alag tools ka dher lagta hai. Linux alag, AWS alag, Docker alag, Kubernetes alag. Yaad to ho jaate hain, par judte nahi. Isliye is course mein ek hi kahaani chalegi. Aur pehle hum kahaani poori sunenge, bina kisi tool ke naam ke. Asli naam uske baad aayenge. Aap ek hotel company chala rahe ho: Atithi Hotels. Atithi Devo Bhava, yaani guest sabse pehle. Atithi Hotels ki apni imaarat nahi hai. Wo ek landlord ki building mein hall kiraye par leti hai, us hall mein apna event chalati hai, aur guests us event mein aakar service lete hain. Is kahaani mein do tarah ke log abhi yaad rakho. Guest, jo aata hai, service leta hai aur chala jaata hai. Aur Atithi ka staff, yaani aap aur aapki team, jo halls book karte ho aur event chalate ho. Guest ko kabhi staff ka ID card nahi milta. Ek teesri team bhi hai, jo hall ke andar kaam karti hai, par uski baat agle episode mein.

Aur is kahaani mein ek client bhi hai: Mrs. Mehta, Atithi Hotels ki owner. Wo techie nahi hain. Unka message aaya hai: "Hamari booking website ek purane computer par chalti hai. Sale wale din site baith jaati hai aur guests phone kaat dete hain. Mujhe bas ye chahiye. Sale wale din bhi site chalni chahiye. Koi booking kabhi gum na ho. Bill mere haath se bahar na jaye. Sirf meri team andar aaye, aur guest ka data safe rahe. Naya feature jaldi aaye, par site tootay nahi. Aur guest ko problem dikhne se pehle mujhe pata chal jaye." Ye chhe maangein, aur poora course inhi chhe ko poora karne ki yatra hai. Aap woh engineer ho jise Mrs. Mehta ne hire kiya hai. Par pehli maang hi dekho: sale wale din bhi site chalni chahiye. Ye tab tak nahi hoga, jab tak aapko ye na pata ho ki ek guest ke aane par asal mein hota kya hai. To chalo, ek guest ke saath chalte hain.

## Ek Guest ka Raasta (sirf kahaani)

Ek guest apne phone par Atithi Hotels ka event kholta hai. Sabse pehle wo directory se hotel ka pata poochta hai. Pata milta hai, aur wo use kuch der ke liye yaad rakh leta hai, isliye agli baar poochna nahi padta. Phir wo public sadkon aur chauraahon se guzarta hai, aur Atithi ke passages ke main gate par pahunchta hai. Gate par ek marshal khada hai, jo use us hall ki taraf bhejta hai jo khula hai aur jawab de raha hai. Hall ke darwaze par ek guard apni list dekhta hai. Hall ke kai darwaze hain, par guests ke liye sirf ek khula hai, aur guard use usi darwaze se andar aane deta hai. Hall ke andar Atithi ka event chal raha hai, aur ek stall guest ko serve karta hai: kamre, daam, photos. Stall apne paas kuch jama nahi rakhta. Bookings ka record peeche ke records office mein hai, aur photos warehouse mein. Stall wahan se laata hai, aur jawab usi raaste se guest tak wapas jaata hai. Ab guest "Book Now" dabata hai. Ye ek nayi request hai, aur raasta wahi hai: gate, marshal, guard, stall. Directory dobara nahi poochni padti, pata yaad hai. Stall booking ko records office mein likh deta hai, aur guest ke phone par aata hai "Booking Confirmed". Ye sab do second mein. Aur is poore dauran ek control room screens par sab kuch dekhta rehta hai. Control room guest ke raaste ka hissa nahi hai. Guest wahan se nahi guzarta. Wo bas ek taraf baith kar nazar rakhta hai.

## Ab Asli Naam

Ye hotel ki kahaani thi. Ab isi kahaani ko asli naam se padhte hain, ek ek karke. Directory DNS hai. Wo naam ko address mein badalta hai, aur uska jawab kuch der yaad rakha jaata hai, jise cache kehte hain. Isliye DNS har click par nahi poocha jaata. Sadkein aur chauraahe internet aur routers hain. Passages ka main gate internet gateway hai, poore network ka ek. Marshal load balancer hai, jo sirf un servers ko request bhejta hai jo health check ka jawab de rahe hain. Hall ek VM hai, yaani ek virtual server. Darwaze ka guard security group hai, aur wo ek khula darwaza port 443 hai. Event hamari application hai, aur stall container, jiske andar application chalti hai. Records office database hai, aur warehouse object storage. Control room monitoring hai, jo poore system ko bahar se dekhta hai, request ke raaste mein nahi aata. Aur "Book Now" dabaana ek doosri request hai: wahi raasta, par DNS dobara nahi. Ab wahi interview ka sawaal dobara suno: traffic sau guna badh gaya aur website slow hai, kahan dekhoge? Jawab ab aasaan hai: pehle monitoring ki screens, phir load balancer, phir servers aur containers, phir database. Aapko pata hai request kahan kahan se guzarti hai, to aapko pata hai kahan dhoondhna hai.

## Vaada aur Shart

Ab saaf baat, pehle hi din. Is course ka vaada: 36 sessions aur ek optional bonus, GitOps, har session mein chaar episodes, aur har episode mein ek lab jo aap apne haath se karoge. Linux se shuru karke cloud, CI/CD, containers, Kubernetes, infrastructure as code aur AI tak. Aur ant mein ek capstone, jahan aap ye poori yatra khud banate ho. Aur aapki shart: sirf dekhna nahi. Hotel chalana kitaab padh kar nahi aata, hotel chala kar aata hai. Har lab karo, jo toote use theek karo, aur apna kaam GitHub par rakho, taaki aapke paas dikhane ke liye saboot ho, sirf certificate nahi. Main kisi package ya naukri ka vaada nahi karunga. Vaada sirf itna hai: jo ye sab karega, wo us interview ke sawaal par blank nahi hoga.

## Activity, Recap aur Bridge

Pehli activity: ek kaagaz lo aur aath dabbe banao. Har dabbe mein aaj sirf story word likho: directory, sadkein, main gate, marshal, guard, stall, records office aur warehouse, control room. Pehle dabbe par chhota sa note: ek baar poocha, phir yaad rakha. Har dabbe ke neeche teen line khaali chhodo: asli naam, kis session mein seekha, aur ek command jo aapne khud chalayi. Screen par ek bhara hua namuna hai. Wo course ke ant ka hai, aaj ka nahi. Aaj sirf story words. Jaise jaise course aage badhega, aap ye lines bharte jaoge, aur ant mein ye ek kaagaz aapka poora DevOps ka naksha hoga, jiski photo aapke portfolio mein jaayegi. Recap: ek guest, ek raasta, aur aap wo insaan jo har jagah banata hai. Ab ye sab kis kram mein seekhenge? Hum Atithi Hotels ko teen zoom levels par dekhenge. Pehla: ek hall ke andar. Doosra: landlord ka poora campus. Teesra: head office. Agle episode mein pehle do levels, yaani Linux aur cloud.

---

# EPISODE 2: Ek Hall aur Kiraye ka Campus

## Raat Do Baje ka Phone, aur Shaadi ka Hall

Raat ke do baj kar saat minute. Phone bajta hai. Mrs. Mehta: "Site nahi khul rahi. Kal sale hai." Ye phone ek din aapke paas bhi aayega. Is episode mein aap jaanoge ki us raat site kyon giri, aur aapne wajah kaise dhoondhi. Par pehle ek seedha sawaal: ye site chal kahan rahi hai?

Ghar mein shaadi hai. Kya koi shaadi ke liye apna banquet hall banwata hai? Zameen, deewarein, generator, AC, guard, aur shaadi ke baad saal bhar khaali? Koi nahi. Aap hall book karte ho, kaam khatam, chaabi wapas. Aur hall ke saath ek team aati hai: bijli, AC, safai, aur ek manager jiske paas har kamre ki chaabi hai. Hall wale kehte hain: "Hamare panel ki teen companies mein se ek chuno." Har company ka apna tareeka.

Mrs. Mehta ki site abhi office ke kone mein rakhe ek purane computer par chalti hai. Yani apna hall khud banwaya hua. Naya tareeka: teen bade landlords ne bade shehron mein tayaar campus bana rakhe hain: buildings, floors, aur har floor par halls. Atithi ghante ke hisaab se ek hall leta hai. Kaun si building, kaun sa floor, ye landlord tay karta hai, aur usi floor par doosri companies ke halls bhi hain, beech mein soundproof deewarein. Aur is duniya ka ek jaadui rule: tayaar hall ki minutes mein photocopy ho sakti hai. Shaadi ke hall ki nahi hoti. Software ki hoti hai.

Ab asli naam. Apna hall banwana on-premises hai, aur kiraye ka hall cloud. Landlord AWS, Azure aur GCP hain. Building server rack hai, floor ek physical server, hall ek VM, yaani virtual machine, aur soundproof deewar hypervisor. Hall ki team operating system hai, hamare course mein Linux, aur panel ki alag companies Linux ki alag distributions: Ubuntu, Amazon Linux, Rocky. Session 1 isi faisle par hai: apna banwana ya kiraye par lena.

## Zoom Level 1: Raat Do Baje, Ek Hall ke Andar

Wapas raat ke do baje. Aap Atithi ke duty manager ho. Laptop kholte ho. Hall tak jaana nahi padta: hall ka ek peechla darwaza hai jo sirf aapki apni chaabi se khulta hai, aur aap ghar baithe andar pahunchte ho. Andar ek instruction desk hai. Yahan aap hall ki team ko likh kar batate ho ki kya karna hai, aur team use core control office tak le jaati hai, jo bijli, storeroom aur saari machinery sambhalta hai. Machine ko aap kabhi seedha haath nahi lagate.

Pehla sawaal: "Abhi kaun kaun se kaam chal rahe hain?" Team list deti hai, har kaam ke saath ek token number. Atithi ka event list mein hai hi nahi. Event band pada hai. Aap kehte ho: "Dobara shuru karo." Team mana kar deti hai: "Ye sirf hamara manager kar sakta hai." Aap is team ke member nahi ho, aap Atithi ke duty manager ho. Aapko manager ki master key udhaar lene ki ijazat hai, par har baar register mein likha jaata hai: kisne, kab, kya kiya. Master key se event shuru hota hai, aur do second mein phir gir jaata hai. Ek chhoti si parchi: "Jagah nahi bachi."

Imagine karo. Do baj kar baarah minute. Site band, phone par teen missed calls, aur ek parchi jo kehti hai, jagah nahi hai. Kahan gayi jagah?

Storeroom ka meter: sau pratishat bhara. Team ke paas ek badi almari hai, folders ke andar folders, sabse andar kaagaz. Kaunsa folder sabse bhaari? Logbook wala. Event har guest ki har request logbook mein likhta hai. Achhi aadat. Par purani logbooks kisi ne kabhi baandh kar archive hi nahi ki, aur mahino ki logbooks poora storeroom kha gayi. Us folder par teen ring wala taala bhi hai: maalik, uska department, aur baaki sab. Baaki sab ko padhne ki bhi ijazat nahi, isliye ye bhi master key se khulta hai.

Purani logbooks baandh kar archive. Storeroom chaalees pratishat. Event shuru. Do baj kar pachchees minute, Mrs. Mehta ka message: "Site chal gayi."

Ab socho, aapne kiya kya. Koi jaadu nahi. Bas teen sawaal, isi kram mein: kaun sa kaam chal raha hai, storeroom kitna bhara hai, aur logbook mein kya likha hai. Jo ye round raat do baje bhi kar le, wahi asli duty manager hai.

Ab wahi raat, asli naam ke saath. Peechla darwaza SSH, aapki chaabi SSH key. Desk shell, control office kernel. Chalte kaam processes, token number PID. Manager root, aur aap sudo user, jiska har kaam log hota hai. Event dobara shuru karna systemctl restart. Wo parchi asli error thi: No space left on device. Storeroom disk, almari filesystem jo slash se shuru hoti hai, logbook folder slash var slash log, teen ring wala taala permissions, aur logbooks baandhna logrotate. Ye poori raat Sessions 3 se 5 aur 5B mein aap khud haath se karoge.

## Taaki Ye Raat Dobara Na Aaye

Agli subah aap wo karte ho jo har achha engineer karta hai: wahi galti dobara na ho. Ek parchi: har ghante storeroom dekho, assi pratishat se upar ho to purani logbooks archive karo aur mujhe message karo. Parchi deewar ki ghadi par lag jaati hai. Ye Bash script aur cron hai, Session 6. Par jab halls bees ho jaayein, parchi kam padti hai. Tab ek operations officer chahiye jo saare halls par ek saath kaam kare aur seedha landlord ke office ko phone laga sake. Ye Python hai, aur wo phone line AWS ki library, Session 7. Bees halls? Haan. Kyunki asli imtihaan raat do baje nahi, kal subah das baje hai.

## Zoom Level 2: Sale Wala Din, Landlord ka Campus

Mrs. Mehta ka agla message: "Kal TV par ad chalega. Sale subah das baje." Aur pichhla saal yaad hai: ek hall, das baj kar do minute, darwaze par bheed, site band. Is baar landlord ka poora campus chahiye, aur har cheez ek sawaal se aayegi.

Kahan? Guests Bharat mein hain, to paas wala shehar, jaise Mumbai. Us shehar mein landlord ke kai campus hain, har ek ki apni bijli. Sale ke din ek campus ki bijli gayi to? Isliye halls do campus mein. Kaisa hall? Das logon ka meeting room ya ballroom, aur kaam ke hisaab se kism. Jitna chahiye, utna hi kiraya.

Ab sabse bada sawaal: das baje bees hall haath se set karoge? Nahi. Ek hall poori tarah tayaar karo aur uski photocopy rakh lo. Landlord ko rule do: bheed badhe to isi photocopy se aur halls, kam ho to wapas. Paune das baje do hall, das baj kar paanch par aath, dopahar mein phir do. Aur main gate par ek marshal, jo guest ko sirf us hall mein bhejta hai jo keh raha hai, "main khula hoon".

Mrs. Mehta ki doosri maang: koi booking gum na ho. Halls to aate jaate rahenge. Jo hall dopahar ko wapas gaya, uske andar likhi booking bhi gayi? Isliye bookings hall mein nahi, ek records office mein, jise landlord ke professionals chalate hain: roz copy, aur doosre campus mein standby. Photos ek kabhi na bharne wale warehouse mein. Aur har hall ka apna storeroom. Haan, wahi jo kal raat bhar gaya tha.

Suraksha: Atithi ke saare halls private passages se jude hain, chahe kisi bhi floor par hon. Kuch passages sadak ke gate tak jaate hain, records office wale sirf andar, isliye guest wahan pahunch hi nahi sakta. Do guard: ek hall ke darwaze par, ek passages ke pravesh par. Aur halls book kaun kare? Landlord ke office mein Atithi ka staff, har ek ke paas permission letter. Naya intern sirf dekh sakta hai, kyunki sale ke din ek galat click saare halls wapas kar sakta hai. Ye staff hall ke andar wali team se bilkul alag log hain.

Aur problem guest se pehle kaise dikhe? Landlord ke meter har hall ki bheed naapte hain, aur paune das baje alarm aapka phone bajata hai. Ek freelancer bhi hai: warehouse mein nayi photo aayi, ghanti baji, wo aaya, photo ka chhota version banaya, chala gaya. Paisa sirf kaam ka.

Das baje. Ad chala. Guests aaye, halls badhe, ek bhi booking gum nahi hui. Aur sale wali raat pehli baar Mrs. Mehta chain se soyi.

Ab asli naam, Sessions 8 se 15 mein AWS ke saath. Shehar region, Mumbai ap-south-1. Campus availability zone. Hall EC2 instance, size aur kism instance type. Photocopy AMI, bheed wala rule Auto Scaling, marshal load balancer jo health check se dekhta hai. Records office RDS, warehouse S3, storeroom EBS, wahi disk jo raat ko bhari thi. Passages VPC, ek software network, koi jagah nahi, public aur private subnet ke saath. Do guard security group aur network ACL. Staff aur permission letters IAM, meter aur alarm CloudWatch, freelancer Lambda.

## Activity aur Bridge

Activity: apna aath dabbon wala kaagaz nikalo. Campus wale chaar dabbon par "level 2" likho: main gate, marshal, guard, aur records office aur warehouse. Aur kaagaz ke peeche raat ke teen sawaal likh lo: kaun sa kaam chal raha hai, storeroom kitna bhara hai, logbook mein kya likha hai. Ye aapka pehla troubleshooting round hai. Ab ek sawaal jo raat se khula hai. Aapne event dobara shuru kiya, par wo event, Atithi ki booking service, banaya kisne? Aur kal naya feature aayega, to wo bees halls tak ek saath kaise pahunchega, bina site giraye? Jawab head office mein hai. Agle episode mein.

---

# EPISODE 3: Head Office: Design se Guest tak

## Gyarah Baje Badla, Gyarah Das par Har Hotel Mein

Subah gyarah baje head office mein ek designer ne ek service ka design badla. Gyarah bajkar das minute par wo badlaav har hall ke event mein chal raha tha. Kisi ne kuch uthaya nahi, kisi ne raat bhar jaag kar deploy nahi kiya. Ye kaise hua? Head office mein chaar cheezein hain jo ye karti hain, aur course ka sabse bada hissa, sessions 16 se 26, yahin hai.

## Vault aur Workshop

Pehli cheez: design. Hamari services ke design code hain. Har badlaav ek register mein tareekh aur dastakhat ke saath likha jaata hai, yaani Git. Naya idea ek alag draft par banta hai, yaani branch, aur chief architect ke review ke baad hi master mein judta hai, yaani pull request. Saare designs ek central vault mein rehte hain, yaani GitHub. Doosri cheez: workshop. Jaise hi vault mein naya revision aata hai, ek ghanti bajti hai aur workshop ka foreman ek conveyor chalu karta hai: banao, jaancho, pack karo, pahunchao. Foreman Jenkins hai, aur conveyor pipeline. Jaanch conveyor ke andar hi hoti hai: ek inspector design ko dekhta hai aur ek X-ray tayaar maal ko, taaki kharab cheez workshop se bahar hi na jaaye. Ye DevSecOps hai. Aur GitHub Actions wahi conveyor hai, bas seedha vault ke andar bana hua.

## Event ke Stalls

Teesri cheez sabse mazedaar hai. Event ke andar hamari har service ek alag stall mein chalti hai. Kisi expo ya shaadi ka stall socho: uska apna saaman, apna stock, apni setting. Wo kisi bhi hall mein lag jaata hai, hall ki bijli se judta hai, event team ke niyam maanta hai, aur har jagah bilkul ek jaisa chalta hai. Har stall apni ghiri hui jagah mein kaam karta hai, isliye ek stall doosre ka stock nahi dekh sakta. Stall ke paas apna generator nahi hota, wo hall ki bijli leta hai, isiliye wo halka hai aur seconds mein lag jaata hai. Har stall ek master design se banta hai, ek set-up sheet ke hisaab se, aur saare designs supplier ke catalogue mein rakhe hote hain. Aur stall ko kabhi uthakar doosre hall mein nahi le jaate. Kharab ho jaaye, to hata do, aur catalogue se bilkul wahi naya laga do.

Ab asli naam: stall container hai, jo host ka kernel use karta hai, isiliye VM se halka hai. Design image, set-up sheet Dockerfile, catalogue registry, aur serving window port. Laptop aur server par wahi image, to "mere laptop par chal raha tha" wali ladai khatam.

## Expo Coordinator aur Control Room

Jab stalls sau se zyada ho jaate hain, to unhe haath se sambhalna namumkin hai. Chauthi cheez: ek expo coordinator. Aap use ye nahi bolte ki "hall saat mein ek stall lagao". Aap ek standing order dete ho: "coffee ke paanch stalls hamesha chalte rehne chahiye". Coordinator khud dekhta hai ki kis hall mein stall ki jagah khaali hai. Ek stall kharab hua, to use theek nahi kiya jaata, catalogue se naya stall lag jaata hai. Queue badhi, to aur stalls khul jaate hain. Bahut saare chhote stalls, har ek ka ek hi kaam, milkar poora event chalate hain. Aur in sab par nazar rakhne ke liye control room: ek inspector jo har meter padhta hai, ek alarm desk jo sahi duty manager ko phone karta hai, aur live screens ki ek deewar.

Ab asli naam: coordinator Kubernetes hai, standing order Deployment, hall node, stall ki jagah Pod, aur ek-kaam wale stalls microservices. Inspector Prometheus, alarm desk Alertmanager, aur screens Grafana.

## Activity aur Bridge

Activity: apne kaagaz par dabba chhah aur dabba aath ke upar "level 3" likho. Phir koi bhi app socho jo aap roz use karte ho, aur andaaza lagao ki uske event mein kaun se teen stalls ho sakte hain, jaise search, cart aur payment. Bas naam likho, sahi galat ki chinta mat karo. Ab ek aakhri sawaal: ye poora campus, itne halls, passages aur gate, kya hum har baar haath se book karenge? Nahi. Agle episode mein campus ek document se banta hai.

---

# EPISODE 4: Document se Campus, Naye Landlord, aur Aapka Day 0

## Naya Sheher, Das Minute

Atithi Hotels ek naye sheher mein khulna chahta hai. Purane tareeke se: console mein ek ek cheez par click, ghanton ka kaam, aur har baar thoda alag. Naye tareeke se: poore campus ka master plan ek document mein likha hai. Ye Terraform hai. Pehle aap poochhte ho "kya kya badlega, dikhao", phir contractor wahi banata hai jo likha hai, aur ek register mein darj hota hai ki asal mein kya bana. Das minute mein halls, passages aur gate khade, har baar bilkul ek jaise. Par Terraform sirf halls aur passages deta hai. Hall ke andar event team ko brief karne aur har hall ko ek jaisa tayaar karne ke liye ek setup crew aata hai, checklist lekar. Wo peechle darwaze se andar jaata hai, kaam karta hai, aur chala jaata hai, peeche koi nahi rukta. Ye Ansible hai, aur wo peechla darwaza SSH. Ab paanchon ko ek line mein yaad rakho: Terraform campus banata hai, Ansible halls tayaar karta hai, Jenkins naye stalls pahunchata hai, Kubernetes unhe chalta rakhta hai, aur Prometheus sab par nazar rakhta hai.

## Doosra Landlord, Assistant aur Grand Opening

Is course ki do khaas baatein. Pehli: ek se zyada landlord. Session 30 mein Atithi ek doosre landlord ke saath bhi kaam shuru karta hai, Azure, aur labs mein Google Cloud bhi aata hai. Halls aur passages wahi hain, bas naam alag, aur ek translation table se kaam chal jaata hai. Isiliye ise multi-cloud kehte hain: aap kisi ek landlord ko nahi, hotel chalana seekhte ho. Doosri: poore course mein aapke saath ek assistant baitha hai, AI. Wo bahut padha-likha aur bahut tez hai, par uska har kaam aap jaanchte ho. Session 2 mein aap use saaf brief dena seekhte ho. Session 32 mein ek stall har guest ke sawaal par ek baahar ke expert ko phone karta hai. Session 33 mein assistant control room mein raat ki duty leta hai, aur aap deewar mein ek service hatch lagate ho jisse wo hotel ke auzaar safely use kar sake. Wo hatch MCP server hai. Aur session 31 grand opening hai: ek designer design badalta hai, vault ki ghanti bajti hai, foreman banata aur jaanchta hai, catalogue mein naya stall design aata hai, coordinator purane stalls ko ek ek karke naye se badalta hai, aur ek guest serve hota hai. Uske baad ek optional bonus, 31B, jahan ek supervisor campus par rehkar sab theek rakhta hai: GitOps. Wahi aath dabbe, par is baar har dabbe ke peeche ki cheez aapne banayi hai.

## Ye Course Kaise Chalega

Course ka tareeka seedha hai. Har session mein chaar episodes, aur har episode mein ek lab, kyunki DevOps dekh kar nahi, kar ke aata hai. Har session do sawaalon se shuru hoga: hum kis zoom level par hain, aur ye tool kis dard ko door karta hai. Aur ek imaandar baat: kahaani sirf ye batati hai ki tool kyun hai aur kahan baithta hai. Wo kabhi ye nahi badlegi ki cheezein asal mein kaise aur kis kram mein chalti hain. Aur har session mein pehle kahaani aayegi, phir alag se asli naam. Commands, YAML aur numbers hum seedhe asli roop mein seekhenge. Ek notebook rakho, pehle page par do column banao, "story word" aur "asli naam", aur aaj ke shabd likh daalo: guest, Atithi ka staff, landlord, campus, hall, event team, event, stall, passages, conveyor, expo coordinator, control room. Ye page har session ke saath badhega.

Aur ek cheez jo asli engineer ki tarah kaam karwayegi. Mrs. Mehta ki chhe maangein aapke saamne tickets ban kar aayengi. Har ticket mein pehle client ki maang, phir shartein, phir aapko kya deliver karna hai, aur ant mein "Done when": kuch checks, jo commands se pass hone chahiye. Aur har ticket ke baad ek handover note: aapne kya banaya, kaise pahunchenge, kitna kharcha, kaise undo karenge, aur abhi kya kami hai. Ye note hi aapko tutorial dekhne wale se kaam deliver karne wala engineer banata hai. Ek zaroori baat: ticket aur handover note mein story ke shabd nahi hote. Wahan seedhi technical bhasha hoti hai, kyunki client ko wahi chahiye.

## Task-002: Day 0 ka Setup

Session 1 se pehle aapka saaman tayaar hona chahiye. Ye Task-002 hai. Pehle landlords ke saath account kholo: Google Cloud ka free trial, jo naye account ko 90 din ke liye 300 dollar ka credit deta hai, aur AWS ka free tier. Free offers ke rules badalte rehte hain, isliye account banate waqt official page zaroor padh lo. Aur pehle hi din billing alert lagao, kyunki kiraye ka hall khaali pada ho tab bhi meter chalta rehta hai. Phir vault aur catalogue ke account: GitHub, jahan aapka code rahega, aur Docker Hub, jahan aapke stall designs, yaani images, rahenge. Aur apne laptop par: VS Code, Git, ek SSH client, yaani Windows par MobaXterm ya built-in terminal, aur VS Code mein ek AI assistant. Abhi kuch launch nahi karna hai. Sirf account aur tools tayaar rakhne hain.

## Task-001, Recap aur Bridge

Aur ab Task-001: apna faisla public karo. LinkedIn par apne shabdon mein likho ki aap ye course aaj shuru kar rahe ho, kya kya seekhoge, aur kab tak khatam karoge. Jab aap sabke saamne bol dete ho, to beech mein chhodna mushkil ho jaata hai, aur aapka har lab us post ka agla saboot banta hai. Recap, poori kahaani ek saans mein. Ek guest, ek raasta, aath dabbe. Teen zoom levels: ek hall ke andar event team, yaani Linux; landlord ka campus, yaani cloud; aur head office jahan design, conveyor, stalls, expo coordinator aur control room hain. Campus document se banta hai, landlord badal sakte hain, aur ek assistant hamesha saath hai. Course ka naam yaad rakho: Build, Ship, Fix. Banao, pahunchao, aur toote to theek karo. Dono tasks poore karo, aur phir Atithi Hotels ka pehla faisla: apni building banayein ya hall kiraye par lein? Session 1 mein milte hain.
