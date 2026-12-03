# 🎙️ 02a: TELEPROMPTER / READ-ALOUD SCRIPT: SESSION-05B_linux-storage-web-server-and-security

*Extracted word-for-word from `02_script.md` by `tools/teleprompter/extract.py` (voiceover prose only; [VISUAL] directives, code fences and metadata removed; markdown stripped). If you edit spoken text, edit the script first, then re-run extraction. `teleprompter/` videos are built from this file.*

**Spoken words:** ~3,584 · **Episodes:** 4

---

# EPISODE 1: Nayi Disk se Kaam ki Jagah tak

## Jagah Khatm (sirf kahaani)

Pichhle session ke round mein ek line dikhi thi: saaman ki jagah lagbhag bhar chuki hai. Aaj wo poori bhar gayi. Team ek aur dibba rakhna chahti hai, aur jagah hi nahi. Atithi hall ke saath ek naya storeroom le leta hai. Par wo bilkul kachcha hai: na deewarein, na shelves, aur master almari ke kisi folder se juda bhi nahi, to team use dhoondh hi nahi sakti. Uspar saaman rakhne se pehle teen kaam karne padenge: deewarein khadi karna, shelving lagana, aur storeroom ko almari ke ek folder se jodna. Aur ek chauthi baat: ye jod har subah phir se lagna chahiye, isliye uska naam ek list mein likhna padega. Ek aur badlaav: is baar hall mein doosri event company ki team hai. Unka catalogue aur ek-do niyam alag hain, par kaam ka dhancha wahi. Ab asli naam.

## Ab Asli Naam: Disk, Partition, File System aur Mount

Bhari hui jagah ka matlab hai server ka "No space left on device". Kachcha storeroom ek nayi khaali disk hai. Deewarein partitions hain, shelving file system, aur almari ke folder se jodna mount hai. Har subah wali list /etc/fstab hai. Aur doosri event company Red Hat family ka distribution hai. Is session ke liye ek alag VM lo: Rocky Linux ya AlmaLinux, aur usme do khaali disks jodo, ek 5 GB aur ek 10 GB. Ab tak hum Ubuntu par the. Yahan package ka tool dnf hai, sudo wale group ka naam wheel hai, aur baaki sab wahi Linux hai. Raasta hamesha yahi hai: khaali disk, phir partition, phir file system, phir mount. lsblk disks aur unke partitions ka ped dikhata hai. sda par aapka system hai, sdb aur sdc abhi khaali hain. sudo blkid har hisse ka file system aur uska UUID batata hai, yaani uska pakka pehchaan number. Partition table ke do tareeke hain. MBR purana hai: chaar primary partitions tak, aur do terabyte tak ki disk. Zyada chahiye to chautha partition extended banta hai aur uske andar logical partitions. GPT naya hai: 128 partitions, aur badi disks. MBR ka tool fdisk hai, GPT ka gdisk, aur aaj ka fdisk dono samajhta hai.

## Lab: Partition, Format, Mount

Lab. sudo fdisk /dev/sdb kholo. Andar m saare options dikhata hai. n dabao naye partition ke liye, p primary ke liye, number aur pehla sector default rehne do, aur aakhri sector ki jagah +2G likho, yaani do GB ka hissa. w se likh kar bahar aao. Jab tak w nahi dabaya, disk par kuch nahi badla. sudo partprobe kernel ko batata hai ki partition table badal gayi hai, aur lsblk mein ab sdb1 dikhega. Ye hissa abhi kachcha hai. sudo mkfs.ext4 /dev/sdb1 uspar ext4 file system banata hai. Dhyaan se: mkfs us hisse ka purana sab kuch mita deta hai, isliye device ka naam do baar padho. Ab mount: sudo mkdir /data, phir sudo mount /dev/sdb1 /data. df -h /data mein nayi jagah dikh rahi hai. Par ye mount kachcha hai. Reboot ke baad ye gayab ho jayega.

Is session ka ticket, ATITHI-005B. Mrs. Mehta kehti hain: "Records badhte ja rahe hain, jagah kam padegi. Aur site ko ek doosre tarah ke Linux server par bhi chalana hai, bina site band kiye aur bina data khoye." Done when: galat fstab line mount -a par pakdi jaaye, logical volume file system ke saath bade, XFS ko shrink karne par inkaar dikhe, firewall ka permanent rule reload ke baad live ho, aur SELinux wali 403 label theek karke 200 ho. Ant mein handover note likhna: asli VM par kya chala aur kya nahi, dono likhna.

