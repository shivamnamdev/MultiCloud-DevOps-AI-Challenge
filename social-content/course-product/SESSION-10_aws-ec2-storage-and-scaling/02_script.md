# ✍️ 02: SCRIPT — SESSION-10: EC2 Storage & Scaling
### *DevOps with AI: Build, Ship, Fix — Original Hinglish Script (Faceless Production Edition)*
*Rules: 3s visual hook + promise + course story (Atithi Hotels) + hands-on lab in every episode + binge bridge. Topic map: `SYLLABUS_BLUEPRINT.md` (original wording). Story words: `ANALOGY_STORY.md` (version 2). Story scenes use story words only; real names come in a separate "Ab asli naam" scene; teaching and lab scenes use real names only.*

## 🎯 Production Metadata
- **Script ID:** `DEVOPS-S10`
- **Story version:** v2 (2026-12-03). AWS module roll-out.
- **Focus:** Instance families, EBS volumes (types, attach, partition and mount, resize online), snapshots, Elastic IP, AMIs, vertical vs horizontal scaling, launch templates, Auto Scaling Groups (target tracking, scheduled scaling, health)
- **Builds on:** Session 05B (partition, file system, `/etc/fstab`, LVM idea) — the same commands now run on a cloud volume. Students who skipped 05B should watch Episode 1 of that session first.
- **Story position:** Zoom level 2, the landlord's campus. Atithi hall ke saath storeroom jodta hai, uski photograph leta hai, ek set-up hall ki photocopy banata hai, aur festival season mein extra halls book karta hai.
- **Story words introduced:** hall ke saath juda storeroom (EBS volume), hall ki deewar mein bani almari (instance store), storeroom ki photograph (snapshot), pakka address (Elastic IP), set-up hall ki photocopy (custom AMI), booking ka nuskha (launch template), festival season mein apne aap extra halls (Auto Scaling Group), bimar hall ki jagah naya (self-healing), halls ko thoda-thoda karke badalna (instance refresh). Hall ka size aur kaam (instance type), campus (AZ), landlord (AWS) Session 8 se.
- **Lab project:** the Atithi booking page from Session 08, served by one EC2 instance that grows into several identical instances.
- **Cost rule:** every lab ends with deleting the volume, snapshot, AMI, its snapshot and the Auto Scaling Group. A forgotten ASG keeps launching instances.
- **Episodes:**
  - Episode 1: Instance Types aur EBS
  - Episode 2: Snapshot aur Elastic IP
  - Episode 3: Custom AMI
  - Episode 4: Launch Template aur Auto Scaling Group

---

# 📺 EPISODE 1: Instance Types aur EBS

