# 🎙️ 02a: TELEPROMPTER / READ-ALOUD SCRIPT: SESSION-10_aws-ec2-storage-and-scaling

*Extracted word-for-word from `02_script.md` by `tools/teleprompter/extract.py` (voiceover prose only; [VISUAL] directives, code fences and metadata removed; markdown stripped). If you edit spoken text, edit the script first, then re-run extraction. `teleprompter/` videos are built from this file.*

**Spoken words:** ~3,097 · **Episodes:** 4

---

# EPISODE 1: Instance Types aur EBS

## Galat Size ka Hall (sirf kahaani)

Pichhle do sessions mein Atithi ne apna pehla hall book kiya aur staff ki permissions tay ki. Par hall ka size kaise chuna? Chhota liya to festival ke din guests sadak par. Bada liya to har mahine bhaari kiraya, aur guest sirf ek. Size anumaan se nahi, meter se tay hota hai: do hafte se meter aath percent dikha raha hai, to hall shayad bahut bada hai. Hall sirf size se nahi, kaam se bhi chuna jaata hai: aam hall, bahut saari working teams wala, lambi tables wala, tez local shelves wala, ya khaas hardware wala. Aur saaman kahan rakhein? Do raaste hain. Ek storeroom, jo corridor se hall se juda hai, usi campus mein. Hall chhod diya, tab bhi storeroom bacha rehta hai, aur use usi campus ke kisi doosre hall se joda ja sakta hai. Doosra, hall ki deewar mein bani almari, jo tez hai, par hall band hote hi khaali. Kaam ka saaman kabhi deewar ki almari mein mat rakho. Ab asli naam.

## Ab Asli Naam: Instance Families, EBS aur Instance Store

Hall ka size aur kaam instance type hai. Session 8 mein humne t3.micro ka naam ek line mein padha tha. Pehla akshar family batata hai. General purpose, jaise t aur m, sab kaamon ke liye. Compute optimised, c, jab CPU ka kaam zyada ho. Memory optimised, r, jab bahut RAM chahiye, jaise ek bade in-memory cache ke liye. Storage optimised, i, bahut tez local storage ke liye. Aur g aur p GPU wali families hain, jo machine learning ke liye hain. t family sasti hoti hai, aur jab kabhi tez kaam aaye to kuch der ke liye burst karti hai. Chhote web apps ke liye wo achhi hai. Rule: pehle chhota lo, monitor karo, aur zaroorat ho to badhao. Instance type badalne ke liye instance ko stop karna padta hai. Storeroom EBS hai, Elastic Block Store: ek network se judi volume. Instance terminate ho jaye, tab bhi uska data bach sakta hai, aur use kisi doosre instance se joda ja sakta hai, par usi Availability Zone mein. Deewar ki almari instance store hai: instance ke host par laga local storage. Instance stop ya terminate hua, to uska data gaya. EBS ke prakaar: gp3 aam general-purpose SSD, aam taur par pehli pasand. io2 bahut tez, database ke liye. Aur st1 aur sc1 sasti HDD, bade sequential data ke liye. Ek yaad: EBS volume ka sirf size nahi, speed ka bhi paisa lagta hai, isliye zaroorat se zyada mat maango.

## Naya Volume Kaam Laayak: Session 05B ki Yaad

Jo Session 5B mein bhaari mehnat se seekha tha, wo yahan ek kaam ki cheez bana. Naya EBS volume bhi shuru mein ek khaali disk hai. lsblk se dekho, wo nvme1n1 jaisa dikhega. Cloud par aap aksar poori disk par seedha file system banate ho, to partition ka kadam chhod dete ho. Seedha mkfs, phir mount. Aur wahi /etc/fstab: UUID=... /data ext4 defaults,nofail 0 2. Yahan ek chhota lafz nofail naya hai. Cloud mein volume kabhi kabhi attach hi nahi hota, aur bina nofail ke instance boot par atak sakta hai. nofail kehta hai: ye volume mount na ho to bhi boot poora karo. LVM bhi yahan chalta hai, par EBS ki apni lacheelapan ke saath, jo hum aage dekhenge.

## Sahi Size ka Saboot: CloudWatch aur Right-Sizing

