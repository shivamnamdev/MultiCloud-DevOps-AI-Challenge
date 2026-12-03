# ✍️ 02: SCRIPT — SESSION-05B: Linux Storage, Web Server & Security Layers
### *DevOps with AI: Build, Ship, Fix — Original Hinglish Script (Faceless Production Edition)*
*Rules: 3s visual hook + promise + course story (Atithi Hotels) + hands-on lab in every episode + binge bridge. Topic map: `SYLLABUS_BLUEPRINT.md` (original wording). Story words: `ANALOGY_STORY.md` (version 2). Story scenes use story words only; real names come in a separate "Ab asli naam" scene; teaching and lab scenes use real names only.*

## 🎯 Production Metadata
- **Script ID:** `DEVOPS-S05B`
- **Story version:** v2 (2026-12-03). Linux module roll-out.
- **Focus:** Disks, partitions (MBR vs GPT), file systems, mounting and `/etc/fstab`, swap, LVM (create, extend, reduce), Apache `httpd`, firewalld zones, SELinux modes and labels, NAT (masquerade, port forwarding, rich rules)
- **Author's notes woven in:** `Linux-Handwritten-Notes.md` sections 10 to 15 (map: `NOTES_INTEGRATION_MAP_LINUX_K8S.md`)
- **Lab machine:** a Red Hat family VM (Rocky Linux or AlmaLinux 9) with two extra empty disks, 5 GB and 10 GB. In VirtualBox they show up as `/dev/sdb` and `/dev/sdc`. On other platforms the names differ (`/dev/vdb`, `/dev/nvme1n1`); always read `lsblk` first.
- **Story position:** Zoom level 1, inside one hall. Hall ki jagah khatm hoti hai, ek khaali storeroom milta hai, guests ke liye front-of-house khulta hai, aur chaabi ke upar ek doosri suraksha lagti hai.
- **Story words introduced:** raw storeroom (disk), deewarein (partitions), shelving (file system), storeroom ko almari ke ek folder se jodna (mount), "har subah ye jodo" wali list (`/etc/fstab`), pooled storeroom aur movable partitions (LVM: PV, VG, LV), front-of-house (Apache `httpd`), door guard ke suraksha star (firewalld zones), guard ki do diary (runtime aur permanent), badge (SELinux label), badge milane wala doosra guard (SELinux), dispatch desk (masquerade), gate ka operator (port forwarding). Overflow room (swap) Session 5 se.
- **Episodes:**
  - Episode 1: Nayi Disk se Kaam ki Jagah tak: Partition, File System, Mount aur Swap
  - Episode 2: LVM: Jagah ko Lacheela Banao
  - Episode 3: Apache aur firewalld
  - Episode 4: SELinux aur NAT

---

# 📺 EPISODE 1: Nayi Disk se Kaam ki Jagah tak

