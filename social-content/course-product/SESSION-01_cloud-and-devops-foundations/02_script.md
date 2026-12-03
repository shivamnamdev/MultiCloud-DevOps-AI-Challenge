# ✍️ 02: SCRIPT — SESSION-01: Cloud & DevOps Foundations
### *DevOps with AI: Build, Ship, Fix — Original Hinglish Script (Faceless Production Edition)*
*Rules: 3s visual hook + promise + course story (Atithi Hotels) + hands-on lab in every episode + binge bridge. Topic map: `SYLLABUS_BLUEPRINT.md` (original wording, no source text reused). Story words: `ANALOGY_STORY.md` (version 2). Story scenes use story words only; real names come in a separate "Ab asli naam" scene; teaching and lab scenes use real names only.*

## 🎯 Production Metadata
- **Script ID:** `DEVOPS-S01`
- **Story version:** v2 (2026-12-03).
- **Focus:** Servers before cloud, virtualization, a first look at containers, cloud's five traits, IaaS/PaaS/SaaS, public, private and hybrid, shared responsibility, regions and Availability Zones (a preview), what DevOps really is, the lifecycle loop, how to measure it (the five DORA metrics), the CI/CD loop
- **Story position:** All three zoom levels. Ye session kahaani shuru karta hai: aap Atithi Hotels naam ki hotel company khol rahe ho, jo apni building nahi banati, landlord se hall book karti hai.
- **Story words introduced:** guest (end user), building (server rack), floor (physical server), soundproof walls aur landlord ka engineer (hypervisor), hall (VM), event team (operating system), stall (container, pehli jhalak), landlord (cloud provider), city aur campus (region aur Availability Zone), bare hall / standard programme wala hall / kisi aur ka event attend karna (IaaS / PaaS / SaaS), head office, conveyor (pipeline), assistant (AI), teen zoom levels
- **Episodes:**
  - Episode 1: Cloud se pehle ki duniya: servers, data center aur virtualization
  - Episode 2: Cloud kya hai: IaaS, PaaS, SaaS aur Shared Responsibility
  - Episode 3: DevOps kya hai: Dev aur Ops ke beech ki deewar
  - Episode 4: The Delivery Loop: CI/CD, tools ka map aur aapka roadmap

---

# 📺 EPISODE 1: Cloud se pehle ki duniya

### [00:00 – 01:25] Scene 1: Ek Hotel Company, Apni Building (sirf kahaani)
**[VISUAL: Title card "Atithi Hotels". An empty plot of land, months of construction on a calendar, no guests yet. The building rises: racks of floors, a generator, a guard. A calendar flips to "Festival Day". A queue of guests stretches out of the door; the floors are full; a sign says "New floor ready in 3 months". Text slams: "GUESTS WAITING. NO SPACE."]**

**(Voiceover):**
Is poore course mein ek hi kahaani chalegi. Aap ek hotel company shuru kar rahe ho: Atithi Hotels. Atithi Devo Bhava, yaani guest sabse pehle. Ab purana tareeka socho. Zameen kharido, apni building banao, har floor taiyaar karo, generator lagao, guard rakho. Mahino lag gaye aur lakhon kharch ho gaye, tab jaakar pehla guest aaya. Phir tyohaar ka din aaya. Roz hazaar guest aate the, aaj pachaas hazaar aa gaye. Saare floors bhar gaye, guest bahar line mein khade hain, aur naya floor banane mein teen mahine lagenge. Tab tak tyohaar khatam. Aur baaki saal? Aadhe floors khaali pade rehte hain, par unka kharcha chalta rehta hai. Is session ka sawaal simple hai: jab tayaar jagah minutes mein kiraye par mil sakti hai, to hum purane tareeke se kyun fase the? Pehle asli duniya mein dekhte hain ki ye kahaani kya hai.

### [01:25 – 03:15] Scene 2: Ab Asli Naam: Data Center aur Physical Server
**[VISUAL: A decoder card: apni building → your own data center and its server racks; floor → one physical server; guests → users of your website. Then a real server rack builds up: power, cooling, network cable, UPS, guard. Each item gets a price tag that fills a "Capex" bucket. A red graph spikes on "Sale Day", the server LED turns red. Text: "SALE START. SERVER DOWN."]**

