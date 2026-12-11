# 🎙️ 02a: TELEPROMPTER / READ-ALOUD SCRIPT: SESSION-10_aws-ec2-storage-and-scaling

*Extracted word-for-word from `02_script.md` by `tools/teleprompter/extract.py` (voiceover prose only; [VISUAL] directives, code fences and metadata removed; markdown stripped). If you edit spoken text, edit the script first, then re-run extraction. `teleprompter/` videos are built from this file.*

**Spoken words:** ~1,714 · **Episodes:** 4

---

# EPISODE 1: Instance Types aur EBS

## Site Slow Hai, Error Koi Nahi

Site sust hai, logs mein koi error nahi, aur restart se kuch nahi badla. Kabhi iska jawab code mein nahi, instance mein hota hai: size galat hai, ya CPU credits khatm ho gaye. Aaj instance type chunna, aur data ke liye alag disk lagana.

## Instance Family aur Size

Instance type ka pehla akshar family batata hai. t aur m aam kaam ke liye. c jab CPU zyada chahiye. r jab RAM zyada chahiye. i bahut tez local storage ke liye. g aur p GPU ke liye. t family sasti aur burstable hai: halke samay mein CPU credits jodti hai, tez kaam mein kharch karti hai. Credits khatm hone par t2 default mein dheema ho jaata hai. t3 default mein unlimited mode mein hota hai: speed milti rehti hai, par extra paisa lag sakta hai. Size anumaan se nahi, metrics se chuno. Do hafte se CPU aath percent par hai to instance shayad bada hai. Type badalne ke liye instance stop karna padta hai.

## EBS aur Instance Store

EBS, Elastic Block Store, network se judi disk hai. Wo instance se alag jeeti hai: detach karke usi Availability Zone ke doosre instance par laga sakte ho. Dhyaan: root volume terminate par default mein delete ho jaata hai. Instance store instance ke host par lagi local disk hai. Tez hai, par instance stop ya terminate hua to data gaya. Types: gp3 general-purpose SSD, aam taur par pehli pasand, aur usi size ke purane gp2 se aksar sasta. io2 database jaise tez kaam ke liye. st1 aur sc1 sasti HDD, bade sequential data ke liye. Volume jab tak hai, paisa lagta hai, laga ho ya nahi.

## Lab: Volume Lagao, Format Karo, Mount Karo

Lab. Pehle galti dekho: doosre zone mein volume banao aur attach karo. ZoneMismatch. Ab instance wale zone mein 8 GB gp3 banao aur attach karo. Hamare naye volume par default 3000 IOPS aur 125 MB per second tha. Instance par lsblk se naam dekho; device ka naam alag ho sakta hai. blkid kuch na de aur exit code do ho, to disk khaali hai. Tabhi mkfs chalao, kyunki wo disk ka sab mita deta hai. Poori disk par file system banaya, partition nahi. Phir mount, aur fstab mein UUID ke saath line. nofail kehta hai: volume na mile to bhi boot poora karo. Reboot se pehle umount aur mount -a se jaancho. Amazon Linux par aksar xfs milega: mkfs.xfs.

## Recap aur Bridge

Recap: kaam ke hisaab se family, EBS aur instance store ka farq, aur Session 5B wale commands cloud disk par. Aur agar kisi ne data delete kar diya? Agle episode mein.

---

# EPISODE 2: Snapshot aur Elastic IP

## Data Delete Ho Gaya

Ek galat rm, aur booking ka data gaya. EBS volume sahi chal raha hai, par jo mit gaya wo mit gaya. Bachaata wahi hai jo pehle se liya ho, aur jise wapas laakar dekha ho.

## Snapshot

Snapshot EBS volume ki ek point-in-time copy hai. Pehle snapshot mein saara likha hua data jaata hai, baad walon mein sirf badle hue blocks, isliye wo incremental hain. Snapshot se naya volume usi Region ke kisi bhi AZ mein ban sakta hai, aur disaster recovery ke liye snapshot doosre Region mein copy hota hai. Snapshot se bana volume pehli baar padhne mein dheema ho sakta hai. Haath se roz mat lo: Data Lifecycle Manager ya AWS Backup schedule par lete hain. Aur chalte database ka snapshot lene se pehle socho ki data disk par poora likha gaya hai ya nahi.