Size sahi hai ya nahi, ye anumaan se nahi, metrics se pata chalta hai. CloudWatch ek instance ka CPU, network aur disk ka graph dikhata hai. Do hafte se CPU aath percent par chal raha hai? To instance shayad bahut bada hai. Aur t family ke instance ke liye ek aur metric: CPU credit balance. t family kam kaam mein credits jodti hai aur tez kaam mein kharch karti hai. Credits zero ho gaye to instance ka CPU seemit kar diya jaata hai, aur site bina kisi error ke sust ho jaati hai. Ye ek aam raaz hai ki "site slow kyun" ka jawab. AWS ek optimizer service, Compute Optimizer, bhi deti hai jo metrics dekh kar size ka sujhav deti hai. EBS par bhi yahi soch lagao: purana gp2 type aksar usi size ke liye gp3 se mehnga padta hai, isliye naye volume gp3 lo.

## Lab: Volume Lagao, Format Karo, Mount Karo

Lab. Instance ke AZ mein ek 8 GB gp3 volume banao. Same AZ ka dhyaan rakho, warna attach hi nahi hoga. Phir Actions, Attach volume. SSH karke lsblk chalao, naya device dikhega, jaise nvme1n1. Pehle sudo blkid /dev/nvme1n1 chalao: khaali aaya to disk saaf hai. Tabhi sudo mkfs -t ext4 /dev/nvme1n1. Ye command us device ka sab kuch mita deti hai, isliye naam do baar padho. Phir sudo mkdir /data aur sudo mount /dev/nvme1n1 /data. df -h /data mein ab alag disk hai. Ab pakka karo: sudo blkid se UUID nikalo, /etc/fstab mein nofail ke saath line jodo, sudo umount /data, aur sudo mount -a. Agar ye chal gaya to reboot par bhi chalega. Amazon Linux mein default file system xfs hota hai, wahi commands, bas mkfs.xfs.

Is session ka ticket, ATITHI-010. Mrs. Mehta kehti hain: "Koi booking kabhi gum nahi honi chahiye, aur sale ke din servers apne aap badh jaayein." Done when: volume ek AZ ka ho aur galat zone mein attach na ho, format aur mount reboot ke baad bhi rahe, snapshot se volume wapas aaye, AMI se naya instance bane, aur ek instance hatane par Auto Scaling replacement laaye. Ant mein handover note likhna: AMI hatao to snapshot alag se delete karna padta hai, nahi to paisa chalta rehta hai.

## Recap aur Bridge

Recap: instance families, EBS aur instance store, aur Session 5B ke commands cloud volume par. Ab do sawaal: volume ka data kharab ho jaye to? Aur instance ka public IP baar baar kyun badalta hai? Agle episode mein. Kahaani mein agla kadam: storeroom ki photograph, aur ek pakka address.

---

# EPISODE 2: Snapshot aur Elastic IP

## Photograph aur Pakka Address (sirf kahaani)

Storeroom ki shelves toot gayi, ya kisi ne galti se sab khaali kar diya. Sabse bura sapna. Iska ilaaj hai storeroom ki photograph. Landlord apni vault mein photographs rakhta hai. Pehli photograph sab kuch dikhati hai. Uske baad ki har photograph sirf wahi dikhati hai jo badla, isliye wo sasti padti hain. Kisi bhi photograph se ek naya storeroom kisi bhi campus mein ban sakta hai, aur photographs ki copy doosre sheher bhi bheji ja sakti hai, agar poora sheher hi mushkil mein aa jaaye. Asli photograph wahi hai jisse kabhi storeroom wapas bana kar dekha gaya ho. Ab hall ka address. Har hall ka ek andar wala number hai. Sadak wala address har baar hall dobara khulne par badal sakta hai. Agar address pakka chahiye, to ek khuda hua address plate lo: Atithi ka apna, jise ek hall se utha kar doosre par lagaya ja sakta hai. Par jo plate kisi hall par nahi laga, uska bhi kiraya chalta hai. Ab asli naam.

## Ab Asli Naam: Snapshot aur Elastic IP

