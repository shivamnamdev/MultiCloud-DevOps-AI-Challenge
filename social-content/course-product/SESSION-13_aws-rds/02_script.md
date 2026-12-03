# ✍️ 02: SCRIPT — SESSION-13: AWS RDS
### *DevOps with AI: Build, Ship, Fix — Original Hinglish Script (Faceless Production Edition)*
*Rules: 3s visual hook + promise + course story (Atithi Hotels) + hands-on lab in every episode + binge bridge. Topic map: `SYLLABUS_BLUEPRINT.md` (original wording). Story words: `ANALOGY_STORY.md` (version 2). Story scenes use story words only; real names come in a separate "Ab asli naam" scene; teaching and lab scenes use real names only.*

## 🎯 Production Metadata
- **Script ID:** `DEVOPS-S13`
- **Story version:** v2 (2026-12-03). AWS module roll-out.
- **Focus:** Why a database, SQL vs NoSQL, transactions and constraints, what RDS manages and what you manage, instance class, storage, parameter and subnet groups, automated backups and point-in-time recovery, snapshots, Multi-AZ vs read replicas, security (network, encryption, secrets), connection limits, connecting from EC2 and from Python
- **Builds on:** Session 08 (security groups), Session 09 (roles, instance profile), Session 10 (EBS snapshots), Session 12 (S3 holds photos and PDFs, not bookings)
- **Story position:** Zoom level 2, the landlord's campus. Landlord ka chalaya hua records office: ek ruled ledger jahan har booking ki ek line hoti hai, raat ki copy, aur doosre campus mein ek standby ledger.
- **Story words introduced:** ruled ledger aur uske panne (relational database, tables), panne ek doosre ki taraf ishaara (foreign keys), "poora ya kuch nahi" (transaction), ledger ke andar likhe niyam (constraints), loose forms ki almari (NoSQL), landlord ka chalaya records office (RDS), office ka naam-plate (endpoint), raat ki copy aur har line ka logbook (automated backup, PITR), doosre campus mein standby ledger (Multi-AZ), padhne ke liye photocopy (read replica), password ki tijori (Secrets Manager), gine-chune counters (connection limit, pool). Door guard (security group), duty badge (role), sealed envelope (TLS) pehle se.
- **Lab project:** the Atithi booking database: tables `guests`, `rooms` and `bookings` first on a laptop, then on a managed PostgreSQL instance that only the booking EC2 instances can reach.
- **Cost rule (AWS):** a running database instance is billed by the hour, plus storage and backups. Free-tier terms for new accounts change, so check the live pricing page first. Every lab ends with deleting the instance and the snapshots made for the lab.
- **Episodes:**
  - Episode 1: Database kyun: SQL vs NoSQL
  - Episode 2: RDS: Managed Database
  - Episode 3: Backups, PITR, Multi-AZ aur Read Replicas
  - Episode 4: Security aur Connect Karna

---

# 📺 EPISODE 1: Database kyun

### [00:00 – 01:55] Scene 1: Do Receptionists, Ek Room (sirf kahaani)
**[VISUAL: Atithi's front desk with a paper register. Two receptionists write the same hotel room for two different guests at the same moment; a red "double booking" stamp lands. A spreadsheet with five lakh rows freezes. Then a ruled ledger: three sets of pages, guests, rooms and bookings, each with fixed columns. A booking line points to a guest's line and a room's line instead of copying their details. A booking is two steps that happen together or not at all. Rules printed at the top of each page: no blank names, the room must exist, check-out after check-in, one room per night. Beside the ledger, a cabinet of loose forms of every shape, for odd notes like a guest's favourite pillow.]**

**(Voiceover):**
Atithi ki booking site ab roz saikdon booking leti hai. Shuru mein ek register kaafi tha. Ab do problems hain. Do receptionists ek hi hotel room do alag guests ko ek saath de dete hain, aur sheet itni bhaari ho gayi hai ki khulne mein minute lagte hain. Photos ke liye warehouse ban gaya, par bookings box mein nahi rakhi ja sakti, kyunki unme rishte hain: kaun guest, kaun room, kaun si raat. Isliye ek ruled ledger chahiye. Usme teen tarah ke panne: guests, rooms aur bookings, har panne ke columns pehle se tay. Booking ki line guest ka poora naam dobara nahi likhti, bas guest ki line ki taraf ishaara karti hai. Ek booking do kaam hai: line likhna aur room ko reserve karna. Dono hon, ya koi nahi, chahe beech mein bijli chali jaaye. Aur niyam ledger ke upar hi chhape hain: naam khaali nahi, room asli ho, check-out check-in ke baad, aur ek room ek raat ek hi baar. Ledger ke bagal mein ek almari bhi hai loose forms ki, jahan har form ka shape alag ho sakta hai, jaise kisi guest ka pasandida pillow. Ab asli naam.

