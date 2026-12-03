# ✍️ 02: SCRIPT — SESSION-04: Linux Users, Permissions & SSH
### *DevOps with AI: Build, Ship, Fix — Original Hinglish Script (Faceless Production Edition)*
*Rules: 3s visual hook + promise + course story (Atithi Hotels) + hands-on lab in every episode + binge bridge. Topic map: `SYLLABUS_BLUEPRINT.md` (original wording). Story words: `ANALOGY_STORY.md` (version 2). Story scenes use story words only; real names come in a separate "Ab asli naam" scene; teaching and lab scenes use real names only.*

## 🎯 Production Metadata
- **Script ID:** `DEVOPS-S04`
- **Story version:** v2 (2026-12-03). Linux module roll-out.
- **Focus:** User types and UIDs, `useradd` options, primary and secondary groups, sudo and sudoers, password policy (`chage`), file permissions (chmod/chown), umask, SUID/SGID/sticky bit, SSH keys, package managers, boot process and targets
- **Author's notes woven in:** `Linux-Handwritten-Notes.md` sections 1 to 6 and 16 (map: `NOTES_INTEGRATION_MAP_LINUX_K8S.md`)
- **Distribution:** Ubuntu is the main line; the Red Hat family equivalent is named once where it differs
- **Story position:** Zoom level 1, inside one hall. Hall ki event team ke log, unke ID cards, folders par taale, aur hall ka back door.
- **Story words introduced:** team ka register aur tijori (`/etc/passwd`, `/etc/shadow`), team ke log (users), ek kaam wale vardi-wale log (system users), duty manager (you, a sudo user), home department aur extra department cards (primary aur secondary groups), ID card ki expiry (password policy), teen-ring taala (permissions), default taala (umask), owner ki mohar wala auzaar (SUID), department ka folder (SGID), lost-and-found tray (sticky bit), hall ka back door (SSH, port 22), company ka supply catalogue (package manager, repository), subah ka opening routine (boot), shift supervisor (systemd)
- **Episodes:**
  - Episode 1: Users, Groups aur sudo
  - Episode 2: File Permissions: rwx, umask aur Teen Khaas Bits
  - Episode 3: SSH Keys: Password se Behtar Login
  - Episode 4: Packages aur Boot Process

---

# 📺 EPISODE 1: Users, Groups aur sudo

### [00:00 – 01:10] Scene 1: Sabke Paas Master Key? (sirf kahaani)
**[VISUAL: The Atithi hall from Session 3. Ten members of the event team, each holding the same master key. One of them empties the logbook folder by mistake. Everyone looks at everyone. Text: "Who did it?"]**

**(Voiceover):**
Pichhle session mein Atithi ka pehla hall book hua, aur hall ko chalane wali event team se mulaqat hui. Ab socho is team mein dus log hain, aur sabke paas master key hai. Ek ne galti se logbook wala folder khaali kar diya. Ab koi nahi bata sakta ki kisne kiya, aur rok bhi koi nahi sakta tha, kyunki sabke paas sab kuch kholne ki chaabi thi. Achhi team aisi nahi chalti. Har insaan ka apna naam aur apna ID card hota hai, aur utni hi chaabi jitni uske kaam ke liye zaroori ho. Is episode mein hum team ka register, departments, ID card ki expiry, aur aapki apni udhaar wali master key dekhenge.

