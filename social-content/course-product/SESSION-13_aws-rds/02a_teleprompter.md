# 🎙️ 02a: TELEPROMPTER / READ-ALOUD SCRIPT: SESSION-13_aws-rds

*Extracted word-for-word from `02_script.md` by `tools/teleprompter/extract.py` (voiceover prose only; [VISUAL] directives, code fences and metadata removed; markdown stripped). If you edit spoken text, edit the script first, then re-run extraction. `teleprompter/` videos are built from this file.*

**Spoken words:** ~3,333 · **Episodes:** 4

---

# EPISODE 1: Database kyun

## Do Receptionists, Ek Room (sirf kahaani)

Atithi ki booking site ab roz saikdon booking leti hai. Shuru mein ek register kaafi tha. Ab do problems hain. Do receptionists ek hi hotel room do alag guests ko ek saath de dete hain, aur sheet itni bhaari ho gayi hai ki khulne mein minute lagte hain. Photos ke liye warehouse ban gaya, par bookings box mein nahi rakhi ja sakti, kyunki unme rishte hain: kaun guest, kaun room, kaun si raat. Isliye ek ruled ledger chahiye. Usme teen tarah ke panne: guests, rooms aur bookings, har panne ke columns pehle se tay. Booking ki line guest ka poora naam dobara nahi likhti, bas guest ki line ki taraf ishaara karti hai. Ek booking do kaam hai: line likhna aur room ko reserve karna. Dono hon, ya koi nahi, chahe beech mein bijli chali jaaye. Aur niyam ledger ke upar hi chhape hain: naam khaali nahi, room asli ho, check-out check-in ke baad, aur ek room ek raat ek hi baar. Ledger ke bagal mein ek almari bhi hai loose forms ki, jahan har form ka shape alag ho sakta hai, jaise kisi guest ka pasandida pillow. Ab asli naam.

## Ab Asli Naam: Database, Tables aur Rishte

Ruled ledger relational database hai. Wo data ko tables mein rakhta hai, jinke beech rishte hote hain. Atithi mein teen tables: guests, rooms aur bookings. bookings ki har row mein guest_id aur room_id hota hai, jo doosre tables ki row ki taraf ishaara karta hai. Isse guest ka naam har booking mein dobara nahi likhna padta. Sawaal poochne ki bhasha SQL hai, aur JOIN se teeno tables ek saath padhe jaate hain. Har table ki ek primary key hoti hai, jo har row ko akela pehchaanti hai, aur foreign key wo ishaara hai jo bataata hai ki ye row kis doosre table se judi hai. Har column ka naam aur type pehle se tay hota hai: ise schema kehte hain. "Poora ya kuch nahi" transaction hai, panne ke niyam constraints, aur loose forms ki almari NoSQL. Teeno ab detail mein.

## ACID: Poora Ya Kuch Nahi

Booking karne mein do kaam hote hain: ek row bookings mein likhna aur room ko reserved mark karna. Agar beech mein server crash ho jaaye to kya hoga? Aadhi booking: guest ka paisa gaya, par room khaali dikhta hai. Relational database iska jawab transaction se deta hai. Ek transaction mein kai kaam hote hain, aur ya to sab hote hain ya kuch bhi nahi. Ise ACID kehte hain. Atomicity: poora ya kuch nahi. Consistency: rules kabhi nahi tootte. Isolation: do transaction ek doosre ko beech mein nahi dekhte. Durability: commit ke baad data khoya nahi. Yahi wajah hai ki bookings, payments aur inventory ke liye relational database hi pehli pasand hai.

## Constraints: Rules Database ke Andar

Rules sirf application ke code mein rakhne se kaam nahi chalta, kyunki kal koi doosra program aayega aur wo bhool jaayega. Behtar hai ki rule database ke andar hi ho. NOT NULL: ye column khaali nahi ho sakta. FOREIGN KEY: room_id ek asli room ki taraf hi ishaara kare. CHECK (check_out > check_in): nikalne ki date aane ki date ke baad ho. Aur UNIQUE: ek hi room ek hi raat ke liye do baar nahi. Jab rule database khud lagata hai, to koi bhi program, koi bhi developer, koi bhi galat jaldbaazi use tod nahi sakta. Ye database ka sabse bada faayda hai, aur Excel mein ye nahi milta.

