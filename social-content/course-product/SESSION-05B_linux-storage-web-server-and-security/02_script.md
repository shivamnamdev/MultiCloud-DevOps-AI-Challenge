# ✍️ 02: SCRIPT — SESSION-05B: Linux Storage, Web Server & Security Layers
### *DevOps with AI: Build, Ship, Fix — Original Hinglish Script (Faceless Production Edition)*
*Rules (technical-first, 2026-12-11): open each episode on a real problem; problem → command → read the output → next step; hands-on lab in every episode; binge bridge. No story or decoder scenes, no analogy beside commands. Outputs come from the tested runs recorded in `03_lab_guide.md` (2026-11-24: Rocky Linux 9 container and a real Rocky 9.9 VM; long lines trimmed; the container run used loop devices, shown here as `sdb`/`sdc` as on a VM).*

## 🎯 Production Metadata
- **Script ID:** `DEVOPS-S05B`
- **Focus:** Disks, partitions (MBR vs GPT), file systems, mounting and `/etc/fstab`, swap, LVM (create, extend, reduce), Apache `httpd`, firewalld zones, SELinux modes and labels, NAT (masquerade, port forwarding, rich rules)
- **Author's notes woven in:** `Linux-Handwritten-Notes.md` sections 10 to 15 (map: `NOTES_INTEGRATION_MAP_LINUX_K8S.md`)
- **Lab machine:** a Red Hat family VM (Rocky Linux or AlmaLinux 9) with two extra empty disks, 5 GB and 10 GB. In VirtualBox they show up as `/dev/sdb` and `/dev/sdc`. On other platforms the names differ (`/dev/vdb`, `/dev/nvme1n1`); always read `lsblk` first.
- **Episodes:**
  - Episode 1: Nayi Disk se Kaam ki Jagah tak: Partition, File System, Mount aur Swap
  - Episode 2: LVM: Bina Downtime Jagah Badhao
  - Episode 3: Apache aur firewalld
  - Episode 4: SELinux aur NAT

---

# 📺 EPISODE 1: Nayi Disk se Kaam ki Jagah tak

### [00:00 – 00:40] Scene 1: No Space Left on Device
**[VISUAL: An application log: "No space left on device". A cloud console: a new 5 GB disk attached to the server. `df -h` shows no change.]**

**(Voiceover):**
Application likhna band kar chuki hai: "No space left on device". Aapne server mein nayi disk jod di, par `df -h` mein kuch nahi badla. Kyunki nayi disk seedha use nahi hoti. Raasta hamesha yahi hai: disk, partition, file system, mount. Aur reboot ke baad bhi rahe, uske liye ek line `/etc/fstab` mein. Ek badlaav: is session mein Red Hat family ka server hai, Rocky Linux. Package tool `dnf` hai, sudo group `wheel`, baaki wahi Linux.

### [00:40 – 01:35] Scene 2: Disk ko Padhna: lsblk, MBR aur GPT
**[VISUAL: Terminal: `lsblk` with the system disk partitioned and `sdb`, `sdc` empty; `sudo blkid`. Side table: MBR vs GPT.]**

**(Voiceover):**
Sabse pehle `lsblk`: disks aur unke partitions ka ped. System wali disk par partitions aur mount points dikhte hain, nayi disks khaali. Naam kabhi andaaze se mat likho; cloud VM par ye `nvme1n1` jaise ho sakte hain, to size dekh kar pakka karo. `sudo blkid` file system aur UUID batata hai. Partition table do tarah ki hoti hai. MBR purana hai: chaar primary partitions, aur do terabyte tak; zyada chahiye to ek extended partition ke andar logical. GPT naya hai: 128 partitions aur badi disks. MBR ke liye `fdisk`, GPT ke liye `gdisk` ya `parted`, aur aaj ka `fdisk` dono samajhta hai.

### [01:35 – 04:05] Scene 3: Lab: Partition, Format, Mount
**[VISUAL: Terminal: `sudo fdisk /dev/sdb` with keys `n`, `p`, Enter, Enter, `+2G`, `w`; then the commands and real result.]**
```text
$ sudo mkfs.ext4 /dev/sdb1
$ sudo mkdir /data && sudo mount /dev/sdb1 /data
$ df -h /data
/dev/sdb1  2.0G  24K  1.8G  1% /data
```

