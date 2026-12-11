# 🎙️ 02a: TELEPROMPTER / READ-ALOUD SCRIPT: SESSION-05B_linux-storage-web-server-and-security

*Extracted word-for-word from `02_script.md` by `tools/teleprompter/extract.py` (voiceover prose only; [VISUAL] directives, code fences and metadata removed; markdown stripped). If you edit spoken text, edit the script first, then re-run extraction. `teleprompter/` videos are built from this file.*

**Spoken words:** ~1,775 · **Episodes:** 4

---

# EPISODE 1: Nayi Disk se Kaam ki Jagah tak

## No Space Left on Device

Application likhna band kar chuki hai: "No space left on device". Aapne server mein nayi disk jod di, par df -h mein kuch nahi badla. Kyunki nayi disk seedha use nahi hoti. Raasta hamesha yahi hai: disk, partition, file system, mount. Aur reboot ke baad bhi rahe, uske liye ek line /etc/fstab mein. Ek badlaav: is session mein Red Hat family ka server hai, Rocky Linux. Package tool dnf hai, sudo group wheel, baaki wahi Linux.

## Disk ko Padhna: lsblk, MBR aur GPT

Sabse pehle lsblk: disks aur unke partitions ka ped. System wali disk par partitions aur mount points dikhte hain, nayi disks khaali. Naam kabhi andaaze se mat likho; cloud VM par ye nvme1n1 jaise ho sakte hain, to size dekh kar pakka karo. sudo blkid file system aur UUID batata hai. Partition table do tarah ki hoti hai. MBR purana hai: chaar primary partitions, aur do terabyte tak; zyada chahiye to ek extended partition ke andar logical. GPT naya hai: 128 partitions aur badi disks. MBR ke liye fdisk, GPT ke liye gdisk ya parted, aur aaj ka fdisk dono samajhta hai.

## Lab: Partition, Format, Mount

Lab. sudo fdisk /dev/sdb kholo. n naya partition, p primary, number aur pehla sector default, aakhri mein +2G. w se likho; w se pehle disk par kuch nahi badalta. sudo partprobe kernel ko nayi table padhwata hai. Phir mkfs.ext4 file system banata hai. Ruk kar device ka naam do baar padho, kyunki mkfs us par jo bhi tha sab mita deta hai. Phir mkdir, mount, aur df -h mein 2 GB hazir. Par ye mount reboot par gayab ho jaayega.

Is session ka ticket, ATITHI-005B. Mrs. Mehta kehti hain: "Records badhte ja rahe hain, jagah kam padegi. Aur site ko ek doosre tarah ke Linux server par bhi chalana hai, bina site band kiye aur bina data khoye." Done when: galat fstab line mount -a par pakdi jaaye, logical volume file system ke saath bade, XFS ko shrink karne par inkaar dikhe, firewall ka permanent rule reload ke baad live ho, aur SELinux wali 403 label theek karke 200 ho. Ant mein handover note likhna: asli VM par kya chala aur kya nahi, dono likhna.

## /etc/fstab, aur Reboot se Pehle Test

/etc/fstab ki har line mein chhe khaane: device, mount point, type, options, dump aur fsck order. Device ki jagah UUID likho, jo blkid se milta hai, kyunki disk ka naam reboot par badal sakta hai, UUID nahi. Line jodne ke baad seedha reboot mat karo. sudo umount /data, phir sudo mount -a. Humne jaan boojh kar galat UUID likha, aur mount -a ne turant bata diya, jab hum abhi server par login the. Yahi line boot par milti to server atak sakta tha.

## Lab: Swap

Swap disk par wo jagah hai jahan kernel kam use hone wale memory pages bhejta hai jab RAM bharne lage. RAM se bahut dheema hai; ye safety hai, RAM ka badal nahi. Lab: fdisk mein +1G ka doosra partition, t se type 82, w, partprobe. Yahan mkfs nahi, mkswap, phir swapon. free -h mein swap ek GB badh gaya. Pakka karne ke liye fstab mein UUID ke saath swap swap defaults 0 0, aur sudo swapon -a se jaancho.

## Recap aur Bridge

Recap: partition, file system, mount, UUID wali fstab line, reboot se pehle mount -a, aur swap. Ek dikkat baaki hai. Partition ka size pakka hai. Kal /data bhar gaya to bada kaise karoge? Jawab LVM, agle episode mein.

---

# EPISODE 2: LVM

## /data Bhar Gaya, Downtime Nahi Chahiye