### [01:10 – 03:00] Scene 2: Register, Departments aur ID Card (sirf kahaani)
**[VISUAL: Inside the hall. Four ID cards in a row: "Manager, master key", "Team member, own folder", "Uniformed staff, one job, never signs in", "Duty manager (you), borrows the key, signs every time". On the desk: the team register with one line split into seven boxes, and a locked safe beside it. A card shows one "home department" stamp and a slot for extra department cards. A calendar marks the card's expiry. Guests walk past outside the hall with no card at all.]**

**(Voiceover):**
Event team mein chaar tarah ke log hote hain. Ek manager, jiske paas master key hai, aur wo kuch bhi khol sakta hai. Aam team members, jinka apna personal folder hai aur limited chaabiyan. Kuch vardi-wale log, jinka sirf ek kaam hai, jaise front-of-house chalana; wo kabhi apne naam se sign in nahi karte. Aur aap, duty manager. Aap is company ke member nahi, Atithi ke engineer ho, par zaroorat padne par manager ki master key udhaar le sakte ho, aur har baar register mein entry hoti hai. Sabke naam team ke register mein likhe hain, par unke chaabi ke code ek band tijori mein rehte hain, jise aam log padh nahi sakte. Har insaan ka ek home department hota hai, aur upar se extra department ke cards mil sakte hain. ID card hamesha ke liye nahi banta: uski expiry hoti hai, renew karne ke niyam hote hain, aur lambi chhutti par card freeze kar diya jaata hai. Aur guests? Wo kabhi team ka card nahi paate. Wo aate hain, serve hote hain, aur chale jaate hain. Ab ye kahaani asli naamon mein kholte hain.

### [03:00 – 05:15] Scene 3: Ab Asli Naam: Users, UID, /etc/passwd aur /etc/shadow
**[VISUAL: A decoder card, story word on the left, real name on the right: team members → users; manager with the master key → `root` (UID 0); uniformed one-job staff → system users; duty manager → a sudo user; register → `/etc/passwd`; locked safe → `/etc/shadow`; home department / extra cards → primary / secondary groups; ID card expiry → password policy (`chage`). Then a terminal: one `/etc/passwd` line split into seven boxes: `asha : x : 1001 : 1001 : Asha Verma : /home/asha : /bin/bash`. Then a shared server where 10 developers are logged in as `root`; one deletes a config folder and every terminal flashes red.]**

**(Voiceover):**
Team ke log Linux ke users hain. Ye website ke end users nahi hain; end user ko kabhi Linux account nahi milta. Master key wala manager `root` hai. Uska UID, yaani user ka number, 0 hota hai, aur wo kuch bhi kar sakta hai. Aam team members local users hain: unki apni home directory hoti hai aur limited rights. Inke UID aam taur par 1000 se shuru hote hain. Vardi-wale log system users hain, jaise web server ka user. Ye kisi service ke liye bane hote hain aur login nahi karte. Aur duty manager sudo user hai: ek local user jise zaroorat par root ki power milti hai, aur har use log hota hai. Asli zindagi mein yahi galti hoti hai: dus developers ek shared server par root se login karte hain, ek galti se zaroori folder hata deta hai, aur pata hi nahi chalta kisne kiya. Isliye rule ye hai: roz ka kaam normal user se, aur zaroorat padne par hi power uthao. Register `/etc/passwd` hai. Uski har line mein saat khaane hote hain: naam, password ki jagah ek `x`, UID, group ka ID, ek comment, home directory aur default shell. Wo `x` batata hai ki password yahan nahi hai. Uska hash `/etc/shadow` mein rehta hai, jise sirf root padh sakta hai. Departments groups hain, aur ID card ki expiry password policy. Ye dono ab detail mein.

### [05:15 – 07:15] Scene 4: Naya User, Primary aur Secondary Groups
**[VISUAL: Terminal: `sudo useradd -m -s /bin/bash -c "Asha Verma" asha`, `tail -1 /etc/passwd`, `sudo passwd asha`, `sudo groupadd devs`, `sudo usermod -aG devs asha`, `id asha`, `sudo gpasswd -d asha devs`. A warning chip on `-aG`: "forget -a and the other groups are gone".]**

**(Voiceover):**
Naya user banate hain. `sudo useradd -m -s /bin/bash asha` ek naya user banata hai. `-m` uski home directory banata hai, aur `-s` uska shell tay karta hai. Do aur options kaam ke hain: `-u` se UID aap khud dete ho, aur `-c` se comment, jaise poora naam. UID na do to Linux pichhle user ke baad wala number de deta hai. `tail -1 /etc/passwd` se file ki aakhri line dekho, asha wahin milegi. `sudo passwd asha` password set karta hai. Ab groups. Har user ka ek primary group hota hai, aur ye sirf ek ho sakta hai. Uske upar kitne bhi secondary groups ho sakte hain. `useradd` mein chhota `-g` primary group deta hai aur bada `-G` secondary. `sudo groupadd devs` group banata hai, aur `sudo usermod -aG devs asha` asha ko us group mein jodta hai. Yahan `-a` ka matlab append hai, aur use bhoolna khatarnaak hai, kyunki tab asha ke baaki secondary groups hat jaate hain. Group se hatana ho to `sudo gpasswd -d asha devs`. `id asha` batata hai ki user kis kis group mein hai. Aur ek baat: naya group user ko agle login se milta hai, isliye group jodne ke baad dobara login karo.

### [07:15 – 09:15] Scene 5: Password Policy: chage, Lock aur userdel
**[VISUAL: A timeline: last change → expiry → inactive period ends → account locked. Terminal: `sudo chage -l asha`, `sudo chage -M 90 -m 1 -W 7 asha`. Then a second user "ravi": `sudo usermod -L ravi`, `sudo grep ravi /etc/shadow` showing a leading `!`, `sudo usermod -U ravi`, `sudo userdel -r ravi`.]**

**(Voiceover):**
Password policy ke liye `chage`. `sudo chage -l asha` asha ki policy dikhata hai. `sudo chage -M 90 asha` ka matlab: nabbe din mein password badalna hi hoga. Chhota `-m` do badlaav ke beech kam se kam din tay karta hai, aur `-W` batata hai expiry se kitne din pehle warning shuru ho. Naye users ke liye default numbers `/etc/login.defs` file mein likhe hote hain. Ek shabd aur: inactive period. Password expire hone ke baad itne din tak user purane password se login karke naya bana sakta hai. Uske baad account band, aur admin ko beech mein aana padta hai. Ab maan lo ravi lambi chhutti par hai. `sudo usermod -L ravi` uska password lock karta hai, aur `-U` kholta hai. `/etc/shadow` mein lock hua password ek `!` se shuru hota hai. Dhyaan: jis user ka password kabhi set hi nahi hua, use `-U` se kholne par Ubuntu mana kar deta hai, "passwordless account" ke darr se, isliye pehle `passwd` se password do. Aur ye sirf password ko rokta hai. SSH key se login tab bhi chal sakta hai. Aur jab koi company chhod de, `sudo userdel -r ravi` user ko hata deta hai, aur `-r` uski home directory bhi.

### [09:15 – 13:40] Scene 6: Lab: sudo ka Sahi Use
**[VISUAL: Terminal: user "asha" runs `apt update` and gets "Permission denied", then `sudo apt update` works. `sudo grep COMMAND /var/log/auth.log | tail -2` shows who ran what. `visudo` shown with a caution sign and three sample lines: `asha ALL=(ALL) ALL`, `asha ALL=(ALL) /usr/bin/systemctl`, `%devs ALL=(ALL) ALL`.]**

**(Voiceover):**
Lab. Asha ko `sudo` group mein jodo, Ubuntu par `sudo usermod -aG sudo asha`. Red Hat family mein isi group ka naam `wheel` hota hai. Ab asha ke naam se login karo, `su - asha` se. Bina sudo ke `apt update` chalao, error milegi. Phir `sudo apt update` chalao, kaam karega. Sudo aapka password maangta hai aur har command ka log rakhta hai, Ubuntu par `/var/log/auth.log` mein, isliye ye root login se behtar hai: pata rehta hai kisne kya kiya. Aur sudo rules badalne ho to seedha file mat kholo, `sudo visudo` use karo, kyunki wo syntax check karta hai aur aapko lock hone se bachata hai. Us file ki ek line aisi dikhti hai: `asha ALL=(ALL) ALL`, yaani asha har command chala sakti hai. Aakhri `ALL` ki jagah ek command ka poora path likho to sirf wahi command milti hai. Aur naam se pehle `%` lagao to rule poore group par lagta hai.

Is session ka ticket, ATITHI-004. Mrs. Mehta kehti hain: "Server par har insaan ko sirf utni hi access mile jitni uske kaam ke liye zaroori ho. Kisi ki file har kisi ko na dikhe, aur bahar se koi password guess karke andar na aa sake." Done when: sudo ka use log mein dikhe, galat sudoers file visudo pakde, secret file sirf maalik padh sake, key se login chale aur sshd -T password band dikhaye. Ant mein handover note likhna: password lock karne se SSH key band nahi hoti, ye bhi likhna.

### [13:40 – 14:20] Scene 7: Recap aur Bridge
**[VISUAL: A card: "Normal user for daily work · sudo for power · one primary group, many secondary · chage for password rules". Then a teaser frame from the story: a lock with three rings on a folder of the master almari.]**

**(Voiceover):**
Recap: users aur unke UID, root, system users, `/etc/passwd` aur `/etc/shadow`, ek primary aur kai secondary groups, `chage` se password policy, aur sudo se zaroorat bhar ki power. Ab sawaal: kaun sa user kis file ke saath kya kar sakta hai, ye kaun tay karta hai? File permissions, agle episode mein. Kahaani mein agla kadam: master almari ke har folder par laga teen-ring taala.

---

# 📺 EPISODE 2: File Permissions

### [00:00 – 01:30] Scene 1: Ek Taala, Teen Ring (sirf kahaani)
**[VISUAL: The master almari from Session 3. Every folder and every kaagaz has a small lock with three rings labelled Owner, Department, Everyone. Each ring has three switches: look, change, operate. A new folder appears with its lock already set. Three special marks glow one by one: a tool stamped with the owner's seal, a department folder that stamps everything put inside it, and the lost-and-found tray.]**

**(Voiceover):**
Event team ki master almari mein har folder aur har kaagaz par ek taala laga hai, aur us taale mein teen ring hain. Pehli ring us insaan ke liye jisne wo cheez banayi, yaani owner. Doosri ring uske department ke liye. Teesri ring baaki sab ke liye. Har ring par teen haq hote hain: dekhna, badalna aur chalana. Naya folder bante hi uspar ek default taala apne aap lag jaata hai, team ke ek tay niyam se. Aur teen khaas nishaan bhi hain. Ek auzaar par owner ki mohar hoti hai: koi bhi use chalaye, us ek kaam ke liye owner ka adhikaar mil jaata hai, jaise apni chaabi ka code khud badalna. Ek department folder aisa hota hai ki usme jo bhi rakho, wo department ka ho jaata hai. Aur lost-and-found tray: koi bhi usme saaman rakh sakta hai, par utha sirf wahi sakta hai jiska saaman hai. Ab asli naam.

### [01:30 – 02:45] Scene 2: Ab Asli Naam: rwx aur `ls -l`
**[VISUAL: A decoder card: three-ring lock → permissions; owner / department / everyone → user (u) / group (g) / others (o); look / change / operate → read (r) / write (w) / execute (x); default lock → `umask`; owner's seal → SUID; department folder → SGID; lost-and-found tray → sticky bit on `/tmp`. Then `-rwxr-xr--  1 asha devs  120 app.sh` with segments highlighted. Under it: r=4, w=2, x=1, and sums 7, 5, 4.]**

**(Voiceover):**
Teen-ring taala Linux ki file permissions hain. Teen ring yaani user, group aur others. Teen haq yaani read, write aur execute. `ls -l` ki pehli column dekho: `-rwxr-xr--`. Pehla akshar file ka type hai, phir teen teen ke group: owner `rwx`, group `r-x`, others `r--`. Number se bhi likha jaa sakta hai: read ka 4, write ka 2, execute ka 1. To `rwx` yaani 7, `r-x` yaani 5, `r--` yaani 4. Is file ki permission 754 hai. Aur ek baat yaad rakhna: directory par `x` ka matlab hota hai us directory ke andar ja sakna, aur `r` ka matlab uski list dekh sakna. Default taala `umask` hai, owner ki mohar SUID, department folder SGID, aur lost-and-found tray `/tmp` par laga sticky bit. Teeno is episode mein aage aayenge.

### [02:45 – 03:50] Scene 3: chmod aur chown
**[VISUAL: Terminal: `chmod 640 secret.txt`, `chmod u+x deploy.sh`, `chmod g=rx deploy.sh`, `sudo chown asha:devs app.log`, `ls -l` shows before/after. A red stamp over `chmod 777`: "never".]**

**(Voiceover):**
Permissions badalne ke liye `chmod`. Number se: `chmod 640 secret.txt` owner ko read-write, group ko read, others ko kuch nahi. Symbolic tareeke se: `chmod u+x deploy.sh` owner ko execute deta hai, aur minus se haq wapas liya jaata hai. Barabar ka nishaan, jaise `chmod g=rx deploy.sh`, purani setting mita kar nayi likhta hai, aur `a` ka matlab teeno ek saath. Owner aur group badalne ke liye `chown`: `sudo chown asha:devs app.log` owner asha aur group devs kar deta hai. Aur ek khatarnaak aadat: `chmod 777` kabhi mat lagao. Iska matlab hai har user ko har haq, aur security audits mein pehli galti yahi pakdi jaati hai.

### [03:50 – 05:55] Scene 4: umask aur Teen Khaas Bits: SUID, SGID, Sticky
**[VISUAL: Terminal: `umask` → `0022`; a small sum: directory 777 − 022 = 755, file 666 − 022 = 644. Then three lines highlighted one by one: `-rwsr-xr-x root root /usr/bin/passwd` (the `s` glows), `drwxrwsr-x root devs /srv/devs` (the group `s` glows), `drwxrwxrwt root root /tmp` (the `t` glows).]**

**(Voiceover):**
Nayi file ya directory bante hi uski permission kya hogi, ye `umask` tay karta hai. `umask` chalao: root par 0022 dikhega, aam user par 0002 ya 0022. umask wo haq hain jo hata diye jaate hain. Directory 777 se shuru hoti hai, 022 hatao to 755. File 666 se shuru hoti hai, kyunki nayi file ko execute apne aap kabhi nahi milta, to 644 banta hai. Ab teen khaas bits, jo `ls -l` mein kabhi kabhi `x` ki jagah dikhte hain. Pehla SUID, owner wale hisse mein chhota `s`. Aisi program file ko jo bhi chalaye, wo program file ke owner ki power se chalta hai. `ls -l /usr/bin/passwd` dekho. Password badalne par `/etc/shadow` badalti hai, jise sirf root likh sakta hai. `passwd` root ka hai aur uspar SUID hai, isliye aam user bhi apna password badal paata hai. Doosra SGID, group wale hisse mein `s`. Directory par lage to uske andar bani har nayi file us directory ke group ki ho jaati hai. Team ke shared folder par `chmod g+s` isi kaam aata hai. Teesra sticky bit, others wale hisse mein `t`. `ls -ld /tmp` dekho. `/tmp` mein koi bhi file rakh sakta hai, par delete sirf uska owner, ya root, kar sakta hai.

### [05:55 – 09:30] Scene 5: Lab: Script Chalao aur Secret Chhupao
**[VISUAL: Terminal: create `hello.sh`, run `./hello.sh` → "Permission denied", `chmod u+x hello.sh` → runs. Then a `secret.txt` with 600; another user tries `cat` and is denied. Last: `umask`, `touch naya.txt`, `mkdir naya-folder`, `ls -l`. A small inset: `git diff` showing `old mode 100644 / new mode 100755`.]**

**(Voiceover):**
Lab. `echo 'echo hello devops' > hello.sh` se script banao, `./hello.sh` chalao, "Permission denied" aayega kyunki execute ka haq nahi hai. `chmod u+x hello.sh` ke baad chalega. Ab ek `secret.txt` banao, `chmod 600 secret.txt` lagao, yaani sirf owner padh aur likh sakta hai, aur doosre user se `cat` karke dekho, access nahi milega. Aakhir mein `umask` chalao, ek nayi file aur ek naya folder banao, aur `ls -l` se dekho ki umask ka hisaab mila ya nahi. Ye principle of least privilege ka pehla abhyas hai: har user ko utna hi haq jitna uske kaam ke liye chahiye. Ek baat aage ke liye yaad rakho: jab hum Git seekhenge, to `git diff` mein file ke mode ki line, jaise `100644` aur `100755`, dikhegi. `755` mein execute ka haq hai. Agar `deploy.sh` repository mein bina execute bit ke commit hui, to doosre developer ke laptop par wo `Permission denied` degi, aur ilaaj wahi `chmod u+x` hai.

### [09:30 – 10:15] Scene 6: Recap aur Bridge
**[VISUAL: A card: "r=4 w=2 x=1 · chmod · chown · umask · s, s, t · never 777". Then a teaser frame from the story: the hall's back door, with a keypad and a crowd of strangers outside.]**

**(Voiceover):**
Recap: user, group aur others, read, write aur execute, number ka hisaab, chmod aur chown, umask, aur teen khaas bits: SUID, SGID aur sticky bit. Files ab safe hain. Par aap server tak pahunchte kaise ho? SSH se, aur uska sabse safe tareeka hai SSH keys. Agle episode mein. Kahaani mein agla kadam: hall ka back door, aur us par ek aisa taala jiski chaabi sirf aapki jeb mein rehti hai.

---

# 📺 EPISODE 3: SSH Keys

### [00:00 – 01:25] Scene 1: Hall ka Back Door (sirf kahaani)
**[VISUAL: The hall from outside. Its back door, number 22, faces a public road. Strangers keep punching random codes into the keypad. Then the keypad is replaced: a lock that can be copied onto the back doors of many halls, and one key that never leaves your pocket. The door asks a question; only your key can answer it; the key stays in your hand.]**

**(Voiceover):**
Hall mein kai darwaze hain, aur har darwaze ka ek number hai. Duty manager ke aane ka darwaza hai back door, number 22. Ye public road ki taraf khulta hai, aur us par ek keypad laga hai. Road se guzarne wala koi bhi keypad par code try kar sakta hai, aur log din raat yahi karte hain. Code kitna bhi accha ho, kabhi na kabhi guess ya leak ho sakta hai. Isliye keypad hata kar ek naya intezaam lagate hain. Ek taala, jiski copy aap kitne bhi halls ke back door par lagwa sakte ho, aur use sabko dikhane mein koi dikkat nahi. Aur ek chaabi, jo sirf aapki jeb mein rehti hai. Aap aate ho to darwaza ek sawaal poochhta hai. Us sawaal ka sahi jawab sirf aapki chaabi de sakti hai, aur chaabi kabhi jeb se bahar nikalti hi nahi. Ab asli naam.

### [01:25 – 02:55] Scene 2: Ab Asli Naam: SSH, Port 22, Public aur Private Key
**[VISUAL: A decoder card: back door → SSH; door number 22 → port 22; keypad → password login; the lock you can copy → public key; the key in your pocket → private key; the door's question → a challenge the server sends. Then a server log with thousands of failed logins from random IPs; a counter ticks fast: "password guesses". Then the handshake: server sends challenge → laptop signs it with the private key → server checks with the public key.]**

**(Voiceover):**
Back door SSH hai, jo port 22 par sunta hai, aur keypad password login hai. Internet par jo bhi server khula hai, uspar kuch hi minute mein anjaan IPs se password guess karne ke attempts shuru ho jaate hain. SSH keys iska behtar jawab hain: ek lambi key jodi jise guess karna lagbhag namumkin hai, aur jiska ek hissa kabhi network par jaata hi nahi. Jo taala copy ho sakta hai, wo public key hai. Use aap kitne bhi servers par rakh sakte ho, aur use dikhane mein koi khatra nahi. Jeb wali chaabi private key hai, jo sirf aapke laptop par rehti hai. Login ke waqt server ek challenge bhejta hai, aapka laptop private key se uspar sign karta hai, aur server public key se check kar leta hai. Private key kabhi network par nahi jaati. Isliye use kabhi share mat karo, aur uspar ek passphrase bhi lagao.

### [02:55 – 04:05] Scene 3: Key Banana aur Server par Lagana
**[VISUAL: Terminal: `ssh-keygen -t ed25519 -C "asha@laptop"`, files `~/.ssh/id_ed25519` and `.pub`; `ssh-copy-id user@server`; `ssh user@server`. On the server: `~/.ssh/authorized_keys` with one line per public key. Small permission chips: `~/.ssh 700`, `id_ed25519 600`.]**

**(Voiceover):**
`ssh-keygen -t ed25519 -C "asha@laptop"` ek modern key jodi banata hai: `id_ed25519` private hai aur `id_ed25519.pub` public. Public key server par `~/.ssh/authorized_keys` file mein jaati hai, jisme har line ek allowed public key hai. `ssh-copy-id user@server` ye kaam aapke liye kar deta hai. Uske baad `ssh user@server` bina password ke login karta hai. Yahi key jodi aage Git wale session mein GitHub par bhi kaam aayegi: aap `cat ~/.ssh/id_ed25519.pub` ka text GitHub ki settings mein rakhoge, aur GitHub aapko isi key se pehchanega. Public hissa hi jaata hai, private kabhi nahi. Aur pichhle episode ki permissions yahan bhi kaam aati hain: `~/.ssh` 700 aur private key 600 honi chahiye, warna SSH khud mana kar deta hai.

### [04:05 – 07:35] Scene 4: Lab: Password Login Band Karo
**[VISUAL: `/etc/ssh/sshd_config` open with `PasswordAuthentication no` and `PermitRootLogin no`; then `sudo systemctl reload ssh`; then `sudo sshd -T | grep -i passwordauthentication`. A file in `/etc/ssh/sshd_config.d/` with `PasswordAuthentication yes` glows red. A warning banner: "Keep one session open!".]**

**(Voiceover):**
Ab password login band karte hain, taaki login sirf key se ho. Lab: pehle key se login kaam karta hai ye pakka karo. Phir `/etc/ssh/sshd_config` mein `PasswordAuthentication no` aur `PermitRootLogin no` karo, aur `sudo systemctl reload ssh` chalao. Phir `sudo sshd -T | grep -i passwordauthentication` se asli value dekho. `/etc/ssh/sshd_config.d/` ke chhote files pehle padhe jaate hain aur pehli value jeet jaati hai, aur kai cloud images wahan `PasswordAuthentication yes` rakhte hain. Humne ek aisi file banakar dekha: main file mein `no` hote hue bhi password login chalta raha. Doosri setting ka matlab: root seedha SSH se login nahi karta. Har koi apne user se aata hai, aur zaroorat par sudo leta hai. Bahut zaroori: ek SSH session khula rakho, aur doosre terminal se naya login test karo. Agar kuch galat hua to aap bahar nahi hoge. Ye chhoti si setting server ko brute-force se kaafi bacha leti hai.

### [07:35 – 08:10] Scene 5: Recap aur Bridge
**[VISUAL: A card: "ed25519 · .pub on server · private stays home · 700/600 · no password". Then a teaser frame from the story: the event company's supply catalogue, and the hall's lights coming on one section at a time at dawn.]**

**(Voiceover):**
Recap: key jodi, public server par, private aapke paas, permissions sahi, aur password login band. Ab aap server par login kar sakte ho aur files safe hain. Agla sawaal: server par naya software kaise aata hai, aur server boot kaise hota hai? Agle episode mein. Kahaani mein agla kadam: event company ka supply catalogue, aur hall ka subah ka opening routine.

---

# 📺 EPISODE 4: Packages aur Boot Process

### [00:00 – 01:20] Scene 1: Supply Catalogue aur Opening Routine (sirf kahaani)
**[VISUAL: The event team never buys from the street market. An order goes to the company's supply catalogue; the item arrives with every fitting it needs. Then the hall at dawn, opening in order: power check → pick the day's playbook → the core control office wakes → the shift supervisor arrives → departments open one by one → the back door opens.]**

**(Voiceover):**
Event team ka koi bhi insaan bazaar se apni marzi ka saaman utha kar nahi laata. Sab kuch company ke supply catalogue se mangwaya jaata hai, aur har cheez apni zaroori fittings ke saath aati hai. Har event company ka catalogue aur mangwane ka tareeka thoda alag hai, par kaam ek hi hai. Aur har subah hall ek tay kram mein khulta hai. Pehle bijli ki jaanch. Phir aaj ki playbook chuni jaati hai. Phir team ka core control office jaagta hai. Phir shift supervisor aata hai, aur wo departments ko sahi kram mein kholta hai. Sabse aakhir mein back door khulta hai, aur duty manager andar aa sakta hai. Jis din hall nahi khulta, us din yahi sawaal hota hai: routine ka kaun sa kadam atka? Ab asli naam.

### [01:20 – 02:10] Scene 2: Ab Asli Naam: Package Manager aur Boot ki Chain
**[VISUAL: A decoder card: supply catalogue → repository; ordering through the catalogue → package manager (`apt`, `dnf`); fittings → dependencies; power check → firmware (BIOS/UEFI); pick the playbook → bootloader (GRUB); control office wakes → kernel (+ initramfs); shift supervisor → `systemd`; departments → services; back door opens → `sshd` and the login prompt.]**

**(Voiceover):**
Supply catalogue repository hai, mangwane ka tareeka package manager, aur fittings dependencies. Package manager software dhoondhta hai, dependencies ke saath download karta hai, aur install, update, remove sab sambhalta hai. Server par kabhi kisi website se installer download karke nahi chalate. Hamesha package manager se. Opening routine boot process hai. Bijli ki jaanch firmware hai, playbook chunna bootloader, control office ka jaagna kernel ka load hona, shift supervisor `systemd`, departments services, aur back door ka khulna `sshd` aur login. Dono ab detail mein.

### [02:10 – 03:00] Scene 3: apt aur dnf
**[VISUAL: Two columns. Ubuntu: `sudo apt update`, `sudo apt install nginx`, `apt search`, `sudo apt remove`. RHEL family: `sudo dnf install nginx`, `dnf search`, `dnf remove`.]**

**(Voiceover):**
Ubuntu aur Debian mein `apt`. `sudo apt update` repository ki taaza package list laata hai. `sudo apt install nginx` software install karta hai, `apt search` dhoondhta hai, `sudo apt remove` hatata hai. Red Hat family mein `dnf`, yaani `sudo dnf install nginx`. Wahan purana naam `yum` tha, aur aaj bhi `yum` likho to wo `dnf` hi chalata hai. Tool alag hai, idea ek. Security ke liye regular updates zaroori hain, aur production par update karne se pehle test environment mein try karo.

### [03:00 – 04:40] Scene 4: Linux Boot Process
**[VISUAL: A chain, left to right: Firmware (BIOS/UEFI) → Bootloader (GRUB) → Kernel + initramfs → systemd (PID 1) → Services → Login prompt. A side card: "run level 3 = multi-user.target · run level 5 = graphical.target". Terminal: `systemctl get-default`.]**

**(Voiceover):**
Server ON kaise hota hai? Ek tay kram mein. Pehle firmware, BIOS ya UEFI, hardware check karta hai. Phir bootloader, GRUB, tay karta hai kaun sa kernel uthana hai aur use memory mein load karta hai. Kernel ke saath ek chhota temporary root bhi load hota hai, initramfs, jisme disk tak pahunchne ke drivers hote hain. Phir kernel hardware chalu karta hai aur pehla process, systemd, start karta hai, jiska PID 1 hota hai. systemd baaki services ko sahi kram mein start karta hai, jaise networking aur SSH. Aakhir mein login aata hai. Purane systems mein systemd ki jagah init tha, jo run levels se kaam karta tha: 3 yaani bina graphics ke poora multi-user mode, 5 yaani graphical. systemd mein inhe targets kehte hain: `multi-user.target` aur `graphical.target`. `systemctl get-default` batata hai ki aapka server kis target tak boot hota hai. Jab server boot nahi hota, to is chain ka kaun sa kadam atka hai ye pehchaan kar hi aap sahi jagah dekh paate ho.

### [04:40 – 07:55] Scene 5: Lab: nginx Install aur Check
**[VISUAL: Terminal: `sudo apt update && sudo apt install -y nginx`, `systemctl status nginx`, `curl -I localhost` → `HTTP/1.1 200 OK`. Browser tab shows the nginx welcome page on port 80.]**

**(Voiceover):**
Lab. `sudo apt update && sudo apt install -y nginx` chalao. nginx ek web server hai, jo port 80 par browser ki requests ka jawab deta hai. `systemctl status nginx` se systemd se poochho ki ye service chal rahi hai ya nahi. `curl -I localhost` se HTTP response header aayega, 200 OK. `systemctl get-default` bhi chala kar dekho: Ubuntu par aksar `graphical.target` dikhta hai, humare test mein wahi tha, aur `multi-user.target` bhi aam hai; dono mein server bina screen ke bhi chalta hai. Agar aapka VM cloud mein hai to uska public IP browser mein kholo aur nginx ka welcome page dekho. Agar na dikhe to firewall ya cloud ka security group rok raha ho sakta hai, jo hum cloud sessions mein detail se dekhenge.

### [07:55 – 08:40] Scene 6: Recap aur Bridge
**[VISUAL: A card: "apt/dnf · firmware → GRUB → kernel → systemd → services · targets". Then a teaser frame from the story: the duty manager walking the hall with a checklist, the live status board on the wall, and the logbooks on a shelf.]**

**(Voiceover):**
Recap: software package manager se, boot ki chain firmware se login tak, aur ek chalti nginx service. Ab server par users hain, permissions hain, key se login hai, aur pehla web server chal raha hai. Agle session mein system administration aur troubleshooting: jab server dheema ho, disk bhar jaye ya service toote, to use kaise dekhein aur theek karein. Kahaani mein agla kadam: duty manager ka roz ka round, aur phir ek bura din.

---

# 📎 Student handout: Session 04 command sheet
*Not spoken. Shown on screen at the end, or given as a download.*

| Kaam | Command |
|---|---|
| Naya user (home, shell, comment, UID) | `sudo useradd -m -s /bin/bash -c "text" -u UID user` |
| Primary / secondary group ke saath user | `sudo useradd -m -g grp -G grp1,grp2 user` |
| Password set karna | `sudo passwd user` |
| Password lock / unlock | `sudo usermod -L user` / `sudo usermod -U user` |
| User hatana (home ke saath) | `sudo userdel -r user` |
| Group banana | `sudo groupadd grp` |
| Secondary group mein jodna | `sudo usermod -aG grp user` ya `sudo gpasswd -a user grp` |
| Group se hatana | `sudo gpasswd -d user grp` |
| User ke groups dekhna | `id user` |
| Password policy dekhna / badalna | `sudo chage -l user` / `sudo chage -m MIN -M MAX -W WARN user` |
| sudo rules badalna | `sudo visudo` |
| Permissions | `chmod u+x file`, `chmod g=rx file`, `chmod 640 file` |
| Owner aur group badalna | `sudo chown user:grp file` |
| Default permissions | `umask` |
| Shared folder par SGID | `sudo chmod g+s dir` |
| SSH key banana aur bhejna | `ssh-keygen -t ed25519`, `ssh-copy-id user@server` |
| SSH ki asli settings dekhna | `sudo sshd -T` |
| Package (Ubuntu / Red Hat family) | `sudo apt install pkg` / `sudo dnf install pkg` |
| Boot target | `systemctl get-default` |

**Kahaani se asli naam (notebook ke liye):**

| Kahaani | Asli naam |
|---|---|
| Event team ke log | Linux users |
| Master key wala manager | `root` (UID 0) |
| Ek kaam wale vardi-wale log | System users (jaise `www-data`) |
| Duty manager (aap) | sudo user |
| Team ka register, band tijori | `/etc/passwd`, `/etc/shadow` |
| Home department, extra department cards | Primary group, secondary groups |
| ID card ki expiry | Password policy (`chage`) |
| Teen-ring taala: owner, department, baaki sab | Permissions: user, group, others |
| Dekhna, badalna, chalana | read, write, execute |
| Default taala | `umask` |
| Owner ki mohar wala auzaar | SUID (jaise `/usr/bin/passwd`) |
| Department ka folder | SGID wali directory |
| Lost-and-found tray | `/tmp` par sticky bit |
| Hall ka back door, number 22 | SSH, port 22 |
| Keypad | Password login |
| Copy hone wala taala, jeb wali chaabi | Public key, private key |
| Supply catalogue, fittings | Repository, dependencies (`apt`, `dnf`) |
| Subah ka opening routine | Boot process |
| Shift supervisor, departments | `systemd`, services |