### [00:00 – 01:25] Scene 1: Jagah Khatm (sirf kahaani)
**[VISUAL: The Atithi hall. The storage space is stuffed to the ceiling; a team member cannot put down one more box. A new raw storeroom is attached at the side of the hall: bare concrete, no walls, no shelves, and not yet connected to any folder of the master almari. A badge on the door of the hall shows a different event company's logo this time.]**

**(Voiceover):**
Pichhle session ke round mein ek line dikhi thi: saaman ki jagah lagbhag bhar chuki hai. Aaj wo poori bhar gayi. Team ek aur dibba rakhna chahti hai, aur jagah hi nahi. Atithi hall ke saath ek naya storeroom le leta hai. Par wo bilkul kachcha hai: na deewarein, na shelves, aur master almari ke kisi folder se juda bhi nahi, to team use dhoondh hi nahi sakti. Uspar saaman rakhne se pehle teen kaam karne padenge: deewarein khadi karna, shelving lagana, aur storeroom ko almari ke ek folder se jodna. Aur ek chauthi baat: ye jod har subah phir se lagna chahiye, isliye uska naam ek list mein likhna padega. Ek aur badlaav: is baar hall mein doosri event company ki team hai. Unka catalogue aur ek-do niyam alag hain, par kaam ka dhancha wahi. Ab asli naam.

### [01:25 – 03:30] Scene 2: Ab Asli Naam: Disk, Partition, File System aur Mount
**[VISUAL: A decoder card: full storage space → `No space left on device`; raw storeroom → a new empty disk; walls → partitions; shelving → a file system (ext4, XFS); joining it to a folder of the almari → mount; the "attach every morning" list → `/etc/fstab`; a different event company → a Red Hat family distribution (Rocky, AlmaLinux). Then four panels: raw disk → partition → file system → mount point. Terminal: `lsblk` showing `sda` with its partitions and `sdb`, `sdc` empty; `sudo blkid`; `df -h`. A side table: "MBR: 4 primary, up to 2 TB, `fdisk` · GPT: 128 partitions, `gdisk`".]**

**(Voiceover):**
Bhari hui jagah ka matlab hai server ka "No space left on device". Kachcha storeroom ek nayi khaali disk hai. Deewarein partitions hain, shelving file system, aur almari ke folder se jodna mount hai. Har subah wali list `/etc/fstab` hai. Aur doosri event company Red Hat family ka distribution hai. Is session ke liye ek alag VM lo: Rocky Linux ya AlmaLinux, aur usme do khaali disks jodo, ek 5 GB aur ek 10 GB. Ab tak hum Ubuntu par the. Yahan package ka tool `dnf` hai, sudo wale group ka naam `wheel` hai, aur baaki sab wahi Linux hai. Raasta hamesha yahi hai: khaali disk, phir partition, phir file system, phir mount. `lsblk` disks aur unke partitions ka ped dikhata hai. `sda` par aapka system hai, `sdb` aur `sdc` abhi khaali hain. `sudo blkid` har hisse ka file system aur uska UUID batata hai, yaani uska pakka pehchaan number. Partition table ke do tareeke hain. MBR purana hai: chaar primary partitions tak, aur do terabyte tak ki disk. Zyada chahiye to chautha partition extended banta hai aur uske andar logical partitions. GPT naya hai: 128 partitions, aur badi disks. MBR ka tool `fdisk` hai, GPT ka `gdisk`, aur aaj ka `fdisk` dono samajhta hai.

### [03:30 – 07:50] Scene 3: Lab: Partition, Format, Mount
**[VISUAL: Terminal: `sudo fdisk /dev/sdb` with the keys typed one by one: `n`, `p`, Enter, Enter, `+2G`, `w`. Then `sudo partprobe`, `lsblk` showing `sdb1`. `sudo mkfs.ext4 /dev/sdb1`, `sudo mkdir /data`, `sudo mount /dev/sdb1 /data`, `df -h /data`.]**

**(Voiceover):**
Lab. `sudo fdisk /dev/sdb` kholo. Andar `m` saare options dikhata hai. `n` dabao naye partition ke liye, `p` primary ke liye, number aur pehla sector default rehne do, aur aakhri sector ki jagah `+2G` likho, yaani do GB ka hissa. `w` se likh kar bahar aao. Jab tak `w` nahi dabaya, disk par kuch nahi badla. `sudo partprobe` kernel ko batata hai ki partition table badal gayi hai, aur `lsblk` mein ab `sdb1` dikhega. Ye hissa abhi kachcha hai. `sudo mkfs.ext4 /dev/sdb1` uspar ext4 file system banata hai. Dhyaan se: `mkfs` us hisse ka purana sab kuch mita deta hai, isliye device ka naam do baar padho. Ab mount: `sudo mkdir /data`, phir `sudo mount /dev/sdb1 /data`. `df -h /data` mein nayi jagah dikh rahi hai. Par ye mount kachcha hai. Reboot ke baad ye gayab ho jayega.

Is session ka ticket, ATITHI-005B. Mrs. Mehta kehti hain: "Records badhte ja rahe hain, jagah kam padegi. Aur site ko ek doosre tarah ke Linux server par bhi chalana hai, bina site band kiye aur bina data khoye." Done when: galat fstab line mount -a par pakdi jaaye, logical volume file system ke saath bade, XFS ko shrink karne par inkaar dikhe, firewall ka permanent rule reload ke baad live ho, aur SELinux wali 403 label theek karke 200 ho. Ant mein handover note likhna: asli VM par kya chala aur kya nahi, dono likhna.

### [07:50 – 09:10] Scene 4: /etc/fstab: Reboot ke Baad bhi Mount
**[VISUAL: `/etc/fstab` with a new line being added: `UUID=3f1c...  /data  ext4  defaults  0  0`, with six labels under the six fields. A warning triangle: "wrong line = server may not boot". Terminal: `sudo blkid /dev/sdb1`, `sudo vim /etc/fstab`, `sudo umount /data`, `sudo mount -a`, `df -h /data`.]**

**(Voiceover):**
Boot ke waqt system `/etc/fstab` padhta hai aur usme likhe har file system ko mount karta hai. Har line mein chhe khaane hote hain: device, mount point, file system ka type, options, aur aakhir mein do number, dump aur fsck ka order. Dono zero rakhna aam baat hai. Device ki jagah `/dev/sdb1` likh sakte ho, par behtar hai UUID likhna, jo `sudo blkid /dev/sdb1` se milta hai. Wajah: disk ka naam reboot par badal sakta hai, UUID nahi badalta. Line jodne ke baad seedha reboot mat karo. Pehle `sudo umount /data`, phir `sudo mount -a`, jo file ki har line ko abhi lagata hai. Error aaya to line galat hai, aur aapne use reboot se pehle pakad liya. Ye aadat zaroori hai, kyunki `/etc/fstab` ki ek galat line server ko boot hone se rok sakti hai.

### [09:10 – 12:30] Scene 5: Lab: Swap
**[VISUAL: Terminal: `free -h`, `sudo fdisk /dev/sdb` (`n`, `p`, Enter, Enter, `+1G`, `t`, `2`, `82`, `w`), `sudo partprobe`, `sudo mkswap /dev/sdb2`, `sudo swapon /dev/sdb2`, `swapon --show`, `free -h` with the Swap line grown. fstab line: `UUID=...  swap  swap  defaults  0  0`.]**

**(Voiceover):**
Session 5 mein swap dekha tha: disk par bani dheemi jagah, jahan kernel kam use hone wale memory pages bhej deta hai jab RAM bharne lage. Wo RAM se bahut dheema hai. Swap RAM ka badal nahi, bas ek safety hai. Lab: `sudo fdisk /dev/sdb` mein ek aur partition banao, `+1G` ka. Phir `t` dabao, partition number 2 chuno, aur type code `82` do, yaani Linux swap. `w` se likho aur `sudo partprobe` chalao. Ab yahan `mkfs` nahi chalta. Swap ka apna tool hai: `sudo mkswap /dev/sdb2`. Phir `sudo swapon /dev/sdb2` use chalu karta hai, aur `swapoff` band. `free -h` mein swap ab ek GB badh gaya hai. Ise pakka karne ke liye `/etc/fstab` mein ek line: UUID, phir `swap`, `swap`, `defaults`, aur do zero. `sudo swapon -a` file ke saare swap chalu kar deta hai.

### [12:30 – 13:05] Scene 6: Recap aur Bridge
**[VISUAL: A card: "disk → partition → file system → mount · fstab with UUID · mount -a before reboot · mkswap + swapon". Then a teaser frame from the story: a storeroom section full to the ceiling, the next section empty, and a fixed brick wall between them.]**

**(Voiceover):**
Recap: nayi disk, partition, file system aur mount, `/etc/fstab` mein UUID, reboot se pehle `mount -a`, aur `mkswap` ke saath `swapon`. Par ek dikkat reh gayi. Partition ka size pakka hai. Kal `/data` bhar gaya to use bada kaise karoge? Iska jawab hai LVM, agle episode mein. Kahaani mein agla kadam: storeroom ki deewarein jo sarak sakti hain.

---

# 📺 EPISODE 2: LVM

### [00:00 – 01:35] Scene 1: Sarakne Wali Deewarein (sirf kahaani)
**[VISUAL: Festival season. Stock for the event arrives by the cartload. The records section of the storeroom is full; the section next to it is empty, but a fixed brick wall stands between them. Then the same storeroom rebuilt as one pool made of small equal tiles, with sliding partitions: one section widens while its boxes stay on the shelves. Then a wall sliding inward toward full shelves, and a red stop sign. One kind of shelving carries a tag: "grows only".]**

**(Voiceover):**
Festival season aa raha hai, aur event ka stock gaadiyon mein bhar kar aa raha hai. Records wala hissa poora bhar gaya hai. Bagal wala hissa khaali pada hai, par beech ki deewar pakki hai. Ab socho ek naya intezaam. Storeroom ke saare tukde ek bade pool mein mila diye jaate hain, aur pool chhoti barabar tiles mein bant jaata hai. Us pool mein se hisse kaate jaate hain, aur unke beech ki deewarein sarakne wali hain. Records ka hissa bada karna ho to pool se kuch aur tiles de do, aur saaman shelves par hi rehta hai, kaam rukta nahi. Pool hi chhota pad jaaye to usme ek naya tukda jod do. Par ulta karna khatarnaak hai: deewar andar sarka di aur shelves wahin rahin, to saaman kuchal jaayega. Isliye pehle shelves chhoti, phir deewar, aur usse bhi pehle saaman ki copy. Aur ek tarah ki shelving aisi hai jo sirf badh sakti hai, kabhi chhoti nahi hoti. Ab asli naam.

### [01:35 – 03:00] Scene 2: Ab Asli Naam: LVM: PV, VG, LV aur Extents
**[VISUAL: A decoder card: fixed brick wall → a normal partition; pieces given to the pool → physical volumes (PV); the pool → volume group (VG); a section carved from it → logical volume (LV); equal tiles → extents (4 MB by default); the shelving → the file system on the LV; "grows only" → XFS. Then three layers stacked: PV (`sdc1`, `sdc2`, `sdc3`) → VG `my_vg` drawn as a grid of tiles → LV `my_lv1` and `my_lv2` with free tiles left over. Cut to `df -h` showing `/data` at 100% while `sdc` sits empty.]**

**(Voiceover):**
Pakki deewar normal partition hai: `/data` bhar gaya, disk par bagal mein jagah khaali hai, phir bhi use bada karna aasaan nahi. Sarakne wali deewarein LVM hain, Logical Volume Manager. Usme teen parat hain. Sabse neeche physical volume, PV: wo partitions ya poori disks jo aap LVM ko saunp dete ho. Beech mein volume group, VG: saare PV mil kar ek bada pool ban jaate hain. Sabse upar logical volume, LV: us pool mein se kaata gaya ek hissa. File system aur mount LV par lagta hai, bilkul normal partition ki tarah. Pool extents mein banta hai, aur ek extent ka default size 4 MB hai. LV bada karna ho to VG se kuch aur extents do. VG hi chhota pad jaye to usme ek naya PV jod do. Aur jo shelving sirf badhti hai, wo XFS hai.

### [03:00 – 06:40] Scene 3: Lab: Pehla Logical Volume
**[VISUAL: Terminal, step by step: `sudo fdisk /dev/sdc` making three partitions (2G, 2G, 2G) each set to type `8e` with `t`; `sudo partprobe`; `lsblk`. `sudo pvcreate /dev/sdc1 /dev/sdc2`, `sudo pvs`. `sudo vgcreate my_vg /dev/sdc1 /dev/sdc2`, `sudo vgs`. `sudo lvcreate -n my_lv1 -L 1G my_vg`, `sudo lvs`. `sudo mkfs.ext4 /dev/my_vg/my_lv1`, `sudo mkdir /events`, fstab line, `sudo mount -a`, `df -h /events`.]**

**(Voiceover):**
Lab, doosri disk par. `sudo fdisk /dev/sdc` mein teen partitions banao, do do GB ke. Har ek ke liye `t` daba kar type `8e` do, yaani Linux LVM. `w` aur `partprobe`. Abhi hum do partitions use karenge, teesra baad ke liye. Kadam ek: `sudo pvcreate /dev/sdc1 /dev/sdc2` dono ko physical volume banata hai. `sudo pvs` se dekho. Kadam do: `sudo vgcreate my_vg /dev/sdc1 /dev/sdc2` dono ko ek volume group mein jodta hai, jiska naam `my_vg` hai. `sudo vgs` mein lagbhag chaar GB ka VG dikhega. Kadam teen: `sudo lvcreate -n my_lv1 -L 1G my_vg`. `-n` naam hai, bada `-L` size hai, aur aakhir mein VG ka naam. Size ki jagah chhota `-l` do to aap extents ki ginti dete ho. `sudo lvs` se dekho. LV ka path hamesha `/dev/` phir VG ka naam phir LV ka naam hota hai. Kadam chaar, wahi purana kaam: `sudo mkfs.ext4 /dev/my_vg/my_lv1`, `sudo mkdir /events`, `/etc/fstab` mein line, aur `sudo mount -a`. `df -h /events` mein ek GB ka LV taiyaar hai.

### [06:40 – 10:00] Scene 4: Lab: LV Bada Karo, VG Bada Karo
**[VISUAL: Terminal: `sudo lvextend -r -L +1G /dev/my_vg/my_lv1`, `df -h /events` before and after, while a file copy keeps running in a second terminal. A side note: "without -r: `resize2fs` for ext4, `xfs_growfs` for XFS". Then the VG grows: `sudo pvcreate /dev/sdc3`, `sudo vgextend my_vg /dev/sdc3`, `sudo vgs`.]**

**(Voiceover):**
Ab `/events` ko bada karte hain. `sudo lvextend -r -L +1G /dev/my_vg/my_lv1` LV ko ek GB bada karta hai. Plus ka nishaan zaroori hai: `+1G` yaani ek GB aur, sirf `1G` yaani kul size ek GB. Aur `-r` bahut kaam ka hai. LV bada hone se file system apne aap nahi badhta. `-r` dono kaam ek saath kar deta hai. Uske bina aapko khud karna padta: ext4 ke liye `resize2fs` aur device ka naam, XFS ke liye `xfs_growfs` aur mount point. `df -h /events` dekho: do GB, aur file system ek pal ke liye bhi unmount nahi hua. Ab VG: `sudo pvcreate /dev/sdc3`, phir `sudo vgextend my_vg /dev/sdc3`. `sudo vgs` mein VG do GB badh gaya. Cloud par yahi hoga: nayi disk jodo, VG mein milao, LV bada karo, aur application ko pata bhi nahi chalega.

### [10:00 – 11:35] Scene 5: Chhota Karna aur Hatana: Sambhal Kar
**[VISUAL: Order shown as a numbered list: 1 backup, 2 `umount`, 3 file system check, 4 shrink file system, 5 shrink LV. Terminal: `sudo umount /events`, `sudo lvreduce -r -L 1G /dev/my_vg/my_lv1`, `sudo mount -a`. A note: "XFS cannot shrink". Then the removal order: `umount` → remove the fstab line → `sudo lvremove /dev/my_vg/<lv-name>`.]**

**(Voiceover):**
Bada karna surakshit hai. Chhota karna nahi. Agar LV pehle chhota ho gaya aur file system ka data us hisse mein tha, to data jayega. Isliye order ulta hai: pehle file system chhota, phir LV. Aur usse bhi pehle backup. Kadam: `sudo umount /events`, phir `sudo lvreduce -r -L 1G /dev/my_vg/my_lv1`. Yahan `-r` phir wahi kaam karta hai: pehle file system ki jaanch, phir use chhota karna, phir LV. Yahan `1G` kul naya size hai. Minus ke saath likho to utna ghatta hai. Phir `sudo mount -a`. Ek seema yaad rakho: XFS, jo Red Hat family ka default file system hai, sirf badh sakta hai, ghat nahi sakta. Chhota karna sirf ext4 par chalta hai. Aur jab LV ki zaroorat hi na rahe: use unmount karo, `/etc/fstab` se uski line hatao, phir `sudo lvremove` aur uska poora path. Line hatana mat bhoolna, warna agle boot par system ek aisa device mount karne jayega jo hai hi nahi, aur boot atak sakta hai.

### [11:35 – 12:20] Scene 6: Recap aur Bridge
**[VISUAL: A card: "PV → VG → LV → file system → mount · lvextend -r · shrink = file system first · XFS grows only". Then a teaser frame from the story: the hall's public door, number 80, shut and dark, with a guest waiting outside.]**

**(Voiceover):**
Recap: PV, VG aur LV. Bada karna aasaan, chhota karna sambhal kar, aur XFS kabhi chhota nahi hota. Ye sab aage cloud ke storage session mein kaam aayega, jahan cloud ki attachable disk par yahi commands chalengi. Ab server mein jagah hai. Agle episode mein Apache web server, aur Red Hat family ka firewall, firewalld. Kahaani mein agla kadam: guests ke liye front-of-house kholna, aur door guard ko ek naya darwaza sikhana.

---

# 📺 EPISODE 3: Apache aur firewalld

### [00:00 – 01:25] Scene 1: Front-of-House aur Door Guard (sirf kahaani)
**[VISUAL: The hall's public door, number 80, shut and dark. A guest stands outside. Inside, a uniformed one-job team member with a name tag waits behind an empty counter. At the door, a guard holds several lists, one per road a visitor can arrive by: "public", "home", "trusted", "block", "drop". At "block" the guard says "sorry, not allowed"; at "drop" he looks straight ahead and says nothing. In his hand, two diaries: "today only" and "permanent".]**

**(Voiceover):**
Hall mein ab jagah hai. Par guest jab public door par aata hai, to use kuch nahi milta, kyunki darwaza number 80 ke peeche koi baitha hi nahi. Guests ko event ke panne dikhane wala department front-of-house hai, aur use event team ka ek vardi-wala insaan chalata hai, jiska sirf yahi kaam hai. Aur darwaze par guard pehle se khada hai. Uske paas kai suraksha star hain: mehmaan kis raaste se aaya, uske hisaab se wo ek list lagata hai. Kuch star mein guard seedha keh deta hai, "maaf kijiye, ijaazat nahi". Kuch mein wo kuch bolta hi nahi, mehmaan wahin khada reh jaata hai. Aur guard ke paas do diary hain. Ek mein sirf aaj ke liye likha jaata hai. Doosri pakki diary hai, par usme likhi baat tab lagti hai jab guard use dobara padhta hai. Ab asli naam.

### [01:25 – 02:35] Scene 2: Ab Asli Naam: Apache `httpd` aur firewalld Zones
**[VISUAL: A decoder card: front-of-house → a web server (Apache, package and service `httpd`); the uniformed team member → the system user `apache`; door number 80 → port 80 (HTTP); the door guard → `firewalld`, used with `firewall-cmd`; security levels by the road you came from → zones (bound to an interface or a source address); "sorry, not allowed" → `block` (reject); silence → `drop`; "today only" diary → runtime rules; the permanent diary → `--permanent`, applied by `--reload`.]**

**(Voiceover):**
Front-of-house web server hai. Session 4 mein humne nginx dekha tha. Aaj uska sabse purana saathi: Apache, jiska package aur service ka naam Red Hat family mein `httpd` hai. Usse chalane wala vardi-wala insaan `apache` naam ka system user hai. Door guard Red Hat family ka firewall hai, `firewalld`, aur usse baat `firewall-cmd` se hoti hai. Suraksha star zones hain. Ek zone ek network interface ya source address se juda hota hai, isliye traffic kahan se aaya, us hisaab se zone ke rules lagte hain. "Maaf kijiye" wala star `block` zone hai, aur chup rehne wala `drop`. Aaj ki diary runtime rules hain, aur pakki diary `--permanent` rules, jo `--reload` ke baad lagte hain.

### [02:35 – 03:55] Scene 3: httpd: Install aur Uska Naksha
**[VISUAL: Terminal: `sudo dnf install -y httpd`, `sudo systemctl enable --now httpd`, `systemctl status httpd`, `curl -I localhost`, `grep apache /etc/passwd`. A map: `/etc/httpd` (ServerRoot), `/etc/httpd/conf/httpd.conf` (main config), `/etc/httpd/conf.d/*.conf` (extra config), `/var/www/html` (DocumentRoot), `/var/log/httpd` (logs).]**

**(Voiceover):**
`sudo dnf install -y httpd` Apache install karta hai. `sudo systemctl enable --now httpd` use abhi chalata hai aur boot par bhi chalne ke liye set karta hai. `curl -I localhost` abhi 403 dega, kyunki `/var/www/html` mein koi page hi nahi; page rakhte hi 200 aayega. Ab Apache ka naksha yaad rakho. `/etc/httpd` iska ServerRoot hai. Main config `/etc/httpd/conf/httpd.conf` hai, aur `conf.d` folder ki har `.conf` file bhi padhi jaati hai. Users ko dikhne wale pages DocumentRoot mein rehte hain, jo default mein `/var/www/html` hai, aur pehla page `index.html`. Logs `/var/log/httpd` mein. Aur `grep apache /etc/passwd` chalao: ye wahi system user hai jiski baat Session 4 mein hui thi. `apache` login nahi karta, bas web server ke worker processes chalata hai. Ubuntu par isi software ka package `apache2` hai aur user `www-data`.

### [03:55 – 05:25] Scene 4: firewalld: Zones, Runtime aur Permanent
**[VISUAL: Terminal: `sudo firewall-cmd --get-default-zone`, `--get-zones`, `--get-active-zones`, `--list-all`, `--get-services`. The `--list-all` output with `services: cockpit dhcpv6-client ssh` highlighted and no `http`.]**

**(Voiceover):**
`sudo firewall-cmd --get-zones` bane-banaye zones dikhata hai, jaise `public`, `home`, `trusted`, `block` aur `drop`, aur `--get-default-zone` aam taur par `public` batata hai. `--get-active-zones` batata hai kaun sa interface kis zone mein hai. Zone rules ka ek set hai, jo tay karta hai kaun si services aur ports khule hain. Do zones ka farq yaad rakho. `block` mein aane wale packet ko reject kiya jaata hai, yaani bhejne wale ko mana ka jawab milta hai. `drop` mein packet chupchaap gira diya jaata hai, koi jawab nahi. `sudo firewall-cmd --list-all` current zone ki poori list dikhata hai, aur usme abhi `ssh` hai par `http` nahi. Ab do tarah ke rules. Bina `--permanent` ke likha rule turant lagta hai, par sirf runtime mein: reload ya reboot par chala jaata hai. `--permanent` ke saath likho to wo config mein save hota hai, par tab tak lagta nahi jab tak aap `--reload` na karo. Isliye dono saath chalte hain.

### [05:25 – 08:30] Scene 5: Lab: Pehla Page Bahar tak
**[VISUAL: Terminal: `echo "<h1>Atithi Hotels: Swagat hai</h1>" | sudo tee /var/www/html/index.html`. From the laptop: `curl http://VM_IP` hangs and fails. Back on the VM: `sudo firewall-cmd --add-service=http --permanent`, `sudo firewall-cmd --reload`, `sudo firewall-cmd --list-services`. Laptop browser now shows the page.]**

**(Voiceover):**
Lab. `/var/www/html/index.html` mein ek line likho: Atithi Hotels, swagat hai. `curl localhost` par page aa gaya. Ab apne laptop se `curl http://VM_IP` chalao. Jawab nahi aayega. Pichhle session ka order lagao: web server sun raha hai, andar se jawab aa raha hai, to teesra kadam, firewall. `sudo firewall-cmd --add-service=http --permanent`, phir `sudo firewall-cmd --reload`. `--list-services` mein ab `http` dikhega, aur laptop ke browser mein page khul jayega. Service ke naam ki jagah port number bhi de sakte ho: `--add-port=8080/tcp`. Aur kisi ek network ko alag zone mein daalna ho to `--add-source` ke saath uska address aur `--zone`. Jaise ek pareshaan karne wale subnet ko `block` zone mein.

### [08:30 – 11:45] Scene 6: Lab: Pages Nayi Jagah, aur Ek Ajeeb Inkaar
**[VISUAL: Terminal: `sudo mkdir /web`, a new `index.html` inside it, `sudo vim /etc/httpd/conf/httpd.conf` with two edits highlighted: `DocumentRoot "/web"` and `<Directory "/web">`. `sudo apachectl configtest` → `Syntax OK`. `sudo systemctl restart httpd`. `curl -I localhost` → `403 Forbidden`. `ls -ld /web` shows `drwxr-xr-x`. A puzzled face.]**

**(Voiceover):**
Ab maan lo pages `/var/www/html` mein nahi, kisi nayi jagah par rakhne hain. `sudo mkdir /web`, aur usme ek naya `index.html`. Phir `/etc/httpd/conf/httpd.conf` mein do jagah badlaav: `DocumentRoot` ki line mein `/web`, aur uske neeche `/var/www/html` wale `Directory` block ka path bhi `/web`. `sudo apachectl configtest` se config jaancho, "Syntax OK" aana chahiye, phir `sudo systemctl restart httpd`. Ab `curl -I localhost`. Jawab: 403 Forbidden. Ajeeb hai. `ls -ld /web` dekho: permissions theek hain, sabko padhne ka haq hai. Phir bhi inkaar. Pehle `tail /var/log/httpd/error_log` dekho: agar usme "client denied by server configuration" likha hai to galti Apache ki apni config mein hai, jaise `Directory` wala block badalna reh gaya. Agar config theek hai, to permissions ke upar koi aur layer rok rahi hai.

### [11:45 – 12:20] Scene 7: Recap aur Bridge
**[VISUAL: A card: "httpd · /etc/httpd/conf/httpd.conf · DocumentRoot · firewall-cmd --permanent + --reload · zones". Then a large "403?" over the `/web` folder, and a teaser frame from the story: a team member with the right key, stopped at a folder by a second guard pointing at a badge.]**

**(Voiceover):**
Recap: `httpd` ka naksha, DocumentRoot, firewalld ke zones, aur `--permanent` ke saath `--reload` ki aadat. Aur ek adhoora sawaal: permissions sahi hain, phir 403 kyun? Us doosri layer ka naam SELinux hai. Agle episode mein hum use samjhenge, aur band kiye bina theek karenge. Kahaani mein agla kadam: chaabi sahi hai, phir bhi ek doosra guard rokta hai, kyunki badge nahi mila.

---

# 📺 EPISODE 4: SELinux aur NAT

### [00:00 – 02:15] Scene 1: Badge aur Dispatch Desk (sirf kahaani)
**[VISUAL: The front-of-house team member at a new folder of the master almari, key in hand, lock open. A second guard steps in and compares two badges: the one on the team member's chest and the one on the folder. They do not match. "Ruko." Then the right fix: not firing the guard, but writing the folder's correct badge in the badge register and sticking it on. Then a wider view: several halls of Atithi joined by private passages, each with an inside-only number. One hall faces the road and has a dispatch desk with a public address. A letter goes out with the sender rewritten; the reply comes back and the desk passes it to the right hall. An operator at the same desk passes a caller on one door number to the right hall inside.]**

**(Voiceover):**
Event team ki suraksha mein do parat hain. Pehli parat taala aur chaabi hai, jo humne Session 4 mein lagayi thi. Doosri parat alag hai: har team member ki chhaati par ek badge hai, aur har folder par bhi ek badge. Ek doosra guard dono ko milata hai. Chaabi aapke paas ho, tab bhi badge na mile to andar nahi ja sakte, aur guard har inkaar apni diary mein likhta hai. Kuch log kehte hain, guard pareshan karta hai to use naukri se nikaal do. Sahi ilaaj hai folder ka sahi badge badge-register mein likhna, aur phir badge sach mein chipkana. Ab thoda bahar chalte hain. Atithi ke kai halls private passages se jude hain, aur unke number sirf andar chalte hain. Road ki taraf wale hall mein ek dispatch desk hai, jiska ek public address hai. Andar se jo chitthi bahar jaati hai, desk uspar bhejne wale ka pata mita kar apna public pata likh deta hai, aur apne register mein note kar leta hai ki asli bhejne wala kaun tha. Jawab desk par aata hai, aur desk use sahi hall tak pahuncha deta hai. Bahar wala andar ka number kabhi nahi dekhta. Aur usi desk par ek operator hai: bahar se koi ek tay darwaze par aaye, to wo use andar ke sahi hall tak bhej deta hai. Ab asli naam.

### [02:15 – 06:05] Scene 2: Ab Asli Naam: SELinux: DAC, MAC, Teen Modes aur Label
**[VISUAL: A decoder card: lock and key → DAC (`chmod`, `chown`); the second guard → SELinux (MAC); badges → SELinux labels (contexts); the guard's diary of refusals → AVC denials in the audit log; badge register → `semanage fcontext`; sticking the badge on → `restorecon`; dispatch desk → masquerade (NAT); operator → port forwarding. Then three switches: Enforcing (blocks + logs), Permissive (logs only), Disabled (nothing). Terminal: `getenforce`, `ls -ldZ /var/www/html` showing `system_u:object_r:httpd_sys_content_t:s0` with the four parts labelled user, role, type, level; `ls -ldZ /web` showing `default_t`; `ps -eZ | grep httpd` showing `httpd_t`.]**

**(Voiceover):**
Taala aur chaabi `chmod` aur `chown` wali permissions hain, jinhe DAC kehte hain, discretionary access control: file ka owner tay karta hai kaun kya karega. Doosra guard SELinux hai, Security-Enhanced Linux, jo MAC hai, mandatory access control: system ki ek policy tay karti hai, aur owner use badal nahi sakta. Dono parat paar karni padti hain. Badge SELinux label hai, aur guard ki diary audit log ke AVC denials. Dispatch desk masquerade hai aur operator port forwarding; dono is episode ke aakhir mein. SELinux ke teen modes hain. Enforcing: galat access ko rokta hai aur likhta hai. Permissive: rokta nahi, sirf likhta hai. Disabled: kuch nahi karta. `getenforce` current mode batata hai. Ab label dekhte hain. `ls -ldZ /var/www/html` mein bada `Z` label dikhata hai. Uske chaar hisse hain: user, role, type aur level. Roz ke kaam mein sirf teesra hissa dekhna hota hai, type. Yahan wo `httpd_sys_content_t` hai. `ps -eZ | grep httpd` dekho: web server ka process `httpd_t` type ka hai. Policy kehti hai: `httpd_t` wala process `httpd_sys_content_t` wali files padh sakta hai. Ab `ls -ldZ /web`: type `default_t` hai. Label alag hai, isliye inkaar.

### [06:05 – 10:00] Scene 3: Lab: Band Mat Karo, Label Theek Karo
**[VISUAL: Terminal: `sudo ausearch -m AVC -ts recent` showing a line with `denied { getattr }`, `scontext=...httpd_t`, `tcontext=...default_t`. `sudo setenforce 0`, `curl -I localhost` → 200; `sudo setenforce 1` → 403 again. Then the real fix: `sudo dnf install -y policycoreutils-python-utils`, `sudo semanage fcontext -a -t httpd_sys_content_t "/web(/.*)?"`, `sudo restorecon -Rv /web`, `ls -ldZ /web`, `curl -I localhost` → 200. A crossed-out line: `SELINUX=disabled`.]**

**(Voiceover):**
Lab. Pehle saboot. `sudo ausearch -m AVC -ts recent` SELinux ke taaza inkaar dikhata hai: `denied`, kisne maanga, `httpd_t`, aur kis par, `default_t`. Ab ek jaanch: `sudo setenforce 0` mode ko permissive kar deta hai. `curl -I localhost` chalao, 200 aa gaya. To pakka ho gaya ki rokne wala SELinux hi tha. Ab turant `sudo setenforce 1` se wapas enforcing karo. Internet par aapko salaah milegi ki SELinux band kar do. Ye galat hai: isse poori doosri parat chali jaati hai. Sahi ilaaj hai sahi label lagana. Do kadam. Pehla: `sudo semanage fcontext -a -t httpd_sys_content_t` aur phir quotes mein `/web` ka pattern, jo handout mein likha hai. Ye policy mein likhta hai ki `/web` aur uske andar ki har cheez ka label kya hona chahiye. Agar `semanage` na mile to `policycoreutils-python-utils` package install karo. Doosra kadam zaroori hai: `sudo restorecon -Rv /web`, jo us rule ke hisaab se label sach mein lagata hai. `ls -ldZ /web` mein ab `httpd_sys_content_t` hai, aur `curl` 200 deta hai, enforcing mode mein. Mode ko pakka badalna ho to `/etc/selinux/config` file hai, aur uske liye reboot lagta hai. Production par use enforcing hi rehne do.

### [10:00 – 11:30] Scene 4: NAT: Masquerade
**[VISUAL: A network drawing. Three internal machines with private addresses 172.25.1.1, .2, .3. A gateway machine with two addresses: internal 172.25.1.4 and public 13.45.23.12. A packet leaves .1 with "src 172.25.1.1"; at the gateway the source is rewritten to "src 13.45.23.12"; the reply comes back to the gateway, which checks its connection table and forwards it to .1. Terminal: `sudo firewall-cmd --add-masquerade --permanent`, `sudo firewall-cmd --reload`, `sudo firewall-cmd --list-all` showing `masquerade: yes`.]**

**(Voiceover):**
Aakhri topic, jo aage cloud mein bahut kaam aayega: NAT, network address translation. Private network ke addresses, jaise `172.25.1.1`, internet par route nahi hote. Bahar ki duniya un par jawab nahi bhej sakti. To andar ki machine internet se baat kaise kare? Ek gateway machine ke paas ek public address hota hai. Andar se jo bhi packet bahar jaata hai, gateway uska source address badal kar apna public address likh deta hai, aur apni connection table mein note kar leta hai ki asli bhejne wala kaun tha. Jawab gateway par aata hai, aur wo use sahi machine tak pahuncha deta hai. Ise masquerade kehte hain. firewalld mein ye ek line hai: `sudo firewall-cmd --add-masquerade --permanent`, phir `--reload`. Bahar wala kabhi andar ka address nahi dekhta, aur khud se andar connection shuru bhi nahi kar sakta. Cloud ke networking session mein yahi kaam cloud provider ki ek managed service karegi, jiska naam NAT gateway hai.

### [11:30 – 15:05] Scene 5: Lab: Port Forwarding aur Rich Rules
**[VISUAL: A table on the gateway: "port 22 → .1 (SSH) · port 21 → .2 (FTP) · port 80 → .3 (HTTP)". Terminal: `sudo firewall-cmd --add-forward-port=port=8080:proto=tcp:toport=80 --permanent`, `sudo firewall-cmd --reload`. Laptop: `curl http://VM_IP:8080` shows the Atithi page. Then a rich rule on screen: `rule family="ipv4" source address="192.168.0.100" service name="ssh" reject`.]**

**(Voiceover):**
Masquerade andar se bahar ka raasta tha. Port forwarding ulta hai: bahar se aane wale connection ko andar sahi jagah bhejna. Gateway ek table dekhta hai: port 22 par aaye to pehli machine par, 80 par aaye to teesri par. Lab ek hi VM par: `sudo firewall-cmd --add-forward-port=port=8080:proto=tcp:toport=80 --permanent`, phir `--reload`. Ab laptop se `curl http://VM_IP:8080` chalao. Aapne 8080 par request bheji, aur jawab port 80 par chal rahe Apache ne diya. Ye jaanch bahar se hi karna, kyunki ye rule sirf bahar se aane wale traffic par lagta hai, VM ke apne `localhost` par nahi. Usi command mein `toaddr` jod do to traffic kisi doosri machine par chala jaata hai, aur tab masquerade bhi chalu hona chahiye. Aur jab seedhe options kaafi na hon, to rich rules hain: poori sharton wala ek rule. Jaise, is ek address se aane wale SSH ko reject karo. Unka poora grammar `man firewalld.richlanguage` mein hai, aur ek namoona handout mein.

### [15:05 – 16:00] Scene 6: Recap aur Bridge
**[VISUAL: A card: "getenforce · ls -Z · semanage fcontext + restorecon · never disable · masquerade = out · forward-port = in". Then a teaser frame from the story: the whole hall lit up, and a written slip of instructions placed on the instruction desk.]**

**(Voiceover):**
Recap: SELinux ko band nahi karte, uska label theek karte hain: `semanage fcontext` aur `restorecon`. Masquerade andar se bahar ke liye ek public address, aur port forwarding bahar se andar ke liye. Is session ke saath aapka Linux server poora taiyaar hai: users, permissions, storage, web server, firewall aur SELinux. Par aapne dekha, har kaam ke liye kitni commands haath se chalani padin. Agle session mein hum inhe ek script mein likhna seekhenge. Yaani Bash scripting. Kahaani mein agla kadam: instruction desk par baar baar wahi baat bolne ki jagah, ek likhi hui parchi.

---

# 📎 Student handout: Session 05B command sheet
*Not spoken. Shown on screen at the end, or given as a download. Device names (`sdb`, `sdc`) are from the lab VM; read `lsblk` on your own machine first.*

| Kaam | Command |
|---|---|
| Disks aur partitions dekhna | `lsblk`, `sudo fdisk -l`, `sudo blkid` |
| Partition banana | `sudo fdisk /dev/sdb` → `n`, `p`, size `+2G`, `w`; phir `sudo partprobe` |
| Partition type badalna | `fdisk` ke andar `t` → `82` (swap), `8e` (LVM) |
| File system banana | `sudo mkfs.ext4 /dev/sdb1`, `sudo mkfs.xfs /dev/sdb1` |
| Mount (temporary) | `sudo mount /dev/sdb1 /data`, `sudo umount /data` |
| Mount (permanent) | `/etc/fstab`: `UUID=<uuid>  /data  ext4  defaults  0 0`, phir `sudo mount -a` |
| Swap | `sudo mkswap /dev/sdb2`, `sudo swapon /dev/sdb2`, `swapon --show`, `sudo swapoff /dev/sdb2` |
| Swap (permanent) | `/etc/fstab`: `UUID=<uuid>  swap  swap  defaults  0 0`, phir `sudo swapon -a` |
| LVM banana | `sudo pvcreate DEV...`, `sudo vgcreate my_vg DEV...`, `sudo lvcreate -n my_lv1 -L 1G my_vg` |
| LVM dekhna | `sudo pvs`, `sudo vgs`, `sudo lvs` (detail: `pvdisplay`, `vgdisplay`, `lvdisplay`) |
| LV bada karna (file system ke saath) | `sudo lvextend -r -L +1G /dev/my_vg/my_lv1` |
| File system alag se badhana | ext4: `sudo resize2fs /dev/my_vg/my_lv1` · XFS: `sudo xfs_growfs /mountpoint` |
| LV chhota karna (sirf ext4, backup ke baad) | `sudo umount /events`, `sudo lvreduce -r -L 1G /dev/my_vg/my_lv1`, `sudo mount -a` |
| VG bada karna | `sudo pvcreate /dev/sdc3`, `sudo vgextend my_vg /dev/sdc3` |
| LV hatana | `sudo umount /mountpoint`, fstab se line hatao, `sudo lvremove /dev/my_vg/<lv-name>` |
| Apache | `sudo dnf install -y httpd`, `sudo systemctl enable --now httpd`, `sudo apachectl configtest` |
| Firewall dekhna | `sudo firewall-cmd --list-all`, `--get-default-zone`, `--get-zones`, `--get-active-zones` |
| Service / port kholna | `sudo firewall-cmd --add-service=http --permanent`, `sudo firewall-cmd --add-port=8080/tcp --permanent`, `sudo firewall-cmd --reload` |
| Ek network ko zone mein daalna | `sudo firewall-cmd --zone=block --add-source=192.168.0.0/24 --permanent` |
| SELinux mode | `getenforce`, `sudo setenforce 0` (permissive), `sudo setenforce 1` (enforcing) |
| Label dekhna | `ls -ldZ PATH`, `ps -eZ \| grep httpd` |
| Inkaar dekhna | `sudo ausearch -m AVC -ts recent` |
| Label theek karna | `sudo semanage fcontext -a -t httpd_sys_content_t "/web(/.*)?"`, phir `sudo restorecon -Rv /web` |
| Masquerade | `sudo firewall-cmd --add-masquerade --permanent`, `sudo firewall-cmd --reload` |
| Port forwarding | `sudo firewall-cmd --add-forward-port=port=8080:proto=tcp:toport=80 --permanent` (doosri machine ke liye `:toaddr=IP` jodo) |
| Rich rule (namoona) | `sudo firewall-cmd --add-rich-rule='rule family="ipv4" source address="192.168.0.100" service name="ssh" reject' --permanent` |

**Kahaani se asli naam (notebook ke liye):**

| Kahaani | Asli naam |
|---|---|
| Kachcha storeroom | Nayi khaali disk |
| Deewarein, shelving | Partitions, file system (ext4, XFS) |
| Storeroom ko almari ke folder se jodna | Mount |
| "Har subah ye jodo" wali list | `/etc/fstab` |
| Overflow room (Session 5) | Swap |
| Pool mein diye gaye tukde, pool, kaata gaya hissa | PV, VG, LV |
| Barabar tiles | Extents (default 4 MB) |
| Sirf badhne wali shelving | XFS |
| Doosri event company | Red Hat family (Rocky, AlmaLinux) |
| Front-of-house, uska vardi-wala insaan | Apache `httpd`, system user `apache` |
| Door guard, uske suraksha star | `firewalld`, zones |
| "Maaf kijiye" / chup rehna | `block` (reject) / `drop` |
| Aaj ki diary, pakki diary | Runtime rules, `--permanent` + `--reload` |
| Taala aur chaabi | DAC (`chmod`, `chown`) |
| Badge milane wala doosra guard, badge | SELinux (MAC), label |
| Guard ki inkaar wali diary | AVC denials (`ausearch -m AVC`) |
| Badge-register, badge chipkana | `semanage fcontext`, `restorecon` |
| Dispatch desk | Masquerade (NAT) |
| Gate ka operator | Port forwarding |