## NoSQL, aur Kab Kya

Doosri tarah ka database NoSQL hai. Usme har item ka shape alag ho sakta hai, aur zyadatar ek hi key se dhoondha jaata hai. Ye kai tarah ke hote hain: key-value, document, wide-column, graph. AWS mein DynamoDB iska bada udaharan hai. Atithi ke liye: bookings relational database mein jayengi, kyunki rishte aur rules chahiye. Par har guest ke "pasandida pillow ka type" jaise bahut alag shape ke notes NoSQL mein bhi rakhe jaa sakte hain. Seedha rule: rishte aur transactions zaroori hain to SQL, aur bahut bade scale par ek key se kaam chalta hai to NoSQL. Aur "NoSQL naya hai, isliye behtar" wali soch galat hai. Pehle sawaal dekho, phir database chuno.

## Lab: Laptop par Database

Lab. Cloud ki zaroorat nahi, laptop par SQLite kholo: sqlite3 atithi.db. Teen tables banao:

Do guests, do rooms aur kuch bookings daalo. Phir SELECT g.name, COUNT(*) FROM bookings b JOIN guests g ON g.id=b.guest_id GROUP BY g.name; chalao. Ab wahi room wahi raat dobara book karne ki koshish karo: UNIQUE use rok dega. Ek chhoti baat: SQLite mein foreign key ki jaanch default mein band hoti hai. PRAGMA foreign_keys=ON; likho tabhi galat guest_id par booking rukti hai; humne bina iske guest 99 ki booking ghus jaate dekhi. Postgres mein ye jaanch hamesha on hai. Aakhir mein BEGIN;, do inserts, phir ROLLBACK; likho, aur SELECT se dekho ki dono gayab hain. Yahi tables agle episodes mein AWS ke managed database, RDS, par jayenge.

## Recap aur Bridge

Recap: tables, constraints aur transactions. Ab ek sawaal: database server khud chalana kaisa hoga? Raat ko patching, har raat ka backup, server girne par standby. Ye sab AWS karta hai, agar aap RDS lete ho. Kahaani mein agla kadam: landlord ka chalaya hua records office.

---

# EPISODE 2: RDS: Managed Database

## Raat Teen Baje ka Records Officer (sirf kahaani)

Maan lo Atithi apne hi ek hall mein records office khud chalata hai. Tab office ki machinery ke updates, ledger software ka naya version, raat ki copy, aur hall gir jaaye to naya office khada karna, sab Atithi ka kaam. Raat ke teen baje koi officer ye sab kar raha hota hai. Landlord ek aur intezaam deta hai: records office landlord ke log chalate hain. Machinery, copy aur standby wo sambhalte hain. Atithi sirf ye dekhta hai ki ledger mein kya likha hai, aur kaun andar aa sakta hai. Badle mein office ka peeche wala kamra Atithi ke liye band hai. Office ke darwaze par ek naam-plate hai: peeche ka kamra badal jaaye, plate wahi rehti hai, isliye log plate se aate hain, kamre ke number se nahi. Aur kholne se pehle darwaze par ek checklist: office sadak ki taraf nahi khulega; sirf booking halls ke guard ke bheje log andar; almariyon par pehle din se tala; galti se office band karne ke khilaaf ek alag tala; aur raat ki copy kabhi band nahi. Ab asli naam.

## Ab Asli Naam: RDS aur Kaun Kya Sambhalta Hai