## /etc/fstab: Reboot ke Baad bhi Mount

Boot ke waqt system /etc/fstab padhta hai aur usme likhe har file system ko mount karta hai. Har line mein chhe khaane hote hain: device, mount point, file system ka type, options, aur aakhir mein do number, dump aur fsck ka order. Dono zero rakhna aam baat hai. Device ki jagah /dev/sdb1 likh sakte ho, par behtar hai UUID likhna, jo sudo blkid /dev/sdb1 se milta hai. Wajah: disk ka naam reboot par badal sakta hai, UUID nahi badalta. Line jodne ke baad seedha reboot mat karo. Pehle sudo umount /data, phir sudo mount -a, jo file ki har line ko abhi lagata hai. Error aaya to line galat hai, aur aapne use reboot se pehle pakad liya. Ye aadat zaroori hai, kyunki /etc/fstab ki ek galat line server ko boot hone se rok sakti hai.

## Lab: Swap

Session 5 mein swap dekha tha: disk par bani dheemi jagah, jahan kernel kam use hone wale memory pages bhej deta hai jab RAM bharne lage. Wo RAM se bahut dheema hai. Swap RAM ka badal nahi, bas ek safety hai. Lab: sudo fdisk /dev/sdb mein ek aur partition banao, +1G ka. Phir t dabao, partition number 2 chuno, aur type code 82 do, yaani Linux swap. w se likho aur sudo partprobe chalao. Ab yahan mkfs nahi chalta. Swap ka apna tool hai: sudo mkswap /dev/sdb2. Phir sudo swapon /dev/sdb2 use chalu karta hai, aur swapoff band. free -h mein swap ab ek GB badh gaya hai. Ise pakka karne ke liye /etc/fstab mein ek line: UUID, phir swap, swap, defaults, aur do zero. sudo swapon -a file ke saare swap chalu kar deta hai.

## Recap aur Bridge

Recap: nayi disk, partition, file system aur mount, /etc/fstab mein UUID, reboot se pehle mount -a, aur mkswap ke saath swapon. Par ek dikkat reh gayi. Partition ka size pakka hai. Kal /data bhar gaya to use bada kaise karoge? Iska jawab hai LVM, agle episode mein. Kahaani mein agla kadam: storeroom ki deewarein jo sarak sakti hain.

---

# EPISODE 2: LVM

## Sarakne Wali Deewarein (sirf kahaani)

Festival season aa raha hai, aur event ka stock gaadiyon mein bhar kar aa raha hai. Records wala hissa poora bhar gaya hai. Bagal wala hissa khaali pada hai, par beech ki deewar pakki hai. Ab socho ek naya intezaam. Storeroom ke saare tukde ek bade pool mein mila diye jaate hain, aur pool chhoti barabar tiles mein bant jaata hai. Us pool mein se hisse kaate jaate hain, aur unke beech ki deewarein sarakne wali hain. Records ka hissa bada karna ho to pool se kuch aur tiles de do, aur saaman shelves par hi rehta hai, kaam rukta nahi. Pool hi chhota pad jaaye to usme ek naya tukda jod do. Par ulta karna khatarnaak hai: deewar andar sarka di aur shelves wahin rahin, to saaman kuchal jaayega. Isliye pehle shelves chhoti, phir deewar, aur usse bhi pehle saaman ki copy. Aur ek tarah ki shelving aisi hai jo sirf badh sakti hai, kabhi chhoti nahi hoti. Ab asli naam.

## Ab Asli Naam: LVM: PV, VG, LV aur Extents

Pakki deewar normal partition hai: /data bhar gaya, disk par bagal mein jagah khaali hai, phir bhi use bada karna aasaan nahi. Sarakne wali deewarein LVM hain, Logical Volume Manager. Usme teen parat hain. Sabse neeche physical volume, PV: wo partitions ya poori disks jo aap LVM ko saunp dete ho. Beech mein volume group, VG: saare PV mil kar ek bada pool ban jaate hain. Sabse upar logical volume, LV: us pool mein se kaata gaya ek hissa. File system aur mount LV par lagta hai, bilkul normal partition ki tarah. Pool extents mein banta hai, aur ek extent ka default size 4 MB hai. LV bada karna ho to VG se kuch aur extents do. VG hi chhota pad jaye to usme ek naya PV jod do. Aur jo shelving sirf badhti hai, wo XFS hai.

