# ✍️ 02: SCRIPT — SESSION-03: Linux Foundations
### *DevOps with AI: Build, Ship, Fix — Original Hinglish Script (Faceless Production Edition)*
*Rules (technical-first, 2026-12-11): open each episode on a real problem; problem → command → read the output → next step; hands-on lab in every episode; binge bridge. No story or decoder scenes, no analogy beside commands. Terminal outputs were captured in containers unless noted.*

## 🎯 Production Metadata
- **Script ID:** `DEVOPS-S03`
- **Focus:** Why Linux, kernel and shell, distributions, prompt and command anatomy, getting help (`--help`, `man`, Tab, history), filesystem hierarchy, absolute and relative paths, reading `ls -l` (file types, links, hidden files), core commands, wildcards, `nano` and `vi` basics, `find` and `which`, reading text (`cat`, `less`, `head`, `tail -f`), `grep`, pipes, redirects, `wc`, `sort`, `cut`, `uniq`, getting a Linux VM
- **Builds on:** Session 01 (cloud versus on-premises), Session 02 (using the assistant to explain a command, then checking it with `man`)
- **Lab project:** Atithi's first Linux VM and its logs: walk the filesystem, build a small project folder, and find the error in a log
- **Cost rule:** a local VM costs nothing; a cloud free-tier VM can still bill, so stop or delete it after the lab and check the console
- **Tested with:** every command in this script was run on Ubuntu 24.04 in November 2026; the outputs shown were captured on 2026-12-11
- **Episodes:**
  - Episode 1: Linux kyun? Kernel, Shell aur Distributions
  - Episode 2: Filesystem: / se Shuru
  - Episode 3: Core Commands: navigate, create, copy, search
  - Episode 4: Text Tools aur Apni Linux VM

---

# 📺 EPISODE 1: Linux kyun?

### [00:00 – 00:50] Scene 1: Pehla Din, Anjaan Server
**[VISUAL: A ticket: "app-server par nginx install karo. Access: ssh asha@app-server". A terminal opens to a blinking prompt `asha@app-server:~$`. A hand starts typing `yum install nginx` copied from a blog.]**

**(Voiceover):**
Job ka pehla din. Ticket aaya hai: is server par nginx install karo. Aapne SSH kiya, aur saamne bas ek blinking cursor hai. Blog se command copy ki, aur error. Ye episode usi jagah se shuru hota hai. Kisi anjaan Linux server par kuch bhi karne se pehle teen cheezein pata honi chahiye: main kaun hoon, ye machine kaun si hai, aur ispar kaun sa Linux chal raha hai. Aur Linux isliye, kyunki cloud ke zyadatar servers, Kubernetes ke nodes aur containers Linux par hi chalte hain.

### [00:50 – 01:35] Scene 2: Main Kahan Hoon?
**[VISUAL: Terminal, real output:]**
```text
asha@app-server:~$ whoami
asha
asha@app-server:~$ hostname
app-server
asha@app-server:~$ head -4 /etc/os-release
PRETTY_NAME="Ubuntu 24.04.5 LTS"
NAME="Ubuntu"
VERSION_ID="24.04"
VERSION="24.04.5 LTS (Noble Numbat)"
```

**(Voiceover):**
Prompt khud bahut kuch batata hai. `asha` user hai, `app-server` hostname, `~` matlab abhi aap apne home directory mein ho, aur `$` matlab normal user. `#` dikhe to aap root ho, aur galti ki koi rok nahi. `whoami` aur `hostname` se confirm karo, khaaskar jab paanch terminal khule hon. Galat server par sahi command chalana asli incidents ki ek aam wajah hai. Phir `/etc/os-release`. Ye batata hai distribution aur version: yahan Ubuntu 24.04.

### [01:35 – 03:20] Scene 3: Kernel, Distribution aur Package Manager
**[VISUAL: Terminal, real output:]**
```text
asha@app-server:~$ yum install nginx
yum: command not found
asha@app-server:~$ apt install nginx
E: Could not open lock file /var/lib/dpkg/lock-frontend - open (13: Permission denied)
E: Unable to acquire the dpkg frontend lock (/var/lib/dpkg/lock-frontend), are you root?
asha@app-server:~$ uname -r
7.0.14-linuxkit
```
**[VISUAL: A two-column card: Debian family → Ubuntu → apt · Red Hat family → RHEL, Rocky, Fedora → dnf (yum) · Alpine → apk. Then a Rocky Linux 9.9 terminal on the same host showing the same `uname -r`.]**