Apne hall mein records office matlab EC2 par khud database chalana: OS patching, database ka naya version, backup, aur failover, sab aapka kaam. Landlord ka chalaya office Amazon RDS hai, Relational Database Service, yaani ek managed service. RDS mein AWS hardware, operating system, database software ki installation aur patching, automatic backups aur failover sambhalta hai. Aap tables aur indexes, queries, settings, aur kaun database tak pahunch sakta hai, ye sambhalte ho. Engine aap chunte ho: PostgreSQL, MySQL, MariaDB, Oracle, SQL Server, Db2, aur AWS ka apna Aurora. Ek zaroori baat: database host mein aap SSH nahi kar sakte. Isliye "managed" ka matlab hai ki aap aaraam paate ho, aur badle mein kuch control chhodte ho. Ye Session 8 ke shared responsibility model ka hi naya roop hai. Naam-plate endpoint hai, aur darwaze ki checklist ek ek setting. Sab ab detail mein.

## Instance, Storage aur Settings

Database banate waqt kuch faisle lene hain. Engine aur uska version. Instance class, jaise db.t4g.micro, jo CPU aur RAM tay karti hai, bilkul Session 10 ke instance type ki tarah. Storage ka type aur size: storage badh sakta hai par ghata nahi sakte, aur aap storage autoscaling ki upar ki seema rakh sakte ho. Subnet group: wo list jisme batate hain ki database kin subnets mein rahega, aur usme kam se kam do AZs ke subnets chahiye. Parameter group: database ke settings ka set, jaise connection ki seema. Aur ek template: free tier, dev ya production, jo kai default badal deta hai. Free tier ki shartein badalti rehti hain, to live page dekhna.

## Endpoint: Naam, IP Nahi

RDS aapko ek endpoint deta hai: ek lamba DNS naam, jaise atithi-db.abc123.ap-south-1.rds.amazonaws.com. Application usi naam se judti hai, IP se kabhi nahi. Wajah: jab standby aage aata hai, ya jab database badal kar naya bana liya jaata hai, tab peeche ka IP badal sakta hai, par naam wahi rehta hai. Aur ek jaal: snapshot se naya database restore karoge, to endpoint naya hoga, aur application ka naam badalna padega. Port bhi engine ke hisaab se alag hai: PostgreSQL ka 5432, MySQL ka 3306. Yahi port security group ke rule mein bhi jaayega.

## Pehle Se Soch Lo: Public Nahi, Delete Protection On

Banane se pehle ek chhoti checklist. Public access: No. Database ka security group sirf booking instances ke security group ko us port par andar aane de. Encryption on, kyunki wo baad mein on nahi ki jaa sakti: ek bina encryption wale database ko encrypt karna ho to snapshot ki copy encryption ke saath banao aur usse restore karo. Deletion protection on, taaki ek galat click database ko hamesha ke liye na hata de. Aur backup ka retention zero nahi. Zero ka matlab: automatic copy band. Ye sab shuru mein ek jaisa rakhne ki aadat hai, taaki baad mein "kisi ne production mein galat setting chhodi thi" wali kahani na bane.

## Lab: Pehla RDS Database

Lab. Console mein Create database, Standard create, PostgreSQL. Template free tier ya dev-test, instance class db.t4g.micro. Master username rakho, aur password ke liye option chuno ki Secrets Manager use manage kare, taaki password aapke notes mein na ho. Public access No. Ek naya security group db-sg banao jisme port 5432 sirf Session 11 ke booking-sg se allow ho. Database banne mein kuch minute lagte hain. Ye intezaar karte hue dekho ki Connectivity tab mein endpoint aur port likhe hain. Aur dhyaan: chalta database ghante ke hisaab se bill banata hai, isliye lab khatam hone par delete karna aur final snapshot ka option dekh lena.

## Recap aur Bridge

Recap: RDS kya sambhalta hai, kya aap, aur banane se pehle ki checklist. Ab uski sabse badi taakat: ek galat DELETE ke baad wapas lautna. Kahaani mein agla kadam: raat ki copy, har line ka logbook, doosre campus mein standby ledger, aur padhne ke liye photocopies.

---

