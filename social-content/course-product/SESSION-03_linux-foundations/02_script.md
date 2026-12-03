# ✍️ 02: SCRIPT — SESSION-03: Linux Foundations
### *DevOps with AI: Build, Ship, Fix — Original Hinglish Script (Faceless Production Edition)*
*Rules: 3s visual hook + promise + course story (Atithi Hotels) + hands-on lab in every episode + binge bridge. Topic map: `SYLLABUS_BLUEPRINT.md` (original wording). Story words: `ANALOGY_STORY_v2_DRAFT.md` (version 2 pilot). Story scenes use story words only; real names come in a separate "Ab asli naam" scene; teaching and lab scenes use real names only.*

## 🎯 Production Metadata
- **Script ID:** `DEVOPS-S03`
- **Story version:** v2 pilot (2026-12-03). The first Linux session written in the version 2 story, for the author to judge while studying. Session 01 and Session 02 still use the version 1 words until the roll-out.
- **Focus:** Why Linux, kernel and shell, distributions, prompt and command anatomy, getting help (`--help`, `man`, Tab, history), filesystem hierarchy, absolute and relative paths, reading `ls -l` (file types, links, hidden files), core commands, wildcards, `nano` and `vi` basics, `find` and `which`, reading text (`cat`, `less`, `head`, `tail -f`), `grep`, pipes, redirects, `wc`, `sort`, `cut`, `uniq`, getting a Linux VM
- **Builds on:** Session 01 (the landlord; Atithi books halls instead of building its own), Session 02 (using the assistant to explain a command, then checking it with `man`)
- **Lab project:** Atithi's first Linux VM and its logs: walk the filesystem, build a small project folder, and find the error in a log
- **Cost rule:** a local VM costs nothing; a cloud free-tier VM can still bill, so stop or delete it after the lab and check the console
- **Tested with:** every command in this script was run on Ubuntu 24.04 in November 2026
- **Story position:** Zoom level 1, inside one hall, run by the event team. Atithi Hotels ka pehla hall book hota hai, aur us hall ko chalane wali event team se mulaqat hoti hai.
- **Story words introduced:** event team (the operating system), event companies (distributions), the team's catalogue (package manager), core control office (kernel), instruction desk (shell), the manager with the master key (root), the team's master almari (`/`), folder and kaagaz (directory and file), personal folders (`/home`), rulebook folder (`/etc`), logbook folder (`/var/log`), tools folder (`/usr/bin`), lost-and-found tray (`/tmp`), switch panel (`/dev`), live status board (`/proc`)
- **Episodes:**
  - Episode 1: Linux kyun? Kernel, Shell aur Distributions
  - Episode 2: Filesystem ka Naksha: / se shuru
  - Episode 3: Core Commands: navigate, create, copy, search
  - Episode 4: Text ka Jaadu: cat, grep, pipes aur apni Linux VM

---

# 📺 EPISODE 1: Linux kyun?

### [00:00 – 01:25] Scene 1: Khaali Hall aur Event Team (sirf kahaani)
**[VISUAL: An empty hall with an "Atithi Hotels" board at the door. Lights off, no furniture. Doors open and a uniformed team from an outside company walks in with a toolkit, a rulebook and a logbook. The lights come on. Text: "A hall does nothing until the team arrives".]**

**(Voiceover):**
Session 1 mein tay hua tha ki Atithi Hotels apni building nahi banayega. Landlord se zaroorat ke hisaab se hall book karega. Aaj pehla hall book ho gaya. Par khaali hall kuch nahi karta. Na lights ka control, na saaman rakhne ki jagah, na koi niyam. Isliye har hall ke saath ek event team aati hai. Ye team Atithi ki apni nahi hai. Ye ek bahari event company ki team hai, jo hall ke andar sab kuch chalati hai: kaun andar aayega, saaman kahan rakha jaayega, aur roz ka hisaab kis logbook mein likha jaayega. Hall book karte waqt hi chunna padta hai ki kaun si company ki team aayegi. Jab tak team nahi aati, hall sirf chaar deewarein hai. Is session ke baad aap is team ke saath itne aaraam se kaam karoge ki kisi bhi hall mein jaao, ghabraoge nahi.