**(Voiceover):**
Ab error samajh aata hai. `yum: command not found`, kyunki ye Ubuntu hai, aur blog Red Hat family ke liye likha tha. Ubuntu aur Debian `apt` use karte hain; RHEL, Rocky aur Fedora `dnf`, jiska purana naam `yum` hai. Doosra error alag hai: `Permission denied`, `are you root?`. Command sahi hai, par software install karne ke liye admin rights chahiye. Wo `sudo` hai, agle session mein.

Ab `uname -r`: ye kernel ka version hai. Kernel operating system ka wo hissa hai jo CPU, memory, disk aur processes sambhalta hai. Linux asal mein sirf kernel ka naam hai. Kernel ke saath tools aur package manager jodkar jo poora system banta hai, wo distribution hai. Ek demo dekho: isi machine par Ubuntu aur Rocky ke do containers mein `uname -r` same aata hai, kyunki containers host ka kernel share karte hain, sirf upar ka distribution alag hai. Apni VM par aapko us VM ka apna kernel dikhega. Interview ka sawaal: kernel aur distribution mein fark kya hai? Ab aap example ke saath bata sakte ho.

### [03:20 – 04:15] Scene 4: Shell, aur Command ka Dhancha
**[VISUAL: Terminal, real output:]**
```text
asha@app-server:~$ echo $SHELL
/bin/bash
asha@app-server:~$ type cd ls
cd is a shell builtin
ls is /usr/bin/ls
asha@app-server:~$ lss -l
lss: command not found
asha@app-server:~$ ls -l /etc/hostname /etc/os-release
-rw-r--r-- 1 root root 11 Dec 11 11:56 /etc/hostname
lrwxrwxrwx 1 root root 21 Sep  6 14:29 /etc/os-release -> ../usr/lib/os-release
```

**(Voiceover):**
Jo aapke type kiye hue ko padhta hai, wo shell hai, yahan Bash. Shell line ko todta hai: command, options, arguments. `ls -l /etc/hostname`: `ls` command, `-l` option, aur path argument. Phir shell command dhoondhta hai. Kuch commands shell ke andar hi bani hain, jaise `cd`. Baaki programs hain, jaise `/usr/bin/ls`, jinhe shell `PATH` wale folders mein dhoondhta hai aur kernel se chalwata hai. `type` batata hai kaun kya hai. Isliye `command not found` ke do aam matlab hain: spelling galat, jaise `lss`, ya wo program installed nahi ya `PATH` mein nahi. Jaise abhi `yum` ke saath hua.

### [04:15 – 05:10] Scene 5: Atak Jao to Madad
**[VISUAL: Terminal: `ls --help | head`, `man ls`, then a minimal server showing "This system has been minimized". Keys: Tab, ↑, Ctrl+R, Ctrl+C.]**

**(Voiceover):**
Command yaad rakhne ki zaroorat nahi, dhoondhna aana chahiye. `ls --help` chhota summary deta hai. `man ls` poora manual, `q` se bahar. Kuch minimal images mein manual pages hote hi nahi; tab `--help` kaam aata hai. Tab naam poora karta hai, aur typo se bachata hai. Upar ka arrow pichhli command laata hai, Ctrl+R purani command search karta hai, aur atki hui command Ctrl+C se rukti hai. AI assistant se bhi poochh sakte ho ki command kya karti hai, par server par chalane se pehle `man` ya `--help` se jaanch lo.

### [05:10 – 06:30] Scene 6: Apna Practice Ground: Teen Raaste
**[VISUAL: Three ways to get a Linux machine: a cloud VM, a VM on your laptop, and a Linux layer on Windows (WSL). A Mac terminal with a note: "close cousin, not the same". A caution tag on the cloud option: "billed while it exists".]**

