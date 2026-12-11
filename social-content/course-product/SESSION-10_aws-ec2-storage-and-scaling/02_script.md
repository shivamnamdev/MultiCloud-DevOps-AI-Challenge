# ✍️ 02: SCRIPT — SESSION-10: EC2 Storage & Scaling
### *DevOps with AI: Build, Ship, Fix — Original Hinglish Script (Faceless Production Edition)*
*Rules (technical-first, 2026-12-11): open each episode on a real problem; problem → command or screen → read the result → next step; hands-on lab in every episode; binge bridge. No story or decoder scenes, no analogy beside commands. Results come from the runs recorded in `03_lab_guide.md` (real AWS in ap-south-1 for the zone error, new volume, mount, snapshot restore, AMI and Auto Scaling). Console screens, online volume resize, XFS, Elastic IP, instance refresh, scheduled scaling and prices were not tested.*

## 🎯 Production Metadata
- **Script ID:** `DEVOPS-S10`
- **Focus:** Instance families, EBS volumes (types, attach, format and mount, resize online), snapshots, Elastic IP, AMIs, vertical vs horizontal scaling, launch templates, Auto Scaling Groups (target tracking, scheduled scaling, health)
- **Builds on:** Session 05B (partition, file system, `/etc/fstab`, LVM). Students who skipped it should watch Episode 1 of that session first.
- **Lab project:** the booking page from Session 08, served by one EC2 instance that grows into several.
- **Cost rule:** every lab ends with deleting the volumes, snapshots, AMI, the AMI's snapshot and the Auto Scaling Group. A forgotten group keeps launching instances.
- **Episodes:**
  - Episode 1: Instance Types aur EBS
  - Episode 2: Snapshot aur Elastic IP
  - Episode 3: Custom AMI
  - Episode 4: Launch Template aur Auto Scaling Group

---

# 📺 EPISODE 1: Instance Types aur EBS

### [00:00 – 00:25] Scene 1: Site Slow Hai, Error Koi Nahi
**[VISUAL: A page loading slowly; the logs show no errors; a CloudWatch graph of CPU credit balance sliding to zero.]**

**(Voiceover):**
Site sust hai, logs mein koi error nahi, aur restart se kuch nahi badla. Kabhi iska jawab code mein nahi, instance mein hota hai: size galat hai, ya CPU credits khatm ho gaye. Aaj instance type chunna, aur data ke liye alag disk lagana.

### [00:25 – 01:25] Scene 2: Instance Family aur Size
**[VISUAL: A table: `t`, `m` general · `c` compute · `r` memory · `i` storage · `g`, `p` GPU. Then a CPU graph at 8 percent for two weeks.]**

**(Voiceover):**
Instance type ka pehla akshar family batata hai. `t` aur `m` aam kaam ke liye. `c` jab CPU zyada chahiye. `r` jab RAM zyada chahiye. `i` bahut tez local storage ke liye. `g` aur `p` GPU ke liye. `t` family sasti aur burstable hai: halke samay mein CPU credits jodti hai, tez kaam mein kharch karti hai. Credits khatm hone par `t2` default mein dheema ho jaata hai. `t3` default mein unlimited mode mein hota hai: speed milti rehti hai, par extra paisa lag sakta hai. Size anumaan se nahi, metrics se chuno. Do hafte se CPU aath percent par hai to instance shayad bada hai. Type badalne ke liye instance stop karna padta hai.

### [01:25 – 02:20] Scene 3: EBS aur Instance Store
**[VISUAL: An instance with a network volume (EBS) and a local disk (instance store); below, `gp3`, `io2`, `st1`, `sc1`.]**

**(Voiceover):**
EBS, Elastic Block Store, network se judi disk hai. Wo instance se alag jeeti hai: detach karke usi Availability Zone ke doosre instance par laga sakte ho. Dhyaan: root volume terminate par default mein delete ho jaata hai. Instance store instance ke host par lagi local disk hai. Tez hai, par instance stop ya terminate hua to data gaya. Types: `gp3` general-purpose SSD, aam taur par pehli pasand, aur usi size ke purane `gp2` se aksar sasta. `io2` database jaise tez kaam ke liye. `st1` aur `sc1` sasti HDD, bade sequential data ke liye. Volume jab tak hai, paisa lagta hai, laga ho ya nahi.