## Lab: Pehla Logical Volume

Lab, doosri disk par. sudo fdisk /dev/sdc mein teen partitions banao, do do GB ke. Har ek ke liye t daba kar type 8e do, yaani Linux LVM. w aur partprobe. Abhi hum do partitions use karenge, teesra baad ke liye. Kadam ek: sudo pvcreate /dev/sdc1 /dev/sdc2 dono ko physical volume banata hai. sudo pvs se dekho. Kadam do: sudo vgcreate my_vg /dev/sdc1 /dev/sdc2 dono ko ek volume group mein jodta hai, jiska naam my_vg hai. sudo vgs mein lagbhag chaar GB ka VG dikhega. Kadam teen: sudo lvcreate -n my_lv1 -L 1G my_vg. -n naam hai, bada -L size hai, aur aakhir mein VG ka naam. Size ki jagah chhota -l do to aap extents ki ginti dete ho. sudo lvs se dekho. LV ka path hamesha /dev/ phir VG ka naam phir LV ka naam hota hai. Kadam chaar, wahi purana kaam: sudo mkfs.ext4 /dev/my_vg/my_lv1, sudo mkdir /events, /etc/fstab mein line, aur sudo mount -a. df -h /events mein ek GB ka LV taiyaar hai.

## Lab: LV Bada Karo, VG Bada Karo

Ab /events ko bada karte hain. sudo lvextend -r -L +1G /dev/my_vg/my_lv1 LV ko ek GB bada karta hai. Plus ka nishaan zaroori hai: +1G yaani ek GB aur, sirf 1G yaani kul size ek GB. Aur -r bahut kaam ka hai. LV bada hone se file system apne aap nahi badhta. -r dono kaam ek saath kar deta hai. Uske bina aapko khud karna padta: ext4 ke liye resize2fs aur device ka naam, XFS ke liye xfs_growfs aur mount point. df -h /events dekho: do GB, aur file system ek pal ke liye bhi unmount nahi hua. Ab VG: sudo pvcreate /dev/sdc3, phir sudo vgextend my_vg /dev/sdc3. sudo vgs mein VG do GB badh gaya. Cloud par yahi hoga: nayi disk jodo, VG mein milao, LV bada karo, aur application ko pata bhi nahi chalega.

## Chhota Karna aur Hatana: Sambhal Kar

Bada karna surakshit hai. Chhota karna nahi. Agar LV pehle chhota ho gaya aur file system ka data us hisse mein tha, to data jayega. Isliye order ulta hai: pehle file system chhota, phir LV. Aur usse bhi pehle backup. Kadam: sudo umount /events, phir sudo lvreduce -r -L 1G /dev/my_vg/my_lv1. Yahan -r phir wahi kaam karta hai: pehle file system ki jaanch, phir use chhota karna, phir LV. Yahan 1G kul naya size hai. Minus ke saath likho to utna ghatta hai. Phir sudo mount -a. Ek seema yaad rakho: XFS, jo Red Hat family ka default file system hai, sirf badh sakta hai, ghat nahi sakta. Chhota karna sirf ext4 par chalta hai. Aur jab LV ki zaroorat hi na rahe: use unmount karo, /etc/fstab se uski line hatao, phir sudo lvremove aur uska poora path. Line hatana mat bhoolna, warna agle boot par system ek aisa device mount karne jayega jo hai hi nahi, aur boot atak sakta hai.

## Recap aur Bridge

Recap: PV, VG aur LV. Bada karna aasaan, chhota karna sambhal kar, aur XFS kabhi chhota nahi hota. Ye sab aage cloud ke storage session mein kaam aayega, jahan cloud ki attachable disk par yahi commands chalengi. Ab server mein jagah hai. Agle episode mein Apache web server, aur Red Hat family ka firewall, firewalld. Kahaani mein agla kadam: guests ke liye front-of-house kholna, aur door guard ko ek naya darwaza sikhana.

---

# EPISODE 3: Apache aur firewalld

## Front-of-House aur Door Guard (sirf kahaani)

