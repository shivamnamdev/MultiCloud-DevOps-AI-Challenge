# 🎙️ 02a: TELEPROMPTER / READ-ALOUD SCRIPT: SESSION-04_linux-users-permissions-ssh

*Extracted word-for-word from `02_script.md` by `tools/teleprompter/extract.py` (voiceover prose only; [VISUAL] directives, code fences and metadata removed; markdown stripped). If you edit spoken text, edit the script first, then re-run extraction. `teleprompter/` videos are built from this file.*

**Spoken words:** ~1,792 · **Episodes:** 4

---

# EPISODE 1: Users, Groups aur sudo

## Kisne Delete Kiya?

Server par logs ka folder gayab hai, aur sawaal hai: kisne kiya? Das developers hain, aur sab root se login karte hain. Isliye jawab kisi ke paas nahi. Do galtiyan hui hain: har kisi ke paas har cheez ka haq tha, aur kisi ki apni pehchaan nahi thi. Is episode mein dono theek karenge: har insaan ka apna user, zaroorat bhar ke haq, aur sudo jo likh kar rakhta hai ki kisne kya chalaya.

## Users, UID, /etc/passwd aur /etc/shadow

Linux mein har user ka ek number hota hai, UID. root ka UID 0 hai, aur wo kuch bhi kar sakta hai. System users services ke liye hote hain, jaise web server ka www-data, aur wo login nahi karte. Insaanon wale users aam taur par UID 1000 se shuru hote hain. Ye aapki website ke end users nahi hain. End user ko Linux account nahi milta.

/etc/passwd ki har line mein saat khaane hain: naam, password ki jagah x, UID, group ID, comment, home directory aur shell. Wo x batata hai ki password yahan nahi hai. Uska hash /etc/shadow mein hai, jise sirf root padh sakta hai.

## Naya User aur Groups

useradd mein -m home directory banata hai, -s shell tay karta hai, -c comment, aur -u se UID khud de sakte ho. Password sudo passwd asha se set hota hai. Ab id ka output padho. gid primary group hai, jo ek hi hota hai. groups mein secondary groups bhi dikhte hain, yahan devs, aur wo kitne bhi ho sakte hain. usermod -aG mein -a kabhi mat bhoolna. Bina -a ke baaki secondary groups hat jaate hain. Group se hatane ke liye sudo gpasswd -d asha devs. Aur naya group user ko agle login se milta hai.

## Password Policy: chage, Lock aur userdel

Security team kehti hai: password har nabbe din mein badle. -M 90 yahi karta hai, -m 1 do badlaav ke beech kam se kam ek din, aur -W 7 saat din pehle warning. Naye users ke defaults /etc/login.defs mein hain. Inactive period matlab expiry ke baad kitne din tak user naya password bana sakta hai, uske baad account band.

Ravi lambi chhutti par hai, to usermod -L. Hash ke aage ! lag gaya, yaani password lock. -U se khulta hai; jiska password kabhi set hi nahi hua, usme pehle passwd chalana padta hai. Dhyaan: lock sirf password rokta hai, SSH key se login tab bhi chal sakta hai. Aur jab koi company chhod de, sudo userdel -r ravi, jisme -r home directory bhi hata deta hai.

## Lab: sudo ka Sahi Use

Lab. Asha ko sudo group mein jodo: sudo usermod -aG sudo asha. Red Hat family mein is group ka naam wheel hai. Phir su - asha se uske user mein jao. Bina sudo ke apt update chalao, "Permission denied". sudo apt update chalao, chal jaayega. Ab auth.log dekho: kisne, kis folder se, kaun si command chalayi, sab likha hai. Shuru wale sawaal, "kisne kiya", ka jawab yahin milta hai.

Sudo ke niyam badalne ho to file seedha mat kholo, sudo visudo use karo. Wo save karne se pehle syntax check karta hai, aur galat file aapko sudo se bahar kar sakti hai. Ek rule aisa dikhta hai: asha ALL=(ALL) ALL, yaani asha har command chala sakti hai. Aakhri ALL ki jagah /usr/bin/systemctl likho to sirf wahi. Naam se pehle % lagao, jaise %devs, to rule poore group par.