**(Voiceover):**
Lab. `sudo fdisk /dev/sdb` kholo. `n` naya partition, `p` primary, number aur pehla sector default, aakhri mein `+2G`. `w` se likho; `w` se pehle disk par kuch nahi badalta. `sudo partprobe` kernel ko nayi table padhwata hai. Phir `mkfs.ext4` file system banata hai. Ruk kar device ka naam do baar padho, kyunki `mkfs` us par jo bhi tha sab mita deta hai. Phir `mkdir`, `mount`, aur `df -h` mein 2 GB hazir. Par ye mount reboot par gayab ho jaayega.

Is session ka ticket, ATITHI-005B. Mrs. Mehta kehti hain: "Records badhte ja rahe hain, jagah kam padegi. Aur site ko ek doosre tarah ke Linux server par bhi chalana hai, bina site band kiye aur bina data khoye." Done when: galat fstab line `mount -a` par pakdi jaaye, logical volume file system ke saath bade, XFS ko shrink karne par inkaar dikhe, firewall ka permanent rule reload ke baad live ho, aur SELinux wali 403 label theek karke 200 ho. Ant mein handover note likhna: asli VM par kya chala aur kya nahi, dono likhna.

### [04:05 – 04:50] Scene 4: /etc/fstab, aur Reboot se Pehle Test
**[VISUAL: The fstab line with its six fields labelled. Then terminal, real output with a deliberately wrong UUID.]**
```text
UUID=81ce8d99-...  /data  ext4  defaults  0  0
$ sudo mount -a
mount: /oops: can't find UUID=00000000-0000-0000-0000-000000000000.
```

**(Voiceover):**
`/etc/fstab` ki har line mein chhe khaane: device, mount point, type, options, dump aur fsck order. Device ki jagah UUID likho, jo `blkid` se milta hai, kyunki disk ka naam reboot par badal sakta hai, UUID nahi. Line jodne ke baad seedha reboot mat karo. `sudo umount /data`, phir `sudo mount -a`. Humne jaan boojh kar galat UUID likha, aur `mount -a` ne turant bata diya, jab hum abhi server par login the. Yahi line boot par milti to server atak sakta tha.

### [04:50 – 07:20] Scene 5: Lab: Swap
**[VISUAL: Terminal: second partition `+1G`, type `82`, then commands and result.]**
```text
$ sudo mkswap /dev/sdb2
Setting up swapspace version 1, size = 1024 MiB
$ sudo swapon /dev/sdb2
$ swapon --show
$ free -h | grep -i swap
```

**(Voiceover):**
Swap disk par wo jagah hai jahan kernel kam use hone wale memory pages bhejta hai jab RAM bharne lage. RAM se bahut dheema hai; ye safety hai, RAM ka badal nahi. Lab: `fdisk` mein `+1G` ka doosra partition, `t` se type `82`, `w`, `partprobe`. Yahan `mkfs` nahi, `mkswap`, phir `swapon`. `free -h` mein swap ek GB badh gaya. Pakka karne ke liye `fstab` mein UUID ke saath `swap swap defaults 0 0`, aur `sudo swapon -a` se jaancho.

### [07:20 – 07:40] Scene 6: Recap aur Bridge
**[VISUAL: A card: "disk → partition → file system → mount · fstab with UUID · mount -a before reboot · mkswap + swapon". Then `df -h` showing `/data` at 100% while another disk is empty.]**

**(Voiceover):**
Recap: partition, file system, mount, UUID wali fstab line, reboot se pehle `mount -a`, aur swap. Ek dikkat baaki hai. Partition ka size pakka hai. Kal `/data` bhar gaya to bada kaise karoge? Jawab LVM, agle episode mein.

---

# 📺 EPISODE 2: LVM

### [00:00 – 00:15] Scene 1: /data Bhar Gaya, Downtime Nahi Chahiye
**[VISUAL: `df -h` with `/data` at 100%. A ticket: "Booking chalti rehni chahiye."]**

