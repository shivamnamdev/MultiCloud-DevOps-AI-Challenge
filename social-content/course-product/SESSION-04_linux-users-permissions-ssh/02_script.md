# ✍️ 02: SCRIPT — SESSION-04: Linux Users, Permissions & SSH
### *DevOps with AI: Build, Ship, Fix — Original Hinglish Script (Faceless Production Edition)*
*Rules (technical-first, 2026-12-11): open each episode on a real problem; problem → command → read the output → next step; hands-on lab in every episode; binge bridge. No story or decoder scenes, no analogy beside commands. Terminal outputs were captured on 2026-12-11 in an Ubuntu 24.04 systemd container (long lines trimmed).*

## 🎯 Production Metadata
- **Script ID:** `DEVOPS-S04`
- **Focus:** User types and UIDs, `useradd` options, primary and secondary groups, sudo and sudoers, password policy (`chage`), file permissions (chmod/chown), umask, SUID/SGID/sticky bit, SSH keys, package managers, boot process and targets
- **Author's notes woven in:** `Linux-Handwritten-Notes.md` sections 1 to 6 and 16 (map: `NOTES_INTEGRATION_MAP_LINUX_K8S.md`)
- **Distribution:** Ubuntu is the main line; the Red Hat family equivalent is named once where it differs
- **Episodes:**
  - Episode 1: Users, Groups aur sudo
  - Episode 2: File Permissions: rwx, umask aur Teen Khaas Bits
  - Episode 3: SSH Keys: Password se Behtar Login
  - Episode 4: Packages aur Boot Process

---

# 📺 EPISODE 1: Users, Groups aur sudo

### [00:00 – 00:40] Scene 1: Kisne Delete Kiya?
**[VISUAL: A chat message: "Production par logs folder gayab hai. Kisne kiya?" A terminal showing ten sessions, every prompt `root@app-server`.]**

**(Voiceover):**
Server par logs ka folder gayab hai, aur sawaal hai: kisne kiya? Das developers hain, aur sab `root` se login karte hain. Isliye jawab kisi ke paas nahi. Do galtiyan hui hain: har kisi ke paas har cheez ka haq tha, aur kisi ki apni pehchaan nahi thi. Is episode mein dono theek karenge: har insaan ka apna user, zaroorat bhar ke haq, aur `sudo` jo likh kar rakhta hai ki kisne kya chalaya.

### [00:40 – 01:35] Scene 2: Users, UID, /etc/passwd aur /etc/shadow
**[VISUAL: Terminal, real output; the seven fields of the line light up one by one.]**
```text
$ tail -1 /etc/passwd
asha:x:1002:1002:Asha Verma:/home/asha:/bin/bash
```

**(Voiceover):**
Linux mein har user ka ek number hota hai, UID. `root` ka UID 0 hai, aur wo kuch bhi kar sakta hai. System users services ke liye hote hain, jaise web server ka `www-data`, aur wo login nahi karte. Insaanon wale users aam taur par UID 1000 se shuru hote hain. Ye aapki website ke end users nahi hain. End user ko Linux account nahi milta.

`/etc/passwd` ki har line mein saat khaane hain: naam, password ki jagah `x`, UID, group ID, comment, home directory aur shell. Wo `x` batata hai ki password yahan nahi hai. Uska hash `/etc/shadow` mein hai, jise sirf root padh sakta hai.

### [01:35 – 02:25] Scene 3: Naya User aur Groups
**[VISUAL: Terminal, real output. A warning chip on `-aG`.]**
```text
$ sudo useradd -m -s /bin/bash -c "Asha Verma" asha
$ sudo groupadd devs
$ sudo usermod -aG devs asha
$ id asha
uid=1002(asha) gid=1002(asha) groups=1002(asha),1003(devs)
```

**(Voiceover):**
`useradd` mein `-m` home directory banata hai, `-s` shell tay karta hai, `-c` comment, aur `-u` se UID khud de sakte ho. Password `sudo passwd asha` se set hota hai. Ab `id` ka output padho. `gid` primary group hai, jo ek hi hota hai. `groups` mein secondary groups bhi dikhte hain, yahan `devs`, aur wo kitne bhi ho sakte hain. `usermod -aG` mein `-a` kabhi mat bhoolna. Bina `-a` ke baaki secondary groups hat jaate hain. Group se hatane ke liye `sudo gpasswd -d asha devs`. Aur naya group user ko agle login se milta hai.

