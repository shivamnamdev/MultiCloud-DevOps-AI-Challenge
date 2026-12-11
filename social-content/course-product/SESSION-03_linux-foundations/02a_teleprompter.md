# 🎙️ 02a: TELEPROMPTER / READ-ALOUD SCRIPT: SESSION-03_linux-foundations

*Extracted word-for-word from `02_script.md` by `tools/teleprompter/extract.py` (voiceover prose only; [VISUAL] directives, code fences and metadata removed; markdown stripped). If you edit spoken text, edit the script first, then re-run extraction. `teleprompter/` videos are built from this file.*

**Spoken words:** ~1,899 · **Episodes:** 4

---

# EPISODE 1: Linux kyun?

## Pehla Din, Anjaan Server

Job ka pehla din. Ticket aaya hai: is server par nginx install karo. Aapne SSH kiya, aur saamne bas ek blinking cursor hai. Blog se command copy ki, aur error. Ye episode usi jagah se shuru hota hai. Kisi anjaan Linux server par kuch bhi karne se pehle teen cheezein pata honi chahiye: main kaun hoon, ye machine kaun si hai, aur ispar kaun sa Linux chal raha hai. Aur Linux isliye, kyunki cloud ke zyadatar servers, Kubernetes ke nodes aur containers Linux par hi chalte hain.

## Main Kahan Hoon?

Prompt khud bahut kuch batata hai. asha user hai, app-server hostname, ~ matlab abhi aap apne home directory mein ho, aur $ matlab normal user. # dikhe to aap root ho, aur galti ki koi rok nahi. whoami aur hostname se confirm karo, khaaskar jab paanch terminal khule hon. Galat server par sahi command chalana asli incidents ki ek aam wajah hai. Phir /etc/os-release. Ye batata hai distribution aur version: yahan Ubuntu 24.04.

## Kernel, Distribution aur Package Manager

Ab error samajh aata hai. yum: command not found, kyunki ye Ubuntu hai, aur blog Red Hat family ke liye likha tha. Ubuntu aur Debian apt use karte hain; RHEL, Rocky aur Fedora dnf, jiska purana naam yum hai. Doosra error alag hai: Permission denied, are you root?. Command sahi hai, par software install karne ke liye admin rights chahiye. Wo sudo hai, agle session mein.

Ab uname -r: ye kernel ka version hai. Kernel operating system ka wo hissa hai jo CPU, memory, disk aur processes sambhalta hai. Linux asal mein sirf kernel ka naam hai. Kernel ke saath tools aur package manager jodkar jo poora system banta hai, wo distribution hai. Ek demo dekho: isi machine par Ubuntu aur Rocky ke do containers mein uname -r same aata hai, kyunki containers host ka kernel share karte hain, sirf upar ka distribution alag hai. Apni VM par aapko us VM ka apna kernel dikhega. Interview ka sawaal: kernel aur distribution mein fark kya hai? Ab aap example ke saath bata sakte ho.

## Shell, aur Command ka Dhancha

Jo aapke type kiye hue ko padhta hai, wo shell hai, yahan Bash. Shell line ko todta hai: command, options, arguments. ls -l /etc/hostname: ls command, -l option, aur path argument. Phir shell command dhoondhta hai. Kuch commands shell ke andar hi bani hain, jaise cd. Baaki programs hain, jaise /usr/bin/ls, jinhe shell PATH wale folders mein dhoondhta hai aur kernel se chalwata hai. type batata hai kaun kya hai. Isliye command not found ke do aam matlab hain: spelling galat, jaise lss, ya wo program installed nahi ya PATH mein nahi. Jaise abhi yum ke saath hua.

## Atak Jao to Madad

Command yaad rakhne ki zaroorat nahi, dhoondhna aana chahiye. ls --help chhota summary deta hai. man ls poora manual, q se bahar. Kuch minimal images mein manual pages hote hi nahi; tab --help kaam aata hai. Tab naam poora karta hai, aur typo se bachata hai. Upar ka arrow pichhli command laata hai, Ctrl+R purani command search karta hai, aur atki hui command Ctrl+C se rukti hai. AI assistant se bhi poochh sakte ho ki command kya karti hai, par server par chalane se pehle man ya --help se jaanch lo.

## Apna Practice Ground: Teen Raaste