### [01:55 – 03:20] Scene 2: Ab Asli Naam: Database, Tables aur Rishte
**[VISUAL: A decoder card: ruled ledger → a relational database; its sets of pages → tables (`guests`, `rooms`, `bookings`); fixed columns → a schema; one line → a row; pointing to another page's line → a foreign key; each line's own number → a primary key; both steps or none → a transaction; rules at the top of the page → constraints; cabinet of loose forms → a NoSQL database. Then three tables: `guests(id, name, phone)`, `rooms(id, number, rate)`, `bookings(id, guest_id, room_id, check_in, check_out)`, arrows from `guest_id` and `room_id`, and a SQL line `SELECT g.name, r.number FROM bookings b JOIN guests g ON ...`.]**

**(Voiceover):**
Ruled ledger relational database hai. Wo data ko tables mein rakhta hai, jinke beech rishte hote hain. Atithi mein teen tables: `guests`, `rooms` aur `bookings`. `bookings` ki har row mein `guest_id` aur `room_id` hota hai, jo doosre tables ki row ki taraf ishaara karta hai. Isse guest ka naam har booking mein dobara nahi likhna padta. Sawaal poochne ki bhasha SQL hai, aur `JOIN` se teeno tables ek saath padhe jaate hain. Har table ki ek primary key hoti hai, jo har row ko akela pehchaanti hai, aur foreign key wo ishaara hai jo bataata hai ki ye row kis doosre table se judi hai. Har column ka naam aur type pehle se tay hota hai: ise schema kehte hain. "Poora ya kuch nahi" transaction hai, panne ke niyam constraints, aur loose forms ki almari NoSQL. Teeno ab detail mein.

### [03:20 – 04:25] Scene 3: ACID: Poora Ya Kuch Nahi
**[VISUAL: A transaction box with two steps: "insert booking row" and "mark room as reserved". A power cut after step 1 shows both rolled back, with the label ROLLBACK. Four letters appear one by one: Atomicity, Consistency, Isolation, Durability.]**

**(Voiceover):**
Booking karne mein do kaam hote hain: ek row `bookings` mein likhna aur room ko reserved mark karna. Agar beech mein server crash ho jaaye to kya hoga? Aadhi booking: guest ka paisa gaya, par room khaali dikhta hai. Relational database iska jawab transaction se deta hai. Ek transaction mein kai kaam hote hain, aur ya to sab hote hain ya kuch bhi nahi. Ise ACID kehte hain. Atomicity: poora ya kuch nahi. Consistency: rules kabhi nahi tootte. Isolation: do transaction ek doosre ko beech mein nahi dekhte. Durability: commit ke baad data khoya nahi. Yahi wajah hai ki bookings, payments aur inventory ke liye relational database hi pehli pasand hai.

### [04:25 – 05:30] Scene 4: Constraints: Rules Database ke Andar
**[VISUAL: A `bookings` table with a rule badge on each column: NOT NULL, a foreign key, a CHECK `check_out > check_in`. A second booking for room 101 on overlapping dates is rejected with an error message.]**

**(Voiceover):**
Rules sirf application ke code mein rakhne se kaam nahi chalta, kyunki kal koi doosra program aayega aur wo bhool jaayega. Behtar hai ki rule database ke andar hi ho. `NOT NULL`: ye column khaali nahi ho sakta. `FOREIGN KEY`: `room_id` ek asli room ki taraf hi ishaara kare. `CHECK (check_out > check_in)`: nikalne ki date aane ki date ke baad ho. Aur `UNIQUE`: ek hi room ek hi raat ke liye do baar nahi. Jab rule database khud lagata hai, to koi bhi program, koi bhi developer, koi bhi galat jaldbaazi use tod nahi sakta. Ye database ka sabse bada faayda hai, aur Excel mein ye nahi milta.

### [05:30 – 06:40] Scene 5: NoSQL, aur Kab Kya
**[VISUAL: Two JSON documents of different shapes: one guest preference document with 3 fields, another with 12. Four icons: key-value, document, wide-column, graph. A decision card: "relations, rules, transactions → SQL; one key, huge scale, flexible shape → NoSQL".]**

**(Voiceover):**
Doosri tarah ka database NoSQL hai. Usme har item ka shape alag ho sakta hai, aur zyadatar ek hi key se dhoondha jaata hai. Ye kai tarah ke hote hain: key-value, document, wide-column, graph. AWS mein DynamoDB iska bada udaharan hai. Atithi ke liye: bookings relational database mein jayengi, kyunki rishte aur rules chahiye. Par har guest ke "pasandida pillow ka type" jaise bahut alag shape ke notes NoSQL mein bhi rakhe jaa sakte hain. Seedha rule: rishte aur transactions zaroori hain to SQL, aur bahut bade scale par ek key se kaam chalta hai to NoSQL. Aur "NoSQL naya hai, isliye behtar" wali soch galat hai. Pehle sawaal dekho, phir database chuno.

### [06:40 – 10:20] Scene 6: Lab: Laptop par Database
**[VISUAL: Terminal with `sqlite3 atithi.db`. Tables created, three INSERTs, a JOIN with GROUP BY, then a failing INSERT for a double booking and a `BEGIN; ... ROLLBACK;` block that undoes two statements.]**