### [02:25 – 03:30] Scene 4: Password Policy: chage, Lock aur userdel
**[VISUAL: Terminal, real output.]**
```text
$ sudo chage -M 90 -m 1 -W 7 asha
$ sudo chage -l asha
Last password change                               : Dec 11, 2026
Password expires                                   : Mar 11, 2027
Password inactive                                  : never
Maximum number of days between password change     : 90
Number of days of warning before password expires  : 7
$ sudo usermod -L ravi
$ sudo grep ^ravi /etc/shadow | cut -c1-12
ravi:!$y$j9T
```

**(Voiceover):**
Security team kehti hai: password har nabbe din mein badle. `-M 90` yahi karta hai, `-m 1` do badlaav ke beech kam se kam ek din, aur `-W 7` saat din pehle warning. Naye users ke defaults `/etc/login.defs` mein hain. Inactive period matlab expiry ke baad kitne din tak user naya password bana sakta hai, uske baad account band.

Ravi lambi chhutti par hai, to `usermod -L`. Hash ke aage `!` lag gaya, yaani password lock. `-U` se khulta hai; jiska password kabhi set hi nahi hua, usme pehle `passwd` chalana padta hai. Dhyaan: lock sirf password rokta hai, SSH key se login tab bhi chal sakta hai. Aur jab koi company chhod de, `sudo userdel -r ravi`, jisme `-r` home directory bhi hata deta hai.

### [03:30 – 06:30] Scene 5: Lab: sudo ka Sahi Use
**[VISUAL: Terminal, real output: permission denied without sudo, success with it, the log line, and a broken sudoers file caught.]**
```text
asha$ apt update
E: Could not open lock file /var/lib/apt/lists/lock - open (13: Permission denied)
asha$ sudo apt update
Reading package lists... Done
$ sudo grep COMMAND /var/log/auth.log | tail -1
... sudo: asha : PWD=/home/asha ; USER=root ; COMMAND=/usr/bin/apt-get -qq update
$ sudo visudo -cf /tmp/bad
/tmp/bad:1:15: syntax error
```

**(Voiceover):**
Lab. Asha ko `sudo` group mein jodo: `sudo usermod -aG sudo asha`. Red Hat family mein is group ka naam `wheel` hai. Phir `su - asha` se uske user mein jao. Bina sudo ke `apt update` chalao, "Permission denied". `sudo apt update` chalao, chal jaayega. Ab `auth.log` dekho: kisne, kis folder se, kaun si command chalayi, sab likha hai. Shuru wale sawaal, "kisne kiya", ka jawab yahin milta hai.

Sudo ke niyam badalne ho to file seedha mat kholo, `sudo visudo` use karo. Wo save karne se pehle syntax check karta hai, aur galat file aapko sudo se bahar kar sakti hai. Ek rule aisa dikhta hai: `asha ALL=(ALL) ALL`, yaani asha har command chala sakti hai. Aakhri `ALL` ki jagah `/usr/bin/systemctl` likho to sirf wahi. Naam se pehle `%` lagao, jaise `%devs`, to rule poore group par.

Is session ka ticket, ATITHI-004. Mrs. Mehta kehti hain: "Server par har insaan ko sirf utni hi access mile jitni uske kaam ke liye zaroori ho. Kisi ki file har kisi ko na dikhe, aur bahar se koi password guess karke andar na aa sake." Done when: sudo ka use log mein dikhe, galat sudoers file visudo pakde, secret file sirf maalik padh sake, key se login chale aur `sshd -T` password band dikhaye. Ant mein handover note likhna: password lock karne se SSH key band nahi hoti, ye bhi likhna.

### [06:30 – 06:50] Scene 6: Recap aur Bridge
**[VISUAL: A card: "apna user · id · primary + secondary groups · chage · sudo (log hota hai) · visudo". Then a terminal: `./hello.sh: Permission denied`.]**

**(Voiceover):**
Recap: UID, `/etc/passwd` aur `/etc/shadow`, groups, `chage`, aur sudo se zaroorat bhar ki power. Ab agla sawaal: aapne script likhi, chalayi, aur mila "Permission denied". File par kiska kya haq hai? Agle episode mein.

---

# 📺 EPISODE 2: File Permissions

### [00:00 – 00:20] Scene 1: Meri Hi Script, Aur Mana
**[VISUAL: Terminal, real output.]**
```text
asha$ ./hello.sh
-bash: ./hello.sh: Permission denied
asha$ ls -l hello.sh
-rw-rw-r-- 1 asha asha 18 Dec 11 13:24 hello.sh
```