Photograph EBS snapshot hai: volume ki ek point-in-time copy, jise AWS sambhal kar rakhta hai. Pehla snapshot poora volume copy karta hai. Uske baad ke sirf wahi blocks rakhte hain jo badle, isliye wo incremental hain aur saste padte hain. Snapshot se naya volume kisi bhi AZ mein banaya ja sakta hai, aur snapshot ko doosre Region mein copy bhi kiya ja sakta hai, disaster recovery ke liye. Ek chhoti baat: snapshot se bana volume pehli baar kuch dheema padh sakta hai, kyunki uska data peeche se laya ja raha hota hai. Aur snapshot ko encrypt karna ho to volume pehle se encrypted rakho. Regular snapshots ke liye har baar haath se click nahi karte: Data Lifecycle Manager ya AWS Backup unhe schedule par chalate hain, bilkul cron ki tarah. Ab address. Har instance ko ek private IP milta hai, jo VPC ke andar kaam karta hai. Internet ke liye ek public IP, jo stop aur start ke baad badal sakta hai. Pakka address chahiye to Elastic IP: ek static public IP jo aapke account ka hai, aur jise aap ek instance se doosre par move kar sakte ho. Par jo Elastic IP kisi instance se juda nahi, usse bhi paise lagte hain, aur ab public IPv4 par aam taur par charge lagta hai. Aur asli production mein aap seedha IP par bharosa nahi karte. Aap ek naam par bharosa karte ho, DNS, aur uske peeche ek load balancer. Wo sab hum agle session mein dekhenge.

## Volume Bada Karna, Bina Instance Roke

Session 5B mein LVM se LV bada karne ki baat hui thi. EBS ki apni ek taakat hai: volume ko bina instance roke bada kiya ja sakta hai. Console mein volume chuno, Modify volume, aur size 8 se 12 GB. Par ye sirf volume bada karta hai, file system nahi. lsblk mein 12G dikhega, par df -h /data ab bhi 8G. Wahi sabak jo LVM mein tha: pehle volume, phir file system. ext4 par sudo resize2fs /dev/nvme1n1, xfs par sudo xfs_growfs /data. Do seemaayein yaad rakho. Volume sirf badhta hai, ghatta nahi, aur ek badlaav ke baad doosre ke liye kuch ghante rukna padta hai. Isliye size ka andaaza lagakar, thoda bada lo, par bahut bada nahi.

## Lab: Snapshot se Restore

Lab. /data mein ek file banao: echo "important" | sudo tee /data/note.txt. Volume ka snapshot lo aur uske Completed hone ka intezaar karo. Snapshot se ek naya volume banao, usi AZ mein, instance se attach karo, aur sudo mkdir /restore, sudo mount /dev/nvme2n1 /restore. Device ka naam lsblk se dekhna, ye aapke setup mein alag ho sakta hai. cat /restore/note.txt: file wapas aa gayi. Ye aapka restore test hai. Asli backup wahi hota hai jiska restore test kiya gaya ho. Aur ab safai: extra volume detach karke delete karo, snapshot delete karo, fstab ki wo line bhi hatao jo ab kisi kaam ki nahi.

## Recap aur Bridge

Recap: snapshot, restore test, volume bada karna, aur IP ke prakaar. Ab ek badi soch: agar aapko ek jaisa instance baar baar chahiye, to? Custom AMI. Kahaani mein agla kadam: ek set-up hall ki photocopy.

---

# EPISODE 3: Custom AMI

## Bees Ek Jaise Halls (sirf kahaani)

Festival season ke liye Atithi ko bees ek jaise halls chahiye: wahi event company, wahi front-of-house, wahi booking page. Har hall haath se set up karoge? Nahi. Ek hall ko ek baar poori tarah set up karo, phir uski photocopy kit banao, aur us kit se jitne chahiye utne halls kholo. Yahi wo rule hai jo Session 0 mein bataya tha: is duniya mein set-up hall ki photocopy ho sakti hai. Kit ke andar teen cheezein hain: hall ke storeroom ki photograph, kaun ye kit use kar sakta hai, aur kaun se storeroom kahan judenge. Kit sirf usi sheher mein chalti hai, doosre sheher ke liye uski copy bhejni padti hai. Photocopy se pehle hall ko saaf karo: koi chhooti chaabi, password wala kaagaz ya purani logbook har copy mein chali jaayegi. Aur ek santulan: jo cheez dheere lagti hai aur kam badalti hai, wo kit mein pakao. Jo roz badalti hai, wo har hall ki pehli opening par parchi se batao. Ab asli naam.

## Ab Asli Naam: Custom AMI Andar se