**(Voiceover):**
Lab. Cloud ki zaroorat nahi, laptop par SQLite kholo: `sqlite3 atithi.db`. Teen tables banao:
```sql
CREATE TABLE guests(id INTEGER PRIMARY KEY, name TEXT NOT NULL);
CREATE TABLE rooms(id INTEGER PRIMARY KEY, number TEXT UNIQUE NOT NULL, rate INT);
CREATE TABLE bookings(id INTEGER PRIMARY KEY, guest_id INT REFERENCES guests(id), room_id INT REFERENCES rooms(id), night TEXT, UNIQUE(room_id, night));
```
Do guests, do rooms aur kuch bookings daalo. Phir `SELECT g.name, COUNT(*) FROM bookings b JOIN guests g ON g.id=b.guest_id GROUP BY g.name;` chalao. Ab wahi room wahi raat dobara book karne ki koshish karo: `UNIQUE` use rok dega. Ek chhoti baat: SQLite mein foreign key ki jaanch default mein band hoti hai. `PRAGMA foreign_keys=ON;` likho tabhi galat `guest_id` par booking rukti hai; humne bina iske guest 99 ki booking ghus jaate dekhi. Postgres mein ye jaanch hamesha on hai. Aakhir mein `BEGIN;`, do inserts, phir `ROLLBACK;` likho, aur `SELECT` se dekho ki dono gayab hain. Yahi tables agle episodes mein AWS ke managed database, RDS, par jayenge.

### [10:20 – 10:45] Scene 7: Recap aur Bridge
**[VISUAL: A card: "table + key + constraints · SQL asks the question · transaction = all or nothing · NoSQL = flexible shape, one key · pick by the question". Then a teaser frame from the story: a records officer patching at 3 AM, and the same office with a "run by the landlord" ribbon.]**

**(Voiceover):**
Recap: tables, constraints aur transactions. Ab ek sawaal: database server khud chalana kaisa hoga? Raat ko patching, har raat ka backup, server girne par standby. Ye sab AWS karta hai, agar aap RDS lete ho. Kahaani mein agla kadam: landlord ka chalaya hua records office.

---

# 📺 EPISODE 2: RDS: Managed Database