# EPISODE 3: Backups, PITR, Multi-AZ aur Read Replicas

## Ek Galat Line, Poora Ledger Khaali (sirf kahaani)

Ek raat ek clerk ne galti se ek aisi line likhi jisne bookings ka poora ledger khaali kar diya. Ab kya? Records office do cheezein rakhta hai: har raat ledger ki ek copy, aur do copies ke beech likhi gayi har line ka logbook. In dono se ledger ko kisi bhi pal par wapas laaya ja sakta hai, galti se ek minute pehle tak. Bas do baatein: sabse taaza pal hamesha abhi se kuch minute peeche hota hai, aur wapas laaya hua ledger ek naye office mein khulta hai, nayi naam-plate ke saath. Purana office waisa hi rehta hai. Phir campus girne ka darr. Isliye doosre campus mein ek standby ledger, jisme har line usi pal likhi jaati hai. Main campus ki bijli gayi, to standby kuch minute mein aage aa jaata hai, aur naam-plate wahi rehti hai. Par aam dino mein koi standby se padhta nahi. Aur jab manager ki reports bahut padhne lagein, to ledger ki photocopies banti hain, jo kuch second peeche chalti hain, aur saara padhne ka kaam unpar chala jaata hai. Ab asli naam.

## Ab Asli Naam: Automated Backup aur PITR

Galat line DELETE FROM bookings; thi, bina WHERE ke. RDS ek automated backup rakhta hai: roz ek snapshot, aur uske beech ke saare badlaav ka transaction log. Retention aap ek se paintees din tak rakh sakte ho. Isse point-in-time recovery, PITR, milta hai: us window ke andar kisi bhi second par database wapas laao. Do dhyaan ki baatein. Ek, latest restorable time hamesha abhi se kuch minute peeche hota hai. Do, restore hamesha ek naya DB instance banata hai, naye endpoint ke saath. Purana wahi rehta hai, jab tak aap use khud na hata do. Manual snapshot alag cheez hai: wo aap delete karoge tab tak rehta hai, bilkul Session 10 ke EBS snapshot jaisa. Aur backup sirf "hai" kehne se kaam nahi chalta, uska restore bhi kabhi try kiya hona chahiye. Standby ledger Multi-AZ hai aur photocopies read replicas. Dono is episode mein aage.

## Recovery ka Asli Kram

Galti ke baad hadbadi mein restore dabana sabse aam galti hai. Ek runbook rakho. Ek, pehle jo likh rahe hain unhe rok do, taaki naya data na bigde. Do, galti ka samay note karo, jaise logs se. Teen, usse thoda pehle ka samay chun kar naye instance mein restore karo. Chaar, naye mein check karo ki bookings ki lines hain. Phir ya to khoyi hui lines purane mein copy kar do, ya application ko naye endpoint par laga do. Paanch, likh lo ki galti kyun hui, aur agli baar BEGIN ke bina production mein DELETE na chalane ka rule bana lo. Ye Session 5 ke troubleshooting method jaisa hai: pehle samjho, phir badlo.

## Multi-AZ: Doosre AZ mein Standby

Ab AZ girne ka sawaal. Multi-AZ matlab: database ki ek exact copy doosre AZ mein, jisme har write saath saath likha jaata hai, yaani synchronous replication. Primary kharab ho jaaye, ya us AZ mein problem aaye, to RDS khud standby ko primary bana deta hai. Endpoint ka naam wahi rehta hai, aur aam taur par kuch hi minute mein kaam wapas chalta hai. Dhyaan: standby aap ke normal reads ke liye nahi hai. Wo sirf tab hai jab zaroorat pade. Isliye Multi-AZ availability ke liye hai, speed ke liye nahi. Isme standby instance ka bhi paisa lagta hai.

## Read Replica