**(Voiceover):**
Script asha ki hai, asha hi chala rahi hai, phir bhi "Permission denied". Jawab `ls -l` ki pehli column mein hai. Use padhna aa gaya to permission wali zyadatar dikkatein do minute mein suljhengi.

### [00:20 – 01:05] Scene 2: ls -l ko Padhna: rwx
**[VISUAL: `-rw-rw-r--` split into type, user, group, others. Under it: r=4, w=2, x=1.]**

**(Voiceover):**
Pehla akshar file ka type hai: `-` file, `d` directory. Phir teen teen ke group: user yaani owner, group, aur others. Har group mein `r` read, `w` write, `x` execute. Hamari script par owner ke paas `rw-` hai, `x` hai hi nahi. Isliye nahi chali. Number mein read 4, write 2, execute 1. To `rw-` yaani 6, `rwx` yaani 7, aur `rw-rw-r--` yaani 664. Directory par matlab thoda alag hai: `r` se uski list dikhti hai, aur `x` se uske andar ja sakte ho.

### [01:05 – 01:45] Scene 3: chmod aur chown
**[VISUAL: Terminal, real output; a red stamp over `chmod 777`.]**
```text
asha$ chmod u+x hello.sh
asha$ ./hello.sh
hello devops
asha$ ls -l hello.sh
-rwxrw-r-- 1 asha asha 18 Dec 11 13:24 hello.sh
```

**(Voiceover):**
`chmod u+x` ne owner ko execute diya, aur script chal gayi. `+` haq deta hai, `-` wapas leta hai, aur `=` jaisa `g=rx` purani setting mita kar nayi likhta hai. Number se: `chmod 640 secret.txt`, owner read-write, group read, others kuch nahi. Owner aur group `chown` se badalte hain: `sudo chown asha:devs app.log`. Aur `chmod 777` kabhi mat lagao. Error chali jaati hai, par har user ko file badalne ka haq mil jaata hai.

### [01:45 – 02:45] Scene 4: umask aur SUID, SGID, Sticky
**[VISUAL: Terminal, real output; the `s`, `s` and `t` glow one by one.]**
```text
asha$ umask
0002
$ ls -l /usr/bin/passwd
-rwsr-xr-x 1 root root 72056 May 30  2024 /usr/bin/passwd
$ ls -ld /srv/devs /tmp
drwxrwsr-x 2 root devs 4096 ... /srv/devs
drwxrwxrwt 1 root root 4096 ... /tmp
```

**(Voiceover):**
Nayi file ki permission `umask` tay karta hai: ye wo haq hain jo hata diye jaate hain. Directory 777 se shuru hoti hai, file 666 se. `0002` hatao to directory 775, file 664.

Ab teen khaas bits. `passwd` par owner ki jagah `s` hai: SUID. Ye program chalane wale ki nahi, owner yaani root ki power se chalta hai, tabhi aam user `/etc/shadow` mein apna password badal paata hai. `/srv/devs` par group ki jagah `s` hai: SGID. Iske andar bani har file ka group `devs` hoga, team ke shared folder ke liye `chmod g+s`. `/tmp` par `t` hai: sticky bit. File koi bhi rakh sakta hai, par delete sirf uska owner ya root.

### [02:45 – 05:15] Scene 5: Lab: Secret Chhupao
**[VISUAL: Terminal, real output: another user is refused.]**
```text
asha$ chmod 600 secret.txt
asha$ ls -l secret.txt
-rw------- 1 asha asha 4 Dec 11 13:24 secret.txt
ravi$ cat /home/asha/secret.txt
cat: /home/asha/secret.txt: Permission denied
```

**(Voiceover):**
Lab. Pehle `echo 'echo hello devops' > hello.sh`, chalao, error padho, `chmod u+x`, dobara chalao. Phir `secret.txt` banao, `chmod 600`, aur doosre user se `cat` karke dekho. Aakhir mein `umask` chalao, ek nayi file aur folder banao, aur `ls -l` se hisaab milao. Aadat ye rakho: har user ko utna hi haq jitna kaam ke liye chahiye. Aur aage ke liye: Git execute bit ko yaad rakhta hai. `deploy.sh` bina `x` ke commit hui to doosre developer ke yahan `Permission denied` degi.

### [05:15 – 05:35] Scene 6: Recap aur Bridge
**[VISUAL: A card: "r=4 w=2 x=1 · chmod · chown · umask · SUID SGID sticky · never 777". Then a server log full of failed logins.]**