Hall mein ab jagah hai. Par guest jab public door par aata hai, to use kuch nahi milta, kyunki darwaza number 80 ke peeche koi baitha hi nahi. Guests ko event ke panne dikhane wala department front-of-house hai, aur use event team ka ek vardi-wala insaan chalata hai, jiska sirf yahi kaam hai. Aur darwaze par guard pehle se khada hai. Uske paas kai suraksha star hain: mehmaan kis raaste se aaya, uske hisaab se wo ek list lagata hai. Kuch star mein guard seedha keh deta hai, "maaf kijiye, ijaazat nahi". Kuch mein wo kuch bolta hi nahi, mehmaan wahin khada reh jaata hai. Aur guard ke paas do diary hain. Ek mein sirf aaj ke liye likha jaata hai. Doosri pakki diary hai, par usme likhi baat tab lagti hai jab guard use dobara padhta hai. Ab asli naam.

## Ab Asli Naam: Apache httpd aur firewalld Zones

Front-of-house web server hai. Session 4 mein humne nginx dekha tha. Aaj uska sabse purana saathi: Apache, jiska package aur service ka naam Red Hat family mein httpd hai. Usse chalane wala vardi-wala insaan apache naam ka system user hai. Door guard Red Hat family ka firewall hai, firewalld, aur usse baat firewall-cmd se hoti hai. Suraksha star zones hain. Ek zone ek network interface ya source address se juda hota hai, isliye traffic kahan se aaya, us hisaab se zone ke rules lagte hain. "Maaf kijiye" wala star block zone hai, aur chup rehne wala drop. Aaj ki diary runtime rules hain, aur pakki diary --permanent rules, jo --reload ke baad lagte hain.

## httpd: Install aur Uska Naksha

sudo dnf install -y httpd Apache install karta hai. sudo systemctl enable --now httpd use abhi chalata hai aur boot par bhi chalne ke liye set karta hai. curl -I localhost abhi 403 dega, kyunki /var/www/html mein koi page hi nahi; page rakhte hi 200 aayega. Ab Apache ka naksha yaad rakho. /etc/httpd iska ServerRoot hai. Main config /etc/httpd/conf/httpd.conf hai, aur conf.d folder ki har .conf file bhi padhi jaati hai. Users ko dikhne wale pages DocumentRoot mein rehte hain, jo default mein /var/www/html hai, aur pehla page index.html. Logs /var/log/httpd mein. Aur grep apache /etc/passwd chalao: ye wahi system user hai jiski baat Session 4 mein hui thi. apache login nahi karta, bas web server ke worker processes chalata hai. Ubuntu par isi software ka package apache2 hai aur user www-data.

## firewalld: Zones, Runtime aur Permanent

sudo firewall-cmd --get-zones bane-banaye zones dikhata hai, jaise public, home, trusted, block aur drop, aur --get-default-zone aam taur par public batata hai. --get-active-zones batata hai kaun sa interface kis zone mein hai. Zone rules ka ek set hai, jo tay karta hai kaun si services aur ports khule hain. Do zones ka farq yaad rakho. block mein aane wale packet ko reject kiya jaata hai, yaani bhejne wale ko mana ka jawab milta hai. drop mein packet chupchaap gira diya jaata hai, koi jawab nahi. sudo firewall-cmd --list-all current zone ki poori list dikhata hai, aur usme abhi ssh hai par http nahi. Ab do tarah ke rules. Bina --permanent ke likha rule turant lagta hai, par sirf runtime mein: reload ya reboot par chala jaata hai. --permanent ke saath likho to wo config mein save hota hai, par tab tak lagta nahi jab tak aap --reload na karo. Isliye dono saath chalte hain.

## Lab: Pehla Page Bahar tak

Lab. /var/www/html/index.html mein ek line likho: Atithi Hotels, swagat hai. curl localhost par page aa gaya. Ab apne laptop se curl http://VM_IP chalao. Jawab nahi aayega. Pichhle session ka order lagao: web server sun raha hai, andar se jawab aa raha hai, to teesra kadam, firewall. sudo firewall-cmd --add-service=http --permanent, phir sudo firewall-cmd --reload. --list-services mein ab http dikhega, aur laptop ke browser mein page khul jayega. Service ke naam ki jagah port number bhi de sakte ho: --add-port=8080/tcp. Aur kisi ek network ko alag zone mein daalna ho to --add-source ke saath uska address aur --zone. Jaise ek pareshaan karne wale subnet ko block zone mein.