Photocopy kit custom AMI hai. AMI ke andar teen cheezein hoti hain: root volume ka snapshot, launch permissions, aur block device mapping, yaani kaun si disk kahan lagegi. Aap AWS ke diye hue AMI se shuru kar sakte ho, jaise Ubuntu ya Amazon Linux. Ya apna AMI bana sakte ho, jisme aapka software pehle se laga ho. Fayda: instance jaldi chalu hota hai aur har baar ek jaisa. Nuksaan: AMI purana ho sakta hai. Security patch ke saath use dobara banana padta hai. Aur AMI Region ke andar hota hai, doosre Region mein use copy karna padta hai. AMI kisi doosre account ke saath share bhi ho sakta hai, par kuch bhi share karne se pehle uske andar ke secrets zaroor dekh lo.

## Golden AMI vs User Data

Do raaste hain. Golden image: sab kuch AMI mein pehle se, instance turant taiyaar, par har badlaav par naya AMI. Ya base AMI aur user data: lacheela, par har instance ke start par install hone mein samay lagta hai. Sabse achha beech ka raasta: jo cheez dheere install hoti hai aur kam badalti hai, jaise runtime ya monitoring agent, use AMI mein pakao. Jo cheez roz badalti hai, jaise booking site ka naya version ya settings, use start par ya deploy ke waqt lagao. Aage hum ye kaam automate karna seekhenge, jaise Jenkins ke pipeline se naya AMI banana, ya Docker se poora kaam badal dena.

## AMI Banane se Pehle Safai

AMI banane se pehle instance ko saaf karo, warna jo bhi usme hai, wo har naye instance mein jayega. Dekho: koi .env ya password wali file to nahi? Bash history mein koi secret to nahi? Kisi ki SSH key authorized_keys mein to nahi chhut gayi? Logs bhare hue to nahi? Image banate waqt console ek option deta hai: reboot na karna. Default mein instance ek baar reboot hota hai, taaki file system ek consistent haalat mein image mein jaaye. No reboot se downtime nahi, par data adhura ho sakta hai. Production ke liye aksar ek alag build instance se AMI banta hai, jise baad mein hata diya jaata hai.

## Lab: Apna AMI Banao

Lab. Ek instance par nginx lagao aur /var/www/html/index.html mein Atithi ka booking page rakho. Instance chuno, Actions, Image and templates, Create image, naam atithi-web-v1. Kuch minute mein AMI taiyaar. Ab "My AMIs" se ek naya instance launch karo, user data bilkul khaali. Browser mein uska public address kholo: Atithi ka page pehle se chalu hai. Ab dhyaan: kaam ke baad AMI ko Deregister karo, aur uske peeche bana snapshot alag se Delete karo. Deregister se snapshot apne aap nahi jaata, aur wahi storage ka kiraya chalta rehta hai. Aur ek aadat: AMI ke naam mein version rakho, jaise -v1, taaki baad mein pata rahe kaun sa kab ka hai.

## Recap aur Bridge

Recap: custom AMI, golden image aur user data ka santulan, saaf image aur safai. Ab asli sawaal: load badhne par kai instances kaise chalayein, aur wo apne aap kaise bane aur hatein? Auto Scaling. Kahaani mein agla kadam: festival season, aur apne aap book hote halls.

---

# EPISODE 4: Auto Scaling

## Festival Season (sirf kahaani)

Session 1 ki sale wali kahaani yaad hai? Is baar Atithi ke saamne festival season hai. Do raaste hain. Ek hi hall ko bada karte jao: par ek seema hai, aur bada karne ke liye hall band karna padta hai. Ya ek jaise kai halls book karo: seema kam, aur ek hall bimar ho to baaki chalte rehte hain. Par tab koi hall apni yaad mein guest ki kahaani nahi rakh sakta; bookings records office mein, photos warehouse mein. Landlord ek intezaam deta hai: aap booking ka ek nuskha likho, aur teen number do: kam se kam kitne halls, abhi kitne, aur zyada se zyada kitne. Bheed badhti hai to naye halls apne aap book hote hain, ghatti hai to chhod diye jaate hain. Halls do campus mein baante jaate hain, aur bimar hall ki jagah naya aa jaata hai. Festival weekend pehle se pata hai, to shukravaar shaam se pehle hi halls badha do. Naye hall ko taiyaar hone mein kuch minute lagte hain, isliye use turant ginti mein nahi lete. Aur jab naya version aaye, to halls thode thode karke badlo, sab ek saath nahi. Ab asli naam.

## Ab Asli Naam: Scaling, Launch Template aur ASG