**(Voiceover):**
Recap: owner, group, others, rwx ka hisaab, chmod, chown, umask aur teen khaas bits. Files ab safe hain. Par server ke darwaze par anjaan log password guess kar rahe hain. Use kaise rokein? Agle episode mein.

---

# 📺 EPISODE 3: SSH Keys

### [00:00 – 00:25] Scene 1: Raat Bhar Password Guess
**[VISUAL: Example log, lines scrolling fast: "Failed password for root from 203.0.113.7", "Failed password for admin from 198.51.100.23".]**

**(Voiceover):**
Naya server internet par daalo, aur kuch hi der mein `auth.log` aisi lines se bharne lagta hai: "Failed password for root". Bots din raat password guess karte hain. Password kitna bhi accha ho, guess ya leak ho sakta hai. Behtar tareeka: password login band, aur SSH keys.

### [00:25 – 01:10] Scene 2: Public Key aur Private Key
**[VISUAL: Handshake diagram: server sends a challenge → laptop signs with the private key → server verifies with the public key.]**

**(Voiceover):**
SSH port 22 par sunta hai. Key login mein ek jodi hoti hai. Public key server par rakhte ho, use dikhane mein koi khatra nahi, aur ek hi public key kitne bhi servers par rakh sakte ho. Private key sirf aapke laptop par rehti hai. Login ke waqt server ek challenge bhejta hai, laptop private key se sign karta hai, aur server public key se check karta hai. Private key kabhi network par nahi jaati. Isliye use kabhi share mat karo, aur us par passphrase lagao.

### [01:10 – 01:45] Scene 3: Key Banana aur Server par Lagana
**[VISUAL: Terminal, real output.]**
```text
asha$ ssh-keygen -t ed25519 -C asha@laptop
asha$ ls -l ~/.ssh
-rw------- 1 asha asha 399 Dec 11 13:24 id_ed25519
-rw-r--r-- 1 asha asha  93 Dec 11 13:24 id_ed25519.pub
```

**(Voiceover):**
`ssh-keygen` do files banata hai. Permission dekho: private key 600, sirf aap; `.pub` 644, sab padh sakte hain. `ssh-copy-id user@server` public key ko server ki `~/.ssh/authorized_keys` mein daal deta hai, har line ek allowed key. Uske baad `ssh user@server` bina server password ke. `~/.ssh` 700 aur private key 600 honi chahiye, warna SSH khud mana kar deta hai. Yahi `.pub` file aage GitHub ki settings mein bhi lagegi.

### [01:45 – 04:15] Scene 4: Lab: Password Login Band Karo
**[VISUAL: Banner: "Ek session khula rakho!" Then terminal, real output: before, after, and the override file that silently turns passwords back on.]**
```text
$ sudo sshd -T | grep -E "^(passwordauthentication|permitrootlogin)"
permitrootlogin without-password
passwordauthentication yes
# sshd_config mein dono "no" karne ke baad:
permitrootlogin no
passwordauthentication no
$ grep -r PasswordAuthentication /etc/ssh/sshd_config.d/
/etc/ssh/sshd_config.d/50-cloud.conf:PasswordAuthentication yes
$ sudo sshd -T | grep ^passwordauthentication
passwordauthentication yes
```

**(Voiceover):**
Lab. Sabse pehle pakka karo ki key se login chal raha hai, aur wo session khula rakho. `/etc/ssh/sshd_config` mein `PasswordAuthentication no` aur `PermitRootLogin no` karo, aur `sudo systemctl reload ssh`. Ab `sshd -T` se asli value dekho, file padh kar andaza mat lagao.

Aakhri teen lines dhyaan se dekho. Main file mein `no` tha, par `sshd_config.d` ke ek chhote file mein `yes` likha tha, aur password login wapas chalu. Ye files pehle padhi jaati hain aur pehli value jeetti hai, aur kai cloud images aisi file saath laati hain. Use theek karo, reload karo, `sshd -T` dobara. Phir naye terminal se login test karo, tab purana session band karna.

### [04:15 – 04:35] Scene 5: Recap aur Bridge
**[VISUAL: A card: "ed25519 · .pub server par · private ghar par · 700/600 · sshd -T". Then a terminal: `nginx: command not found`.]**

**(Voiceover):**
Recap: key jodi, public key server par, private aapke paas, aur password login band, jise `sshd -T` se confirm kiya. Ab server surakshit hai, par khaali hai. Us par software kaise aata hai, aur server boot kaise hota hai? Agle episode mein.