Is session ka ticket, ATITHI-004. Mrs. Mehta kehti hain: "Server par har insaan ko sirf utni hi access mile jitni uske kaam ke liye zaroori ho. Kisi ki file har kisi ko na dikhe, aur bahar se koi password guess karke andar na aa sake." Done when: sudo ka use log mein dikhe, galat sudoers file visudo pakde, secret file sirf maalik padh sake, key se login chale aur sshd -T password band dikhaye. Ant mein handover note likhna: password lock karne se SSH key band nahi hoti, ye bhi likhna.

## Recap aur Bridge

Recap: UID, /etc/passwd aur /etc/shadow, groups, chage, aur sudo se zaroorat bhar ki power. Ab agla sawaal: aapne script likhi, chalayi, aur mila "Permission denied". File par kiska kya haq hai? Agle episode mein.

---

# EPISODE 2: File Permissions

## Meri Hi Script, Aur Mana

Script asha ki hai, asha hi chala rahi hai, phir bhi "Permission denied". Jawab ls -l ki pehli column mein hai. Use padhna aa gaya to permission wali zyadatar dikkatein do minute mein suljhengi.

## ls -l ko Padhna: rwx

Pehla akshar file ka type hai: - file, d directory. Phir teen teen ke group: user yaani owner, group, aur others. Har group mein r read, w write, x execute. Hamari script par owner ke paas rw- hai, x hai hi nahi. Isliye nahi chali. Number mein read 4, write 2, execute 1. To rw- yaani 6, rwx yaani 7, aur rw-rw-r-- yaani 664. Directory par matlab thoda alag hai: r se uski list dikhti hai, aur x se uske andar ja sakte ho.

## chmod aur chown

chmod u+x ne owner ko execute diya, aur script chal gayi. + haq deta hai, - wapas leta hai, aur = jaisa g=rx purani setting mita kar nayi likhta hai. Number se: chmod 640 secret.txt, owner read-write, group read, others kuch nahi. Owner aur group chown se badalte hain: sudo chown asha:devs app.log. Aur chmod 777 kabhi mat lagao. Error chali jaati hai, par har user ko file badalne ka haq mil jaata hai.

## umask aur SUID, SGID, Sticky

Nayi file ki permission umask tay karta hai: ye wo haq hain jo hata diye jaate hain. Directory 777 se shuru hoti hai, file 666 se. 0002 hatao to directory 775, file 664.

Ab teen khaas bits. passwd par owner ki jagah s hai: SUID. Ye program chalane wale ki nahi, owner yaani root ki power se chalta hai, tabhi aam user /etc/shadow mein apna password badal paata hai. /srv/devs par group ki jagah s hai: SGID. Iske andar bani har file ka group devs hoga, team ke shared folder ke liye chmod g+s. /tmp par t hai: sticky bit. File koi bhi rakh sakta hai, par delete sirf uska owner ya root.

## Lab: Secret Chhupao

Lab. Pehle echo 'echo hello devops' > hello.sh, chalao, error padho, chmod u+x, dobara chalao. Phir secret.txt banao, chmod 600, aur doosre user se cat karke dekho. Aakhir mein umask chalao, ek nayi file aur folder banao, aur ls -l se hisaab milao. Aadat ye rakho: har user ko utna hi haq jitna kaam ke liye chahiye. Aur aage ke liye: Git execute bit ko yaad rakhta hai. deploy.sh bina x ke commit hui to doosre developer ke yahan Permission denied degi.

## Recap aur Bridge

Recap: owner, group, others, rwx ka hisaab, chmod, chown, umask aur teen khaas bits. Files ab safe hain. Par server ke darwaze par anjaan log password guess kar rahe hain. Use kaise rokein? Agle episode mein.

---

# EPISODE 3: SSH Keys

## Raat Bhar Password Guess

Naya server internet par daalo, aur kuch hi der mein auth.log aisi lines se bharne lagta hai: "Failed password for root". Bots din raat password guess karte hain. Password kitna bhi accha ho, guess ya leak ho sakta hai. Behtar tareeka: password login band, aur SSH keys.

## Public Key aur Private Key