### [01:25 – 02:55] Scene 2: Control Office aur Instruction Desk (sirf kahaani)
**[VISUAL: Inside the hall. A duty-manager badge on "You". You → Instruction desk → The team's core control office → Power, lights, AC, storage. A locked key cabinet with a "Manager only" tag. At the side, three event-company logos, each holding its own supply catalogue.]**

**(Voiceover):**
Ab hall ke andar chalte hain. Bijli, lights, AC aur store ki machinery ko koi seedha haath nahi lagata. Unhe team ka core control office chalata hai. Aap Atithi ke engineer ho, aur is hall mein aapka role duty manager ka hai. Aap control office mein ghuskar switch nahi dabaate. Aap ek instruction desk par apni baat likhte ho. Desk us baat ko control office tak pahunchata hai, control office machinery se kaam karwata hai, aur jawab wapas desk par aata hai. Team ka ek manager bhi hai, jiske paas master key hai; uski poori kahaani agle session mein. Aur event companies ek nahi, kai hain. Sabka control office lagbhag ek jaisa hai, par har company ka saaman mangwane ka apna catalogue aur apna tareeka hai. Ek company ka kaam seekh liya, to doosri company mein catalogue badalta hai, kaam ka dhancha nahi. Ab ye kahaani asli naamon mein kholte hain.

### [02:55 – 05:25] Scene 3: Ab Asli Naam: Linux, Kernel, Shell aur Distributions
**[VISUAL: A decoder card, story word on the left, real name on the right: hall → VM; event team → operating system (Linux); core control office → kernel; instruction desk → shell (Bash); manager with the master key → root; event companies → distributions; catalogue → package manager (`apt`, `dnf`). Then a family tree: Linux kernel → Debian → Ubuntu; Red Hat → RHEL / Rocky / Fedora; Alpine; Amazon Linux. Text: "Most of the cloud runs on this".]**

**(Voiceover):**
Hall asal mein ek VM hai, cloud ki virtual machine. Event team us VM ka operating system hai, aur cloud mein zyadatar wo Linux hota hai. AWS ke servers, Google ke servers, Kubernetes ke nodes, Docker ke containers: inke andar zyadatar Linux chal raha hai. Isliye DevOps mein Linux optional nahi hai. Core control office kernel hai. Memory, CPU, disk aur processes wahi sambhalta hai, aur hardware se seedhi baat sirf wahi karta hai. Instruction desk shell hai, jaise Bash. Aap `ls` likhte ho, shell use kernel tak pahunchata hai, aur nateeja aapko dikhata hai. Master key wala manager root user hai. Alag event companies distributions hain. Linux asal mein sirf kernel hai; usme tools aur ek package manager jodkar jo poora system banta hai, use distribution kehte hain. Debian family mein Ubuntu hai, jo `apt` use karta hai. Red Hat family mein RHEL, Rocky aur Fedora hain, jo `dnf` ya purana `yum` use karte hain. Alpine bahut chhota hai aur containers mein aam hai. Amazon Linux AWS ke liye bana hai. Concepts sab mein ek jaise hain; fark mostly package manager aur kuch paths ka hai. Jaise hall book karte waqt team chunte ho, waise VM banate waqt ek image chunte ho, aur wahi tay karti hai ki kaun sa distribution chalega. Ye sab open source hai, to koi bhi code padh sakta hai. Interview mein poochha jaaye ki kernel aur shell mein kya fark hai, to jawab: kernel hardware aur processes sambhalta hai, shell user ki commands kernel tak le jaata hai.

### [05:25 – 07:10] Scene 4: Command ka Dhancha aur Madad Kahan Milti Hai
**[VISUAL: A prompt `asha@atithi-web1:~$` with parts labelled: user, hostname, current directory, `$`. A command `ls -l /etc` split into three colours: command, option, argument. Then a help trio: `ls --help`, `man ls`, and the Tab and Ctrl+R keys with a small lightning bolt.]**

**(Voiceover):**
Terminal kholte hi ek line dikhti hai, jaise `asha@atithi-web1:~$`. Usme user ka naam, machine ka naam yaani hostname, abhi aap kis directory mein ho, `~` matlab home, aur aakhir mein `$`. Dollar ka matlab hai aap normal user ho. Agar `#` dikhe, to aap root ho, aur har galti bhaari padti hai. Har command ka dhancha ek hi hota hai: command, option, argument. `ls -l /etc`: `ls` kaam hai, `-l` kaam ka tareeka, `/etc` kis par. Chhote options ek saath likh sakte ho, jaise `-la`. Ab sabse zaroori aadat: madad kahan milti hai. `ls --help` chhota summary deta hai. `man ls` poora manual, jisse `q` dabakar nikalte ho. Tab key naam poora kar deti hai. Upar ka arrow pichhli command laata hai, `history` poori list, aur Ctrl+R se purani command ka koi hissa type karke use dhoondh lo. Command atak jaaye to Ctrl+C. Ye chhoti aadatein hi Linux par tez banati hain, aur Session 2 ka assistant bhi yahin kaam aata hai: use poocho ki ye command kya karti hai, phir `man` se jaanch lo.

### [07:10 – 08:30] Scene 5: Apna Practice Ground: Teen Raaste
**[VISUAL: Three ways to get a Linux machine: a cloud VM, a VM on your laptop, and a Linux layer on Windows (WSL). A Mac terminal with a note: "close cousin, not the same". A caution tag on the cloud option: "billed while it exists".]**

**(Voiceover):**
Practice ke liye Linux chahiye, aur teen raaste hain. Ek: cloud ki VM. Isse AWS ya GCP ke free tier se le sakte ho, par free offers ke rules badalte rehte hain aur VM ghante ke hisaab se bill hoti hai, isliye lab ke baad band karna ya hatana yaad rakho. Do: laptop par VM, jaise VirtualBox ya UTM, jo bilkul free hai aur internet ke bina bhi chalti hai. Teen: Windows par WSL, jo ek asli Linux ka hissa deta hai. Mac ka terminal Linux ka kareebi rishtedaar hai, par bilkul wahi nahi: kuch commands ke options alag hain. Isliye is course ke labs ke liye ek Ubuntu VM lo. Teeno raaste theek hain, par ek rakhna, aur uska ek snapshot ya notes rakhna, taaki beech mein bigad jaaye to wapas aa sako.

### [08:30 – 12:10] Scene 6: Lab: Pehli Command
**[VISUAL: A terminal. User types `whoami`, `hostname`, `uname -a`, `cat /etc/os-release`. Each output is annotated.]**

**(Voiceover):**
Lab. Terminal kholo. `whoami` batata hai aap kaun ho. `hostname` machine ka naam. `uname -a` kernel ki jaankari. `cat /etc/os-release` batata hai kaun sa distribution aur version chal raha hai. Phir `ls --help` aur `man ls` kholkar dekho. Ye chaaron commands har naye server par sabse pehle chalte hain, kyunki kisi bhi machine par kaam karne se pehle pata hona chahiye ki aap kahan ho. Screenshot lo aur apni notebook mein output likh lo.

Is session ka ticket, ATITHI-003. Mrs. Mehta kehti hain: "Pehla Linux server mil gaya hai. Mujhe bharosa chahiye ki aap isme ghoom-phir sakte ho, kaam ki cheezein dhoondh sakte ho, aur galti se kuch mita nahi doge." Done when: demo folder bane, cp aur cp -i ka fark tumne dekha ho, naam mein space wali galti samajh aaye, aur log mein se do ERROR wali line grep, sort aur uniq se nikle. Ant mein handover note likhna: abhi asli VM par nahi, container mein kiya hai, ye gap likh dena.

### [12:10 – 12:50] Scene 7: Recap aur Bridge
**[VISUAL: A mini diagram: You → Shell → Kernel → Hardware.]**

**(Voiceover):**
Recap: Linux cloud ka base hai. Kernel hardware aur processes sambhalta hai, shell aapki commands kernel tak le jaata hai, aur distributions ek hi kernel ki alag packaging hain. Aur ab aapke paas command ka dhancha, madad ke teen tareeke, aur ek practice ground bhi hai. Ab is machine ka naksha chahiye. Linux ka filesystem Windows se bilkul alag dikhta hai, aur agla episode usi ka naksha hai.

---

# 📺 EPISODE 2: Filesystem ka Naksha

### [00:00 – 01:25] Scene 1: Team ki Ek Master Almari (sirf kahaani)
**[VISUAL: Inside the hall, the event team's single tall master cabinet. It opens: big folders inside it, smaller folders inside those, and papers at the end, branching like an upside-down tree. Labels light up one by one: personal folders, rulebook folder, logbook folder, tools folder, lost-and-found tray, the manager's own folder, a switch panel, a live status board.]**

**(Voiceover):**
Event team apna saara kaam ek hi jagah se chalati hai: ek master almari. Do almariyan nahi, alag alag godown nahi. Sab kuch isi ek almari mein hai, folder ke andar folder, aur aakhir mein kaagaz. Almari kholo to sabse pehle kuch bade folders dikhte hain. Team ke har member ka ek personal folder. Ek rulebook folder, jahan har kaam ke niyam likhe hain. Ek logbook folder, jahan roz ka hisaab likha jaata hai. Ek tools folder, jahan kaam ke auzaar rakhe hain. Ek lost-and-found tray, jahan cheezein thodi der ke liye rakhi jaati hain. Manager ka apna alag folder. Ek switch panel, jisse hall ke equipment tak baat pahunchti hai. Aur ek live status board, jo kaagaz nahi hai: wo us pal ka haal dikhata hai. Team ka niyam seedha hai. Kuch kharab ho to logbook dekho. Koi setting badalni ho to rulebook.

### [01:25 – 03:10] Scene 2: Ab Asli Naam: / se Shuru Hone Wala Filesystem
**[VISUAL: A Windows Explorer with C:, D: fades out. A single `/` tree grows in its place. Then a decoder card: master almari → `/` (root directory); folder → directory; kaagaz → file; personal folders → `/home`; rulebook folder → `/etc`; logbook folder → `/var/log`; tools folder → `/usr/bin` (and `/bin`); lost-and-found tray → `/tmp`; manager's folder → `/root`; switch panel → `/dev`; live status board → `/proc`. A red note between `/` and `/root`: "not the same".]**

**(Voiceover):**
Windows mein C drive, D drive hote hain. Linux mein koi drive letter nahi. Master almari Linux ka root directory hai, jise `/` likhte hain. Har file, har directory, har disk aur device usi `/` ke neeche kahin judta hai. Folder ko Linux mein directory kehte hain, aur kaagaz file hai. Ab har folder ka asli path. Personal folders `/home` hain, jaise `/home/asha`. Rulebook folder `/etc` hai, jahan configuration files rehti hain. Logbook folder `/var/log` hai; `/var` mein wo data rehta hai jo badalta rehta hai. Tools folder `/usr/bin` hai, jahan commands ke programs hain, aur `/bin` usi ka shortcut. Lost-and-found tray `/tmp` hai, temporary files ke liye. Manager ka folder `/root` hai, yaani root user ka home. Ise `/` mat samajh lena: dono alag cheezein hain, bas naam milta hai. Switch panel `/dev` hai, jahan devices files ki shakal mein dikhte hain. Aur live status board `/proc` hai: disk par koi asli file nahi, kernel wahan us pal ki processes ki jaankari dikhata hai. Rule of thumb: kuch kharab ho to `/var/log`, setting badalni ho to `/etc`.

### [03:10 – 03:55] Scene 3: Absolute vs Relative Path, aur Special Symbols
**[VISUAL: A path `/home/asha/projects/app` is drawn from `/`. Then relative hops: `.` (here), `..` (parent), `~` (home).]**

**(Voiceover):**
Path do tarah ke hote hain. Absolute path `/` se shuru hota hai, yaani root se poora raasta, jaise `/home/asha/projects`. Relative path wahan se shuru hota hai jahan aap abhi khade ho, jaise `projects/app`. Teen symbols yaad rakho. Ek dot matlab yahin ki directory. Do dots matlab ek level upar. Aur `~` matlab aapka home directory. Aur ek zaroori baat: Linux case-sensitive hai, to `App` aur `app` do alag cheezein hain.

### [03:55 – 05:05] Scene 4: `ls -l` ko Padhna: Type, Size aur Shortcut
**[VISUAL: Output of `ls -l /` with each column labelled: type, permissions, links, owner, group, size, date, name. The first letters highlighted: `-` file, `d` directory, `l` link with the arrow in `bin -> usr/bin`, `c` device. Beside it `ls -lh` and `ls -a` showing a hidden `.bashrc`.]**

**(Voiceover):**
`ls` sirf naam dikhata hai. `ls -l` poori kahani. Har line ka pehla akshar batata hai ki ye kya hai: `-` normal file, `d` directory, `l` link yaani shortcut, `c` device. Phir nau akshar permissions ke, jo agle session mein padhenge. Phir owner aur group, size, tareekh aur naam. `ls -lh` size ko `4.0K` ya `1.2M` jaisa padhne layak banata hai. `ls -a` chhupi files dikhata hai, jinka naam dot se shuru hota hai, jaise `.bashrc`. Ek chhoti hairat: naye distributions mein `ls -l /` par `bin -> usr/bin` dikhta hai. Matlab `/bin` asli directory nahi, `/usr/bin` ka shortcut hai, aur tir ke baad wahi asli cheez hai. Programs ki jagah ek hi hai, bas naam do.

### [05:05 – 06:15] Scene 5: Baaki Directories: /opt, /srv, /mnt aur /boot
**[VISUAL: The `/` tree again with more directories lit, each with a one-line label: `/opt` (software not from the distribution), `/usr/local` (tools you installed yourself), `/srv` (data this server serves), `/mnt` (a place to attach another disk for a while), `/boot` (kernel and boot files).]**

**(Voiceover):**
`/` ke neeche kuch aur directories, jo server par roz milti hain. `/opt` mein wo software jo distribution ka hissa nahi, jaise kisi bade vendor ka package. `/usr/local` mein wo tools jo aapne khud lagaye. `/srv` mein wo data jo ye server bahar serve karta hai, jaise web ki files. `/mnt` ek khaali jagah hai jahan doosra disk kuch der ke liye jodte hain, yaani mount karte hain; Session 5B mein disk ka poora kaam aayega. `/boot` mein kernel aur boot ki files hain, aur usse tab tak mat chhedo jab tak pata na ho. Ye sab ek hi rule ka nateeja hai: har cheez ki ek tay jagah, taaki naya admin bhi pehchaan le.

### [06:15 – 09:15] Scene 6: Lab: Filesystem mein Ghoomo
**[VISUAL: Terminal: `pwd`, `ls -l /`, `cd /var/log`, `ls`, `cd ~`, `cd ..`, `cd -`.]**

**(Voiceover):**
Lab: `pwd` se current directory dekho. `ls -l /` se root ke andar ki saari directories. `cd /var/log` karo aur `ls` chalao: yahan system ke logs milte hain. `cd ~` se home par wapas. `cd ..` se ek level upar, aur `cd -` se pichli jagah par. Ab apne hi haath se `/etc` mein jaakar `ls` chalao. Aapko configuration files dikhengi. Phir `ls -l /` chalao aur `bin -> usr/bin` wali line dhoondho, `ls -la ~` se chhupi files dekho, aur `ls -lh /var/log` mein sabse badi file ka size padho. Dhyaan: abhi kuch badalna nahi hai, sirf dekhna hai.

### [09:15 – 09:40] Scene 7: Recap aur Bridge
**[VISUAL: A cheat card: "/etc config, /var/log logs, /home users, /tmp temp".]**

**(Voiceover):**
Recap: ek hi tree, sab kuch `/` se shuru. Config `/etc` mein, logs `/var/log` mein, aur `/root` alag hai `/` se. Navigation aa gayi. Ab files banana, copy karna, hatana aur dhoondhna seekhte hain, aur wo bhi safely.

---

# 📺 EPISODE 3: Core Commands

### [00:00 – 00:40] Scene 1: Ek Galti, Poora Server Gaya
**[VISUAL: A terminal with `rm -rf /` typed. A big warning hand appears before Enter. Text: "Commands are sharp tools".]**

**(Voiceover):**
Linux mein delete ka koi recycle bin nahi hota. Isliye ye episode commands sikhaata hai, lekin saath mein safe aadat bhi. Ek rule: jo command aap samjhe nahi, wo kabhi production par mat chalao. Aur `rm -rf` ke saath path hamesha do baar padho. Naye GNU `rm` ne `rm -rf /` ko khud rok diya hai, par `rm -rf ~` ya khaali variable wale path ko nahi rokta.

### [00:40 – 01:25] Scene 2: Banana, Copy, Move, Delete
**[VISUAL: Terminal commands with outcome icons: `mkdir`, `touch`, `cp`, `mv`, `rm`, `rmdir`.]**

**(Voiceover):**
`mkdir` nayi directory banata hai. `touch` ek khaali file. `cp source dest` copy karta hai, directory ke liye `cp -r`. `mv` move karta hai aur rename bhi, kyunki rename bas ek move hai. `rm` file hatata hai, aur `rm -r` directory ko andar ki cheezon ke saath. Safe aadat: pehle `ls` se dekho kya hatane wale ho, aur seekhte waqt `rm -i` ka use karo, jo har delete se pehle poochta hai.

### [01:25 – 02:35] Scene 3: Overwrite ka Jaal: cp aur mv
**[VISUAL: Terminal: `echo new > b`, `cp b a` replacing the contents of `a` without a word. A red box: "no warning, no recycle bin". Then the safe versions: `cp -i`, `mv -i`, `cp --update=none`, and `cp -r` for a folder.]**

**(Voiceover):**
Ek aur chup chaap jaal. `cp b a` agar `a` pehle se hai, to bina poochhe `a` ka purana content mita deta hai. `mv b a` bhi wahi karta hai. Recycle bin nahi, chetavani nahi. Safe aadat: `cp -i` aur `mv -i` har overwrite se pehle poochte hain. Jo file pehle se hai use chhodna ho, to `cp --update=none`, jo naye versions mein purane `-n` ki jagah hai. Aur folder copy karna ho to `cp -r`, nahi to `cp: -r not specified; omitting directory` ka message aata hai. Hamare test mein ye sab Ubuntu 24.04 par yahi nikla. Production par config file badalne se pehle hamesha `cp app.conf app.conf.bak`, jaise abhi lab mein kiya.

### [02:35 – 03:15] Scene 4: Dhoondhna: find aur which
**[VISUAL: Terminal: `find /var/log -name "*.log"`, `find . -type f -mtime -1`, `which python3`, `locate` mention.]**

**(Voiceover):**
Server par file kahan hai? `find` se. `find /var/log -name "*.log"` naam se dhoondhta hai. `find . -type f -mtime -1` pichle ek din mein badli hui files dikhata hai. `which python3` batata hai ki command ka program kis path par hai. Ye teen cheezein roz kaam aati hain, khaaskar jab koi bole ki "kal se kuch toota hai", to pata karo ki kal kaun si file badli.

### [03:15 – 04:35] Scene 5: Wildcard aur Text Editor
**[VISUAL: Terminal: `ls *.log`, `ls app?.conf`, `rm -i *.bak` with the matched files highlighted, and `"My Notes.txt"` in quotes. Then `nano app.conf` with its shortcut bar at the bottom (Ctrl+O save, Ctrl+X exit), and a small vim card: `i` insert, `Esc`, `:wq`, `:q!`.]**

**(Voiceover):**
Ek ek naam likhne ki jagah pattern. `*` matlab kuch bhi, `?` matlab ek akshar. `ls *.log` saari log files, `rm -i *.bak` saari backup files, har ek se poochkar. Dhyaan: wildcard ko shell kholta hai, command nahi, isliye `rm *` par do baar sochna. Jis naam mein space ho, use quotes mein likho: `"My Notes.txt"`. Ab file ke andar badalna. Sabse aasaan `nano app.conf`: likho, `Ctrl+O` se save, `Ctrl+X` se bahar, aur neeche shortcut ki line hamesha dikhti rehti hai. Kabhi kisi server par sirf `vi` ya `vim` mile, to teen cheezein. `i` dabao to likh sakte ho. `Esc` dabao to likhna band. Phir `:wq` Enter se save aur bahar, ya `:q!` se bina save kiye bahar. Ye aakhri wala wahi hai jo har naya student ek baar zaroor dhoondhta hai.

### [04:35 – 07:30] Scene 6: Lab: Ek Mini Project Folder
**[VISUAL: Terminal builds `demo/{src,logs,config}`, creates files, copies one, renames one, and lists with `ls -R`.]**

**(Voiceover):**
Lab. `mkdir -p demo/{src,logs,config}` ek hi command mein teen folders banata hai. `touch demo/src/app.py demo/config/app.conf` files banao. `cp demo/config/app.conf demo/config/app.conf.bak` se backup. `mv demo/src/app.py demo/src/main.py` se rename. `ls -R demo` se poora tree dekho. Phir `echo new > b`, `cp b a`, `cat a` se overwrite ka jaal khud dekho, aur `cp -i` se wahi dobara. Ab `ls *.conf*` se dono config files ek saath dekho, aur `nano demo/config/app.conf` mein ek line likhkar save karo. Aakhir mein `rm -r demo` se saaf karo, aur dhyaan se padho kya hata rahe ho.

### [07:30 – 07:50] Scene 7: Recap aur Bridge
**[VISUAL: A cheat sheet card of the commands used.]**

**(Voiceover):**
Recap: mkdir, touch, cp, mv, rm, find, which, wildcard aur nano. Overwrite ka jaal yaad rakho. Ab ye files ke andar kya hai wo padhna aur filter karna seekhte hain. Agle episode mein pipes ka jaadu hai.

---

# 📺 EPISODE 4: Text ka Jaadu aur Apni Linux VM

### [00:00 – 00:45] Scene 1: Log File mein Ek Line Dhoondho
**[VISUAL: A 100,000-line log file scrolling fast. A search beam moves down and highlights a single `ERROR` line.]**

**(Voiceover):**
Atithi ki booking site har request ko log file mein likhti hai, aur jab search page dheemi chalti hai, to pehla sawaal wahi hota hai ki log mein kya likha hai. `/var/log` mein ek lakh lines ki file hai, aur usme ek error ki line dhoondhni hai. Notepad mein khol ke scroll karoge? Linux ne text ko ek power tool bana diya hai. Aaj hum seekhenge `cat`, `less`, `head`, `tail`, `grep`, aur sabse zaroori idea: pipe.

### [00:45 – 01:25] Scene 2: Padhne ke Tools
**[VISUAL: Terminal: `cat file`, `less file`, `head -n 5 file`, `tail -n 5 file`, `tail -f app.log` with live lines streaming.]**

**(Voiceover):**
`cat` poori file print karta hai. Badi files ke liye `less`, jisme upar neeche scroll karke `q` se bahar nikalte hain. `head -n 5` shuru ki paanch lines, `tail -n 5` aakhri paanch. Aur sabse popular, `tail -f app.log`: file ke ant mein jo nayi lines judti hain wo live dikhata hai. Deploy ke waqt isse logs dekhna DevOps ki roz ki aadat hai.

### [01:25 – 02:05] Scene 3: grep aur Pipe
**[VISUAL: A pipe diagram: `cat app.log` → `grep ERROR` → `sort` → `uniq -c`. Counts appear on the right.]**

**(Voiceover):**
`grep ERROR app.log` sirf wo lines dikhata hai jisme ERROR hai. `grep -i` case ignore karta hai, `grep -v` ulta, `grep -n` line number ke saath. Ab pipe: `|`, jo ek command ka output doosri command ka input bana deta hai. `grep ERROR app.log | sort | uniq -c` batata hai ki kaun si error kitni baar aayi. Chhoti commands ko jod kar bada kaam, yahi Linux ka philosophy hai.

### [02:05 – 03:15] Scene 4: Redirect aur Ginti ke Chhote Tools
**[VISUAL: Arrows from a command to a file: `>` writes and replaces, `>>` adds at the end, `2>` catches errors. A small toolbox: `wc -l`, `sort -n`, `cut -d, -f2`, `uniq -c`, `grep -c`. A one-line report: `grep ERROR app.log > errors.txt` then `wc -l errors.txt`.]**

**(Voiceover):**
Output sirf screen par kyun? `>` output ko file mein likhta hai, par purani file mita kar. `>>` file ke ant mein jodta hai. `grep ERROR app.log > errors.txt`. Errors ke liye alag raasta hai, `2>`, jaise `ls /nonexistent 2> err.txt`. Ab chhote tools jo pipe mein kaam aate hain. `wc -l` lines gintata hai. `sort -n` numbers ko sahi kram mein lagata hai. `cut -d, -f2` comma wali file ka doosra column nikalta hai. `uniq -c` gintata hai, par sirf paas paas ki repeat lines, isliye pehle `sort`. `grep -c ERROR app.log` seedha ginti deta hai. Badi file par chalane se pehle ek chhota sample banao aur socho ki kitna output aana chahiye. Phir asli file par chalao.

### [03:15 – 06:30] Scene 5: Lab: Apni Linux VM aur Log Analysis
**[VISUAL: A split screen: cloud VM console on left (a Linux VM launched), terminal SSH session on right. A log file is created with `printf` and analysed.]**

**(Voiceover):**
Lab. Ek Linux VM lo, VirtualBox ya cloud ki free-tier. Uspar SSH karo. SSH ek encrypted connection hai, jisse doosri machine ka terminal aapke laptop par chalta hai. Pehli baar SSH poochega ki is machine ki pehchaan par bharosa hai ya nahi, aur `yes` likhne par wo use yaad rakh leta hai. Keys ka poora kaam agle session mein hai. Ek sample log banao: `printf "INFO start\nERROR db timeout\nERROR db timeout\nWARN slow\n" > app.log`. Ab `grep ERROR app.log | sort | uniq -c` chalao, aur dekho ki "db timeout" do baar aaya hai. Phir `grep ERROR app.log > errors.txt` aur `wc -l errors.txt` se dekho ki do lines hain. Ye ek mini incident investigation hai, jo asli servers par bhi bilkul isi tarah hoti hai.

### [06:30 – 07:05] Scene 6: Recap aur Bridge
**[VISUAL: A card: "cat · less · head · tail · grep · | · sort · uniq". Then a teaser frame from the story: the event team's ID cards, a lock on a folder, and the hall's back door.]**

**(Voiceover):**
Recap: padhna, filter karna, pipe se jodna, aur redirect se report file banana. Aapke paas ab Linux ki neev hai: filesystem ka naksha, navigation aur text tools. Agle session mein users, groups, permissions aur SSH keys: server ko safe kaise rakhte hain. Kahaani mein wahi agla kadam hai: event team ke ID cards, folders par taale, aur hall ka back door.


---

# 📎 Student handout: Session 03 cheat sheet
*Not spoken. Shown on screen at the end, or given as a download.*

| Cheez | Yaad rakho |
|---|---|
| Prompt | `user@host:~$`; `$` normal user, `#` root |
| Command ka dhancha | command, option, argument: `ls -l /etc` |
| Madad | `--help`, `man NAME` (`q` se bahar), Tab, upar arrow, `history`, Ctrl+R, Ctrl+C |
| Raaste | `/` root, `~` home, `.` yahin, `..` upar; Linux case-sensitive; `/root` alag hai `/` se |
| Kahan kya | `/etc` config, `/var/log` logs, `/home` users, `/tmp` temporary, `/usr/bin` programs, `/proc` live status |
| `ls -l` | Pehla akshar: `-` file, `d` directory, `l` link, `c` device; `-h` size, `-a` chhupi files |
| Banana, hatana | `mkdir -p`, `touch`, `cp -r`, `mv`, `rm -i`, `rm -r` savdhani se; `cp` aur `mv` bina poochhe overwrite karte hain, `-i` lagao |
| Dhoondhna | `find PATH -name "*.log"`, `find . -type f -mtime -1`, `which CMD` |
| Wildcard | `*` kuch bhi, `?` ek akshar; space wale naam quotes mein |
| Editor | `nano FILE` (Ctrl+O, Ctrl+X); `vi`: `i`, `Esc`, `:wq`, `:q!` |
| Padhna | `cat`, `less`, `head -n`, `tail -n`, `tail -f` |
| Filter | `grep` (`-i -v -n -c`), `|`, `sort`, `uniq -c`, `wc -l`, `cut -d, -f2` |
| Redirect | `>` likhta (purani file mita kar), `>>` jodta, `2>` errors |
| Pehli commands | `whoami`, `hostname`, `uname -a`, `cat /etc/os-release` |

**Kahaani se asli naam (notebook ke liye):**

| Kahaani | Asli naam |
|---|---|
| Hall | VM |
| Event team | Operating system (Linux) |
| Event companies, unka catalogue | Distributions, package manager (`apt`, `dnf`) |
| Core control office | Kernel |
| Instruction desk | Shell (Bash) |
| Master key wala manager | `root` |
| Master almari | `/` (root directory) |
| Folder, kaagaz | Directory, file |
| Personal folders, rulebook, logbook | `/home`, `/etc`, `/var/log` |
| Tools folder, lost-and-found tray | `/usr/bin`, `/tmp` |
| Switch panel, live status board | `/dev`, `/proc` |