---

# 📺 EPISODE 4: Packages aur Boot Process

### [00:00 – 00:25] Scene 1: Web Server Chahiye
**[VISUAL: A ticket: "Is server par web page dikhao." Terminal: `nginx -v` → command not found.]**

**(Voiceover):**
Ticket aaya hai: is server par web page chalao. nginx installed hi nahi hai. Website se installer download karne ka khayal chhodo. Linux par software package manager se aata hai: wahi download karta hai, saath ki zaroori libraries laata hai, aur baad mein update aur remove bhi sambhalta hai.

### [00:25 – 01:05] Scene 2: apt aur dnf
**[VISUAL: Two columns. Ubuntu: `apt update`, `apt install`, `apt search`, `apt remove`. Red Hat family: `dnf install`, `dnf search`, `dnf remove`.]**

**(Voiceover):**
Ubuntu aur Debian mein `apt`. `sudo apt update` package list taaza karta hai, ye software update nahi karta. `sudo apt install nginx` install, `apt search` dhoondhta hai, `sudo apt remove` hatata hai, aur `sudo apt upgrade` installed software update karta hai. Red Hat family mein `dnf`, jaise `sudo dnf install nginx`; purana naam `yum` aaj bhi `dnf` hi chalata hai. Packages repository se aate hain, aur jo dusre packages saath chahiye wo dependencies hain. Production par update pehle test environment mein.

### [01:05 – 02:00] Scene 3: Linux Boot Process
**[VISUAL: Chain: Firmware → GRUB → Kernel + initramfs → systemd (PID 1) → Services → Login.]**
```text
$ systemctl get-default
graphical.target
```

**(Voiceover):**
Server on hota hai to ek tay kram chalta hai. Firmware, BIOS ya UEFI, hardware check karta hai. Bootloader GRUB kernel chun kar memory mein load karta hai, saath mein initramfs, jisme disk tak pahunchne ke drivers hote hain. Kernel pehla process chalata hai, `systemd`, PID 1. Wo services ko sahi kram mein chalu karta hai, jaise network aur SSH, aur phir login aata hai. Purane init system ke run levels, 3 aur 5, systemd mein `multi-user.target` aur `graphical.target` hain. `get-default` batata hai server kis target tak boot hota hai. Boot atke to pehle pehchano ki chain ka kaun sa kadam atka hai.

### [02:00 – 04:30] Scene 4: Lab: nginx Install aur Check
**[VISUAL: Terminal, real output; then the nginx welcome page in a browser.]**
```text
$ sudo apt update && sudo apt install -y nginx
$ systemctl is-active nginx
active
$ curl -sI localhost | head -2
HTTP/1.1 200 OK
Server: nginx/1.24.0 (Ubuntu)
```

**(Voiceover):**
Lab. `sudo apt update && sudo apt install -y nginx`. Phir teen jaanch. `systemctl is-active` batata hai service chal rahi hai. `curl -I localhost` se `200 OK`, yaani server jawab de raha hai. Cloud VM ho to teesri: browser mein public IP kholo. Server par `200` aaye par bahar se page na khule, to nginx theek hai aur raaste mein firewall ya cloud ka security group rok raha ho sakta hai. `systemctl get-default` bhi chala kar dekho.

### [04:30 – 04:50] Scene 5: Recap aur Bridge
**[VISUAL: A card: "apt / dnf · firmware → GRUB → kernel → systemd → services". Then a chat message: "Site bahut dheemi hai."]**

**(Voiceover):**
Recap: software package manager se, boot ki chain firmware se login tak, aur ek chalta hua web server. Ab asli kaam shuru hota hai. Message aata hai: "site bahut dheemi hai". Server ko kaise padhein aur theek karein? Agle session mein.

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
| Kisne sudo chalaya | `sudo grep COMMAND /var/log/auth.log` |
| Permissions | `chmod u+x file`, `chmod g=rx file`, `chmod 640 file` |
| Owner aur group badalna | `sudo chown user:grp file` |
| Default permissions | `umask` |
| Shared folder par SGID | `sudo chmod g+s dir` |
| SSH key banana aur bhejna | `ssh-keygen -t ed25519`, `ssh-copy-id user@server` |
| SSH ki asli settings dekhna | `sudo sshd -T` |
| Package (Ubuntu / Red Hat family) | `sudo apt install pkg` / `sudo dnf install pkg` |
| Boot target | `systemctl get-default` |