/data 100 percent. Disk par jagah khaali hai, par normal partition ko chalte hue bada karna aasaan nahi, aur booking rukni nahi chahiye. LVM, Logical Volume Manager, isi ke liye hai.

## PV, VG, LV aur Extents

Teen parat. Physical volume, PV: partitions ya disks jo aap LVM ko dete ho. Volume group, VG: un sab PVs ka ek pool. Logical volume, LV: pool mein se kaata gaya hissa, jis par file system aur mount lagta hai, normal partition ki tarah. Pool extents mein banta hai, default 4 MB. LV bada karna ho to VG se aur extents do; VG chhota pade to usme naya PV jodo.

## Lab: Pehla Logical Volume

Lab. sdc par do do GB ke teen partitions, type 8e, yaani Linux LVM. pvcreate do partitions ko PV banata hai, teesra baad ke liye. vgcreate dono ko my_vg mein jodta hai. vgs mein 3.99 GB, yaani lagbhag chaar. lvcreate mein -n naam, bada -L size; chhota -l extents ki ginti leta hai. Path hamesha /dev/VG/LV. Aage wahi purana kaam: mkfs, mkdir /events, fstab line, mount -a. 1 GB ka volume df mein 974M dikhta hai, ye normal hai.

## Lab: Chalte Hue Bada Karo

lvextend -r -L +1G: volume ek GB bada, aur df mein 2 GB, bina unmount ke. Ab farq dekho. -L 3G bina plus ke matlab kul size 3 GB, aur bina -r ke LV to bada hua par df abhi bhi 2 GB. File system apne aap nahi badhta. -r na do to khud badhao: ext4 mein resize2fs, XFS mein xfs_growfs mount point ke saath. VG bhar jaaye to nayi partition pvcreate karke vgextend se pool mein jodo. Cloud par bhi yahi flow hai: disk attach, VG mein jodo, LV badhao.

## Chhota Karna aur Hatana

Badhana surakshit hai, ghatana nahi. File system se pehle LV chhota hua to data gaya. Isliye pehle backup, phir umount, phir lvreduce -r, jo file system check karke pehle use ghatata hai, phir LV. Aur XFS, Red Hat family ka default, ghat hi nahi sakta; aakhri line wahi inkaar hai. Chhota karna sirf ext4 par. LV hatana ho to order: umount, fstab se line hatao, phir lvremove. Line reh gayi to mount -a bolega "special device does not exist", aur boot atak sakta hai.

## Recap aur Bridge

Recap: PV, VG, LV, lvextend -r, ghatane mein savdhani, aur XFS sirf badhta hai. Server mein jagah hai. Ab is par website chalani hai, aur Red Hat family ka firewall kholna hai. Agle episode mein.

---

# EPISODE 3: Apache aur firewalld

## Server Par Page Hai, Browser Mein Nahi

Server par curl localhost se page aata hai. Laptop se wahi page nahi khulta. Is episode mein Apache chalayenge, aur raaste ka firewall theek karenge.

## httpd: Install aur Files ki Jagah

Red Hat family mein Apache ka package aur service httpd hai; Ubuntu par apache2. Install, enable --now, aur pehla curl: 403. Folder khaali hai, aur Apache folder ki list nahi dikhata. index.html likhte hi 200. Naksha yaad rakho: main config /etc/httpd/conf/httpd.conf, extra files conf.d mein, pages /var/www/html, jise DocumentRoot kehte hain, aur logs /var/log/httpd. apache ek system user hai, nologin shell ke saath; web server ke worker processes isi se chalte hain.

## firewalld: Zones, Runtime aur Permanent

Red Hat family ka firewall firewalld hai, command firewall-cmd. Rules zones mein bante hain, aur zone interface ya source address se judta hai. list-all padho: ssh hai, http nahi. Isliye bahar se page nahi khulta. Do tarah ke rules hote hain. Bina --permanent wala turant lagta hai, par reload ya reboot par chala jaata hai. --permanent wala save hota hai, par --reload tak lagta nahi.

## Lab: Port Kholo, aur block vs drop

Lab. Pehle laptop se curl: timeout. --add-service=http --permanent lagao aur list dekho: http abhi nahi, kyunki permanent rule live nahi hota. --reload karo: ab hai, aur page khul gaya. Port number se kholna ho to --add-port=8080/tcp.