SSH port 22 par sunta hai. Key login mein ek jodi hoti hai. Public key server par rakhte ho, use dikhane mein koi khatra nahi, aur ek hi public key kitne bhi servers par rakh sakte ho. Private key sirf aapke laptop par rehti hai. Login ke waqt server ek challenge bhejta hai, laptop private key se sign karta hai, aur server public key se check karta hai. Private key kabhi network par nahi jaati. Isliye use kabhi share mat karo, aur us par passphrase lagao.

## Key Banana aur Server par Lagana

ssh-keygen do files banata hai. Permission dekho: private key 600, sirf aap; .pub 644, sab padh sakte hain. ssh-copy-id user@server public key ko server ki ~/.ssh/authorized_keys mein daal deta hai, har line ek allowed key. Uske baad ssh user@server bina server password ke. ~/.ssh 700 aur private key 600 honi chahiye, warna SSH khud mana kar deta hai. Yahi .pub file aage GitHub ki settings mein bhi lagegi.

## Lab: Password Login Band Karo

Lab. Sabse pehle pakka karo ki key se login chal raha hai, aur wo session khula rakho. /etc/ssh/sshd_config mein PasswordAuthentication no aur PermitRootLogin no karo, aur sudo systemctl reload ssh. Ab sshd -T se asli value dekho, file padh kar andaza mat lagao.

Aakhri teen lines dhyaan se dekho. Main file mein no tha, par sshd_config.d ke ek chhote file mein yes likha tha, aur password login wapas chalu. Ye files pehle padhi jaati hain aur pehli value jeetti hai, aur kai cloud images aisi file saath laati hain. Use theek karo, reload karo, sshd -T dobara. Phir naye terminal se login test karo, tab purana session band karna.

## Recap aur Bridge

Recap: key jodi, public key server par, private aapke paas, aur password login band, jise sshd -T se confirm kiya. Ab server surakshit hai, par khaali hai. Us par software kaise aata hai, aur server boot kaise hota hai? Agle episode mein.

---

# EPISODE 4: Packages aur Boot Process

## Web Server Chahiye

Ticket aaya hai: is server par web page chalao. nginx installed hi nahi hai. Website se installer download karne ka khayal chhodo. Linux par software package manager se aata hai: wahi download karta hai, saath ki zaroori libraries laata hai, aur baad mein update aur remove bhi sambhalta hai.

## apt aur dnf

Ubuntu aur Debian mein apt. sudo apt update package list taaza karta hai, ye software update nahi karta. sudo apt install nginx install, apt search dhoondhta hai, sudo apt remove hatata hai, aur sudo apt upgrade installed software update karta hai. Red Hat family mein dnf, jaise sudo dnf install nginx; purana naam yum aaj bhi dnf hi chalata hai. Packages repository se aate hain, aur jo dusre packages saath chahiye wo dependencies hain. Production par update pehle test environment mein.

## Linux Boot Process

Server on hota hai to ek tay kram chalta hai. Firmware, BIOS ya UEFI, hardware check karta hai. Bootloader GRUB kernel chun kar memory mein load karta hai, saath mein initramfs, jisme disk tak pahunchne ke drivers hote hain. Kernel pehla process chalata hai, systemd, PID 1. Wo services ko sahi kram mein chalu karta hai, jaise network aur SSH, aur phir login aata hai. Purane init system ke run levels, 3 aur 5, systemd mein multi-user.target aur graphical.target hain. get-default batata hai server kis target tak boot hota hai. Boot atke to pehle pehchano ki chain ka kaun sa kadam atka hai.

## Lab: nginx Install aur Check

Lab. sudo apt update && sudo apt install -y nginx. Phir teen jaanch. systemctl is-active batata hai service chal rahi hai. curl -I localhost se 200 OK, yaani server jawab de raha hai. Cloud VM ho to teesri: browser mein public IP kholo. Server par 200 aaye par bahar se page na khule, to nginx theek hai aur raaste mein firewall ya cloud ka security group rok raha ho sakta hai. systemctl get-default bhi chala kar dekho.

## Recap aur Bridge

Recap: software package manager se, boot ki chain firmware se login tak, aur ek chalta hua web server. Ab asli kaam shuru hota hai. Message aata hai: "site bahut dheemi hai". Server ko kaise padhein aur theek karein? Agle session mein.