**(Voiceover):**
`/data` 100 percent. Disk par jagah khaali hai, par normal partition ko chalte hue bada karna aasaan nahi, aur booking rukni nahi chahiye. LVM, Logical Volume Manager, isi ke liye hai.

### [00:15 – 00:50] Scene 2: PV, VG, LV aur Extents
**[VISUAL: Three layers: PV (`sdc1`, `sdc2`, `sdc3`) → VG `my_vg` as a grid → LV `my_lv1` with free space left.]**

**(Voiceover):**
Teen parat. Physical volume, PV: partitions ya disks jo aap LVM ko dete ho. Volume group, VG: un sab PVs ka ek pool. Logical volume, LV: pool mein se kaata gaya hissa, jis par file system aur mount lagta hai, normal partition ki tarah. Pool extents mein banta hai, default 4 MB. LV bada karna ho to VG se aur extents do; VG chhota pade to usme naya PV jodo.

### [00:50 – 03:20] Scene 3: Lab: Pehla Logical Volume
**[VISUAL: Terminal: three 2 GB partitions of type `8e` on `sdc`, then real output.]**
```text
$ sudo pvcreate /dev/sdc1 /dev/sdc2
$ sudo vgcreate my_vg /dev/sdc1 /dev/sdc2
$ sudo vgs
  my_vg   2   0   0 wz--n- 3.99g 3.99g
$ sudo lvcreate -n my_lv1 -L 1G my_vg
  Logical volume "my_lv1" created.
$ sudo mkfs.ext4 /dev/my_vg/my_lv1
$ df -h /events
/dev/mapper/my_vg-my_lv1  974M ... /events
```

**(Voiceover):**
Lab. `sdc` par do do GB ke teen partitions, type `8e`, yaani Linux LVM. `pvcreate` do partitions ko PV banata hai, teesra baad ke liye. `vgcreate` dono ko `my_vg` mein jodta hai. `vgs` mein 3.99 GB, yaani lagbhag chaar. `lvcreate` mein `-n` naam, bada `-L` size; chhota `-l` extents ki ginti leta hai. Path hamesha `/dev/VG/LV`. Aage wahi purana kaam: `mkfs`, `mkdir /events`, fstab line, `mount -a`. 1 GB ka volume `df` mein 974M dikhta hai, ye normal hai.

### [03:20 – 05:50] Scene 4: Lab: Chalte Hue Bada Karo
**[VISUAL: Terminal, real results highlighted.]**
```text
$ sudo lvextend -r -L +1G /dev/my_vg/my_lv1
  Extended file system ext4 on my_vg/my_lv1.
$ df -h /events        # 2.0G
$ sudo lvextend -L 3G /dev/my_vg/my_lv1
$ df -h /events        # abhi bhi 2.0G
$ sudo resize2fs /dev/my_vg/my_lv1
$ df -h /events        # 3.0G
$ sudo pvcreate /dev/sdc3 && sudo vgextend my_vg /dev/sdc3
```

**(Voiceover):**
`lvextend -r -L +1G`: volume ek GB bada, aur `df` mein 2 GB, bina unmount ke. Ab farq dekho. `-L 3G` bina plus ke matlab kul size 3 GB, aur bina `-r` ke LV to bada hua par `df` abhi bhi 2 GB. File system apne aap nahi badhta. `-r` na do to khud badhao: ext4 mein `resize2fs`, XFS mein `xfs_growfs` mount point ke saath. VG bhar jaaye to nayi partition `pvcreate` karke `vgextend` se pool mein jodo. Cloud par bhi yahi flow hai: disk attach, VG mein jodo, LV badhao.

### [05:50 – 06:35] Scene 5: Chhota Karna aur Hatana
**[VISUAL: Order list: backup → `umount` → shrink file system → shrink LV. Terminal, real XFS refusal.]**
```text
$ sudo umount /events
$ sudo lvreduce -r -L 1G /dev/my_vg/my_lv1
$ sudo lvreduce -r -L 512M /dev/my_vg/xfs_lv
  File system reduce is required and not supported (xfs).
```