## Private, Public aur Elastic IP

Instance ka private IP VPC ke andar kaam karta hai. Internet ke liye public IP milta hai, jo stop aur start ke baad badal sakta hai. Pakka address chahiye to Elastic IP: static public IP, jo aapke account ka hai aur ek instance se doosre par move hota hai. Public IPv4 par charge lagta hai, aur khaali pada Elastic IP bhi paisa leta hai. Production mein users ko IP nahi, DNS naam dete hain, jiske peeche load balancer hota hai. Wo agle sessions mein.

## Volume Bada Karo, Instance Chalte Hue

Disk bharne lagi to instance rokne ki zaroorat nahi. Volume modify karo aur size badhao. Par isse sirf disk badi hoti hai, file system nahi: lsblk naya size dikhayega aur df purana. ext4 par resize2fs, xfs par xfs_growfs. Agar disk par partition hota, jaise root volume par aksar hota hai, to pehle partition bhi badhana padta. Do seemaayein: volume badhta hai, ghatta nahi; aur lagataar badlaav par AWS limit lagata hai. Ye resize humne khud test nahi kiya.

## Lab: Snapshot se Restore

Lab. /data mein file likho aur sync karo. Snapshot lo aur wait se uske completed hone tak ruko; hamare lagbhag khaali 8 GB volume par ek minute laga. Snapshot se naya volume usi zone mein banao, attach karo, aur lsblk se naam dekh kar /restore par mount karo. File wapas mil gayi. Naye volume ka UUID purane jaisa hi hota hai; ext4 par dono saath mount ho gaye. xfs par -o nouuid lagana pad sakta hai. Backup tabhi backup hai jab restore karke dekha ho. Ab safai: /restore unmount, extra volume detach aur delete, aur snapshot delete.

## Recap aur Bridge

Recap: snapshot, restore test, IP ke teen prakaar aur online resize. Ab agar yahi set-up server bees baar chahiye, to? Custom AMI.

---

# EPISODE 3: Custom AMI

## Bees Server, Haath se?

Ek server haath se set up karna theek hai. Bees karoge to kahin ek package chhootega, kahin version alag hoga, aur bug sirf ek server par aayega. Ek baar set up karo, uski image banao, aur usi se sab launch karo.

## AMI Andar se

AMI, Amazon Machine Image, mein teen cheezein hoti hain: root volume ka snapshot, launch permissions yaani kaun use kar sakta hai, aur block device mapping yaani kaun si disk kahan lagegi. AMI ek Region ki cheez hai; doosre Region mein copy karni padti hai. Wo us machine ka architecture bhi le jaata hai: x86 ki image ARM instance par nahi chalegi. Doosre account se share karne se pehle andar ke secrets zaroor dekho.

## Golden AMI ya User Data

Do raaste hain. Golden AMI: sab pehle se andar, instance jaldi taiyaar, par har badlaav par nayi image. Base AMI aur user data: lacheela, par har start par install ka samay aur fail hone ka mauka. Beech ka raasta: jo dheere install hota hai aur kam badalta hai, wo image mein. Jo roz badalta hai, wo start ya deploy ke waqt. Aur image purani hoti hai, to security patches ke liye dobara banani padti hai.

## Image se Pehle Safai

Server par jo hai, wo har copy mein jaayega. Image se pehle dekho: password ya .env wali file, shell history mein secret, authorized_keys mein kisi ki purani key, aur bhare hue logs. Create image default mein instance ko reboot karta hai, taaki file system saaf haalat mein copy ho. No reboot chuno to downtime nahi, par data adhura aa sakta hai. Isliye production mein aksar image ek alag build instance se banti hai.

## Lab: Apna AMI Banao