**(Voiceover):**
Practice ke liye Linux chahiye, aur teen raaste hain. Ek: cloud ki VM. Isse AWS ya GCP ke free tier se le sakte ho, par free offers ke rules badalte rehte hain aur VM ghante ke hisaab se bill hoti hai, isliye lab ke baad band karna ya hatana yaad rakho. Do: laptop par VM, jaise VirtualBox ya UTM, jo bilkul free hai aur internet ke bina bhi chalti hai. Teen: Windows par WSL, jo ek asli Linux ka hissa deta hai. Mac ka terminal Linux ka kareebi rishtedaar hai, par bilkul wahi nahi: kuch commands ke options alag hain. Isliye is course ke labs ke liye ek Ubuntu VM lo. Teeno raaste theek hain, par ek rakhna, aur uska ek snapshot ya notes rakhna, taaki beech mein bigad jaaye to wapas aa sako.

### [06:30 – 09:30] Scene 7: Lab: Pehli Command
**[VISUAL: A terminal. User types `whoami`, `hostname`, `uname -a`, `cat /etc/os-release`. Each output is annotated.]**

**(Voiceover):**
Lab. Terminal kholo. `whoami` batata hai aap kaun ho. `hostname` machine ka naam. `uname -a` kernel ki jaankari. `cat /etc/os-release` batata hai kaun sa distribution aur version chal raha hai. Phir `ls --help` aur `man ls` kholkar dekho. Ye chaaron commands har naye server par sabse pehle chalte hain, kyunki kisi bhi machine par kaam karne se pehle pata hona chahiye ki aap kahan ho. Screenshot lo aur apni notebook mein output likh lo.

Is session ka ticket, ATITHI-003. Mrs. Mehta kehti hain: "Pehla Linux server mil gaya hai. Mujhe bharosa chahiye ki aap isme ghoom-phir sakte ho, kaam ki cheezein dhoondh sakte ho, aur galti se kuch mita nahi doge." Done when: demo folder bane, cp aur cp -i ka fark tumne dekha ho, naam mein space wali galti samajh aaye, aur log mein se do ERROR wali line grep, sort aur uniq se nikle. Ant mein handover note likhna: abhi asli VM par nahi, container mein kiya hai, ye gap likh dena.

### [09:30 – 10:10] Scene 8: Recap aur Bridge
**[VISUAL: A mini diagram: You → Shell → Kernel → Hardware.]**

**(Voiceover):**
Recap: Linux cloud ka base hai. Kernel hardware aur processes sambhalta hai, shell aapki commands kernel tak le jaata hai, aur distributions ek hi kernel ki alag packaging hain. Aur ab aapke paas command ka dhancha, madad ke teen tareeke, aur ek practice ground bhi hai. Ab is machine ka naksha chahiye. Linux ka filesystem Windows se bilkul alag dikhta hai, aur agla episode usi ka naksha hai.

---

# 📺 EPISODE 2: Filesystem: / se Shuru

### [00:00 – 00:40] Scene 1: Config Kahan Hai?
**[VISUAL: A ticket: "App ka port badalna hai. Config file kahan hai?" A Windows user looks for C: and D: drives; the terminal shows only `/`.]**

**(Voiceover):**
Ticket aaya: app ka port badalna hai. Sawaal ye nahi ki badlein kaise, sawaal ye hai ki file kahan hai. Linux mein C drive, D drive nahi hoti. Sab kuch ek hi tree hai, jo `/` se shuru hota hai. Disk bhi lagao to wo isi tree ke kisi folder par judti hai. Is tree ka naksha pata ho, to kisi bhi anjaan server par aap seedha sahi jagah pahunchte ho.

### [00:40 – 01:20] Scene 2: ls -l / ko Padhna
**[VISUAL: Terminal, real output (trimmed), columns labelled: type, permissions, owner, group, size, date, name.]**
```text
$ ls -l /
lrwxrwxrwx   1 root root    7 Apr 22  2024 bin -> usr/bin
dr-xr-xr-x 229 root root    0 Dec 11 12:18 proc
drwxr-xr-x   1 root root 4096 Dec 11 12:18 etc
drwx------   2 root root 4096 Nov 10 04:40 root
drwxrwxrwt   2 root root 4096 Nov 10 04:40 tmp
drwxr-xr-x  11 root root 4096 Nov 10 04:40 var
```