Ek hall ko bada karna vertical scaling hai: zyada CPU, zyada RAM. Isme ek seema hoti hai, aur aksar instance ko restart karna padta hai. Zyada halls jodna horizontal scaling hai: seema kam, aur ek instance girne par baaki chalte rehte hain. Par app ko stateless banana padta hai: booking ka data database mein, photos S3 mein, aur instance mein sirf kaam. Cloud ka sabse mazboot raasta horizontal scaling hai, aur Auto Scaling Group uska automation hai. Vertical bhi kabhi kabhi theek hai, jaise ek database ke liye. Booking ka nuskha launch template hai, teen number min, desired aur max, do campus do AZs ke subnets, aur halls ko thoda-thoda badalna instance refresh. Ab har ek detail mein.

## Launch Template aur Auto Scaling Group

Launch template ek template hai: kaun sa AMI, kaun sa instance type, kaun sa key pair, kaun sa security group, kaun sa IAM role, aur user data. Auto Scaling Group, yaani ASG, isi template se instances banata hai. Aap teen number batate ho: minimum, desired aur maximum. Minimum se kam kabhi nahi, maximum se zyada kabhi nahi, aur desired abhi ka lakshya. Do ya zyada AZs ke subnets do, taaki ek AZ girne par bhi kaam chale. Sabse saral scaling policy target tracking hai: jaise "average CPU 50% ke aas paas rakho", aur ASG khud instances jodta aur hatata hai. Aur agar koi instance unhealthy ho jaye, to ASG use hata kar nayi bana deta hai. Ye self-healing hai.

## Peak Pehle se Pata Hai To Pehle se Taiyari

Target tracking tab chalta hai jab traffic aa chuka ho. Par Atithi ko festival ka weekend pehle se pata hai. Isliye ek aur tareeka hai: scheduled scaling, jisme aap kehte ho "shukravaar shaam se pehle minimum chaar kar do, aur somvaar ko wapas do". Dono ek saath chalte hain, ek pehle se taiyaar, doosra surprise ke liye. Do chhoti baatein jo pareshan karti hain. Ek, naye instance ko chalu hone aur page serve karne mein samay lagta hai. Isliye warm-up time dena padta hai, taaki wo tab tak CPU ke hisaab mein na ginay. Do, scale-out jaldi hota hai, par scale-in dheere, kyunki wapas kam karne mein jaldi karna khatarnaak hai. Isliye dashboard par instances turant kam hote nahi dikhenge.

## Naya AMI Sab Instances tak: Instance Refresh

Ab ek sawaal jo asli kaam mein roz aata hai: booking page ka naya version aaya, naya AMI bana. Ab bees chalte instances ko kaise badlein? Launch template ka naya version banao, jisme naya AMI ho. Phir ASG mein Instance refresh chalao. Wo purane instances ko kuch-kuch karke naye se badalta hai, aur aap batate ho ki kam se kam kitne percent instances hamesha healthy rahen, jaise nabbe, aur naye instance ko kitna warm-up samay milega. Isse users ko kabhi poori site band nahi dikhti. Ye wahi cheez hai jo hum aage rolling update ke naam se Kubernetes mein dobara dekhenge. Par yaad rakho, agar naya AMI kharab hai, to refresh usse saare instances tak le jaayega. Isliye pehle ek instance par test karo, ya refresh mein health check rakho jo galti par ruk jaaye.

## Lab: ASG aur Load Test

Lab. atithi-web-v1 AMI se ek launch template banao. Phir ek Auto Scaling Group: do alag AZs ke subnets, minimum 1, maximum 3, aur target tracking CPU 40%. Ek instance mein SSH karo, sudo apt install -y stress aur stress --cpu 2 --timeout 600. Ab Activity tab dekho. Jab CPU kuch minute tak 40% se upar rahega, to ek naya "Launching a new EC2 instance" dikhega. CPU ka graph Monitoring tab mein dekho. Aakhir mein ASG ke desired aur minimum ko 0 karo aur ASG delete karo, aur AMI aur uska snapshot bhi. Nahi to ASG instances banata hi rahega, aur aapka bill chalta rahega.

## Recap aur Bridge

Recap: vertical aur horizontal scaling, launch template, ASG, aur peak ke liye scheduled scaling. Par ek sawaal bacha hai: jab instances kai hon, to user ki request kis instance par jaye? Jawab: load balancer, agle session mein. Kahaani mein agla kadam: main gate ka marshal, jo guests ko sirf khule halls tak bhejta hai.