## Lab: Pages Nayi Jagah, aur Ek Ajeeb Inkaar

Ab maan lo pages /var/www/html mein nahi, kisi nayi jagah par rakhne hain. sudo mkdir /web, aur usme ek naya index.html. Phir /etc/httpd/conf/httpd.conf mein do jagah badlaav: DocumentRoot ki line mein /web, aur uske neeche /var/www/html wale Directory block ka path bhi /web. sudo apachectl configtest se config jaancho, "Syntax OK" aana chahiye, phir sudo systemctl restart httpd. Ab curl -I localhost. Jawab: 403 Forbidden. Ajeeb hai. ls -ld /web dekho: permissions theek hain, sabko padhne ka haq hai. Phir bhi inkaar. Pehle tail /var/log/httpd/error_log dekho: agar usme "client denied by server configuration" likha hai to galti Apache ki apni config mein hai, jaise Directory wala block badalna reh gaya. Agar config theek hai, to permissions ke upar koi aur layer rok rahi hai.

## Recap aur Bridge

Recap: httpd ka naksha, DocumentRoot, firewalld ke zones, aur --permanent ke saath --reload ki aadat. Aur ek adhoora sawaal: permissions sahi hain, phir 403 kyun? Us doosri layer ka naam SELinux hai. Agle episode mein hum use samjhenge, aur band kiye bina theek karenge. Kahaani mein agla kadam: chaabi sahi hai, phir bhi ek doosra guard rokta hai, kyunki badge nahi mila.

---

# EPISODE 4: SELinux aur NAT

## Badge aur Dispatch Desk (sirf kahaani)

Event team ki suraksha mein do parat hain. Pehli parat taala aur chaabi hai, jo humne Session 4 mein lagayi thi. Doosri parat alag hai: har team member ki chhaati par ek badge hai, aur har folder par bhi ek badge. Ek doosra guard dono ko milata hai. Chaabi aapke paas ho, tab bhi badge na mile to andar nahi ja sakte, aur guard har inkaar apni diary mein likhta hai. Kuch log kehte hain, guard pareshan karta hai to use naukri se nikaal do. Sahi ilaaj hai folder ka sahi badge badge-register mein likhna, aur phir badge sach mein chipkana. Ab thoda bahar chalte hain. Atithi ke kai halls private passages se jude hain, aur unke number sirf andar chalte hain. Road ki taraf wale hall mein ek dispatch desk hai, jiska ek public address hai. Andar se jo chitthi bahar jaati hai, desk uspar bhejne wale ka pata mita kar apna public pata likh deta hai, aur apne register mein note kar leta hai ki asli bhejne wala kaun tha. Jawab desk par aata hai, aur desk use sahi hall tak pahuncha deta hai. Bahar wala andar ka number kabhi nahi dekhta. Aur usi desk par ek operator hai: bahar se koi ek tay darwaze par aaye, to wo use andar ke sahi hall tak bhej deta hai. Ab asli naam.

## Ab Asli Naam: SELinux: DAC, MAC, Teen Modes aur Label

Taala aur chaabi chmod aur chown wali permissions hain, jinhe DAC kehte hain, discretionary access control: file ka owner tay karta hai kaun kya karega. Doosra guard SELinux hai, Security-Enhanced Linux, jo MAC hai, mandatory access control: system ki ek policy tay karti hai, aur owner use badal nahi sakta. Dono parat paar karni padti hain. Badge SELinux label hai, aur guard ki diary audit log ke AVC denials. Dispatch desk masquerade hai aur operator port forwarding; dono is episode ke aakhir mein. SELinux ke teen modes hain. Enforcing: galat access ko rokta hai aur likhta hai. Permissive: rokta nahi, sirf likhta hai. Disabled: kuch nahi karta. getenforce current mode batata hai. Ab label dekhte hain. ls -ldZ /var/www/html mein bada Z label dikhata hai. Uske chaar hisse hain: user, role, type aur level. Roz ke kaam mein sirf teesra hissa dekhna hota hai, type. Yahan wo httpd_sys_content_t hai. ps -eZ | grep httpd dekho: web server ka process httpd_t type ka hai. Policy kehti hai: httpd_t wala process httpd_sys_content_t wali files padh sakta hai. Ab ls -ldZ /web: type default_t hai. Label alag hai, isliye inkaar.