Read replica alag cheez hai. Wo database ki ek copy hai, jo kuch second peeche rehti hai, kyunki replication asynchronous hoti hai. Isse reports, analytics aur manager ki dashboard padhne ka kaam replica par chala jaata hai, aur primary par booking likhne ka bojh kam rehta hai. Ye availability ka vaada nahi karti. Zaroorat padne par ek replica ko promote karke apna alag primary banaya ja sakta hai, par ye haath se hota hai. Kuch engines mein replica doosre region mein bhi rakh sakte ho. Seedha rule: AZ ya instance girne ka darr hai to Multi-AZ. Padhne ka bojh bahut hai to read replica. Dono ek hi cheez nahi, aur bahut jagah dono saath chalte hain.

## Lab: Snapshot, Restore aur Tulna

Is lab ka ticket, ATITHI-013. Mrs. Mehta kehti hain: "Koi booking kabhi gum nahi honi chahiye, galti se bhi nahi." Done when: database private ho aur public se na khule, saat din ka backup ho, deletion protection delete ko roke, aur snapshot se restore karne par purana data wapas mile. Lab. Database mein tab tak kuch bookings daalo. Phir Actions mein jaakar ek manual snapshot lo, atithi-lab-snap. Us snapshot se ek naya instance restore karo, naam atithi-restored. Dono endpoints par SELECT COUNT(*) FROM bookings; chalao, aur dekho ki dono mein wahi ginti hai, par endpoint alag hain. Ab Modify screen par jaao aur dekho ki Multi-AZ aur read replica kahan se on hote hain. Mehnge options hain, isliye sirf padho, apply mat karo. Aakhir mein safai: atithi-restored ko hata do, original ko final snapshot ke saath hata do, aur snapshots ko bhi, kyunki wo bina instance ke bhi paisa lete hain.

## Recap aur Bridge

Recap: PITR galti ke liye, Multi-AZ failover ke liye, read replica padhne ke liye. Restore hamesha naya instance. Ab database ko surakshit rakhna, aur application se judna. Kahaani mein agla kadam: sadak ki taraf khula records office.

---

# EPISODE 4: Security aur Connect Karna

## Khula Records Office (sirf kahaani)

Ek records office ka darwaza sadak ki taraf khula, aur clerk ka password "admin123". Anjaan log kuch hi ghanton mein use dhoondh lete hain. Records office mein sabse sensitive jaankari hai: guests ke naam, phone number, tareekhein. Isliye suraksha ek tale se nahi, kai paraton mein. Office aise passages mein jo sirf andar le jaate hain. Uska guard sirf unhe andar aane de jinhe booking halls ke guard ne bheja. Almariyon par tala. Har baat-cheet sealed envelope mein. Password ek tijori mein, aur booking hall use apna duty badge dikha kar maangta hai. Office ke counters bhi gine-chune hain: har guest ke liye naya counter khologe to counters khatam. Isliye ek queue manager kuch counters khule rakhta hai aur baari baari deta hai. Aur ek chaalaak guest apne naam ki jagah "; DROP TABLE" likh deta hai. Jo clerk naam ko seedha instruction mein jod deta hai, wo dhokha kha jaata hai. Ab asli naam.

## Ab Asli Naam: Network aur Security Group Chain

Internet par khula database, aur uska password saral: scanners ye kuch hi ghanton mein dhoondh lete hain. Session 11 ki security group chain yahan dobara kaam aati hai. Database ka security group port 5432 sirf booking-sg se allow kare, kisi IP ki list se nahi. Isse booking instances badho ya ghatao, rule apne aap kaam karta rahega. Database ko private subnets wale subnet group mein rakho, jaisa hum Session 14 mein banayenge, taaki uske liye internet se koi raasta ho hi nahi. Laptop se kaam karna ho to bastion ya Session Manager se jaao, public access se nahi. Aur ek pakki aadat: wo purane tutorials jisme sab ke liye 0.0.0.0/0 kholne ko kaha jaata hai, unhe kabhi follow mat karo. Tala encryption hai, tijori Secrets Manager, counters connection limit, aur chaalaak naam SQL injection. Baaki ab detail mein.

## Encryption aur Secrets