**(Voiceover):**
Badhana surakshit hai, ghatana nahi. File system se pehle LV chhota hua to data gaya. Isliye pehle backup, phir `umount`, phir `lvreduce -r`, jo file system check karke pehle use ghatata hai, phir LV. Aur XFS, Red Hat family ka default, ghat hi nahi sakta; aakhri line wahi inkaar hai. Chhota karna sirf ext4 par. LV hatana ho to order: `umount`, fstab se line hatao, phir `lvremove`. Line reh gayi to `mount -a` bolega "special device does not exist", aur boot atak sakta hai.

### [06:35 – 06:55] Scene 6: Recap aur Bridge
**[VISUAL: A card: "PV → VG → LV → file system → mount · lvextend -r · shrink = file system first · XFS grows only". Then a browser: page not loading.]**

**(Voiceover):**
Recap: PV, VG, LV, `lvextend -r`, ghatane mein savdhani, aur XFS sirf badhta hai. Server mein jagah hai. Ab is par website chalani hai, aur Red Hat family ka firewall kholna hai. Agle episode mein.

---

# 📺 EPISODE 3: Apache aur firewalld

### [00:00 – 00:15] Scene 1: Server Par Page Hai, Browser Mein Nahi
**[VISUAL: Split screen: on the server `curl localhost` returns the page; on the laptop the browser keeps loading.]**

**(Voiceover):**
Server par `curl localhost` se page aata hai. Laptop se wahi page nahi khulta. Is episode mein Apache chalayenge, aur raaste ka firewall theek karenge.

### [00:15 – 00:55] Scene 2: httpd: Install aur Files ki Jagah
**[VISUAL: Terminal, real output; then a map of the Apache paths.]**
```text
$ sudo dnf install -y httpd
$ sudo systemctl enable --now httpd
$ curl -sI localhost | head -1
HTTP/1.1 403 Forbidden
$ echo "<h1>Swagat hai</h1>" | sudo tee /var/www/html/index.html
$ curl -sI localhost | head -1
HTTP/1.1 200 OK
$ grep apache /etc/passwd
apache:x:48:48:Apache:/usr/share/httpd:/sbin/nologin
```

**(Voiceover):**
Red Hat family mein Apache ka package aur service `httpd` hai; Ubuntu par `apache2`. Install, `enable --now`, aur pehla `curl`: 403. Folder khaali hai, aur Apache folder ki list nahi dikhata. `index.html` likhte hi 200. Naksha yaad rakho: main config `/etc/httpd/conf/httpd.conf`, extra files `conf.d` mein, pages `/var/www/html`, jise DocumentRoot kehte hain, aur logs `/var/log/httpd`. `apache` ek system user hai, `nologin` shell ke saath; web server ke worker processes isi se chalte hain.

### [00:55 – 01:30] Scene 3: firewalld: Zones, Runtime aur Permanent
**[VISUAL: Terminal, real output.]**
```text
$ sudo firewall-cmd --get-default-zone
public
$ sudo firewall-cmd --list-all
  services: cockpit dhcpv6-client ssh
```

**(Voiceover):**
Red Hat family ka firewall `firewalld` hai, command `firewall-cmd`. Rules zones mein bante hain, aur zone interface ya source address se judta hai. `list-all` padho: `ssh` hai, `http` nahi. Isliye bahar se page nahi khulta. Do tarah ke rules hote hain. Bina `--permanent` wala turant lagta hai, par reload ya reboot par chala jaata hai. `--permanent` wala save hota hai, par `--reload` tak lagta nahi.

### [01:30 – 04:00] Scene 4: Lab: Port Kholo, aur block vs drop
**[VISUAL: Terminal on the server, and a client on another machine, real results.]**
```text
client$ curl -m 5 http://SERVER_IP/        # timeout
$ sudo firewall-cmd --add-service=http --permanent
$ sudo firewall-cmd --list-services        # http abhi nahi
$ sudo firewall-cmd --reload
$ sudo firewall-cmd --list-services
cockpit dhcpv6-client http ssh
client$ curl http://SERVER_IP/             # page aa gaya

# block zone:  curl: (7) Failed to connect   (turant)
# drop zone:   curl: (28) Connection timed out after 4006 milliseconds
```