Practice ke liye Linux chahiye, aur teen raaste hain. Ek: cloud ki VM. Isse AWS ya GCP ke free tier se le sakte ho, par free offers ke rules badalte rehte hain aur VM ghante ke hisaab se bill hoti hai, isliye lab ke baad band karna ya hatana yaad rakho. Do: laptop par VM, jaise VirtualBox ya UTM, jo bilkul free hai aur internet ke bina bhi chalti hai. Teen: Windows par WSL, jo ek asli Linux ka hissa deta hai. Mac ka terminal Linux ka kareebi rishtedaar hai, par bilkul wahi nahi: kuch commands ke options alag hain. Isliye is course ke labs ke liye ek Ubuntu VM lo. Teeno raaste theek hain, par ek rakhna, aur uska ek snapshot ya notes rakhna, taaki beech mein bigad jaaye to wapas aa sako.

## Lab: Pehli Command

Lab. Terminal kholo. whoami batata hai aap kaun ho. hostname machine ka naam. uname -a kernel ki jaankari. cat /etc/os-release batata hai kaun sa distribution aur version chal raha hai. Phir ls --help aur man ls kholkar dekho. Ye chaaron commands har naye server par sabse pehle chalte hain, kyunki kisi bhi machine par kaam karne se pehle pata hona chahiye ki aap kahan ho. Screenshot lo aur apni notebook mein output likh lo.

Is session ka ticket, ATITHI-003. Mrs. Mehta kehti hain: "Pehla Linux server mil gaya hai. Mujhe bharosa chahiye ki aap isme ghoom-phir sakte ho, kaam ki cheezein dhoondh sakte ho, aur galti se kuch mita nahi doge." Done when: demo folder bane, cp aur cp -i ka fark tumne dekha ho, naam mein space wali galti samajh aaye, aur log mein se do ERROR wali line grep, sort aur uniq se nikle. Ant mein handover note likhna: abhi asli VM par nahi, container mein kiya hai, ye gap likh dena.

## Recap aur Bridge

Recap: Linux cloud ka base hai. Kernel hardware aur processes sambhalta hai, shell aapki commands kernel tak le jaata hai, aur distributions ek hi kernel ki alag packaging hain. Aur ab aapke paas command ka dhancha, madad ke teen tareeke, aur ek practice ground bhi hai. Ab is machine ka naksha chahiye. Linux ka filesystem Windows se bilkul alag dikhta hai, aur agla episode usi ka naksha hai.

---

# EPISODE 2: Filesystem: / se Shuru

## Config Kahan Hai?

Ticket aaya: app ka port badalna hai. Sawaal ye nahi ki badlein kaise, sawaal ye hai ki file kahan hai. Linux mein C drive, D drive nahi hoti. Sab kuch ek hi tree hai, jo / se shuru hota hai. Disk bhi lagao to wo isi tree ke kisi folder par judti hai. Is tree ka naksha pata ho, to kisi bhi anjaan server par aap seedha sahi jagah pahunchte ho.

## ls -l / ko Padhna

ls -l ki har line ka pehla akshar type batata hai: d directory, - normal file, l link, c device. Phir nau akshar permissions, jo agle session mein. Phir owner, group, size, tareekh, naam. Pehli line dekho: bin -> usr/bin. /bin asli folder nahi, /usr/bin ka shortcut hai. Aur /root par sirf owner ke akshar hain, isliye normal user uske andar nahi ja sakta.

## Kya Kahan Rehta Hai

Roz ke kaam ke chaar: configuration /etc mein, logs /var/log mein, users ke ghar /home mein, temporary files /tmp mein. Programs /usr/bin mein, aur jo aapne khud lagaye wo /usr/local mein. Vendor ka alag software /opt mein. /proc mein asli files nahi, kernel ki live jaankari hai: processes, memory, sab. /boot mein kernel hai; bina jaane mat chhedo. Hamare ticket ka jawab: app ki config pehle /etc mein dhoondhoge, aur wahan na mile to /opt ya app ke apne folder mein.

## Absolute aur Relative Path

Path do tarah ke. Absolute / se shuru hota hai, har jagah se same kaam karta hai. Relative wahan se shuru hota hai jahan aap khade ho. . yahin, .. ek upar, ~ aapka home, aur cd - pichhli jagah. Scripts aur cron mein absolute path likho, kyunki wahan aapko pata nahi hota ki script kahan se chalegi. Aur aakhri error dekho: Linux case-sensitive hai. projects hai, Projects nahi.

## Lab: Filesystem mein Ghoomo

Lab. pwd se dekho kahan ho. ls -l / chalao aur bin -> usr/bin wali line dhoondho. cd /var/log aur ls -lh, sabse badi log file ka size padho. cd ~ karke ls -la: dot se shuru hone wali chhupi files, jaise .bashrc, ab dikhengi. cd /etc, ls, phir cd - se wapas. Abhi sirf dekhna hai, kuch badalna nahi.

## Recap aur Bridge