Aakhri do lines debugging mein bahut kaam aati hain. Client ke network ko block zone mein daala to turant "failed to connect": server ne mana ka jawab diya. drop mein 4 second baad timeout: koi jawab hi nahi. Turant inkaar aur lambi chuppi, dono alag kahani batate hain. Network ko zone mein daalne ke liye --zone ke saath --add-source.

## Lab: Nayi DocumentRoot, aur 403

Ab pages /web se dikhane hain. mkdir /web, usme index.html, aur httpd.conf mein do jagah path badlo: DocumentRoot aur uske neeche wala Directory block. configtest "Syntax OK", restart, aur curl: 403. Permissions drwxr-xr-x, sab padh sakte hain. Phir kyun?

Pehle Apache ka log padho: tail /var/log/httpd/error_log. Agar likha hai "client denied by server configuration", to Apache ki config mein galti hai, aam taur par Directory block badalna reh gaya. Agar "Permission denied" likha hai aur permissions sahi hain, to koi aur layer rok rahi hai.

## Recap aur Bridge

Recap: Apache ki files, firewalld ke zones, --permanent ke saath --reload, aur 403 par pehle log. Par ye 403 abhi baaki hai. Wo doosri layer SELinux hai. Agle episode mein use band kiye bina theek karenge.

---

# EPISODE 4: SELinux aur NAT

## Permissions Sahi, Phir Bhi 403

Permissions sahi, config sahi, phir bhi 403. Search karoge to salaah milegi: SELinux band kar do. Mat karo. Isse poori suraksha parat chali jaati hai, aur asli ilaaj do command ka hai.

## SELinux: DAC, MAC aur Labels

chmod aur chown wali permissions DAC hain: file ka owner tay karta hai. SELinux MAC hai: system ki policy tay karti hai, owner badal nahi sakta. Dono paar karni padti hain. SELinux har process aur file par label lagata hai, aur roz ke kaam mein label ka type dekhna kaafi hai. Apache ka process httpd_t hai, aur policy use httpd_sys_content_t wali files padhne deti hai. /web ka type default_t hai, isliye inkaar. Modes teen hain: Enforcing rokta aur likhta hai, Permissive sirf likhta hai, Disabled kuch nahi karta.

## Lab: Saboot, phir Label Theek Karo

Lab. Pehle saboot: ausearch -m AVC. Line padho: denied, kisne maanga, httpd, kis file par, aur file ka label default_t. Pakka karne ke liye setenforce 0, yaani permissive: 200. To rokne wala SELinux hi tha. Turant setenforce 1.

Ab ilaaj. semanage fcontext -a policy mein likhta hai ki /web aur uske andar ka label kya hona chahiye. Ye label lagata nahi; restorecon -Rv lagata hai. curl 200, Enforcing mein hi, aur humare VM par reboot ke baad bhi raha. semanage na mile to policycoreutils-python-utils install karo. Script mein ausearch chalao to ant mein </dev/null lagao, warna wo baaki script ko input samajh kar padh leta hai.

## NAT: Masquerade

Private address jaise 172.25.1.1 internet par route nahi hote, to andar ki machine bahar kaise baat kare? Gateway machine bahar jaate packet ka source address apne public address se badal deta hai, connection table mein note karta hai, aur jawab sahi machine tak lautata hai. Ise masquerade kehte hain. Bahar wala andar ka address nahi dekhta. Cloud mein yahi kaam NAT gateway karta hai. Humne rule on hota dekha hai; do machines ke beech asli traffic is lab mein test nahi hua.

## Lab: Port Forwarding aur Rich Rules

Port forwarding bahar se aane wale connection ko andar bhejta hai. Yahan 8080 par aaya request port 80 wale Apache ko gaya. Dhyaan do: server ke apne localhost se ye nahi chala, bahar se chala. Ye rule bahar se aane wale traffic par lagta hai, isliye test bhi bahar se karo. Doosri machine par bhejna ho to toaddr=IP jodo aur masquerade on rakho. Jab simple options kaafi na hon to rich rule: ek rule mein source, service aur action. Neeche wala rule us network ka http reject karta hai. Poora grammar man firewalld.richlanguage mein. Test ke baad ye rules hata do.

## Recap aur Bridge

Recap: SELinux band nahi karte, label theek karte hain. Masquerade andar se bahar, port forwarding bahar se andar. Aur shell history dekho: in chaar episodes mein kitni commands haath se chalayin. Kal doosre server par dobara? Agle session mein inhe script banana seekhenge: Bash scripting.