**(Voiceover):**
Lab. Pehle laptop se `curl`: timeout. `--add-service=http --permanent` lagao aur list dekho: `http` abhi nahi, kyunki permanent rule live nahi hota. `--reload` karo: ab hai, aur page khul gaya. Port number se kholna ho to `--add-port=8080/tcp`.

Aakhri do lines debugging mein bahut kaam aati hain. Client ke network ko `block` zone mein daala to turant "failed to connect": server ne mana ka jawab diya. `drop` mein 4 second baad timeout: koi jawab hi nahi. Turant inkaar aur lambi chuppi, dono alag kahani batate hain. Network ko zone mein daalne ke liye `--zone` ke saath `--add-source`.

### [04:00 – 06:30] Scene 5: Lab: Nayi DocumentRoot, aur 403
**[VISUAL: Terminal: new `/web`, two edits in `httpd.conf`, real result on an SELinux server.]**
```text
$ sudo apachectl configtest
Syntax OK
$ sudo systemctl restart httpd
$ curl -sI localhost | head -1
HTTP/1.1 403 Forbidden
$ ls -ld /web
drwxr-xr-x ... /web
```

**(Voiceover):**
Ab pages `/web` se dikhane hain. `mkdir /web`, usme `index.html`, aur `httpd.conf` mein do jagah path badlo: `DocumentRoot` aur uske neeche wala `Directory` block. `configtest` "Syntax OK", restart, aur `curl`: 403. Permissions `drwxr-xr-x`, sab padh sakte hain. Phir kyun?

Pehle Apache ka log padho: `tail /var/log/httpd/error_log`. Agar likha hai "client denied by server configuration", to Apache ki config mein galti hai, aam taur par `Directory` block badalna reh gaya. Agar "Permission denied" likha hai aur permissions sahi hain, to koi aur layer rok rahi hai.

### [06:30 – 06:50] Scene 6: Recap aur Bridge
**[VISUAL: A card: "httpd · DocumentRoot · error_log pehle · --permanent + --reload · block vs drop". Then a large "403?" over `/web`.]**

**(Voiceover):**
Recap: Apache ki files, firewalld ke zones, `--permanent` ke saath `--reload`, aur 403 par pehle log. Par ye 403 abhi baaki hai. Wo doosri layer SELinux hai. Agle episode mein use band kiye bina theek karenge.

---

# 📺 EPISODE 4: SELinux aur NAT

### [00:00 – 00:15] Scene 1: Permissions Sahi, Phir Bhi 403
**[VISUAL: `ls -ld /web` fine, browser 403. A search result suggesting `SELINUX=disabled`, crossed out.]**

**(Voiceover):**
Permissions sahi, config sahi, phir bhi 403. Search karoge to salaah milegi: SELinux band kar do. Mat karo. Isse poori suraksha parat chali jaati hai, aur asli ilaaj do command ka hai.

### [00:15 – 01:00] Scene 2: SELinux: DAC, MAC aur Labels
**[VISUAL: Terminal, real output; the type field highlighted.]**
```text
$ getenforce
Enforcing
$ ls -Zd /var/www/html          # ...:httpd_sys_content_t:...
$ ps -eZ | grep httpd           # ...:httpd_t:...
$ ls -ldZ /web                  # ...:default_t:...
```

**(Voiceover):**
`chmod` aur `chown` wali permissions DAC hain: file ka owner tay karta hai. SELinux MAC hai: system ki policy tay karti hai, owner badal nahi sakta. Dono paar karni padti hain. SELinux har process aur file par label lagata hai, aur roz ke kaam mein label ka type dekhna kaafi hai. Apache ka process `httpd_t` hai, aur policy use `httpd_sys_content_t` wali files padhne deti hai. `/web` ka type `default_t` hai, isliye inkaar. Modes teen hain: Enforcing rokta aur likhta hai, Permissive sirf likhta hai, Disabled kuch nahi karta.