### [00:00 – 01:45] Scene 1: Raat Teen Baje ka Records Officer (sirf kahaani)
**[VISUAL: Atithi runs its own records office inside one of its halls: at 3 AM an officer is fixing the office's equipment, checking last night's copy and drinking tea. Then the same office run by the landlord, with a "run by the landlord" ribbon: the landlord's people handle the machinery, the nightly copy and a standby; Atithi only looks after what is written in the ledger and who may come in. The office's back room is locked to Atithi. The office has a name plate at its door; behind it the room can change, but the plate stays. A checklist on the door: not open to the road; only the booking halls' guard lets people in; cabinets locked from day one; a lock against closing the office by mistake; nightly copies never switched off.]**

**(Voiceover):**
Maan lo Atithi apne hi ek hall mein records office khud chalata hai. Tab office ki machinery ke updates, ledger software ka naya version, raat ki copy, aur hall gir jaaye to naya office khada karna, sab Atithi ka kaam. Raat ke teen baje koi officer ye sab kar raha hota hai. Landlord ek aur intezaam deta hai: records office landlord ke log chalate hain. Machinery, copy aur standby wo sambhalte hain. Atithi sirf ye dekhta hai ki ledger mein kya likha hai, aur kaun andar aa sakta hai. Badle mein office ka peeche wala kamra Atithi ke liye band hai. Office ke darwaze par ek naam-plate hai: peeche ka kamra badal jaaye, plate wahi rehti hai, isliye log plate se aate hain, kamre ke number se nahi. Aur kholne se pehle darwaze par ek checklist: office sadak ki taraf nahi khulega; sirf booking halls ke guard ke bheje log andar; almariyon par pehle din se tala; galti se office band karne ke khilaaf ek alag tala; aur raat ki copy kabhi band nahi. Ab asli naam.

### [01:45 – 03:10] Scene 2: Ab Asli Naam: RDS aur Kaun Kya Sambhalta Hai
**[VISUAL: A decoder card: records office in your own hall → a database on EC2 that you run; the landlord-run office → Amazon RDS (Relational Database Service), a managed service; the machinery → hardware, OS, database engine patching; the locked back room → no SSH into the database host; the name plate → the endpoint (a DNS name); not open to the road → Public access: No; only the booking halls' guard → a security group rule from `booking-sg`; locked cabinets → encryption at rest; a lock against closing → deletion protection; nightly copies → automated backups with retention. Then a two-column card: AWS: hardware, OS, engine install and patching, automated backups, failover. You: schema and indexes, queries, parameters, access, cost.]**

**(Voiceover):**
Apne hall mein records office matlab EC2 par khud database chalana: OS patching, database ka naya version, backup, aur failover, sab aapka kaam. Landlord ka chalaya office Amazon RDS hai, Relational Database Service, yaani ek managed service. RDS mein AWS hardware, operating system, database software ki installation aur patching, automatic backups aur failover sambhalta hai. Aap tables aur indexes, queries, settings, aur kaun database tak pahunch sakta hai, ye sambhalte ho. Engine aap chunte ho: PostgreSQL, MySQL, MariaDB, Oracle, SQL Server, Db2, aur AWS ka apna Aurora. Ek zaroori baat: database host mein aap SSH nahi kar sakte. Isliye "managed" ka matlab hai ki aap aaraam paate ho, aur badle mein kuch control chhodte ho. Ye Session 8 ke shared responsibility model ka hi naya roop hai. Naam-plate endpoint hai, aur darwaze ki checklist ek ek setting. Sab ab detail mein.

### [03:10 – 04:20] Scene 3: Instance, Storage aur Settings
**[VISUAL: The Create database form. Highlights: engine and version, template (Free tier / Dev-Test / Production), instance class `db.t4g.micro`, storage type and size with "autoscaling limit", a Subnet group, a Parameter group.]**

**(Voiceover):**
Database banate waqt kuch faisle lene hain. Engine aur uska version. Instance class, jaise `db.t4g.micro`, jo CPU aur RAM tay karti hai, bilkul Session 10 ke instance type ki tarah. Storage ka type aur size: storage badh sakta hai par ghata nahi sakte, aur aap storage autoscaling ki upar ki seema rakh sakte ho. Subnet group: wo list jisme batate hain ki database kin subnets mein rahega, aur usme kam se kam do AZs ke subnets chahiye. Parameter group: database ke settings ka set, jaise connection ki seema. Aur ek template: free tier, dev ya production, jo kai default badal deta hai. Free tier ki shartein badalti rehti hain, to live page dekhna.

### [04:20 – 05:15] Scene 4: Endpoint: Naam, IP Nahi
**[VISUAL: A connection string `postgresql://app@atithi-db.abc123.ap-south-1.rds.amazonaws.com:5432/atithi`. Beside it, a failover animation where the name stays and the machine behind it changes. A cross over a typed IP address.]**

**(Voiceover):**
RDS aapko ek endpoint deta hai: ek lamba DNS naam, jaise `atithi-db.abc123.ap-south-1.rds.amazonaws.com`. Application usi naam se judti hai, IP se kabhi nahi. Wajah: jab standby aage aata hai, ya jab database badal kar naya bana liya jaata hai, tab peeche ka IP badal sakta hai, par naam wahi rehta hai. Aur ek jaal: snapshot se naya database restore karoge, to endpoint naya hoga, aur application ka naam badalna padega. Port bhi engine ke hisaab se alag hai: PostgreSQL ka 5432, MySQL ka 3306. Yahi port security group ke rule mein bhi jaayega.

### [05:15 – 06:20] Scene 5: Pehle Se Soch Lo: Public Nahi, Delete Protection On
**[VISUAL: A short checklist beside the create form: "Public access: No", "VPC security group: only the booking instances", "Encryption: On", "Deletion protection: On", "Backup retention: not zero". A "do not copy a tutorial's 0.0.0.0/0" note.]**

**(Voiceover):**
Banane se pehle ek chhoti checklist. Public access: No. Database ka security group sirf booking instances ke security group ko us port par andar aane de. Encryption on, kyunki wo baad mein on nahi ki jaa sakti: ek bina encryption wale database ko encrypt karna ho to snapshot ki copy encryption ke saath banao aur usse restore karo. Deletion protection on, taaki ek galat click database ko hamesha ke liye na hata de. Aur backup ka retention zero nahi. Zero ka matlab: automatic copy band. Ye sab shuru mein ek jaisa rakhne ki aadat hai, taaki baad mein "kisi ne production mein galat setting chhodi thi" wali kahani na bane.

### [06:20 – 09:20] Scene 6: Lab: Pehla RDS Database
**[VISUAL: Console: Create database → Standard create → PostgreSQL → Free tier / Dev-Test template → `db.t4g.micro` → manage master password in Secrets Manager → Public access No → VPC security group `db-sg` with inbound 5432 from `booking-sg` → Create.]**

**(Voiceover):**
Lab. Console mein Create database, Standard create, PostgreSQL. Template free tier ya dev-test, instance class `db.t4g.micro`. Master username rakho, aur password ke liye option chuno ki Secrets Manager use manage kare, taaki password aapke notes mein na ho. Public access No. Ek naya security group `db-sg` banao jisme port 5432 sirf Session 11 ke `booking-sg` se allow ho. Database banne mein kuch minute lagte hain. Ye intezaar karte hue dekho ki Connectivity tab mein endpoint aur port likhe hain. Aur dhyaan: chalta database ghante ke hisaab se bill banata hai, isliye lab khatam hone par delete karna aur final snapshot ka option dekh lena.

### [09:20 – 09:50] Scene 7: Recap aur Bridge
**[VISUAL: A card: "AWS: hardware, OS, patch, backup · you: schema, queries, access · endpoint name not IP · public No, encryption On, deletion protection On". Then a teaser frame from the story: a ledger going blank after one wrong line, and a slider labelled "time" moving back one minute.]**

**(Voiceover):**
Recap: RDS kya sambhalta hai, kya aap, aur banane se pehle ki checklist. Ab uski sabse badi taakat: ek galat DELETE ke baad wapas lautna. Kahaani mein agla kadam: raat ki copy, har line ka logbook, doosre campus mein standby ledger, aur padhne ke liye photocopies.

---

# 📺 EPISODE 3: Backups, PITR, Multi-AZ aur Read Replicas

### [00:00 – 01:45] Scene 1: Ek Galat Line, Poora Ledger Khaali (sirf kahaani)
**[VISUAL: A clerk writes one wrong instruction and the whole bookings ledger goes blank. Then the office's protections: a copy of the ledger every night, and between copies a logbook of every line ever written. A slider labelled "time" moves back one minute, and a new office opens with the ledger as it was, under a new name plate; the old office stays as it is. Then, in another campus, a standby ledger written at the same moment as the main one; when the main campus loses power, the standby takes over under the same name plate within minutes; nobody reads from the standby on normal days. Last, photocopies of the ledger for the manager's reports, a few seconds behind.]**

**(Voiceover):**
Ek raat ek clerk ne galti se ek aisi line likhi jisne bookings ka poora ledger khaali kar diya. Ab kya? Records office do cheezein rakhta hai: har raat ledger ki ek copy, aur do copies ke beech likhi gayi har line ka logbook. In dono se ledger ko kisi bhi pal par wapas laaya ja sakta hai, galti se ek minute pehle tak. Bas do baatein: sabse taaza pal hamesha abhi se kuch minute peeche hota hai, aur wapas laaya hua ledger ek naye office mein khulta hai, nayi naam-plate ke saath. Purana office waisa hi rehta hai. Phir campus girne ka darr. Isliye doosre campus mein ek standby ledger, jisme har line usi pal likhi jaati hai. Main campus ki bijli gayi, to standby kuch minute mein aage aa jaata hai, aur naam-plate wahi rehti hai. Par aam dino mein koi standby se padhta nahi. Aur jab manager ki reports bahut padhne lagein, to ledger ki photocopies banti hain, jo kuch second peeche chalti hain, aur saara padhne ka kaam unpar chala jaata hai. Ab asli naam.

### [01:45 – 03:10] Scene 2: Ab Asli Naam: Automated Backup aur PITR
**[VISUAL: A decoder card: one wrong line → `DELETE FROM bookings;` without WHERE; nightly copy → the daily automated snapshot; logbook of every line → transaction logs; back to any moment → point-in-time recovery (PITR) within the retention window (1 to 35 days); a few minutes behind → the latest restorable time; a new office with a new name plate → restore creates a new instance with a new endpoint; standby ledger in another campus → Multi-AZ (synchronous standby, automatic failover); photocopies for reading → read replicas (asynchronous). Then a calendar with a nightly snapshot each day and a continuous line of log entries between them.]**

**(Voiceover):**
Galat line `DELETE FROM bookings;` thi, bina WHERE ke. RDS ek automated backup rakhta hai: roz ek snapshot, aur uske beech ke saare badlaav ka transaction log. Retention aap ek se paintees din tak rakh sakte ho. Isse point-in-time recovery, PITR, milta hai: us window ke andar kisi bhi second par database wapas laao. Do dhyaan ki baatein. Ek, latest restorable time hamesha abhi se kuch minute peeche hota hai. Do, restore hamesha ek naya DB instance banata hai, naye endpoint ke saath. Purana wahi rehta hai, jab tak aap use khud na hata do. Manual snapshot alag cheez hai: wo aap delete karoge tab tak rehta hai, bilkul Session 10 ke EBS snapshot jaisa. Aur backup sirf "hai" kehne se kaam nahi chalta, uska restore bhi kabhi try kiya hona chahiye. Standby ledger Multi-AZ hai aur photocopies read replicas. Dono is episode mein aage.

### [03:10 – 04:20] Scene 3: Recovery ka Asli Kram
**[VISUAL: A runbook, five steps: 1 Stop the writers. 2 Note the time of the mistake. 3 Restore to just before it, as a new instance. 4 Compare the data, copy the lost rows back or switch the app to the new endpoint. 5 Write down what went wrong.]**

**(Voiceover):**
Galti ke baad hadbadi mein restore dabana sabse aam galti hai. Ek runbook rakho. Ek, pehle jo likh rahe hain unhe rok do, taaki naya data na bigde. Do, galti ka samay note karo, jaise logs se. Teen, usse thoda pehle ka samay chun kar naye instance mein restore karo. Chaar, naye mein check karo ki `bookings` ki lines hain. Phir ya to khoyi hui lines purane mein copy kar do, ya application ko naye endpoint par laga do. Paanch, likh lo ki galti kyun hui, aur agli baar `BEGIN` ke bina production mein DELETE na chalane ka rule bana lo. Ye Session 5 ke troubleshooting method jaisa hai: pehle samjho, phir badlo.

### [04:20 – 05:20] Scene 4: Multi-AZ: Doosre AZ mein Standby
**[VISUAL: A primary DB instance in AZ A and an identical standby in AZ B, linked by "synchronous replication". The primary is crossed out; the endpoint name moves to AZ B automatically. A label: "the standby does not answer normal reads".]**

**(Voiceover):**
Ab AZ girne ka sawaal. Multi-AZ matlab: database ki ek exact copy doosre AZ mein, jisme har write saath saath likha jaata hai, yaani synchronous replication. Primary kharab ho jaaye, ya us AZ mein problem aaye, to RDS khud standby ko primary bana deta hai. Endpoint ka naam wahi rehta hai, aur aam taur par kuch hi minute mein kaam wapas chalta hai. Dhyaan: standby aap ke normal reads ke liye nahi hai. Wo sirf tab hai jab zaroorat pade. Isliye Multi-AZ availability ke liye hai, speed ke liye nahi. Isme standby instance ka bhi paisa lagta hai.

### [05:20 – 06:30] Scene 5: Read Replica
**[VISUAL: A primary DB instance with two read replicas. Reports and the manager's dashboard read from the replicas. A tiny delay marker on the arrow reads "a few seconds behind". A replica being promoted to its own primary.]**

**(Voiceover):**
Read replica alag cheez hai. Wo database ki ek copy hai, jo kuch second peeche rehti hai, kyunki replication asynchronous hoti hai. Isse reports, analytics aur manager ki dashboard padhne ka kaam replica par chala jaata hai, aur primary par booking likhne ka bojh kam rehta hai. Ye availability ka vaada nahi karti. Zaroorat padne par ek replica ko promote karke apna alag primary banaya ja sakta hai, par ye haath se hota hai. Kuch engines mein replica doosre region mein bhi rakh sakte ho. Seedha rule: AZ ya instance girne ka darr hai to Multi-AZ. Padhne ka bojh bahut hai to read replica. Dono ek hi cheez nahi, aur bahut jagah dono saath chalte hain.

### [06:30 – 10:00] Scene 6: Lab: Snapshot, Restore aur Tulna
**[VISUAL: Terminal and console. `psql` inserts three rows, then console: Actions → Take snapshot `atithi-lab-snap`. Restore snapshot as `atithi-restored`. Both endpoints queried with `SELECT COUNT(*) FROM bookings;`. Then Modify with Multi-AZ box visible but not applied.]**

**(Voiceover):**
Is lab ka ticket, ATITHI-013. Mrs. Mehta kehti hain: "Koi booking kabhi gum nahi honi chahiye, galti se bhi nahi." Done when: database private ho aur public se na khule, saat din ka backup ho, deletion protection delete ko roke, aur snapshot se restore karne par purana data wapas mile. Lab. Database mein tab tak kuch bookings daalo. Phir Actions mein jaakar ek manual snapshot lo, `atithi-lab-snap`. Us snapshot se ek naya instance restore karo, naam `atithi-restored`. Dono endpoints par `SELECT COUNT(*) FROM bookings;` chalao, aur dekho ki dono mein wahi ginti hai, par endpoint alag hain. Ab Modify screen par jaao aur dekho ki Multi-AZ aur read replica kahan se on hote hain. Mehnge options hain, isliye sirf padho, apply mat karo. Aakhir mein safai: `atithi-restored` ko hata do, original ko final snapshot ke saath hata do, aur snapshots ko bhi, kyunki wo bina instance ke bhi paisa lete hain.

### [10:00 – 10:20] Scene 7: Recap aur Bridge
**[VISUAL: A card: "backup + log = PITR · restore = new instance · Multi-AZ = standby, failover · read replica = copy for reads · test your restore". Then a teaser frame from the story: the records office door open to the road, with an easy password on a sticky note.]**

**(Voiceover):**
Recap: PITR galti ke liye, Multi-AZ failover ke liye, read replica padhne ke liye. Restore hamesha naya instance. Ab database ko surakshit rakhna, aur application se judna. Kahaani mein agla kadam: sadak ki taraf khula records office.

---

# 📺 EPISODE 4: Security aur Connect Karna

### [00:00 – 01:35] Scene 1: Khula Records Office (sirf kahaani)
**[VISUAL: A records office whose door faces the road, with the clerk's name "admin" and password "admin123" on a sticky note; strangers with scanners find it within hours. Then the right way, layer by layer: the office sits in passages that lead only inside; its guard lets in only people sent by the booking halls' guard; the cabinets are locked; every conversation travels in a sealed envelope; the password is in a vault, and a booking hall fetches it by showing its duty badge. The office has only so many counters; a queue manager keeps a few counters open and passes them around. A guest writes "; DROP TABLE" as their name, and the clerk who copies names straight into instructions is tricked.]**

**(Voiceover):**
Ek records office ka darwaza sadak ki taraf khula, aur clerk ka password "admin123". Anjaan log kuch hi ghanton mein use dhoondh lete hain. Records office mein sabse sensitive jaankari hai: guests ke naam, phone number, tareekhein. Isliye suraksha ek tale se nahi, kai paraton mein. Office aise passages mein jo sirf andar le jaate hain. Uska guard sirf unhe andar aane de jinhe booking halls ke guard ne bheja. Almariyon par tala. Har baat-cheet sealed envelope mein. Password ek tijori mein, aur booking hall use apna duty badge dikha kar maangta hai. Office ke counters bhi gine-chune hain: har guest ke liye naya counter khologe to counters khatam. Isliye ek queue manager kuch counters khule rakhta hai aur baari baari deta hai. Aur ek chaalaak guest apne naam ki jagah "; DROP TABLE" likh deta hai. Jo clerk naam ko seedha instruction mein jod deta hai, wo dhokha kha jaata hai. Ab asli naam.

### [01:35 – 03:00] Scene 2: Ab Asli Naam: Network aur Security Group Chain
**[VISUAL: A decoder card: door to the road → Public access: Yes, port 5432 open to `0.0.0.0/0`; passages that lead only inside → a private subnet (Session 14); the office guard → the database security group; sent by the booking halls' guard → inbound 5432 from `booking-sg`; locked cabinets → encryption at rest (KMS); sealed envelope → TLS in transit; the password vault → AWS Secrets Manager; the duty badge → the instance's IAM role; counters → the connection limit; the queue manager → a connection pool, RDS Proxy; the trick name → SQL injection. Then a chain: Laptop → (no path) → Database. Booking instance → (5432 from `booking-sg` only) → Database in a private subnet.]**

**(Voiceover):**
Internet par khula database, aur uska password saral: scanners ye kuch hi ghanton mein dhoondh lete hain. Session 11 ki security group chain yahan dobara kaam aati hai. Database ka security group port 5432 sirf `booking-sg` se allow kare, kisi IP ki list se nahi. Isse booking instances badho ya ghatao, rule apne aap kaam karta rahega. Database ko private subnets wale subnet group mein rakho, jaisa hum Session 14 mein banayenge, taaki uske liye internet se koi raasta ho hi nahi. Laptop se kaam karna ho to bastion ya Session Manager se jaao, public access se nahi. Aur ek pakki aadat: wo purane tutorials jisme sab ke liye `0.0.0.0/0` kholne ko kaha jaata hai, unhe kabhi follow mat karo. Tala encryption hai, tijori Secrets Manager, counters connection limit, aur chaalaak naam SQL injection. Baaki ab detail mein.

### [03:00 – 04:10] Scene 3: Encryption aur Secrets
**[VISUAL: A TLS padlock on the connection and a lock on the storage (encryption at rest with KMS). Secrets Manager holding the password. The booking EC2 instance, using its IAM role, calls `GetSecretValue`.]**

**(Voiceover):**
Teen aur parton. Ek, encryption at rest: database ka storage KMS key se encrypt, jo creation ke samay hi on hota hai. Do, in transit: connection par TLS, aur database ko aisa bana sakte ho ki bina TLS ke connection na le. Teen, secrets. Password code mein ya git mein nahi, Secrets Manager mein, aur booking instance apne IAM role, yaani Session 9 ke instance profile, se use maangta hai. Isse password kisi file mein baitha hi nahi, aur use ghumaya, yaani rotate, ja sakta hai. Secrets Manager ka bhi alag chhota kharcha hai, jo live pricing page par hai. Aur database ke andar bhi least privilege: application ke liye alag user, jise sirf zaroori tables par ijaazat ho.

### [04:10 – 05:25] Scene 4: Connection Pool aur Limits
**[VISUAL: Three booking instances each opening ten connections to the database; the database has a limit of 100 and a "too many connections" error appears when a hundred small workers join. A pool box in front of the database, and RDS Proxy shown as a managed pool.]**

**(Voiceover):**
Ek database ek saath sirf kuch hi connections sambhal sakta hai, aur ye seema instance class se judi hoti hai. Agar har request par naya connection khole, to wo seema jaldi toot sakti hai, aur "too many connections" aata hai. Isliye application ek pool rakhti hai: kuch connections pehle se khule, jinhe requests baari baari use karti hain. Agar bahut saare chhote functions, jaise Lambda jo hum Session 15 mein dekhenge, ek saath chalte hain, to har ek apna connection kholti hai. Tab RDS Proxy jaisi service beech mein pool ka kaam karti hai. Aur ek aur aadat: sawal ko hamesha parameter ke saath bhejo, jodkar nahi. Text jodne se SQL injection hota hai, jisme koi guest ke naam mein `; DROP TABLE` likh kar database bigaad sakta hai.

### [05:25 – 06:30] Scene 5: Connect Nahi Ho Raha? Teen Sawaal
**[VISUAL: A decision tree. "Timeout → check security group and route". "Connection refused → wrong port or database not ready". "Password authentication failed → wrong user or password". "Database does not exist → wrong database name". A terminal shows `nc -vz ENDPOINT 5432`.]**

**(Voiceover):**
Jab connection nahi bana, to Session 5 ka troubleshooting method yaad karo: error ka shabd padho. Timeout ka matlab aksar raaste mein security group ya route hai: `nc -vz ENDPOINT 5432` chalao, aur check karo ki database ke security group mein booking instances ka group hai ya nahi. Connection refused matlab ya to galat port ya database abhi tayyar nahi. "Password authentication failed" matlab user ya password galat, ya Secrets Manager ka naya password abhi application tak nahi pahunchaya. "Database does not exist" matlab database ka naam galat likha, jo instance ke naam se alag hota hai. Har ek ka ilaaj alag hai, isliye pehle shabd padho, phir kuch badlo.

### [06:30 – 10:15] Scene 6: Lab: EC2 se RDS tak
**[VISUAL: SSH to the booking instance. `sudo apt install -y postgresql-client`. A secret fetched with `aws secretsmanager get-secret-value`. `psql -h ENDPOINT -U atithi_admin -d postgres`. A Python snippet with `psycopg2`, `os.environ["DB_PASSWORD"]`, and a parameterised `INSERT`.]**

**(Voiceover):**
Lab. Session 11 ke booking instance mein SSH karo. `sudo apt install -y postgresql-client`. Phir `psql -h YOUR-RDS-ENDPOINT -U atithi_admin -d postgres`. Password Secrets Manager se `aws secretsmanager get-secret-value --secret-id YOUR-SECRET --query SecretString --output text` se lo, aur check karo ki instance ke role ko ye padhne ki ijaazat hai. Connect hone par Episode 1 ke teen tables banao, par Postgres mein `id INTEGER PRIMARY KEY` apne aap number nahi deta: `id SERIAL PRIMARY KEY` likho, warna insert `null value in column "id"` ka error deta hai. Phir ek `SELECT`. Ab Python mein `psycopg2` se wahi query chalao: password `os.environ["DB_PASSWORD"]` se aaye, aur insert mein `%s` parameter ho, text jodna nahi. Agar timeout aaye to pichhle scene ka nuskha chalao. Ab handover note likho: kya banaya, endpoint aur password kahan se milta hai, kitna kharcha, kaise undo karte hain, aur known gaps. Yahan gaps ye hain: Multi-AZ aur read replica nahi lagaye, aur CLI se bana database default mein encrypted nahi tha. Aakhir mein safai: database aur lab ke snapshots delete.

### [10:15 – 10:50] Scene 7: Recap aur Bridge
**[VISUAL: A card: "private subnet · SG chain from booking-sg · encrypt at rest and in transit · Secrets Manager + role · pool · parameters, not text join". Then a teaser frame from the story: Atithi's halls linked by private passages, some leading to the road-facing gate and some only inside.]**

**(Voiceover):**
Recap: RDS ka poora safar: tables, backup, standby aur suraksha. Ab ek sawaal baki hai jo humne baar baar taala: "private subnet", "security group chain", "route", ye sab asli mein banta kaise hai? Agle session mein hum apna network khud banayenge: VPC, cloud networking ka dil. Kahaani mein agla kadam: Atithi ke halls ko jodne wale private passages.

---

# 📎 Student handout: Session 13 cheat sheet
*Not spoken. Shown on screen at the end, or given as a download.*

| Cheez | Yaad rakho |
|---|---|
| SQL | Tables, primary key, foreign key, JOIN |
| Constraints | NOT NULL, FOREIGN KEY, CHECK, UNIQUE |
| ACID | Atomicity, Consistency, Isolation, Durability; transaction = poora ya kuch nahi |
| NoSQL | Flexible shape; ek key se access; scale; sawaal dekh kar chuno |
| RDS mein AWS sambhalta | Hardware, OS, database patch, backup, failover |
| Aap sambhalte ho | Schema, queries, indexes, access, kharcha |
| Endpoint | DNS naam, IP nahi; restore par naya endpoint |
| Banane se pehle | Public No, encryption On, deletion protection On, retention zero nahi |
| Backup | Daily snapshot + log; retention 1 se 35 din; PITR; restore = naya instance |
| Multi-AZ | Synchronous standby, automatic failover; availability |
| Read replica | Asynchronous copy; padhne ka bojh; manual promote |
| Security group | Port 5432 ya 3306, sirf application ke security group se |
| Secrets | Secrets Manager + role; password code mein nahi |
| Connect error | Timeout = SG ya route; refused = port; auth failed = user ya password |
| Pool | Connections kam khuli rakho; RDS Proxy; parameter se query |
| Safai | Instance, restored instance, manual snapshots |

**Kahaani se asli naam (notebook ke liye):**

| Kahaani | Asli naam |
|---|---|
| Ruled ledger, uske panne, fixed columns | Relational database, tables, schema |
| Doosre panne ki line ki taraf ishaara | Foreign key |
| Poora ya kuch nahi | Transaction (ACID) |
| Panne ke upar chhape niyam | Constraints |
| Loose forms ki almari | NoSQL (jaise DynamoDB) |
| Landlord ka chalaya records office | Amazon RDS (managed database) |
| Office ki naam-plate | Endpoint (DNS naam) |
| Raat ki copy aur har line ka logbook | Automated backup, transaction logs, PITR |
| Doosre campus mein standby ledger | Multi-AZ |
| Padhne ke liye photocopy | Read replica |
| Password ki tijori | Secrets Manager |
| Gine-chune counters, queue manager | Connection limit, connection pool, RDS Proxy |
| Naam mein "; DROP TABLE" | SQL injection |