Recap: ek tree, / se shuru. Config /etc, logs /var/log. Absolute path scripts mein. Agle episode mein files banana, copy karna aur hatana, aur wo galtiyan jinse data jaata hai.

---

# EPISODE 3: Core Commands

## Config Ud Gayi

App ki config mein port=8080 tha. Kisi ne ek test file uske upar copy ki. Na warning, na sawaal, aur purana content gaya. Linux mein recycle bin nahi hota. Isliye is episode mein commands ke saath unki safe aadat bhi.

## Banana, Copy, Move

mkdir -p poora raasta banata hai, aur curly brackets se ek saath teen folders. touch khaali file. mv move bhi karta hai aur rename bhi. cp file copy karta hai; folder ke liye -r, nahi to wahi error. Ab bachav: cp -i aur mv -i overwrite se pehle poochte hain, yahan n bola to file bach gayi. Production config badalne se pehle hamesha cp app.conf app.conf.bak.

## Delete, Wildcard aur Quotes

rm My Notes.txt ko shell ne do alag files samjha. Space wale naam quotes mein. * matlab kuch bhi, ? ek akshar, aur inhe command nahi, shell kholta hai. Isliye rm se pehle wahi pattern ls ke saath chalao aur dekho kya match hota hai. rm -r folder ko andar sab ke saath hatata hai. Naya rm, rm -rf / ko rokta hai, par script mein khaali variable wala path ya rm -rf ~ nahi rokta.

## Dhoondhna aur Edit Karna

find naam se dhoondhta hai, aur -mtime -1 se wo files jo pichhle ek din mein badli. "Kal se kuch toota hai" ho to yahi pehla sawaal hai. which program ka path batata hai. Yahan python3 ke liye kuch nahi aaya, yaani wo installed nahi ya PATH mein nahi. Edit karne ke liye nano: Ctrl+O save, Ctrl+X bahar. Sirf vi mile to i se likho, Esc, phir :wq save karke bahar, ya :q! bina save.

## Lab: Mini Project Folder

Lab. mkdir -p demo/{src,logs,config}, do files touch se, config ka .bak backup, aur app.py ko main.py rename karo. ls -R demo se tree dekho. Phir overwrite khud karke dekho: pehle bina -i, phir -i ke saath. nano se config mein ek line likho. Aakhir mein ls demo dekhkar rm -r demo.

## Recap aur Bridge

Recap: mkdir, cp, mv, rm, find, which. Overwrite se pehle -i ya backup, delete se pehle ls. Ab files ke andar ka maal: logs padhna aur pipes.

---

# EPISODE 4: Text Tools aur Apni Linux VM

## Ek Lakh Lines, Ek Error

Payment fail ho rahi hai, aur log file mein ek lakh lines hain. Scroll karke nahi milega. Linux mein chhote tools hain jinhe jodkar aap seconds mein jawab nikaalte ho: kaun sa error, aur kitni baar.

## Padhne ke Tools

cat poori file print karta hai, sirf chhoti file ke liye. Badi file less se kholo, / se search, q se bahar. head shuru ki lines, tail aakhri. Aur tail -f app.log nayi lines live dikhata hai; deploy ke waqt yahi khula rakhte hain.

## grep aur Pipe

grep matching lines nikalta hai. -n line number, -c ginti, -i case ignore, -v ulta. Pipe ek command ka output agli ko deta hai. sort same lines ko paas laata hai, uniq -c unhe ginta hai, aur sort -nr sabse zyada wali ko upar. sort pehle zaroori hai, kyunki uniq sirf paas paas ki lines milata hai. Jawab saamne hai: db timeout do baar.

## Redirect

> output ko file mein likhta hai aur purana content mita deta hai. >> ant mein jodta hai. 2> sirf error messages ko alag file mein bhejta hai. Report banani ho to grep ka output file mein, aur wc -l se verify. Comma wali file se ek column chahiye to cut -d, -f2.

## Lab: Apni VM aur Log Analysis

Lab. Ek Linux VM lo, laptop par ya cloud free tier mein; cloud wali ko kaam ke baad band karna. SSH se andar jao; pehli baar wo pehchaan par bharosa poochta hai. Log banao: printf "INFO start\nERROR db timeout\nERROR db timeout\nWARN slow\n" > app.log. Ab grep ERROR app.log | sort | uniq -c, db timeout do baar. Phir grep ERROR app.log > errors.txt aur wc -l errors.txt. Yahi asli incident investigation ka chhota roop hai.

## Recap aur Bridge

Recap: padho, filter karo, pipe se jodo, report file mein likho. Agle session mein users, groups, permissions aur SSH keys: wahi Permission denied jo pehle episode mein aaya tha.