**(Voiceover):**
`ls -l` ki har line ka pehla akshar type batata hai: `d` directory, `-` normal file, `l` link, `c` device. Phir nau akshar permissions, jo agle session mein. Phir owner, group, size, tareekh, naam. Pehli line dekho: `bin -> usr/bin`. `/bin` asli folder nahi, `/usr/bin` ka shortcut hai. Aur `/root` par sirf owner ke akshar hain, isliye normal user uske andar nahi ja sakta.

### [01:20 – 02:10] Scene 3: Kya Kahan Rehta Hai
**[VISUAL: The tree, one label per folder: `/etc` config · `/var/log` logs · `/home` users · `/root` root ka home · `/tmp` temporary · `/usr/bin` programs · `/usr/local` khud lagaye tools · `/opt` vendor software · `/srv` served data · `/mnt` temporary mount · `/boot` kernel · `/dev` devices · `/proc` live kernel info.]**

**(Voiceover):**
Roz ke kaam ke chaar: configuration `/etc` mein, logs `/var/log` mein, users ke ghar `/home` mein, temporary files `/tmp` mein. Programs `/usr/bin` mein, aur jo aapne khud lagaye wo `/usr/local` mein. Vendor ka alag software `/opt` mein. `/proc` mein asli files nahi, kernel ki live jaankari hai: processes, memory, sab. `/boot` mein kernel hai; bina jaane mat chhedo. Hamare ticket ka jawab: app ki config pehle `/etc` mein dhoondhoge, aur wahan na mile to `/opt` ya app ke apne folder mein.

### [02:10 – 02:50] Scene 4: Absolute aur Relative Path
**[VISUAL: Terminal, real output:]**
```text
$ mkdir -p projects/app; cd projects/app; pwd
/home/asha/projects/app
$ cd ../..; pwd
/home/asha
$ cd /var/log; cd ~; cd -
/var/log
$ ls Projects
ls: cannot access 'Projects': No such file or directory
```

**(Voiceover):**
Path do tarah ke. Absolute `/` se shuru hota hai, har jagah se same kaam karta hai. Relative wahan se shuru hota hai jahan aap khade ho. `.` yahin, `..` ek upar, `~` aapka home, aur `cd -` pichhli jagah. Scripts aur cron mein absolute path likho, kyunki wahan aapko pata nahi hota ki script kahan se chalegi. Aur aakhri error dekho: Linux case-sensitive hai. `projects` hai, `Projects` nahi.

### [02:50 – 05:50] Scene 5: Lab: Filesystem mein Ghoomo
**[VISUAL: Terminal: `pwd`, `ls -l /`, `cd /var/log`, `ls -lh`, `cd ~`, `ls -la`, `cd /etc`, `cd -`.]**

**(Voiceover):**
Lab. `pwd` se dekho kahan ho. `ls -l /` chalao aur `bin -> usr/bin` wali line dhoondho. `cd /var/log` aur `ls -lh`, sabse badi log file ka size padho. `cd ~` karke `ls -la`: dot se shuru hone wali chhupi files, jaise `.bashrc`, ab dikhengi. `cd /etc`, `ls`, phir `cd -` se wapas. Abhi sirf dekhna hai, kuch badalna nahi.

### [05:50 – 06:05] Scene 6: Recap aur Bridge
**[VISUAL: A card: "/etc config · /var/log logs · /home users · /tmp temp".]**

**(Voiceover):**
Recap: ek tree, `/` se shuru. Config `/etc`, logs `/var/log`. Absolute path scripts mein. Agle episode mein files banana, copy karna aur hatana, aur wo galtiyan jinse data jaata hai.

---

# 📺 EPISODE 3: Core Commands

### [00:00 – 00:20] Scene 1: Config Ud Gayi
**[VISUAL: Terminal, real output. The second line empties the old config without any message.]**
```text
$ echo port=8080 > demo/config/app.conf
$ cp new.conf demo/config/app.conf; cat demo/config/app.conf
test
```