## Lab: Band Mat Karo, Label Theek Karo

Lab. Pehle saboot. sudo ausearch -m AVC -ts recent SELinux ke taaza inkaar dikhata hai: denied, kisne maanga, httpd_t, aur kis par, default_t. Ab ek jaanch: sudo setenforce 0 mode ko permissive kar deta hai. curl -I localhost chalao, 200 aa gaya. To pakka ho gaya ki rokne wala SELinux hi tha. Ab turant sudo setenforce 1 se wapas enforcing karo. Internet par aapko salaah milegi ki SELinux band kar do. Ye galat hai: isse poori doosri parat chali jaati hai. Sahi ilaaj hai sahi label lagana. Do kadam. Pehla: sudo semanage fcontext -a -t httpd_sys_content_t aur phir quotes mein /web ka pattern, jo handout mein likha hai. Ye policy mein likhta hai ki /web aur uske andar ki har cheez ka label kya hona chahiye. Agar semanage na mile to policycoreutils-python-utils package install karo. Doosra kadam zaroori hai: sudo restorecon -Rv /web, jo us rule ke hisaab se label sach mein lagata hai. ls -ldZ /web mein ab httpd_sys_content_t hai, aur curl 200 deta hai, enforcing mode mein. Mode ko pakka badalna ho to /etc/selinux/config file hai, aur uske liye reboot lagta hai. Production par use enforcing hi rehne do.

## NAT: Masquerade

Aakhri topic, jo aage cloud mein bahut kaam aayega: NAT, network address translation. Private network ke addresses, jaise 172.25.1.1, internet par route nahi hote. Bahar ki duniya un par jawab nahi bhej sakti. To andar ki machine internet se baat kaise kare? Ek gateway machine ke paas ek public address hota hai. Andar se jo bhi packet bahar jaata hai, gateway uska source address badal kar apna public address likh deta hai, aur apni connection table mein note kar leta hai ki asli bhejne wala kaun tha. Jawab gateway par aata hai, aur wo use sahi machine tak pahuncha deta hai. Ise masquerade kehte hain. firewalld mein ye ek line hai: sudo firewall-cmd --add-masquerade --permanent, phir --reload. Bahar wala kabhi andar ka address nahi dekhta, aur khud se andar connection shuru bhi nahi kar sakta. Cloud ke networking session mein yahi kaam cloud provider ki ek managed service karegi, jiska naam NAT gateway hai.

## Lab: Port Forwarding aur Rich Rules

Masquerade andar se bahar ka raasta tha. Port forwarding ulta hai: bahar se aane wale connection ko andar sahi jagah bhejna. Gateway ek table dekhta hai: port 22 par aaye to pehli machine par, 80 par aaye to teesri par. Lab ek hi VM par: sudo firewall-cmd --add-forward-port=port=8080:proto=tcp:toport=80 --permanent, phir --reload. Ab laptop se curl http://VM_IP:8080 chalao. Aapne 8080 par request bheji, aur jawab port 80 par chal rahe Apache ne diya. Ye jaanch bahar se hi karna, kyunki ye rule sirf bahar se aane wale traffic par lagta hai, VM ke apne localhost par nahi. Usi command mein toaddr jod do to traffic kisi doosri machine par chala jaata hai, aur tab masquerade bhi chalu hona chahiye. Aur jab seedhe options kaafi na hon, to rich rules hain: poori sharton wala ek rule. Jaise, is ek address se aane wale SSH ko reject karo. Unka poora grammar man firewalld.richlanguage mein hai, aur ek namoona handout mein.

## Recap aur Bridge

Recap: SELinux ko band nahi karte, uska label theek karte hain: semanage fcontext aur restorecon. Masquerade andar se bahar ke liye ek public address, aur port forwarding bahar se andar ke liye. Is session ke saath aapka Linux server poora taiyaar hai: users, permissions, storage, web server, firewall aur SELinux. Par aapne dekha, har kaam ke liye kitni commands haath se chalani padin. Agle session mein hum inhe ek script mein likhna seekhenge. Yaani Bash scripting. Kahaani mein agla kadam: instruction desk par baar baar wahi baat bolne ki jagah, ek likhi hui parchi.