Lab. Session 8 wali user data se nginx server banao, aur usse atithi-web-v1 image. Hamare run mein image lagbhag teen minute mein available hui. Ab us image se naya instance launch karo, user data khaali. Page pehle se chalu hai. Par dhyaan se padho: hostname builder wala likha hai, kyunki page image mein jam gaya tha. Har instance apna naam dikhaye, iske liye boot par page dobara likhna padega; lab files mein userdata_asg.sh yahi karti hai. Image Episode 4 mein chahiye, to rakho. Safai ka kram yaad rakho: pehle deregister, phir snapshot delete. Deregister karne se snapshot apne aap nahi jaata, aur paisa chalta rehta hai.

## Recap aur Bridge

Recap: AMI ke teen hisse, bake aur user data ka santulan, safai aur delete ka kram. Ab sale ke din traffic chaar guna ho jaaye to server kaun badhayega? Auto Scaling.

---

# EPISODE 4: Auto Scaling

## Sale ka Din

Sale shuru, traffic achanak chaar guna, aur akela server sau percent CPU par. Aap haath se naya server banaoge to tab tak customer ja chuke honge. Servers ko apne aap badhna, ghatna aur marne par wapas aana chahiye.

## Vertical aur Horizontal

Vertical scaling: wahi server bada karo. Seema hai, aur EC2 par type badalne ke liye stop karna padta hai. Horizontal scaling: usi jaise aur servers jodo. Ek gire to baaki chalte hain. Shart ye hai ki app stateless ho: booking ka data database mein, files S3 jaisi jagah par, aur server par sirf code. Database ke liye vertical aaj bhi aam hai; web servers ke liye horizontal.

## Launch Template aur Auto Scaling Group

Launch template batata hai server kaisa ho: AMI, instance type, key pair, security group, IAM role aur user data. Auto Scaling Group batata hai kitne hon aur kahan. Minimum se kam nahi, maximum se zyada nahi, desired abhi ka lakshya. Do AZs ke subnets do, taaki ek zone girne par doosra chale. Target tracking policy kehti hai, jaise, average CPU chalees percent ke aas paas rakho, aur group khud servers jodta hatata hai. Unhealthy instance ko wo badal deta hai.

## Pehle se Taiyari: Schedule aur Warm-up

Target tracking load aane ke baad react karta hai. Sale ki tareekh pata ho to scheduled scaling se pehle hi minimum badha do, aur baad mein wapas. Naye instance ko page serve karne mein samay lagta hai, isliye warm-up set karo, taaki aadha taiyaar server hisaab bigaade nahi. Aur ghatana jaan boojh kar dheere hota hai, taaki traffic wapas aaye to servers maujood hon.

## Naya Version: Instance Refresh

Page ka naya version aaya aur nayi AMI bani. Launch template ka naya version banao, aur group par instance refresh chalao. Wo purane instances ko thode thode karke badalta hai, aur aap batate ho ki kam se kam kitne percent healthy rahein. Kharab image ho to wahi sab jagah phail jaayegi, isliye pehle ek instance par test karo aur health check sahi rakho. Instance refresh aur scheduled scaling humne khud test nahi kiye.

## Lab: Group Banao, Server Girao, Load Do

Is session ka ticket, ATITHI-010. Mrs. Mehta kehti hain: "Koi booking kabhi gum nahi honi chahiye, aur sale ke din servers apne aap badh jaayein." Done when: data snapshot se wapas aaye, AMI se server bane, mara hua instance wapas aaye, aur load par group bade.

Lab. atithi-web-v1 aur userdata_asg.sh se launch template, phir group: do subnets, minimum ek, maximum do, CPU target chalees. Maximum do isliye ki naye account par vCPU limit chhoti ho sakti hai. Account ka pehla group dheere shuru ho sakta hai. Ek instance terminate karo: hamare run mein replacement lagbhag paune do minute mein shuru hua. Phir stress-ng chalao. Hamare yahan doosra instance lagbhag saadhe chhe minute baad juda, aur load hatne par hat gaya. Ant mein group ko zero karke delete karo, phir launch template, image, uska snapshot aur extra volumes.

## Recap aur Bridge

Recap: horizontal scaling, launch template, Auto Scaling Group aur self-healing. Ab do server hain aur do address. User kis par jaaye? Load balancer, agle session mein.