**(Voiceover):**
App ki config mein `port=8080` tha. Kisi ne ek test file uske upar copy ki. Na warning, na sawaal, aur purana content gaya. Linux mein recycle bin nahi hota. Isliye is episode mein commands ke saath unki safe aadat bhi.

### [00:20 – 01:00] Scene 2: Banana, Copy, Move
**[VISUAL: Terminal, real output:]**
```text
$ mkdir -p demo/{src,logs,config}
$ touch demo/src/app.py demo/config/app.conf
$ mv demo/src/app.py demo/src/main.py
$ cp demo demo2
cp: -r not specified; omitting directory 'demo'
$ echo n | cp -i new.conf demo/config/app.conf
cp: overwrite 'demo/config/app.conf'?
```

**(Voiceover):**
`mkdir -p` poora raasta banata hai, aur curly brackets se ek saath teen folders. `touch` khaali file. `mv` move bhi karta hai aur rename bhi. `cp` file copy karta hai; folder ke liye `-r`, nahi to wahi error. Ab bachav: `cp -i` aur `mv -i` overwrite se pehle poochte hain, yahan `n` bola to file bach gayi. Production config badalne se pehle hamesha `cp app.conf app.conf.bak`.

### [01:00 – 01:45] Scene 3: Delete, Wildcard aur Quotes
**[VISUAL: Terminal, real output:]**
```text
$ touch "My Notes.txt"; rm My Notes.txt
rm: cannot remove 'My': No such file or directory
rm: cannot remove 'Notes.txt': No such file or directory
```
**[VISUAL: `ls *.log`, `ls app?.conf`, `rm -i *.bak`. A red card: `rm -rf "$DIR"/` with DIR empty.]**

**(Voiceover):**
`rm My Notes.txt` ko shell ne do alag files samjha. Space wale naam quotes mein. `*` matlab kuch bhi, `?` ek akshar, aur inhe command nahi, shell kholta hai. Isliye `rm` se pehle wahi pattern `ls` ke saath chalao aur dekho kya match hota hai. `rm -r` folder ko andar sab ke saath hatata hai. Naya `rm`, `rm -rf /` ko rokta hai, par script mein khaali variable wala path ya `rm -rf ~` nahi rokta.

### [01:45 – 02:30] Scene 4: Dhoondhna aur Edit Karna
**[VISUAL: Terminal, real output:]**
```text
$ find demo -name "*.conf*"
demo/config/app.conf
demo/config/app.conf.bak
$ find demo -type f -mtime -1
demo/src/main.py
demo/config/app.conf
demo/config/app.conf.bak
$ which python3 ls
/usr/bin/ls
```
**[VISUAL: `nano app.conf` with its shortcut bar; a vim card: `i`, `Esc`, `:wq`, `:q!`.]**

**(Voiceover):**
`find` naam se dhoondhta hai, aur `-mtime -1` se wo files jo pichhle ek din mein badli. "Kal se kuch toota hai" ho to yahi pehla sawaal hai. `which` program ka path batata hai. Yahan `python3` ke liye kuch nahi aaya, yaani wo installed nahi ya `PATH` mein nahi. Edit karne ke liye `nano`: `Ctrl+O` save, `Ctrl+X` bahar. Sirf `vi` mile to `i` se likho, `Esc`, phir `:wq` save karke bahar, ya `:q!` bina save.

### [02:30 – 05:30] Scene 5: Lab: Mini Project Folder
**[VISUAL: Terminal builds `demo/`, backs up, renames, overwrites with and without `-i`, then cleans up.]**

**(Voiceover):**
Lab. `mkdir -p demo/{src,logs,config}`, do files `touch` se, config ka `.bak` backup, aur `app.py` ko `main.py` rename karo. `ls -R demo` se tree dekho. Phir overwrite khud karke dekho: pehle bina `-i`, phir `-i` ke saath. `nano` se config mein ek line likho. Aakhir mein `ls demo` dekhkar `rm -r demo`.

### [05:30 – 05:50] Scene 6: Recap aur Bridge
**[VISUAL: A cheat card of the commands used.]**