### [02:20 – 04:50] Scene 4: Lab: Volume Lagao, Format Karo, Mount Karo
**[VISUAL: Terminal: attach error from the wrong zone; create in the right zone; on the instance, lsblk, blkid, mkfs, mount, fstab.]**
```text
$ aws ec2 attach-volume --volume-id <VOL> --instance-id <ID> --device /dev/sdf
An error occurred (InvalidVolume.ZoneMismatch) ... is not in the same availability zone as instance

$ lsblk                              # naya disk: nvme1n1
$ sudo blkid /dev/nvme1n1; echo $?
2                                    # kuch print nahi hua: disk khaali
$ sudo mkfs -t ext4 /dev/nvme1n1
$ sudo mkdir /data && sudo mount /dev/nvme1n1 /data
$ sudo blkid /dev/nvme1n1            # UUID yahan se
$ echo 'UUID=<UUID> /data ext4 defaults,nofail 0 2' | sudo tee -a /etc/fstab
$ sudo umount /data && sudo mount -a && df -h /data
```

**(Voiceover):**
Lab. Pehle galti dekho: doosre zone mein volume banao aur attach karo. `ZoneMismatch`. Ab instance wale zone mein 8 GB `gp3` banao aur attach karo. Hamare naye volume par default 3000 IOPS aur 125 MB per second tha. Instance par `lsblk` se naam dekho; device ka naam alag ho sakta hai. `blkid` kuch na de aur exit code do ho, to disk khaali hai. Tabhi `mkfs` chalao, kyunki wo disk ka sab mita deta hai. Poori disk par file system banaya, partition nahi. Phir mount, aur `fstab` mein UUID ke saath line. `nofail` kehta hai: volume na mile to bhi boot poora karo. Reboot se pehle `umount` aur `mount -a` se jaancho. Amazon Linux par aksar `xfs` milega: `mkfs.xfs`.

### [04:50 – 05:05] Scene 5: Recap aur Bridge
**[VISUAL: A card: "family by workload · EBS same AZ · blkid → mkfs → mount → fstab nofail". Then a deleted folder.]**

**(Voiceover):**
Recap: kaam ke hisaab se family, EBS aur instance store ka farq, aur Session 5B wale commands cloud disk par. Aur agar kisi ne data delete kar diya? Agle episode mein.

---

# 📺 EPISODE 2: Snapshot aur Elastic IP

### [00:00 – 00:20] Scene 1: Data Delete Ho Gaya
**[VISUAL: `rm -r` on a data folder; an empty `ls`.]**

**(Voiceover):**
Ek galat `rm`, aur booking ka data gaya. EBS volume sahi chal raha hai, par jo mit gaya wo mit gaya. Bachaata wahi hai jo pehle se liya ho, aur jise wapas laakar dekha ho.

### [00:20 – 01:10] Scene 2: Snapshot
**[VISUAL: Three snapshots on a timeline: the first full, later ones only changed blocks; arrows to another zone and another Region.]**

**(Voiceover):**
Snapshot EBS volume ki ek point-in-time copy hai. Pehle snapshot mein saara likha hua data jaata hai, baad walon mein sirf badle hue blocks, isliye wo incremental hain. Snapshot se naya volume usi Region ke kisi bhi AZ mein ban sakta hai, aur disaster recovery ke liye snapshot doosre Region mein copy hota hai. Snapshot se bana volume pehli baar padhne mein dheema ho sakta hai. Haath se roz mat lo: Data Lifecycle Manager ya AWS Backup schedule par lete hain. Aur chalte database ka snapshot lene se pehle socho ki data disk par poora likha gaya hai ya nahi.

### [01:10 – 01:55] Scene 3: Private, Public aur Elastic IP
**[VISUAL: Private IP inside the VPC; public IP changing after stop and start; an Elastic IP moved from one instance to another.]**

**(Voiceover):**
Instance ka private IP VPC ke andar kaam karta hai. Internet ke liye public IP milta hai, jo stop aur start ke baad badal sakta hai. Pakka address chahiye to Elastic IP: static public IP, jo aapke account ka hai aur ek instance se doosre par move hota hai. Public IPv4 par charge lagta hai, aur khaali pada Elastic IP bhi paisa leta hai. Production mein users ko IP nahi, DNS naam dete hain, jiske peeche load balancer hota hai. Wo agle sessions mein.

### [01:55 – 02:35] Scene 4: Volume Bada Karo, Instance Chalte Hue
**[VISUAL: Modify volume 8 → 12 GB; lsblk shows 12G while df shows 8G; resize2fs; df shows 12G.]**
```text
$ lsblk                          # disk: 12G
$ df -h /data                    # file system: abhi bhi 8G
$ sudo resize2fs /dev/nvme1n1    # ext4
$ sudo xfs_growfs /data          # xfs ho to ye
$ df -h /data
```