**(Voiceover):**
Ab asli naam. Apni building matlab aapka apna data center, jisme server racks khade hain. Har floor ek physical server hai. Aur guest hai aapki website ka end user. Software ki duniya mein ye kahaani aise hoti thi. Maan lijiye aapne ek online kapde ki dukaan kholi. Ek server kharida, office ke ek kone mein rakha, aur kaam chal gaya. Phir sale ka din aaya. Achanak hazaar ki jagah pachaas hazaar log website par aa gaye. Server ki CPU sau percent, website slow, phir band. Naya server order kiya, aur wo aaya teen hafte baad. Tab tak sale khatam. Aur ek physical server sirf ek machine nahi hota. Uske saath jagah chahiye, bijli, backup power, thanda rakhne ke liye cooling, network, security aur ek admin jo raat ko bhi alert sun sake. Ye sab upfront kharch hai, isse capital expenditure kehte hain. Sabse bada dard: aapko peak load ke hisaab se server kharidna padta tha, jabki saal ke zyadatar din machine aadhi khaali rehti thi. Ise over-provisioning kehte hain. Ulta, kam server liya to peak par fail. Dono taraf nuksaan.

### [03:15 – 04:25] Scene 3: Ek Floor, Kai Hall (sirf kahaani)
**[VISUAL: One floor of a building with a single small event in one corner and the rest empty. The landlord's engineer arrives and raises soundproof walls, splitting the floor into three halls, each with its own door. Each hall gets its own event team in a different uniform. In one hall a speaker blows and the lights go out; the other two halls carry on as normal.]**

**(Voiceover):**
Ab ek aur chaal dekho. Ek poore floor par sirf ek chhota sa event chal raha hai, aur baaki floor khaali pada hai. Building ka engineer aata hai aur us floor par soundproof deewarein khadi kar deta hai. Ek floor ab teen alag hall ban gaya. Har hall ka apna darwaza, apni event team aur apna event. Ek hall mein speaker phat jaaye aur lights chali jaayein, to bagal wale hall ko pata bhi nahi chalta, unka event chalta rehta hai. Aur wahi ek floor ab teen guna kaam kar raha hai. Har hall ko lagta hai ki wo akela hai, jabki deewar ke us paar kisi aur ka event chal raha hai.

### [04:25 – 05:30] Scene 4: Hall ke Andar ek Stall (sirf kahaani)
**[VISUAL: Left: setting up a whole new hall takes time: walls, a new event team arriving and being briefed. Right: inside one running hall, several stalls are set up in seconds, each with its own equipment and stock, all plugged into the hall's power and following the same event team. A caption: "a new hall, or a stall inside this hall?"]**

**(Voiceover):**
Hall ke andar ek aur cheez hoti hai: stall. Naya hall khada karna bhaari kaam hai. Deewarein, ek nayi event team, uski briefing, sab mein samay lagta hai. Stall halka hai. Uska apna saaman aur apna stock hota hai, par wo hall ki bijli se chalta hai aur hall ki usi event team ke niyam maanta hai. Isliye stall minutes nahi, seconds mein lag jaata hai. Alag hall zyada alag-thalag, stall zyada halka aur tez. Ek baat pakki: stall kabhi ek hall se doosre hall mein dhakel kar nahi le jaate. Zaroorat ho to doosre hall mein naya stall lag jaata hai. Ab in dono kahaaniyon ke asli naam.

### [05:30 – 07:20] Scene 5: Ab Asli Naam: Hypervisor, VM aur Container
**[VISUAL: A decoder card: floor → physical server; soundproof walls and the engineer → hypervisor; hall → virtual machine (VM); each hall's own event team → each VM's own operating system; stall → container; the hall's power and team → the host's kernel, shared. Then a stack: Hardware → Hypervisor → VM1, VM2, VM3, each with its own OS and app. Beside it: one host kernel → container engine → Container A, Container B.]**

**(Voiceover):**
Floor ek physical server hai. Soundproof deewarein aur unhe khada karne wala engineer hypervisor hai: ek software jo hardware ke upar baithta hai aur CPU, RAM aur disk ko baant kar kai virtual machines banata hai. Har hall ek VM hai. Har hall ki apni event team, matlab har VM ka apna operating system, apne apps. Har VM ko lagta hai ki wo akeli poori machine hai. Ek VM crash ho to doosri chalti rehti hain, ise isolation kehte hain. Aur hardware ka use badhta hai, kyunki ek server par kai kaam chalte hain. Is poore course mein jab hum "hall" bolenge, uska matlab hoga ek VM. Aur stall container hai. VM apna poora operating system boot karta hai, isliye bhaari hai aur shuru hone mein der lagti hai. Container host ke kernel ko saajha karta hai, isliye halka hai aur jaldi chalta hai. Aur jab container ko doosri machine par chalana ho, to use move nahi karte, wahan naya container shuru hota hai. Aaj kal cloud mein dono saath chalte hain: VM ke andar containers. Poora kaam Session 21 mein hoga.

### [07:20 – 11:20] Scene 6: Type-1 vs Type-2 aur Lab: Pehli VM
**[VISUAL: Two stacks side by side. Left: Hardware → Hypervisor → VMs (Type 1). Right: Hardware → Host OS → Hypervisor app → VMs (Type 2). Then a screen recording of VirtualBox creating a VM.]**

**(Voiceover):**
Hypervisor do tarah ke hote hain. Type-1 seedha hardware par chalta hai, jaise KVM ya VMware ESXi, aur data center mein yahi use hota hai. Type-2 aapke laptop ke OS ke upar app ki tarah chalta hai, jaise VirtualBox. Seekhne ke liye Type-2 kaafi hai. Aaj ka lab: VirtualBox install karo, ek naya VM banao, 2 GB RAM aur 20 GB disk do (Apple chip wale Mac par VirtualBox sirf ARM Linux chalata hai, to ARM wali ISO lo), aur dekho ki aapke laptop ke andar ek alag computer boot ho raha hai. Cloud mein jab aap ek server launch karte ho, peeche ye hi idea bade scale par chal raha hota hai.

Is session ka ticket, ATITHI-001. Mrs. Mehta kehti hain: "Sale ke din hazaar ki jagah pachaas hazaar guest aate hain. Saal bhar ke liye itne bade servers kharidna mujhe samajh nahi aata. Kahan se kiraye par lein, aur kharcha bina bataye na badhe." Done when: idle server ka hisaab dhai percent aaye, container aur VM ka fark tumne naap kar dekha ho, tumhare region ke zones gine hon, aur zero-spend budget ka plan likha ho. Ant mein handover note likhna: abhi koi VM boot nahi ki, ye gap likhna.

### [11:20 – 12:15] Scene 7: Recap aur Bridge
**[VISUAL: Three-line recap card: "Problem: slow, costly servers → Fix: virtualization → Next: rent them over the internet".]**

**(Voiceover):**
Recap: physical server mehenge aur dheere the. Virtualization ne hypervisor ke zariye ek machine ko kai VMs mein baanta, aur container ne usse bhi halka raasta diya, jo host ka kernel saajha karta hai. Lekin ab bhi wo server aapka tha, aapke data center mein. Kahaani mein agla sawaal: agar koi landlord tayaar hall ghante ke hisaab se de de, to? Agle episode mein dekhenge ki cloud asal mein hai kya, aur IaaS, PaaS, SaaS ke teen shabd kya bolte hain. Ab tak ke teen shabd saath yaad rakhna: hypervisor, container aur region.

---

# 📺 EPISODE 2: Cloud kya hai?

### [00:00 – 01:40] Scene 1: Apni Building ya Landlord ka Hall? (sirf kahaani)
**[VISUAL: Split screen. Left: the Atithi founder at a construction site beside a noisy diesel generator. Right: a city skyline with three landlords' campuses, a booking counter with a "Book by the hour" meter, and a menu of hall sizes from a meeting room to a ballroom. A booked hall appears in minutes; later it is released and the meter stops. Text: "Own it" vs "Book it, pay per use".]**

**(Voiceover):**
Atithi Hotels ke saamne do raaste hain. Ya to apni zameen kharido, building banao, generator mein tel bharo, repair karao. Ya ek landlord se tayaar hall book karo, ghante ke hisaab se, aur kaam khatam ho to chhod do. Teen bade landlord hain, jinke duniya ke bade shehron mein campus hain, aur har campus mein buildings, floors aur hall. Aap hall uske size se chunte ho, chhote meeting room se lekar bade ballroom tak, aur uske kaam se. Par aap ye nahi chunte ki hall kis building ke kis floor par hoga. Wo landlord tay karta hai, aur aapke bagal wale hall mein kisi aur company ka event soundproof deewar ke us paar chal raha ho sakta hai. Building, bijli aur maintenance landlord ki. Na intezaar, na upfront kharch. Aur is duniya ka ek jaadui niyam yaad rakho: ek saja-sajaya hall minutes mein photocopy ho sakta hai, aur bina kharch ke chhoda bhi ja sakta hai. Asli imaarat ke saath ye nahi hota.

### [01:40 – 03:40] Scene 2: Ab Asli Naam: Cloud aur Uske Paanch Gun
**[VISUAL: A decoder card: landlord → cloud provider (AWS, Azure, GCP); booking a hall → launching a VM; by the hour → pay per use; the landlord picks the floor → the provider places your VM; other companies on your floor → resource pooling, multi-tenancy; photocopying a hall → images and elasticity. Then five icons appear one by one: Self-service, Network access, Resource pool, Elasticity, Metered billing. At "Elasticity", one VM becomes five, then four fade away.]**

**(Voiceover):**
Landlord cloud provider hai: AWS, Azure aur GCP. Hall book karna matlab ek VM launch karna, aur ghante ke hisaab se kiraya matlab pay per use. Servers, storage, database, networking, sab internet par, jitna use karo utna paisa. Aap ek button se ek sau server bhi launch kar sakte ho aur kaam khatam hone par band bhi. Aur jaise landlord floor chunta hai, waise hi provider tay karta hai ki aapki VM kis physical server par chalegi. Ab cloud ke paanch gun. Self-service: aap khud console ya API se resource maangte ho. Broad network access: internet se kahin se bhi. Resource pooling: provider ke bade pool se aapko hissa milta hai, aur ek hi physical server par kai customers ki VMs chal sakti hain. Elasticity: load badhe to resource badhao, ghate to ghatao. Aur measured service: jitna use, utna bill. Photocopy wala niyam yahin hai: ek taiyaar machine ki image se minutes mein kai copies, aur kaam khatam to hatao. Software ke saath ye hota hai, aur cloud ki poori taakat isi mein hai. Dhyaan rakhna, sirf "kisi aur ka server" ko cloud nahi kehte. Agar aap ticket daal kar teen din baad machine paate ho, to wo hosting hai, cloud nahi.

### [03:40 – 04:40] Scene 3: Bare Hall, Taiyaar Programme, ya Kisi aur ka Event (sirf kahaani)
**[VISUAL: Four doors. 1: your own building, everything yours. 2: a bare hall: you choose the event company and bring the event. 3: a hall where the event team already runs a standard programme; you hand over only your content. 4: you simply attend someone else's event.]**

**(Voiceover):**
Atithi ke saamne chaar raaste hain. Pehla: apni building, neev se lekar mic tak sab aapka. Doosra: landlord se ek bare hall. Deewarein, bijli aur building landlord ki, par kaun si event company aayegi aur event kya hoga, wo poora aapka. Teesra: aisa hall jahan event team pehle se ek standard programme chala rahi hai. Aap sirf apna content dete ho, baaki sab unka. Chautha: aap kisi aur ka event attend karte ho. Na hall aapka, na team, bas aap aate ho aur use karte ho. Jaise jaise aage badhte ho, control kam hota hai, aur dimaagi bojh bhi kam.

### [04:40 – 05:45] Scene 4: Ab Asli Naam: On-premises, IaaS, PaaS, SaaS
**[VISUAL: Four columns: "On-premises", "IaaS", "PaaS", "SaaS". Layers listed on the left (Networking, Storage, Servers, Virtualization, OS, Runtime, App, Data) with colours showing who manages what. Small examples under each: your data center; EC2, Compute Engine; App Engine; Gmail, Google Docs.]**

**(Voiceover):**
Apni building on-premises hai: hardware se lekar data tak sab aapka. Bare hall IaaS hai, Infrastructure as a Service. Jaise AWS EC2 ya Google Compute Engine: machine milti hai, operating system aur app aap sambhalo. Event company chunna yahan OS ki image chunna hai. Standard programme wala hall PaaS hai, Platform as a Service. Jaise Google App Engine: aap sirf code do, OS aur runtime provider ka. Kisi aur ka event SaaS hai, Software as a Service. Gmail ya Google Docs: aap sirf use karte ho. Ek line yaad rakho: IaaS mein OS aapka, PaaS mein sirf code aapka, SaaS mein sirf data aur use aapka.

### [05:45 – 07:15] Scene 5: Kiske Campus, Kaun Zimmedar, Kis Shehar Mein (sirf kahaani)
**[VISUAL: Three pictures: many companies' events in the landlord's halls; a campus used by one company only; Atithi's own old building joined to booked halls by a private tunnel. Then a split: the landlord looks after the building, floors, walls, power and campus gates; inside the hall, Atithi decides who gets which key and who is on the door list. Then a map: a city with three separate campuses, each with its own power line. One campus goes dark; guests are still served from the other two.]**

**(Voiceover):**
Landlord ke hall teen tarah se milte hain. Ek: landlord ke campus, jahan kai companies apne apne hall book karti hain. Do: ek campus jo sirf ek company ke liye bana hai. Teen: Atithi ki apni purani building bhi, aur kiraye ke hall bhi, dono ek private tunnel se jude hue. Ab zimmedari ka batwara. Building, floors, deewarein, bijli aur campus ke gate landlord sambhalta hai. Lekin hall ke andar kise kaun si chaabi milegi, darwaze ki list mein kaun hai, aur almari mein kya rakha hai, ye sab Atithi ka kaam hai. Darwaza khula chhod diya, to galti landlord ki nahi. Aur landlord ke hall har jagah nahi hote. Wo kuch shehron mein hain, aur har shehar mein alag alag campus, jinki bijli alag hai. Ek campus ki bijli jaaye, to doosre campus ke hall chalte rehte hain. Isliye samajhdaar company apne hall ek se zyada campus mein rakhti hai.

### [07:15 – 08:55] Scene 6: Ab Asli Naam: Public, Private, Hybrid, Shared Responsibility aur Region
**[VISUAL: A decoder card: the landlord's shared campuses → public cloud; a campus for one company → private cloud; own building plus booked halls → hybrid; landlord's part → security OF the cloud; Atithi's part → security IN the cloud; city → region; separate campus → Availability Zone. Then a split bar: "Security OF the cloud" (provider) vs "Security IN the cloud" (you).]**

**(Voiceover):**
Landlord ke shared campus public cloud hain, jaise AWS, Azure aur GCP. Ek company ka campus private cloud hai. Apna data center aur cloud dono saath, ek private connection se, ye hybrid hai. Zimmedari ke batwaare ko shared responsibility model kehte hain. Provider zimmedar hai security OF the cloud ka: data center, hardware aur hypervisor. Aap zimmedar ho security IN the cloud ke: aapka data, aapki permissions, aapka firewall, aapka password. Duniya ke zyadatar cloud leaks provider ki galti se nahi, galat configuration se hote hain. Isliye is course mein har cloud session ke saath security ki aadat banayenge. Aur shehar region hai, jaise Mumbai. Shehar ke alag campus Availability Zones hain: alag data centers, jinki bijli aur network alag hai. Ek zone band ho jaaye, to doosre chalte rehte hain, isliye gambhir system kai zones mein chalta hai. Region chunne ke teen karan: user kitna paas hai, kanoon ke hisaab se data kahan rakhna allowed hai, aur kharch. Poora detail Session 8 mein.

### [08:55 – 12:05] Scene 7: Lab aur Bridge
**[VISUAL: Screen recording: opening the free-tier page of a cloud provider, then a checklist: "Billing alert ON", "MFA ON", "No root usage".]**

**(Voiceover):**
Homework lab: apne sabse paas ka region dhoondho, jaise AWS ki region list mein, aur likho ki us shehar mein kitni Availability Zones hain. Phir ek cloud account ke liye ready ho jao. Abhi account banana zaroori nahi, par sab providers ke free-tier rules padho aur ek baat note karo: billing alert pehle din lagana hai. Cloud mein "bhool gaya band karna" sabse mehnga sabak hota hai, kyunki VM bekaar padi ho tab bhi meter chalta rehta hai. Ab aapko pata hai ki cloud kya hai. Agla sawaal: jab server itni aasaani se milta hai, to dev aur ops ke beech jhagde kyun hote the? Episode 3 mein DevOps ki wo deewar girate hain.

---

# 📺 EPISODE 3: DevOps kya hai?

### [00:00 – 01:25] Scene 1: Deewar ke Us Paar (sirf kahaani)
**[VISUAL: Atithi head office: a designer throws a rolled-up stall design over a brick wall to the people running the event, who look at a queue of unhappy guests because the stall does not work in their hall. Then the wall cracks and dissolves. In its place a conveyor runs from head office to the halls, and a feedback arrow runs back from the guests to head office.]**

**(Voiceover):**
Atithi Hotels mein do tarah ke log hain. Head office ke designers, jo event ke naye stalls design karte hain. Aur event chalane wale operators, jinhe guest ke saamne sab kuch theek rakhna hai. Designer ne naya design deewar ke us paar phenk diya. Operators ne hall mein lagaya, aur wo chala hi nahi. Designer bola, mere drawing board par to theek tha. Operator bola, hum to bas lagate hain, design galat hai. Dono sahi the, aur dono phase the, kyunki dono ke goal alag the: designer ko naye stall chahiye, operator ko shaanti. Naya stall matlab risk, isliye operator naye stall rokta tha. Phir Atithi ne deewar gira di. Designers aur operators ek hi team bane, beech mein ek conveyor laga jo naya kaam seedha halls tak pahunchata hai, aur guests ki shikayat aur taareef wapas head office tak aati hai.

### [01:25 – 03:10] Scene 2: Ab Asli Naam: "Mere Laptop Par To Chal Raha Tha" aur DevOps
**[VISUAL: A decoder card: designers → developers; operators → operations (ops) team; the wall → handing code over and walking away; conveyor → pipeline; guest feedback → monitoring and user feedback. Then a developer shrugs with a laptop showing a green app; an ops engineer at a server with a red error. Two circles (Dev, Ops) merge into one loop labelled "You build it, you run it".]**

**(Voiceover):**
Designers developers hain, aur operators operations team, yaani ops. Software mein ye bilkul purani kahaani hai. Developer ne feature banaya, apne laptop par chalaya, sab theek. Code ops team ko diya gaya. Production par wo chala hi nahi. Developer bola, mere laptop par to chal raha tha. Ops bola, hum to bas deploy karte hain, code galat hai. Developer ko naye features chahiye, ops ko stability, aur release roka jaata tha. Deewar yahin se bani. DevOps koi tool ya job title bhar nahi, ye kaam karne ka tareeka hai. Seedhi baat: dev aur ops ek hi team ki tarah poore lifecycle ki zimmedari lete hain, plan se lekar production monitoring tak. Conveyor yahan pipeline hai, aur guest ka feedback monitoring aur users ka feedback. Isme culture pehle aata hai, tools baad mein. Chhote chhote releases baar baar, kyunki chhota change fail ho to dhoondhna aasaan. Automation, kyunki insaan thakta hai, script nahi. Measurement, kyunki bina naape sudhar nahi hota. Aur sharing, kyunki jo ek ko pata hai, poori team ko pata hona chahiye.

### [03:10 – 04:00] Scene 3: DevOps Lifecycle ka Infinity Loop
**[VISUAL: An infinity symbol. Left loop: Plan → Code → Build → Test. Right loop: Release → Deploy → Operate → Monitor. Arrow from Monitor back to Plan, labelled "user feedback".]**

**(Voiceover):**
DevOps ko ek infinity loop ki tarah dekho. Plan, code, build, test: ye hissa banane ka hai. Release, deploy, operate, monitor: ye hissa chalane ka hai. Aur monitor se jo seekh mili, yaani users ka feedback, wo wapas plan mein jaati hai. Ye loop kabhi khatam nahi hota. Hamare course ka naam isi se juda hai: Build, Ship, Fix. Build matlab code se artifact, Ship matlab usse safely production tak pahunchana, Fix matlab jab wo toote to jaldi pakadna aur theek karna.

### [04:00 – 05:10] Scene 4: DevOps Achha Chal Raha Hai? Paanch Number
**[VISUAL: A dashboard with five dials: how often we release, how long a change takes to reach users, how often a release breaks something, how fast we recover, how often we redo work because of production problems. Two groups: three dials for speed, two for stability.]**

**(Voiceover):**
DevOps achha chal raha hai ya nahi, ye andaze se nahi, kuch numbers se pata chalta hai. DORA ki research paanch number batati hai. Hum kitni baar release karte hain. Ek badlaav code se user tak kitne samay mein pahunchta hai. Kitne release mein gadbad hoti hai. Gadbad ho to kitni jaldi theek hoti hai. Aur kitne release sirf production ki kisi problem ki wajah se bina plan ke karne pade, yaani rework. Pehle teen speed ke hain, aakhri do stability ke. Ek zaroori baat: speed aur stability dushman nahi, achhi teams dono mein achhi hoti hain. Aur ye number kisi insaan ko number dene ke liye nahi, system ki kamzori dhoondhne ke liye hain.

### [05:10 – 06:10] Scene 5: Waterfall vs Agile vs DevOps
**[VISUAL: Three timelines: a long waterfall staircase, small agile sprints, and tiny rapid DevOps releases looping continuously.]**

**(Voiceover):**
Pehle software waterfall mein banta tha: requirement, design, code, test, release, har step ke baad agla, aur feedback saal bhar baad. Saal mein ek bada release, aur saath mein bada risk. Agile ne development ko chhote sprints mein baant diya, lekin release ab bhi ops ke paas atka rehta tha. DevOps ne wo aakhri deewar bhi hatayi: code likhte hi test, package aur release automatic. Result: din mein kai baar deploy, aur wo bhi kam darr ke saath, kyunki har release chhota hai. Dhyaan rahe: speed ka matlab laaparwahi nahi, automation ke bharose tez chalna hai.

### [06:10 – 09:00] Scene 6: Lab aur Bridge
**[VISUAL: A notebook page titled "My last release" with three prompts: Who deployed? How long? What broke?]**

**(Voiceover):**
Lab: kisi bhi chhote project ko dimaag mein rakho, apna ya office ka. Teen sawaal likho: deploy kaun karta hai, kitna time lagta hai, aur pichli baar kya toota. Ek andaza bhi likho: kitni baar release hota hai, aur kitne release mein gadbad hui. Wahi aapke DORA ke pehle do number hain. Jo steps haath se hote hain, unke aage star lagao. Ye star hi aapki automation ki list hain. Agle episode mein hum us list ko CI/CD ke saath jodenge aur poore course ka map dekhenge.

---

# 📺 EPISODE 4: The Delivery Loop aur Aapka Roadmap

### [00:00 – 00:45] Scene 1: Haath se Deploy ka Dard
**[VISUAL: A person typing 12 commands on a server, copy-pasting from a text file, and one typo turns the screen red. Counter: "Manual steps: 12".]**

**(Voiceover):**
Soch ke dekho: har release ke liye barah commands, ek text file se copy karke. Ek jagah typo, aur raat ki neend gayi. Isi dard ko door karne ke liye CI/CD aaya. CI, Continuous Integration, matlab sabka code baar baar ek shared jagah milaya jaye aur har baar automatic build aur test chale. CD, Continuous Delivery ya Deployment, matlab jo pass ho gaya wo ready-to-release ho, ya seedha production tak chala jaye.

### [00:45 – 01:30] Scene 2: Ek Pipeline ki Shakal
**[VISUAL: A pipeline with stations: Commit → Build → Unit tests → Package (artifact) → Deploy to staging → Smoke test → Deploy to prod → Monitor. Green ticks run across; one station turns red and the pipeline stops.]**

**(Voiceover):**
Ek pipeline aisi dikhti hai. Developer code commit karta hai, aur pipeline chalu ho jaati hai: build, tests, package, staging par deploy, smoke test, aur phir production. Jahan bhi koi stage fail, pipeline ruk jaati hai aur team ko turant pata chalta hai. Pipeline ke do fayde: speed, aur repeatability. Jo kaam aaj haath se aap karte ho, kal ek button se ya bina button ke, har baar ek jaisa hoga.

### [01:30 – 03:10] Scene 3: Atithi ke Teen Zoom Level (sirf kahaani)
**[VISUAL: A map of Atithi Hotels at three zoom levels, joined by public roads. Level 1, inside one hall: the event team, its control office and desk, the master almari, ID cards, locks, logbooks. Level 2, the landlord's campus: many halls, private passages, the main gate, door guards, a marshal, a warehouse, a records office. Level 3, head office and the expo: blueprints in a vault, an automated workshop, stalls in many halls, an expo coordinator, a control room with screens. An assistant sits beside every team.]**

**(Voiceover):**
Ab Atithi Hotels ko teen zoom levels mein dekho. Pehla level: ek hall ke andar. Wahan event team hai, uska control office aur instruction desk, folders ki ek master almari, ID cards, taale aur logbooks. Doosra level: landlord ka campus. Kai hall, unhe jodne wale Atithi ke apne private passages, main gate, darwazon par guard, ek marshal jo guest ko khule hall ki taraf bhejta hai, ek warehouse aur ek records office. Teesra level: head office aur expo. Yahan designers ke blueprints ek vault mein rakhe hain, ek automated workshop unse stall ke design taiyaar karke bhejti hai, stall kai halls mein lagte hain, ek expo coordinator dhyaan rakhta hai ki sahi ginti mein stall chalte rahein, aur ek control room sab par nazar rakhta hai. Teeno levels ko public sadkein jodti hain. Aur har team ke saath ek padha-likha assistant baithta hai. Kahaani mein teen tarah ke log hain: Atithi ka staff, har hall ki event team, aur guest. Guest ko kabhi staff ka ID card nahi milta.

### [03:10 – 04:30] Scene 4: Ab Asli Naam: Course ka Map
**[VISUAL: The same three-level map, now with a decoder strip under each level. Level 1: event team → Linux; instruction desk → Bash; Python. Level 2: halls and passages → AWS, Azure, GCP (VMs and VPC); master plan and setup crew → Terraform, Ansible. Level 3: vault → Git, GitHub; workshop → Jenkins, GitHub Actions (CI/CD); stall → Docker container; expo coordinator → Kubernetes; control room → Prometheus, Grafana. Roads → internet. Assistant → AI. Staff → cloud and server users; guest → end user.]**

**(Voiceover):**
Ab is map ke asli naam, aur yahi poore course ka roadmap hai. Pehla level Linux hai, uske saath Bash aur Python. Doosra level cloud hai: AWS, Azure aur GCP ki VMs aur networks, aur unhe code se banane ke liye Terraform aur Ansible. Teesra level: blueprints ka vault Git aur GitHub hai. Workshop CI/CD hai, yaani Jenkins aur GitHub Actions. Stall Docker container hai, expo coordinator Kubernetes, aur control room Prometheus aur Grafana. Sadkein internet hain, aur assistant AI hai. Atithi ka staff cloud aur server ke users hain, jaise aap. Guest website ka end user hai. Ek baat yaad rakhna: tool badalte rehte hain, concept nahi. Isliye har session mein hum pehle do sawaal poochhenge: hum kis zoom level par hain, aur ye tool kis dard ko door karta hai.

### [04:30 – 05:15] Scene 5: AI ki Jagah aur DevOps Engineer ka Kaam
**[VISUAL: A DevOps engineer's day: reading an alert, checking logs, reviewing a pipeline diff, asking an AI assistant for a draft, verifying it with a stamp "Reviewed by human".]**

**(Voiceover):**
DevOps engineer ka din kya hota hai? Pipelines banana aur sudharna, infrastructure ko code mein sambhalna, alerts dekhna, incident aane par logs padhna aur fix nikalna, aur security aur cost par nazar. Aur ab har engineer ke saath AI bhi hai. Wo tez draft de sakta hai, par wo aapke production ka context nahi jaanta. Isliye ye course aapko AI ke saath chalna sikhayega: draft AI ka, jaanch aapki. User tak wahi pahunchta hai jo aapne khud jaancha ho.

### [05:15 – 08:05] Scene 6: Lab aur Next Session Bridge
**[VISUAL: A checklist: "Create GitHub account", "Install VS Code", "Install Git", "Pick a cloud (AWS free tier)", each ticking.]**

**(Voiceover):**
Aaj ka lab, setup. GitHub account banao, VS Code aur Git install karo, aur ek cloud free-tier ke liye taiyaar raho. Pehla assignment: apne last release ki list se ek haath wala step chuno jise aap automate karna chahte ho. Hum is course mein usse sach mein automate karenge. Agla session isi assistant ka hai: AI ko ek co-programmer ki tarah kaise use karna hai, bina uspar aandhi bharosa kiye. Ab tak ka safar yaad rakho: server, VM, cloud, DevOps, aur uske paanch number.


---

# 📎 Student handout: Session 01 cheat sheet
*Not spoken. Shown on screen at the end, or given as a download.*

| Cheez | Yaad rakho |
|---|---|
| Virtualization | Hypervisor ek physical server ko kai alag VMs mein baantta hai; har VM ka apna OS |
| VM vs container | VM apna poora OS boot karti hai; container host ka kernel saajha karta hai, isliye halka aur tez; container move nahi hota, naya shuru hota hai |
| Cloud ke 5 gun | Self-service, broad network access, resource pooling, elasticity, measured service |
| IaaS, PaaS, SaaS | IaaS mein OS aapka; PaaS mein sirf code aapka; SaaS mein sirf data aur use aapka |
| Model | Public, private, hybrid |
| Shared responsibility | Provider: data center, hardware, hypervisor. Aap: data, permissions, firewall, password |
| Region aur AZ | Region = shehar; Availability Zone = us shehar ka alag data center, alag bijli |
| DevOps | Ek team, ek loop; code se user tak, aur wapas feedback |
| DORA ke paanch number | Release kitni baar, lead time, change failure, recovery time, rework |

**Kahaani se asli naam (notebook ke liye):**

| Kahaani | Asli naam |
|---|---|
| Apni building | Apna data center aur uske server racks |
| Floor | Physical server |
| Soundproof deewarein, landlord ka engineer | Hypervisor |
| Hall | VM |
| Hall ki event team | VM ka operating system |
| Stall | Container |
| Landlord, hall book karna | Cloud provider, VM launch karna |
| Shehar, alag campus | Region, Availability Zone |
| Bare hall / standard programme / kisi aur ka event | IaaS / PaaS / SaaS |
| Halls ki photocopy | Image se kai VMs, elasticity |
| Designers, operators, conveyor | Developers, ops, pipeline |
| Assistant | AI |
| Guest | End user |