**(Voiceover):**
Recap: `mkdir`, `cp`, `mv`, `rm`, `find`, `which`. Overwrite se pehle `-i` ya backup, delete se pehle `ls`. Ab files ke andar ka maal: logs padhna aur pipes.

---

# 📺 EPISODE 4: Text Tools aur Apni Linux VM

### [00:00 – 00:20] Scene 1: Ek Lakh Lines, Ek Error
**[VISUAL: A huge log scrolling. Ticket: "Payment fail ho rahi hai. Log dekho."]**

**(Voiceover):**
Payment fail ho rahi hai, aur log file mein ek lakh lines hain. Scroll karke nahi milega. Linux mein chhote tools hain jinhe jodkar aap seconds mein jawab nikaalte ho: kaun sa error, aur kitni baar.

### [00:20 – 00:45] Scene 2: Padhne ke Tools
**[VISUAL: Terminal, real output:]**
```text
$ head -n 2 app.log
INFO start
ERROR db timeout
$ tail -n 2 app.log
WARN slow query
ERROR payment 502
```

**(Voiceover):**
`cat` poori file print karta hai, sirf chhoti file ke liye. Badi file `less` se kholo, `/` se search, `q` se bahar. `head` shuru ki lines, `tail` aakhri. Aur `tail -f app.log` nayi lines live dikhata hai; deploy ke waqt yahi khula rakhte hain.

### [00:45 – 01:25] Scene 3: grep aur Pipe
**[VISUAL: Terminal, real output, built up one pipe at a time:]**
```text
$ grep -n ERROR app.log
2:ERROR db timeout
4:ERROR db timeout
6:ERROR payment 502
$ grep -c ERROR app.log
3
$ grep ERROR app.log | sort | uniq -c | sort -nr
      2 ERROR db timeout
      1 ERROR payment 502
```

**(Voiceover):**
`grep` matching lines nikalta hai. `-n` line number, `-c` ginti, `-i` case ignore, `-v` ulta. Pipe ek command ka output agli ko deta hai. `sort` same lines ko paas laata hai, `uniq -c` unhe ginta hai, aur `sort -nr` sabse zyada wali ko upar. `sort` pehle zaroori hai, kyunki `uniq` sirf paas paas ki lines milata hai. Jawab saamne hai: db timeout do baar.

### [01:25 – 01:55] Scene 4: Redirect
**[VISUAL: Terminal, real output:]**
```text
$ grep ERROR app.log > errors.txt; wc -l errors.txt
3 errors.txt
$ ls /nonexistent 2> err.txt; cat err.txt
ls: cannot access '/nonexistent': No such file or directory
```

**(Voiceover):**
`>` output ko file mein likhta hai aur purana content mita deta hai. `>>` ant mein jodta hai. `2>` sirf error messages ko alag file mein bhejta hai. Report banani ho to `grep` ka output file mein, aur `wc -l` se verify. Comma wali file se ek column chahiye to `cut -d, -f2`.

### [01:55 – 04:55] Scene 5: Lab: Apni VM aur Log Analysis
**[VISUAL: A VM, an SSH session, then `printf` creating the log.]**

**(Voiceover):**
Lab. Ek Linux VM lo, laptop par ya cloud free tier mein; cloud wali ko kaam ke baad band karna. SSH se andar jao; pehli baar wo pehchaan par bharosa poochta hai. Log banao: `printf "INFO start\nERROR db timeout\nERROR db timeout\nWARN slow\n" > app.log`. Ab `grep ERROR app.log | sort | uniq -c`, db timeout do baar. Phir `grep ERROR app.log > errors.txt` aur `wc -l errors.txt`. Yahi asli incident investigation ka chhota roop hai.

### [04:55 – 05:15] Scene 6: Recap aur Bridge
**[VISUAL: A card: "less · head · tail -f · grep · | · sort · uniq -c · > · 2>".]**

**(Voiceover):**
Recap: padho, filter karo, pipe se jodo, report file mein likho. Agle session mein users, groups, permissions aur SSH keys: wahi `Permission denied` jo pehle episode mein aaya tha.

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