**(Voiceover):**
Disk bharne lagi to instance rokne ki zaroorat nahi. Volume modify karo aur size badhao. Par isse sirf disk badi hoti hai, file system nahi: `lsblk` naya size dikhayega aur `df` purana. ext4 par `resize2fs`, xfs par `xfs_growfs`. Agar disk par partition hota, jaise root volume par aksar hota hai, to pehle partition bhi badhana padta. Do seemaayein: volume badhta hai, ghatta nahi; aur lagataar badlaav par AWS limit lagata hai. Ye resize humne khud test nahi kiya.

### [02:35 – 05:05] Scene 5: Lab: Snapshot se Restore
**[VISUAL: Write a file; create snapshot; wait for Completed; create volume; attach; mount at /restore; read the file.]**
```text
$ echo "important" | sudo tee /data/note.txt && sync
$ aws ec2 create-snapshot --volume-id <VOL> --query SnapshotId --output text
$ aws ec2 wait snapshot-completed --snapshot-ids <SNAP>
$ aws ec2 create-volume --snapshot-id <SNAP> --availability-zone <AZ> --volume-type gp3
$ aws ec2 attach-volume --volume-id <NEW_VOL> --instance-id <ID> --device /dev/sdg
$ sudo mkdir /restore && sudo mount /dev/nvme2n1 /restore
$ cat /restore/note.txt
important
```

**(Voiceover):**
Lab. `/data` mein file likho aur `sync` karo. Snapshot lo aur `wait` se uske completed hone tak ruko; hamare lagbhag khaali 8 GB volume par ek minute laga. Snapshot se naya volume usi zone mein banao, attach karo, aur `lsblk` se naam dekh kar `/restore` par mount karo. File wapas mil gayi. Naye volume ka UUID purane jaisa hi hota hai; ext4 par dono saath mount ho gaye. xfs par `-o nouuid` lagana pad sakta hai. Backup tabhi backup hai jab restore karke dekha ho. Ab safai: `/restore` unmount, extra volume detach aur delete, aur snapshot delete.

### [05:05 – 05:15] Scene 6: Recap aur Bridge
**[VISUAL: A card: "snapshot = incremental · test the restore · volume, then file system". Then one server configured by hand, and twenty empty ones.]**

**(Voiceover):**
Recap: snapshot, restore test, IP ke teen prakaar aur online resize. Ab agar yahi set-up server bees baar chahiye, to? Custom AMI.

---

# 📺 EPISODE 3: Custom AMI

### [00:00 – 00:20] Scene 1: Bees Server, Haath se?
**[VISUAL: The same install commands typed again and again; one server has a different version.]**

**(Voiceover):**
Ek server haath se set up karna theek hai. Bees karoge to kahin ek package chhootega, kahin version alag hoga, aur bug sirf ek server par aayega. Ek baar set up karo, uski image banao, aur usi se sab launch karo.

### [00:20 – 01:00] Scene 2: AMI Andar se
**[VISUAL: An AMI opened: root volume snapshot, launch permissions, block device mapping; "per Region".]**

**(Voiceover):**
AMI, Amazon Machine Image, mein teen cheezein hoti hain: root volume ka snapshot, launch permissions yaani kaun use kar sakta hai, aur block device mapping yaani kaun si disk kahan lagegi. AMI ek Region ki cheez hai; doosre Region mein copy karni padti hai. Wo us machine ka architecture bhi le jaata hai: x86 ki image ARM instance par nahi chalegi. Doosre account se share karne se pehle andar ke secrets zaroor dekho.

### [01:00 – 01:40] Scene 3: Golden AMI ya User Data
**[VISUAL: Left "bake everything: fast start, rebuild on change"; right "base AMI + user data: flexible, slower start"; middle "bake slow, configure fast".]**

**(Voiceover):**
Do raaste hain. Golden AMI: sab pehle se andar, instance jaldi taiyaar, par har badlaav par nayi image. Base AMI aur user data: lacheela, par har start par install ka samay aur fail hone ka mauka. Beech ka raasta: jo dheere install hota hai aur kam badalta hai, wo image mein. Jo roz badalta hai, wo start ya deploy ke waqt. Aur image purani hoti hai, to security patches ke liye dobara banani padti hai.

### [01:40 – 02:20] Scene 4: Image se Pehle Safai
**[VISUAL: Checks: `.env` file, shell history, authorized_keys, old logs; "No reboot" option on Create image.]**

**(Voiceover):**
Server par jo hai, wo har copy mein jaayega. Image se pehle dekho: password ya `.env` wali file, shell history mein secret, `authorized_keys` mein kisi ki purani key, aur bhare hue logs. Create image default mein instance ko reboot karta hai, taaki file system saaf haalat mein copy ho. No reboot chuno to downtime nahi, par data adhura aa sakta hai. Isliye production mein aksar image ek alag build instance se banti hai.