### [01:00 – 03:30] Scene 3: Lab: Saboot, phir Label Theek Karo
**[VISUAL: Terminal, real output from the Rocky VM.]**
```text
$ sudo ausearch -m AVC -ts recent
avc: denied { getattr } ... comm="httpd" path="/web/index.html"
     scontext=...httpd_t tcontext=...default_t
$ sudo setenforce 0     # curl: 200
$ sudo setenforce 1     # curl: 403
$ sudo semanage fcontext -a -t httpd_sys_content_t "/web(/.*)?"
$ sudo restorecon -Rv /web
Relabeled /web from ...default_t to ...httpd_sys_content_t
                        # curl: 200, mode Enforcing
```

**(Voiceover):**
Lab. Pehle saboot: `ausearch -m AVC`. Line padho: `denied`, kisne maanga, `httpd`, kis file par, aur file ka label `default_t`. Pakka karne ke liye `setenforce 0`, yaani permissive: 200. To rokne wala SELinux hi tha. Turant `setenforce 1`.

Ab ilaaj. `semanage fcontext -a` policy mein likhta hai ki `/web` aur uske andar ka label kya hona chahiye. Ye label lagata nahi; `restorecon -Rv` lagata hai. `curl` 200, Enforcing mein hi, aur humare VM par reboot ke baad bhi raha. `semanage` na mile to `policycoreutils-python-utils` install karo. Script mein `ausearch` chalao to ant mein `</dev/null` lagao, warna wo baaki script ko input samajh kar padh leta hai.

### [03:30 – 04:15] Scene 4: NAT: Masquerade
**[VISUAL: Internal machines 172.25.1.1 to .3, a gateway with internal and public addresses; source address rewritten at the gateway; reply comes back.]**
```text
$ sudo firewall-cmd --add-masquerade --permanent
$ sudo firewall-cmd --reload
$ sudo firewall-cmd --list-all | grep masquerade
  masquerade: yes
```

**(Voiceover):**
Private address jaise `172.25.1.1` internet par route nahi hote, to andar ki machine bahar kaise baat kare? Gateway machine bahar jaate packet ka source address apne public address se badal deta hai, connection table mein note karta hai, aur jawab sahi machine tak lautata hai. Ise masquerade kehte hain. Bahar wala andar ka address nahi dekhta. Cloud mein yahi kaam NAT gateway karta hai. Humne rule on hota dekha hai; do machines ke beech asli traffic is lab mein test nahi hua.

### [04:15 – 06:45] Scene 5: Lab: Port Forwarding aur Rich Rules
**[VISUAL: Terminal, real results; then a rich rule on screen.]**
```text
$ sudo firewall-cmd --permanent --add-forward-port=port=8080:proto=tcp:toport=80
$ sudo firewall-cmd --reload
$ curl -m 3 localhost:8080            # kuch nahi
client$ curl http://SERVER_IP:8080/   # 200

rule family="ipv4" source address="172.17.0.0/16" service name="http" reject
```

**(Voiceover):**
Port forwarding bahar se aane wale connection ko andar bhejta hai. Yahan 8080 par aaya request port 80 wale Apache ko gaya. Dhyaan do: server ke apne `localhost` se ye nahi chala, bahar se chala. Ye rule bahar se aane wale traffic par lagta hai, isliye test bhi bahar se karo. Doosri machine par bhejna ho to `toaddr=IP` jodo aur masquerade on rakho. Jab simple options kaafi na hon to rich rule: ek rule mein source, service aur action. Neeche wala rule us network ka `http` reject karta hai. Poora grammar `man firewalld.richlanguage` mein. Test ke baad ye rules hata do.

### [06:45 – 07:10] Scene 6: Recap aur Bridge
**[VISUAL: A card: "getenforce · ls -Z · ausearch · semanage fcontext + restorecon · never disable · masquerade = out · forward-port = in". Then a long shell history.]**

**(Voiceover):**
Recap: SELinux band nahi karte, label theek karte hain. Masquerade andar se bahar, port forwarding bahar se andar. Aur shell history dekho: in chaar episodes mein kitni commands haath se chalayin. Kal doosre server par dobara? Agle session mein inhe script banana seekhenge: Bash scripting.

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
| Apache | `sudo dnf install -y httpd`, `sudo systemctl enable --now httpd`, `sudo apachectl configtest`, `sudo tail /var/log/httpd/error_log` |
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