### [00:00 – 01:40] Scene 1: Galat Size ka Hall (sirf kahaani)
**[VISUAL: Two Atithi halls. A tiny meeting room on a festival day, guests spilling onto the road. A huge ballroom with one lonely guest and a big rent bill. Then the hall catalogue by purpose: general, many working teams, long tables, fast local shelves, special hardware. A meter on the wall reads 8 percent for two weeks. Then a storeroom joined to the hall by a corridor, inside the same campus; the hall is released but the storeroom stays and is joined to another hall of the same campus. Beside it, a cupboard built into the hall's wall, emptied the moment the hall closes.]**

**(Voiceover):**
Pichhle do sessions mein Atithi ne apna pehla hall book kiya aur staff ki permissions tay ki. Par hall ka size kaise chuna? Chhota liya to festival ke din guests sadak par. Bada liya to har mahine bhaari kiraya, aur guest sirf ek. Size anumaan se nahi, meter se tay hota hai: do hafte se meter aath percent dikha raha hai, to hall shayad bahut bada hai. Hall sirf size se nahi, kaam se bhi chuna jaata hai: aam hall, bahut saari working teams wala, lambi tables wala, tez local shelves wala, ya khaas hardware wala. Aur saaman kahan rakhein? Do raaste hain. Ek storeroom, jo corridor se hall se juda hai, usi campus mein. Hall chhod diya, tab bhi storeroom bacha rehta hai, aur use usi campus ke kisi doosre hall se joda ja sakta hai. Doosra, hall ki deewar mein bani almari, jo tez hai, par hall band hote hi khaali. Kaam ka saaman kabhi deewar ki almari mein mat rakho. Ab asli naam.

### [01:40 – 04:05] Scene 2: Ab Asli Naam: Instance Families, EBS aur Instance Store
**[VISUAL: A decoder card: hall size and purpose → instance type and family (`t` `m` general, `c` compute, `r` memory, `i` storage, `g` `p` GPU); the meter → CloudWatch metrics; storeroom joined by a corridor → EBS volume (network-attached, same AZ); cupboard in the wall → instance store (ephemeral); campus → Availability Zone. Then a catalogue of EBS types: `gp3` SSD (default), `io2` fast SSD for databases, `st1` and `sc1` cheap HDD for big sequential data.]**

**(Voiceover):**
Hall ka size aur kaam instance type hai. Session 8 mein humne `t3.micro` ka naam ek line mein padha tha. Pehla akshar family batata hai. General purpose, jaise `t` aur `m`, sab kaamon ke liye. Compute optimised, `c`, jab CPU ka kaam zyada ho. Memory optimised, `r`, jab bahut RAM chahiye, jaise ek bade in-memory cache ke liye. Storage optimised, `i`, bahut tez local storage ke liye. Aur `g` aur `p` GPU wali families hain, jo machine learning ke liye hain. `t` family sasti hoti hai, aur jab kabhi tez kaam aaye to kuch der ke liye burst karti hai. Chhote web apps ke liye wo achhi hai. Rule: pehle chhota lo, monitor karo, aur zaroorat ho to badhao. Instance type badalne ke liye instance ko stop karna padta hai. Storeroom EBS hai, Elastic Block Store: ek network se judi volume. Instance terminate ho jaye, tab bhi uska data bach sakta hai, aur use kisi doosre instance se joda ja sakta hai, par usi Availability Zone mein. Deewar ki almari instance store hai: instance ke host par laga local storage. Instance stop ya terminate hua, to uska data gaya. EBS ke prakaar: `gp3` aam general-purpose SSD, aam taur par pehli pasand. `io2` bahut tez, database ke liye. Aur `st1` aur `sc1` sasti HDD, bade sequential data ke liye. Ek yaad: EBS volume ka sirf size nahi, speed ka bhi paisa lagta hai, isliye zaroorat se zyada mat maango.

### [04:05 – 05:15] Scene 3: Naya Volume Kaam Laayak: Session 05B ki Yaad
**[VISUAL: A side-by-side. Left: the three steps from Session 05B in a row: partition, file system, mount. Right: the same three steps on the cloud volume `/dev/nvme1n1`, but the first step is greyed: "whole disk, no partition". A line below: `/etc/fstab` with `UUID=... /data ext4 defaults,nofail 0 2`.]**

**(Voiceover):**
Jo Session 5B mein bhaari mehnat se seekha tha, wo yahan ek kaam ki cheez bana. Naya EBS volume bhi shuru mein ek khaali disk hai. `lsblk` se dekho, wo `nvme1n1` jaisa dikhega. Cloud par aap aksar poori disk par seedha file system banate ho, to partition ka kadam chhod dete ho. Seedha `mkfs`, phir mount. Aur wahi `/etc/fstab`: `UUID=... /data ext4 defaults,nofail 0 2`. Yahan ek chhota lafz `nofail` naya hai. Cloud mein volume kabhi kabhi attach hi nahi hota, aur bina `nofail` ke instance boot par atak sakta hai. `nofail` kehta hai: ye volume mount na ho to bhi boot poora karo. LVM bhi yahan chalta hai, par EBS ki apni lacheelapan ke saath, jo hum aage dekhenge.

### [05:15 – 06:40] Scene 4: Sahi Size ka Saboot: CloudWatch aur Right-Sizing
**[VISUAL: A CloudWatch panel for one instance: CPU utilization at 8 percent for two weeks, a note "over-sized?". A second panel for a `t3` instance: CPU credit balance hitting zero, "throttled". A card for the optimizer service that suggests a size. A small EBS card: `gp2` vs `gp3` with a note "gp3 is usually cheaper at the same size".]**

**(Voiceover):**
Size sahi hai ya nahi, ye anumaan se nahi, metrics se pata chalta hai. CloudWatch ek instance ka CPU, network aur disk ka graph dikhata hai. Do hafte se CPU aath percent par chal raha hai? To instance shayad bahut bada hai. Aur `t` family ke instance ke liye ek aur metric: CPU credit balance. `t` family kam kaam mein credits jodti hai aur tez kaam mein kharch karti hai. Credits zero ho gaye to instance ka CPU seemit kar diya jaata hai, aur site bina kisi error ke sust ho jaati hai. Ye ek aam raaz hai ki "site slow kyun" ka jawab. AWS ek optimizer service, Compute Optimizer, bhi deti hai jo metrics dekh kar size ka sujhav deti hai. EBS par bhi yahi soch lagao: purana `gp2` type aksar usi size ke liye `gp3` se mehnga padta hai, isliye naye volume `gp3` lo.

### [06:40 – 10:50] Scene 5: Lab: Volume Lagao, Format Karo, Mount Karo
**[VISUAL: Console: Create volume 8 GB `gp3` in the same AZ as the instance, then Actions → Attach volume. Terminal: `lsblk`, `sudo blkid /dev/nvme1n1` (empty), `sudo mkfs -t ext4 /dev/nvme1n1`, `sudo mkdir /data`, `sudo mount /dev/nvme1n1 /data`, `df -h /data`, `sudo blkid` for the UUID, the fstab line, `sudo umount /data`, `sudo mount -a`.]**

**(Voiceover):**
Lab. Instance ke AZ mein ek 8 GB `gp3` volume banao. Same AZ ka dhyaan rakho, warna attach hi nahi hoga. Phir Actions, Attach volume. SSH karke `lsblk` chalao, naya device dikhega, jaise `nvme1n1`. Pehle `sudo blkid /dev/nvme1n1` chalao: khaali aaya to disk saaf hai. Tabhi `sudo mkfs -t ext4 /dev/nvme1n1`. Ye command us device ka sab kuch mita deti hai, isliye naam do baar padho. Phir `sudo mkdir /data` aur `sudo mount /dev/nvme1n1 /data`. `df -h /data` mein ab alag disk hai. Ab pakka karo: `sudo blkid` se UUID nikalo, `/etc/fstab` mein `nofail` ke saath line jodo, `sudo umount /data`, aur `sudo mount -a`. Agar ye chal gaya to reboot par bhi chalega. Amazon Linux mein default file system `xfs` hota hai, wahi commands, bas `mkfs.xfs`.

Is session ka ticket, ATITHI-010. Mrs. Mehta kehti hain: "Koi booking kabhi gum nahi honi chahiye, aur sale ke din servers apne aap badh jaayein." Done when: volume ek AZ ka ho aur galat zone mein attach na ho, format aur mount reboot ke baad bhi rahe, snapshot se volume wapas aaye, AMI se naya instance bane, aur ek instance hatane par Auto Scaling replacement laaye. Ant mein handover note likhna: AMI hatao to snapshot alag se delete karna padta hai, nahi to paisa chalta rehta hai.

### [10:50 – 11:20] Scene 6: Recap aur Bridge
**[VISUAL: A card: "t m c r i g families · EBS persists, same AZ · gp3 default · mkfs → mount → fstab with nofail". Then a teaser frame from the story: a storeroom whose shelves crack, a dated photograph in the landlord's vault, and an engraved address plate.]**

**(Voiceover):**
Recap: instance families, EBS aur instance store, aur Session 5B ke commands cloud volume par. Ab do sawaal: volume ka data kharab ho jaye to? Aur instance ka public IP baar baar kyun badalta hai? Agle episode mein. Kahaani mein agla kadam: storeroom ki photograph, aur ek pakka address.

---

# 📺 EPISODE 2: Snapshot aur Elastic IP

### [00:00 – 01:40] Scene 1: Photograph aur Pakka Address (sirf kahaani)
**[VISUAL: A storeroom cracks and its shelves collapse. In the landlord's vault, a row of dated photographs: the first shows everything, each later one only what changed. A new storeroom is built from a photograph in another campus; a copy of the photographs is sent to another city. Then the hall's address plates: an inside number for the passages, a road address that changes each time the hall reopens, and an engraved permanent address that Atithi owns and can move from one hall to another. A small meter keeps ticking on an engraved plate lying unused.]**

**(Voiceover):**
Storeroom ki shelves toot gayi, ya kisi ne galti se sab khaali kar diya. Sabse bura sapna. Iska ilaaj hai storeroom ki photograph. Landlord apni vault mein photographs rakhta hai. Pehli photograph sab kuch dikhati hai. Uske baad ki har photograph sirf wahi dikhati hai jo badla, isliye wo sasti padti hain. Kisi bhi photograph se ek naya storeroom kisi bhi campus mein ban sakta hai, aur photographs ki copy doosre sheher bhi bheji ja sakti hai, agar poora sheher hi mushkil mein aa jaaye. Asli photograph wahi hai jisse kabhi storeroom wapas bana kar dekha gaya ho. Ab hall ka address. Har hall ka ek andar wala number hai. Sadak wala address har baar hall dobara khulne par badal sakta hai. Agar address pakka chahiye, to ek khuda hua address plate lo: Atithi ka apna, jise ek hall se utha kar doosre par lagaya ja sakta hai. Par jo plate kisi hall par nahi laga, uska bhi kiraya chalta hai. Ab asli naam.

### [01:40 – 04:10] Scene 2: Ab Asli Naam: Snapshot aur Elastic IP
**[VISUAL: A decoder card: photograph → EBS snapshot (point-in-time, incremental, stored by AWS); a new storeroom from a photograph → a new volume from a snapshot, in any AZ; copy to another city → cross-Region snapshot copy; trying it once → a restore test; inside number → private IP; road address → public IP (changes on stop/start); engraved plate → Elastic IP (charged when not attached). Then a timeline of three snapshots: full, then changes only.]**

**(Voiceover):**
Photograph EBS snapshot hai: volume ki ek point-in-time copy, jise AWS sambhal kar rakhta hai. Pehla snapshot poora volume copy karta hai. Uske baad ke sirf wahi blocks rakhte hain jo badle, isliye wo incremental hain aur saste padte hain. Snapshot se naya volume kisi bhi AZ mein banaya ja sakta hai, aur snapshot ko doosre Region mein copy bhi kiya ja sakta hai, disaster recovery ke liye. Ek chhoti baat: snapshot se bana volume pehli baar kuch dheema padh sakta hai, kyunki uska data peeche se laya ja raha hota hai. Aur snapshot ko encrypt karna ho to volume pehle se encrypted rakho. Regular snapshots ke liye har baar haath se click nahi karte: Data Lifecycle Manager ya AWS Backup unhe schedule par chalate hain, bilkul cron ki tarah. Ab address. Har instance ko ek private IP milta hai, jo VPC ke andar kaam karta hai. Internet ke liye ek public IP, jo stop aur start ke baad badal sakta hai. Pakka address chahiye to Elastic IP: ek static public IP jo aapke account ka hai, aur jise aap ek instance se doosre par move kar sakte ho. Par jo Elastic IP kisi instance se juda nahi, usse bhi paise lagte hain, aur ab public IPv4 par aam taur par charge lagta hai. Aur asli production mein aap seedha IP par bharosa nahi karte. Aap ek naam par bharosa karte ho, DNS, aur uske peeche ek load balancer. Wo sab hum agle session mein dekhenge.

### [04:10 – 05:20] Scene 3: Volume Bada Karna, Bina Instance Roke
**[VISUAL: Console: Modify volume → size 8 GB to 12 GB. Terminal: `lsblk` shows `nvme1n1` at 12G while `df -h /data` still shows 8G, then `sudo resize2fs /dev/nvme1n1` and `df -h /data` shows 12G. For an xfs volume: `sudo xfs_growfs /data`. A caution: "can grow, not shrink; wait before the next change".]**

**(Voiceover):**
Session 5B mein LVM se LV bada karne ki baat hui thi. EBS ki apni ek taakat hai: volume ko bina instance roke bada kiya ja sakta hai. Console mein volume chuno, Modify volume, aur size 8 se 12 GB. Par ye sirf volume bada karta hai, file system nahi. `lsblk` mein 12G dikhega, par `df -h /data` ab bhi 8G. Wahi sabak jo LVM mein tha: pehle volume, phir file system. ext4 par `sudo resize2fs /dev/nvme1n1`, xfs par `sudo xfs_growfs /data`. Do seemaayein yaad rakho. Volume sirf badhta hai, ghatta nahi, aur ek badlaav ke baad doosre ke liye kuch ghante rukna padta hai. Isliye size ka andaaza lagakar, thoda bada lo, par bahut bada nahi.

### [05:20 – 08:20] Scene 4: Lab: Snapshot se Restore
**[VISUAL: Terminal: `echo "important" | sudo tee /data/note.txt`. Console: Create snapshot of the volume, wait until Completed. Create a new volume from the snapshot, attach it, then `sudo mkdir /restore`, `sudo mount /dev/nvme2n1 /restore`, `cat /restore/note.txt`. Then delete the extra volume and the snapshot.]**

**(Voiceover):**
Lab. `/data` mein ek file banao: `echo "important" | sudo tee /data/note.txt`. Volume ka snapshot lo aur uske `Completed` hone ka intezaar karo. Snapshot se ek naya volume banao, usi AZ mein, instance se attach karo, aur `sudo mkdir /restore`, `sudo mount /dev/nvme2n1 /restore`. Device ka naam `lsblk` se dekhna, ye aapke setup mein alag ho sakta hai. `cat /restore/note.txt`: file wapas aa gayi. Ye aapka restore test hai. Asli backup wahi hota hai jiska restore test kiya gaya ho. Aur ab safai: extra volume detach karke delete karo, snapshot delete karo, fstab ki wo line bhi hatao jo ab kisi kaam ki nahi.

### [08:20 – 08:40] Scene 5: Recap aur Bridge
**[VISUAL: A card: "snapshot = incremental · test the restore · resize volume then file system · Elastic IP costs when idle". Then a teaser frame from the story: one set-up hall being cleaned before a photocopy, and twenty identical halls behind it.]**

**(Voiceover):**
Recap: snapshot, restore test, volume bada karna, aur IP ke prakaar. Ab ek badi soch: agar aapko ek jaisa instance baar baar chahiye, to? Custom AMI. Kahaani mein agla kadam: ek set-up hall ki photocopy.

---

# 📺 EPISODE 3: Custom AMI

### [00:00 – 01:40] Scene 1: Bees Ek Jaise Halls (sirf kahaani)
**[VISUAL: Festival season needs twenty identical halls. One hall is set up fully, by hand, once: the event team briefed, the front-of-house ready, the booking page up. Before copying, it is cleaned: no leftover keys, no notes with passwords, no stale logbooks. Then a photocopy kit opens: a photograph of the hall's storeroom, a list of who may use the kit, and a map of which storerooms to attach. Twenty identical halls appear from the kit. A small note: the kit works only in this city unless copied to another. Beside it, a balance: what is baked into the kit vs what is told on a slip at each hall's first opening.]**

**(Voiceover):**
Festival season ke liye Atithi ko bees ek jaise halls chahiye: wahi event company, wahi front-of-house, wahi booking page. Har hall haath se set up karoge? Nahi. Ek hall ko ek baar poori tarah set up karo, phir uski photocopy kit banao, aur us kit se jitne chahiye utne halls kholo. Yahi wo rule hai jo Session 0 mein bataya tha: is duniya mein set-up hall ki photocopy ho sakti hai. Kit ke andar teen cheezein hain: hall ke storeroom ki photograph, kaun ye kit use kar sakta hai, aur kaun se storeroom kahan judenge. Kit sirf usi sheher mein chalti hai, doosre sheher ke liye uski copy bhejni padti hai. Photocopy se pehle hall ko saaf karo: koi chhooti chaabi, password wala kaagaz ya purani logbook har copy mein chali jaayegi. Aur ek santulan: jo cheez dheere lagti hai aur kam badalti hai, wo kit mein pakao. Jo roz badalti hai, wo har hall ki pehli opening par parchi se batao. Ab asli naam.

### [01:40 – 02:55] Scene 2: Ab Asli Naam: Custom AMI Andar se
**[VISUAL: A decoder card: set-up hall's photocopy kit → custom AMI; photograph of the storeroom → the root volume's EBS snapshot; who may use the kit → launch permissions; which storerooms where → block device mapping; only in this city → AMIs are per Region (copy to another Region); cleaning before the copy → removing secrets, keys, history and logs; the slip at first opening → user data. Then an AMI box opened to show: snapshot, launch permissions, device map; an arrow "Launch" produces a running instance.]**

**(Voiceover):**
Photocopy kit custom AMI hai. AMI ke andar teen cheezein hoti hain: root volume ka snapshot, launch permissions, aur block device mapping, yaani kaun si disk kahan lagegi. Aap AWS ke diye hue AMI se shuru kar sakte ho, jaise Ubuntu ya Amazon Linux. Ya apna AMI bana sakte ho, jisme aapka software pehle se laga ho. Fayda: instance jaldi chalu hota hai aur har baar ek jaisa. Nuksaan: AMI purana ho sakta hai. Security patch ke saath use dobara banana padta hai. Aur AMI Region ke andar hota hai, doosre Region mein use copy karna padta hai. AMI kisi doosre account ke saath share bhi ho sakta hai, par kuch bhi share karne se pehle uske andar ke secrets zaroor dekh lo.

### [02:55 – 04:00] Scene 3: Golden AMI vs User Data
**[VISUAL: A balance scale. Left: "Golden AMI: everything baked in, fast start, must rebuild for every change". Right: "Base AMI + user data: flexible, installs on every start, slower". A middle path drawn on the scale's beam: "bake the slow and stable, configure the fast-changing at start".]**

**(Voiceover):**
Do raaste hain. Golden image: sab kuch AMI mein pehle se, instance turant taiyaar, par har badlaav par naya AMI. Ya base AMI aur user data: lacheela, par har instance ke start par install hone mein samay lagta hai. Sabse achha beech ka raasta: jo cheez dheere install hoti hai aur kam badalti hai, jaise runtime ya monitoring agent, use AMI mein pakao. Jo cheez roz badalti hai, jaise booking site ka naya version ya settings, use start par ya deploy ke waqt lagao. Aage hum ye kaam automate karna seekhenge, jaise Jenkins ke pipeline se naya AMI banana, ya Docker se poora kaam badal dena.

### [04:00 – 05:05] Scene 4: AMI Banane se Pehle Safai
**[VISUAL: An instance being checked before an image is made: bash history cleared, `/home/ubuntu/.ssh/authorized_keys` reviewed, a stray `.env` removed, log files rotated and emptied. A note on the Create image dialog: "No reboot" option.]**

**(Voiceover):**
AMI banane se pehle instance ko saaf karo, warna jo bhi usme hai, wo har naye instance mein jayega. Dekho: koi `.env` ya password wali file to nahi? Bash history mein koi secret to nahi? Kisi ki SSH key `authorized_keys` mein to nahi chhut gayi? Logs bhare hue to nahi? Image banate waqt console ek option deta hai: reboot na karna. Default mein instance ek baar reboot hota hai, taaki file system ek consistent haalat mein image mein jaaye. No reboot se downtime nahi, par data adhura ho sakta hai. Production ke liye aksar ek alag build instance se AMI banta hai, jise baad mein hata diya jaata hai.

### [05:05 – 08:10] Scene 5: Lab: Apna AMI Banao
**[VISUAL: A running instance with nginx and the booking page. Console: Actions → Image and templates → Create image, name `atithi-web-v1`. When "available", Launch instance from "My AMIs" with no user data. The browser shows the Atithi page already there. Then Deregister AMI and Delete snapshot.]**

**(Voiceover):**
Lab. Ek instance par nginx lagao aur `/var/www/html/index.html` mein Atithi ka booking page rakho. Instance chuno, Actions, Image and templates, Create image, naam `atithi-web-v1`. Kuch minute mein AMI taiyaar. Ab "My AMIs" se ek naya instance launch karo, user data bilkul khaali. Browser mein uska public address kholo: Atithi ka page pehle se chalu hai. Ab dhyaan: kaam ke baad AMI ko Deregister karo, aur uske peeche bana snapshot alag se Delete karo. Deregister se snapshot apne aap nahi jaata, aur wahi storage ka kiraya chalta rehta hai. Aur ek aadat: AMI ke naam mein version rakho, jaise `-v1`, taaki baad mein pata rahe kaun sa kab ka hai.

### [08:10 – 08:40] Scene 6: Recap aur Bridge
**[VISUAL: A card: "custom AMI · bake slow, configure fast · clean before imaging · deregister + delete snapshot". Then a teaser frame from the story: a festival-season traffic graph, and extra identical halls appearing and disappearing with it.]**

**(Voiceover):**
Recap: custom AMI, golden image aur user data ka santulan, saaf image aur safai. Ab asli sawaal: load badhne par kai instances kaise chalayein, aur wo apne aap kaise bane aur hatein? Auto Scaling. Kahaani mein agla kadam: festival season, aur apne aap book hote halls.

---

# 📺 EPISODE 4: Auto Scaling

### [00:00 – 01:55] Scene 1: Festival Season (sirf kahaani)
**[VISUAL: The traffic graph from Session 1 returns, a spike on the festival weekend. One hall grows bigger, hits a ceiling and must close to grow. Then many identical halls side by side: new ones are booked as the line rises and released as it falls. A booking recipe card: the photocopy kit, the size, the door key, the door guard, the duty badge, the first-opening slip. Three numbers on a dial: never fewer, right now, never more. Halls spread across two campuses. A sick hall is quietly replaced. A calendar with the festival weekend circled: halls booked before Friday evening. A new hall waits a few minutes before it is counted. Last, halls swapped to a new version a few at a time, never all at once.]**

**(Voiceover):**
Session 1 ki sale wali kahaani yaad hai? Is baar Atithi ke saamne festival season hai. Do raaste hain. Ek hi hall ko bada karte jao: par ek seema hai, aur bada karne ke liye hall band karna padta hai. Ya ek jaise kai halls book karo: seema kam, aur ek hall bimar ho to baaki chalte rehte hain. Par tab koi hall apni yaad mein guest ki kahaani nahi rakh sakta; bookings records office mein, photos warehouse mein. Landlord ek intezaam deta hai: aap booking ka ek nuskha likho, aur teen number do: kam se kam kitne halls, abhi kitne, aur zyada se zyada kitne. Bheed badhti hai to naye halls apne aap book hote hain, ghatti hai to chhod diye jaate hain. Halls do campus mein baante jaate hain, aur bimar hall ki jagah naya aa jaata hai. Festival weekend pehle se pata hai, to shukravaar shaam se pehle hi halls badha do. Naye hall ko taiyaar hone mein kuch minute lagte hain, isliye use turant ginti mein nahi lete. Aur jab naya version aaye, to halls thode thode karke badlo, sab ek saath nahi. Ab asli naam.

### [01:55 – 03:05] Scene 2: Ab Asli Naam: Scaling, Launch Template aur ASG
**[VISUAL: A decoder card: one hall made bigger → vertical scaling; more identical halls → horizontal scaling; no guest story kept in a hall → stateless app (data in a database and S3); booking recipe → launch template; the automatic arrangement → Auto Scaling Group (ASG); never fewer / right now / never more → min / desired / max; two campuses → subnets in two AZs; a sick hall replaced → health checks and self-healing; booked before Friday → scheduled scaling; wait before counting → warm-up; swapping a few at a time → instance refresh.]**

**(Voiceover):**
Ek hall ko bada karna vertical scaling hai: zyada CPU, zyada RAM. Isme ek seema hoti hai, aur aksar instance ko restart karna padta hai. Zyada halls jodna horizontal scaling hai: seema kam, aur ek instance girne par baaki chalte rehte hain. Par app ko stateless banana padta hai: booking ka data database mein, photos S3 mein, aur instance mein sirf kaam. Cloud ka sabse mazboot raasta horizontal scaling hai, aur Auto Scaling Group uska automation hai. Vertical bhi kabhi kabhi theek hai, jaise ek database ke liye. Booking ka nuskha launch template hai, teen number min, desired aur max, do campus do AZs ke subnets, aur halls ko thoda-thoda badalna instance refresh. Ab har ek detail mein.

### [03:05 – 04:15] Scene 3: Launch Template aur Auto Scaling Group
**[VISUAL: A launch template card: AMI `atithi-web-v1`, type `t3.micro`, key pair, security group, user data, IAM role. An ASG card: min 2, desired 2, max 6, subnets in two AZs, a scaling policy "CPU around 50%". A dial shows desired capacity moving between min and max.]**

**(Voiceover):**
Launch template ek template hai: kaun sa AMI, kaun sa instance type, kaun sa key pair, kaun sa security group, kaun sa IAM role, aur user data. Auto Scaling Group, yaani ASG, isi template se instances banata hai. Aap teen number batate ho: minimum, desired aur maximum. Minimum se kam kabhi nahi, maximum se zyada kabhi nahi, aur desired abhi ka lakshya. Do ya zyada AZs ke subnets do, taaki ek AZ girne par bhi kaam chale. Sabse saral scaling policy target tracking hai: jaise "average CPU 50% ke aas paas rakho", aur ASG khud instances jodta aur hatata hai. Aur agar koi instance unhealthy ho jaye, to ASG use hata kar nayi bana deta hai. Ye self-healing hai.

### [04:15 – 05:25] Scene 4: Peak Pehle se Pata Hai To Pehle se Taiyari
**[VISUAL: A calendar with a festival weekend circled. Three ASG policy cards: target tracking (react), scheduled scaling (be ready before Friday evening), warm-up time (a new instance is not counted for a few minutes). A graph showing scale-out in minutes and scale-in more slowly.]**

**(Voiceover):**
Target tracking tab chalta hai jab traffic aa chuka ho. Par Atithi ko festival ka weekend pehle se pata hai. Isliye ek aur tareeka hai: scheduled scaling, jisme aap kehte ho "shukravaar shaam se pehle minimum chaar kar do, aur somvaar ko wapas do". Dono ek saath chalte hain, ek pehle se taiyaar, doosra surprise ke liye. Do chhoti baatein jo pareshan karti hain. Ek, naye instance ko chalu hone aur page serve karne mein samay lagta hai. Isliye warm-up time dena padta hai, taaki wo tab tak CPU ke hisaab mein na ginay. Do, scale-out jaldi hota hai, par scale-in dheere, kyunki wapas kam karne mein jaldi karna khatarnaak hai. Isliye dashboard par instances turant kam hote nahi dikhenge.

### [05:25 – 06:45] Scene 5: Naya AMI Sab Instances tak: Instance Refresh
**[VISUAL: A launch template with version 1 (`atithi-web-v1`) and a new version 2 (`atithi-web-v2`). An ASG panel: Instance refresh, minimum healthy 90 percent, warm-up 300 seconds. Four instances are swapped for new ones two at a time, never all together, while the load balancer keeps sending traffic to the rest.]**

**(Voiceover):**
Ab ek sawaal jo asli kaam mein roz aata hai: booking page ka naya version aaya, naya AMI bana. Ab bees chalte instances ko kaise badlein? Launch template ka naya version banao, jisme naya AMI ho. Phir ASG mein Instance refresh chalao. Wo purane instances ko kuch-kuch karke naye se badalta hai, aur aap batate ho ki kam se kam kitne percent instances hamesha healthy rahen, jaise nabbe, aur naye instance ko kitna warm-up samay milega. Isse users ko kabhi poori site band nahi dikhti. Ye wahi cheez hai jo hum aage rolling update ke naam se Kubernetes mein dobara dekhenge. Par yaad rakho, agar naya AMI kharab hai, to refresh usse saare instances tak le jaayega. Isliye pehle ek instance par test karo, ya refresh mein health check rakho jo galti par ruk jaaye.

### [06:45 – 09:45] Scene 6: Lab: ASG aur Load Test
**[VISUAL: Create a launch template using `atithi-web-v1`. Create an ASG across two subnets in two AZs with min 1, max 3, target tracking CPU 40%. On an instance: `sudo apt install -y stress`, `stress --cpu 2 --timeout 600`. The Activity tab shows "Launching a new EC2 instance". Finally, set desired and minimum to 0 and delete the ASG.]**

**(Voiceover):**
Lab. `atithi-web-v1` AMI se ek launch template banao. Phir ek Auto Scaling Group: do alag AZs ke subnets, minimum 1, maximum 3, aur target tracking CPU 40%. Ek instance mein SSH karo, `sudo apt install -y stress` aur `stress --cpu 2 --timeout 600`. Ab Activity tab dekho. Jab CPU kuch minute tak 40% se upar rahega, to ek naya "Launching a new EC2 instance" dikhega. CPU ka graph Monitoring tab mein dekho. Aakhir mein ASG ke desired aur minimum ko 0 karo aur ASG delete karo, aur AMI aur uska snapshot bhi. Nahi to ASG instances banata hi rahega, aur aapka bill chalta rahega.

### [09:45 – 10:15] Scene 7: Recap aur Bridge
**[VISUAL: A card: "launch template + ASG · min / desired / max · target tracking + scheduled · warm-up · multi-AZ · self-healing". Then a teaser frame from the story: a marshal at the main gate pointing guests only to halls that answer "we are open".]**

**(Voiceover):**
Recap: vertical aur horizontal scaling, launch template, ASG, aur peak ke liye scheduled scaling. Par ek sawaal bacha hai: jab instances kai hon, to user ki request kis instance par jaye? Jawab: load balancer, agle session mein. Kahaani mein agla kadam: main gate ka marshal, jo guests ko sirf khule halls tak bhejta hai.

---

# 📎 Student handout: Session 10 cheat sheet
*Not spoken. Shown on screen at the end, or given as a download.*

| Kaam | Command ya yaad rakho |
|---|---|
| Disk dekhna | `lsblk`, `sudo blkid /dev/nvme1n1`, `df -h` |
| Volume format aur mount | `sudo mkfs -t ext4 /dev/nvme1n1`, `sudo mount /dev/nvme1n1 /data` |
| Pakka mount | `/etc/fstab`: `UUID=<uuid> /data ext4 defaults,nofail 0 2`; test `sudo mount -a` |
| Volume bada karna | Console Modify volume; phir `sudo resize2fs /dev/nvme1n1` (ext4) ya `sudo xfs_growfs /data` (xfs) |
| EBS | Network volume; usi AZ mein; gp3 default; sirf badhta hai |
| Instance store | Host ka local storage; stop par data gaya |
| Snapshot | Incremental; restore test zaroori; DLM ya AWS Backup se schedule |
| Elastic IP | Static public IP; juda na ho to bhi charge |
| AMI | Region-specific; deregister + snapshot delete |
| Launch template | AMI, type, key, SG, role, user data |
| ASG | min / desired / max; multi-AZ; target tracking; scheduled; warm-up |
| Safai | ASG 0 aur delete, AMI, snapshots, volumes, Elastic IP |

**Kahaani se asli naam (notebook ke liye):**

| Kahaani | Asli naam |
|---|---|
| Hall ka size aur kaam, meter | Instance type aur family, CloudWatch metrics |
| Corridor se juda storeroom | EBS volume (same AZ) |
| Deewar mein bani almari | Instance store |
| Storeroom ki photograph | EBS snapshot |
| Andar ka number / sadak ka address / khuda hua plate | Private IP / public IP / Elastic IP |
| Set-up hall ki photocopy kit | Custom AMI |
| Photocopy se pehle safai | Secrets, keys, history aur logs hatana |
| Ek hall bada / kai halls | Vertical / horizontal scaling |
| Booking ka nuskha | Launch template |
| Apne aap halls badhana-ghatana | Auto Scaling Group |
| Kam se kam / abhi / zyada se zyada | min / desired / max |
| Bimar hall ki jagah naya | Health checks, self-healing |
| Festival se pehle booking | Scheduled scaling |
| Halls thode-thode karke badalna | Instance refresh |