Teen aur parton. Ek, encryption at rest: database ka storage KMS key se encrypt, jo creation ke samay hi on hota hai. Do, in transit: connection par TLS, aur database ko aisa bana sakte ho ki bina TLS ke connection na le. Teen, secrets. Password code mein ya git mein nahi, Secrets Manager mein, aur booking instance apne IAM role, yaani Session 9 ke instance profile, se use maangta hai. Isse password kisi file mein baitha hi nahi, aur use ghumaya, yaani rotate, ja sakta hai. Secrets Manager ka bhi alag chhota kharcha hai, jo live pricing page par hai. Aur database ke andar bhi least privilege: application ke liye alag user, jise sirf zaroori tables par ijaazat ho.

## Connection Pool aur Limits

Ek database ek saath sirf kuch hi connections sambhal sakta hai, aur ye seema instance class se judi hoti hai. Agar har request par naya connection khole, to wo seema jaldi toot sakti hai, aur "too many connections" aata hai. Isliye application ek pool rakhti hai: kuch connections pehle se khule, jinhe requests baari baari use karti hain. Agar bahut saare chhote functions, jaise Lambda jo hum Session 15 mein dekhenge, ek saath chalte hain, to har ek apna connection kholti hai. Tab RDS Proxy jaisi service beech mein pool ka kaam karti hai. Aur ek aur aadat: sawal ko hamesha parameter ke saath bhejo, jodkar nahi. Text jodne se SQL injection hota hai, jisme koi guest ke naam mein ; DROP TABLE likh kar database bigaad sakta hai.

## Connect Nahi Ho Raha? Teen Sawaal

Jab connection nahi bana, to Session 5 ka troubleshooting method yaad karo: error ka shabd padho. Timeout ka matlab aksar raaste mein security group ya route hai: nc -vz ENDPOINT 5432 chalao, aur check karo ki database ke security group mein booking instances ka group hai ya nahi. Connection refused matlab ya to galat port ya database abhi tayyar nahi. "Password authentication failed" matlab user ya password galat, ya Secrets Manager ka naya password abhi application tak nahi pahunchaya. "Database does not exist" matlab database ka naam galat likha, jo instance ke naam se alag hota hai. Har ek ka ilaaj alag hai, isliye pehle shabd padho, phir kuch badlo.

## Lab: EC2 se RDS tak

Lab. Session 11 ke booking instance mein SSH karo. sudo apt install -y postgresql-client. Phir psql -h YOUR-RDS-ENDPOINT -U atithi_admin -d postgres. Password Secrets Manager se aws secretsmanager get-secret-value --secret-id YOUR-SECRET --query SecretString --output text se lo, aur check karo ki instance ke role ko ye padhne ki ijaazat hai. Connect hone par Episode 1 ke teen tables banao, par Postgres mein id INTEGER PRIMARY KEY apne aap number nahi deta: id SERIAL PRIMARY KEY likho, warna insert null value in column "id" ka error deta hai. Phir ek SELECT. Ab Python mein psycopg2 se wahi query chalao: password os.environ["DB_PASSWORD"] se aaye, aur insert mein %s parameter ho, text jodna nahi. Agar timeout aaye to pichhle scene ka nuskha chalao. Ab handover note likho: kya banaya, endpoint aur password kahan se milta hai, kitna kharcha, kaise undo karte hain, aur known gaps. Yahan gaps ye hain: Multi-AZ aur read replica nahi lagaye, aur CLI se bana database default mein encrypted nahi tha. Aakhir mein safai: database aur lab ke snapshots delete.

## Recap aur Bridge

Recap: RDS ka poora safar: tables, backup, standby aur suraksha. Ab ek sawaal baki hai jo humne baar baar taala: "private subnet", "security group chain", "route", ye sab asli mein banta kaise hai? Agle session mein hum apna network khud banayenge: VPC, cloud networking ka dil. Kahaani mein agla kadam: Atithi ke halls ko jodne wale private passages.