### [02:20 – 04:50] Scene 5: Lab: Apna AMI Banao
**[VISUAL: Create image `atithi-web-v1`; wait; launch with no user data; browser shows the page with the builder's hostname; deregister; delete snapshot.]**
```text
$ aws ec2 create-image --instance-id <ID> --name atithi-web-v1 --query ImageId --output text
$ aws ec2 wait image-available --image-ids <AMI>
$ aws ec2 describe-images --image-ids <AMI> \
    --query "Images[0].BlockDeviceMappings[0].Ebs.SnapshotId" --output text
$ aws ec2 delete-snapshot --snapshot-id <SNAP>
An error occurred (InvalidSnapshot.InUse) ...
$ aws ec2 deregister-image --image-id <AMI>
$ aws ec2 delete-snapshot --snapshot-id <SNAP>
```

**(Voiceover):**
Lab. Session 8 wali user data se nginx server banao, aur usse `atithi-web-v1` image. Hamare run mein image lagbhag teen minute mein available hui. Ab us image se naya instance launch karo, user data khaali. Page pehle se chalu hai. Par dhyaan se padho: hostname builder wala likha hai, kyunki page image mein jam gaya tha. Har instance apna naam dikhaye, iske liye boot par page dobara likhna padega; lab files mein `userdata_asg.sh` yahi karti hai. Image Episode 4 mein chahiye, to rakho. Safai ka kram yaad rakho: pehle deregister, phir snapshot delete. Deregister karne se snapshot apne aap nahi jaata, aur paisa chalta rehta hai.

### [04:50 – 05:05] Scene 6: Recap aur Bridge
**[VISUAL: A card: "clean → image → launch · deregister, then delete snapshot". Then a traffic graph with a sharp spike.]**

**(Voiceover):**
Recap: AMI ke teen hisse, bake aur user data ka santulan, safai aur delete ka kram. Ab sale ke din traffic chaar guna ho jaaye to server kaun badhayega? Auto Scaling.

---

# 📺 EPISODE 4: Auto Scaling

### [00:00 – 00:20] Scene 1: Sale ka Din
**[VISUAL: A traffic spike at 8 pm; one server at 100% CPU; timeouts.]**

**(Voiceover):**
Sale shuru, traffic achanak chaar guna, aur akela server sau percent CPU par. Aap haath se naya server banaoge to tab tak customer ja chuke honge. Servers ko apne aap badhna, ghatna aur marne par wapas aana chahiye.

### [00:20 – 00:55] Scene 2: Vertical aur Horizontal
**[VISUAL: One server growing bigger vs more identical servers; data moved out to a database and S3.]**

**(Voiceover):**
Vertical scaling: wahi server bada karo. Seema hai, aur EC2 par type badalne ke liye stop karna padta hai. Horizontal scaling: usi jaise aur servers jodo. Ek gire to baaki chalte hain. Shart ye hai ki app stateless ho: booking ka data database mein, files S3 jaisi jagah par, aur server par sirf code. Database ke liye vertical aaj bhi aam hai; web servers ke liye horizontal.

### [00:55 – 01:35] Scene 3: Launch Template aur Auto Scaling Group
**[VISUAL: Launch template fields; ASG with min, desired, max across two subnets; a CPU target.]**
```text
$ aws autoscaling create-auto-scaling-group --auto-scaling-group-name atithi-asg \
    --launch-template 'LaunchTemplateName=atithi-web,Version=$Latest' \
    --min-size 1 --max-size 2 --desired-capacity 1 --vpc-zone-identifier "<SUBNET_A>,<SUBNET_B>"
```

**(Voiceover):**
Launch template batata hai server kaisa ho: AMI, instance type, key pair, security group, IAM role aur user data. Auto Scaling Group batata hai kitne hon aur kahan. Minimum se kam nahi, maximum se zyada nahi, desired abhi ka lakshya. Do AZs ke subnets do, taaki ek zone girne par doosra chale. Target tracking policy kehti hai, jaise, average CPU chalees percent ke aas paas rakho, aur group khud servers jodta hatata hai. Unhealthy instance ko wo badal deta hai.

### [01:35 – 02:10] Scene 4: Pehle se Taiyari: Schedule aur Warm-up
**[VISUAL: A calendar with a sale day; a scheduled action before it; a warm-up timer; scale-out fast, scale-in slow.]**

**(Voiceover):**
Target tracking load aane ke baad react karta hai. Sale ki tareekh pata ho to scheduled scaling se pehle hi minimum badha do, aur baad mein wapas. Naye instance ko page serve karne mein samay lagta hai, isliye warm-up set karo, taaki aadha taiyaar server hisaab bigaade nahi. Aur ghatana jaan boojh kar dheere hota hai, taaki traffic wapas aaye to servers maujood hon.

### [02:10 – 02:50] Scene 5: Naya Version: Instance Refresh
**[VISUAL: Launch template version 2; instance refresh with minimum healthy percentage; servers replaced in batches.]**

**(Voiceover):**
Page ka naya version aaya aur nayi AMI bani. Launch template ka naya version banao, aur group par instance refresh chalao. Wo purane instances ko thode thode karke badalta hai, aur aap batate ho ki kam se kam kitne percent healthy rahein. Kharab image ho to wahi sab jagah phail jaayegi, isliye pehle ek instance par test karo aur health check sahi rakho. Instance refresh aur scheduled scaling humne khud test nahi kiye.

### [02:50 – 05:20] Scene 6: Lab: Group Banao, Server Girao, Load Do
**[VISUAL: Create the group; terminate one instance; Activity shows a replacement; stress-ng; a second instance appears; delete the group.]**
```text
$ aws ec2 terminate-instances --instance-ids <ID>       # group naya banayega
$ aws autoscaling set-desired-capacity --auto-scaling-group-name atithi-asg --desired-capacity 3
... New SetDesiredCapacity value 3 is above max value 2
$ stress-ng --cpu 2 --timeout 900                       # instance par
$ aws autoscaling delete-auto-scaling-group --auto-scaling-group-name atithi-asg
An error occurred (ResourceInUse) ...
$ aws autoscaling update-auto-scaling-group --auto-scaling-group-name atithi-asg --min-size 0 --desired-capacity 0
$ aws autoscaling delete-auto-scaling-group --auto-scaling-group-name atithi-asg
```

**(Voiceover):**
Is session ka ticket, ATITHI-010. Mrs. Mehta kehti hain: "Koi booking kabhi gum nahi honi chahiye, aur sale ke din servers apne aap badh jaayein." Done when: data snapshot se wapas aaye, AMI se server bane, mara hua instance wapas aaye, aur load par group bade.

Lab. `atithi-web-v1` aur `userdata_asg.sh` se launch template, phir group: do subnets, minimum ek, maximum do, CPU target chalees. Maximum do isliye ki naye account par vCPU limit chhoti ho sakti hai. Account ka pehla group dheere shuru ho sakta hai. Ek instance terminate karo: hamare run mein replacement lagbhag paune do minute mein shuru hua. Phir `stress-ng` chalao. Hamare yahan doosra instance lagbhag saadhe chhe minute baad juda, aur load hatne par hat gaya. Ant mein group ko zero karke delete karo, phir launch template, image, uska snapshot aur extra volumes.

### [05:20 – 05:35] Scene 7: Recap aur Bridge
**[VISUAL: A card: "launch template + ASG · min / desired / max · two AZs · warm-up · delete the group first". Then two servers with two different IP addresses.]**

**(Voiceover):**
Recap: horizontal scaling, launch template, Auto Scaling Group aur self-healing. Ab do server hain aur do address. User kis par jaaye? Load balancer, agle session mein.

---

# 📎 Student handout: Session 10 cheat sheet
*Not spoken. Shown on screen at the end, or given as a download.*

| Kaam | Command ya yaad rakho |
|---|---|
| Disk dekhna | `lsblk`, `sudo blkid /dev/nvme1n1`, `df -h` |
| Format aur mount | `sudo mkfs -t ext4 /dev/nvme1n1`, `sudo mount /dev/nvme1n1 /data` |
| Pakka mount | `/etc/fstab`: `UUID=<uuid> /data ext4 defaults,nofail 0 2`; test `sudo mount -a` |
| Volume bada karna | Modify volume; phir `resize2fs` (ext4) ya `xfs_growfs` (xfs) |
| EBS | Network disk; usi AZ mein; gp3 pehli pasand; sirf badhta hai |
| Instance store | Local disk; stop par data gaya |
| Snapshot | Incremental; restore test zaroori; DLM ya AWS Backup |
| Elastic IP | Static public IP; khaali ho to bhi charge |
| AMI | Region ki cheez; deregister, phir snapshot delete |
| Launch template | AMI, type, key, SG, role, user data |
| ASG | min / desired / max; multi-AZ; target tracking; scheduled; warm-up |
| Safai | ASG zero aur delete, template, AMI, snapshots, volumes, Elastic IP |
