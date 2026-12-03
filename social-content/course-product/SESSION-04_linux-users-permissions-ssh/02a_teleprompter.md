# 🎙️ 02a: TELEPROMPTER / READ-ALOUD SCRIPT: SESSION-04_linux-users-permissions-ssh

*Extracted word-for-word from `02_script.md` by `tools/teleprompter/extract.py` (voiceover prose only; [VISUAL] directives, code fences and metadata removed; markdown stripped). If you edit spoken text, edit the script first, then re-run extraction. `teleprompter/` videos are built from this file.*

**Spoken words:** ~3,333 · **Episodes:** 4

---

# EPISODE 1: Users, Groups aur sudo

## Sabke Paas Master Key? (sirf kahaani)

Pichhle session mein Atithi ka pehla hall book hua, aur hall ko chalane wali event team se mulaqat hui. Ab socho is team mein dus log hain, aur sabke paas master key hai. Ek ne galti se logbook wala folder khaali kar diya. Ab koi nahi bata sakta ki kisne kiya, aur rok bhi koi nahi sakta tha, kyunki sabke paas sab kuch kholne ki chaabi thi. Achhi team aisi nahi chalti. Har insaan ka apna naam aur apna ID card hota hai, aur utni hi chaabi jitni uske kaam ke liye zaroori ho. Is episode mein hum team ka register, departments, ID card ki expiry, aur aapki apni udhaar wali master key dekhenge.

## Register, Departments aur ID Card (sirf kahaani)

Event team mein chaar tarah ke log hote hain. Ek manager, jiske paas master key hai, aur wo kuch bhi khol sakta hai. Aam team members, jinka apna personal folder hai aur limited chaabiyan. Kuch vardi-wale log, jinka sirf ek kaam hai, jaise front-of-house chalana; wo kabhi apne naam se sign in nahi karte. Aur aap, duty manager. Aap is company ke member nahi, Atithi ke engineer ho, par zaroorat padne par manager ki master key udhaar le sakte ho, aur har baar register mein entry hoti hai. Sabke naam team ke register mein likhe hain, par unke chaabi ke code ek band tijori mein rehte hain, jise aam log padh nahi sakte. Har insaan ka ek home department hota hai, aur upar se extra department ke cards mil sakte hain. ID card hamesha ke liye nahi banta: uski expiry hoti hai, renew karne ke niyam hote hain, aur lambi chhutti par card freeze kar diya jaata hai. Aur guests? Wo kabhi team ka card nahi paate. Wo aate hain, serve hote hain, aur chale jaate hain. Ab ye kahaani asli naamon mein kholte hain.

## Ab Asli Naam: Users, UID, /etc/passwd aur /etc/shadow

Team ke log Linux ke users hain. Ye website ke end users nahi hain; end user ko kabhi Linux account nahi milta. Master key wala manager root hai. Uska UID, yaani user ka number, 0 hota hai, aur wo kuch bhi kar sakta hai. Aam team members local users hain: unki apni home directory hoti hai aur limited rights. Inke UID aam taur par 1000 se shuru hote hain. Vardi-wale log system users hain, jaise web server ka user. Ye kisi service ke liye bane hote hain aur login nahi karte. Aur duty manager sudo user hai: ek local user jise zaroorat par root ki power milti hai, aur har use log hota hai. Asli zindagi mein yahi galti hoti hai: dus developers ek shared server par root se login karte hain, ek galti se zaroori folder hata deta hai, aur pata hi nahi chalta kisne kiya. Isliye rule ye hai: roz ka kaam normal user se, aur zaroorat padne par hi power uthao. Register /etc/passwd hai. Uski har line mein saat khaane hote hain: naam, password ki jagah ek x, UID, group ka ID, ek comment, home directory aur default shell. Wo x batata hai ki password yahan nahi hai. Uska hash /etc/shadow mein rehta hai, jise sirf root padh sakta hai. Departments groups hain, aur ID card ki expiry password policy. Ye dono ab detail mein.

## Naya User, Primary aur Secondary Groups

Naya user banate hain. sudo useradd -m -s /bin/bash asha ek naya user banata hai. -m uski home directory banata hai, aur -s uska shell tay karta hai. Do aur options kaam ke hain: -u se UID aap khud dete ho, aur -c se comment, jaise poora naam. UID na do to Linux pichhle user ke baad wala number de deta hai. tail -1 /etc/passwd se file ki aakhri line dekho, asha wahin milegi. sudo passwd asha password set karta hai. Ab groups. Har user ka ek primary group hota hai, aur ye sirf ek ho sakta hai. Uske upar kitne bhi secondary groups ho sakte hain. useradd mein chhota -g primary group deta hai aur bada -G secondary. sudo groupadd devs group banata hai, aur sudo usermod -aG devs asha asha ko us group mein jodta hai. Yahan -a ka matlab append hai, aur use bhoolna khatarnaak hai, kyunki tab asha ke baaki secondary groups hat jaate hain. Group se hatana ho to sudo gpasswd -d asha devs. id asha batata hai ki user kis kis group mein hai. Aur ek baat: naya group user ko agle login se milta hai, isliye group jodne ke baad dobara login karo.

## Password Policy: chage, Lock aur userdel

Password policy ke liye chage. sudo chage -l asha asha ki policy dikhata hai. sudo chage -M 90 asha ka matlab: nabbe din mein password badalna hi hoga. Chhota -m do badlaav ke beech kam se kam din tay karta hai, aur -W batata hai expiry se kitne din pehle warning shuru ho. Naye users ke liye default numbers /etc/login.defs file mein likhe hote hain. Ek shabd aur: inactive period. Password expire hone ke baad itne din tak user purane password se login karke naya bana sakta hai. Uske baad account band, aur admin ko beech mein aana padta hai. Ab maan lo ravi lambi chhutti par hai. sudo usermod -L ravi uska password lock karta hai, aur -U kholta hai. /etc/shadow mein lock hua password ek ! se shuru hota hai. Dhyaan: jis user ka password kabhi set hi nahi hua, use -U se kholne par Ubuntu mana kar deta hai, "passwordless account" ke darr se, isliye pehle passwd se password do. Aur ye sirf password ko rokta hai. SSH key se login tab bhi chal sakta hai. Aur jab koi company chhod de, sudo userdel -r ravi user ko hata deta hai, aur -r uski home directory bhi.

## Lab: sudo ka Sahi Use

Lab. Asha ko sudo group mein jodo, Ubuntu par sudo usermod -aG sudo asha. Red Hat family mein isi group ka naam wheel hota hai. Ab asha ke naam se login karo, su - asha se. Bina sudo ke apt update chalao, error milegi. Phir sudo apt update chalao, kaam karega. Sudo aapka password maangta hai aur har command ka log rakhta hai, Ubuntu par /var/log/auth.log mein, isliye ye root login se behtar hai: pata rehta hai kisne kya kiya. Aur sudo rules badalne ho to seedha file mat kholo, sudo visudo use karo, kyunki wo syntax check karta hai aur aapko lock hone se bachata hai. Us file ki ek line aisi dikhti hai: asha ALL=(ALL) ALL, yaani asha har command chala sakti hai. Aakhri ALL ki jagah ek command ka poora path likho to sirf wahi command milti hai. Aur naam se pehle % lagao to rule poore group par lagta hai.

Is session ka ticket, ATITHI-004. Mrs. Mehta kehti hain: "Server par har insaan ko sirf utni hi access mile jitni uske kaam ke liye zaroori ho. Kisi ki file har kisi ko na dikhe, aur bahar se koi password guess karke andar na aa sake." Done when: sudo ka use log mein dikhe, galat sudoers file visudo pakde, secret file sirf maalik padh sake, key se login chale aur sshd -T password band dikhaye. Ant mein handover note likhna: password lock karne se SSH key band nahi hoti, ye bhi likhna.

## Recap aur Bridge

Recap: users aur unke UID, root, system users, /etc/passwd aur /etc/shadow, ek primary aur kai secondary groups, chage se password policy, aur sudo se zaroorat bhar ki power. Ab sawaal: kaun sa user kis file ke saath kya kar sakta hai, ye kaun tay karta hai? File permissions, agle episode mein. Kahaani mein agla kadam: master almari ke har folder par laga teen-ring taala.

---

# EPISODE 2: File Permissions

## Ek Taala, Teen Ring (sirf kahaani)

Event team ki master almari mein har folder aur har kaagaz par ek taala laga hai, aur us taale mein teen ring hain. Pehli ring us insaan ke liye jisne wo cheez banayi, yaani owner. Doosri ring uske department ke liye. Teesri ring baaki sab ke liye. Har ring par teen haq hote hain: dekhna, badalna aur chalana. Naya folder bante hi uspar ek default taala apne aap lag jaata hai, team ke ek tay niyam se. Aur teen khaas nishaan bhi hain. Ek auzaar par owner ki mohar hoti hai: koi bhi use chalaye, us ek kaam ke liye owner ka adhikaar mil jaata hai, jaise apni chaabi ka code khud badalna. Ek department folder aisa hota hai ki usme jo bhi rakho, wo department ka ho jaata hai. Aur lost-and-found tray: koi bhi usme saaman rakh sakta hai, par utha sirf wahi sakta hai jiska saaman hai. Ab asli naam.

## Ab Asli Naam: rwx aur ls -l

Teen-ring taala Linux ki file permissions hain. Teen ring yaani user, group aur others. Teen haq yaani read, write aur execute. ls -l ki pehli column dekho: -rwxr-xr--. Pehla akshar file ka type hai, phir teen teen ke group: owner rwx, group r-x, others r--. Number se bhi likha jaa sakta hai: read ka 4, write ka 2, execute ka 1. To rwx yaani 7, r-x yaani 5, r-- yaani 4. Is file ki permission 754 hai. Aur ek baat yaad rakhna: directory par x ka matlab hota hai us directory ke andar ja sakna, aur r ka matlab uski list dekh sakna. Default taala umask hai, owner ki mohar SUID, department folder SGID, aur lost-and-found tray /tmp par laga sticky bit. Teeno is episode mein aage aayenge.

## chmod aur chown

Permissions badalne ke liye chmod. Number se: chmod 640 secret.txt owner ko read-write, group ko read, others ko kuch nahi. Symbolic tareeke se: chmod u+x deploy.sh owner ko execute deta hai, aur minus se haq wapas liya jaata hai. Barabar ka nishaan, jaise chmod g=rx deploy.sh, purani setting mita kar nayi likhta hai, aur a ka matlab teeno ek saath. Owner aur group badalne ke liye chown: sudo chown asha:devs app.log owner asha aur group devs kar deta hai. Aur ek khatarnaak aadat: chmod 777 kabhi mat lagao. Iska matlab hai har user ko har haq, aur security audits mein pehli galti yahi pakdi jaati hai.

## umask aur Teen Khaas Bits: SUID, SGID, Sticky

Nayi file ya directory bante hi uski permission kya hogi, ye umask tay karta hai. umask chalao: root par 0022 dikhega, aam user par 0002 ya 0022. umask wo haq hain jo hata diye jaate hain. Directory 777 se shuru hoti hai, 022 hatao to 755. File 666 se shuru hoti hai, kyunki nayi file ko execute apne aap kabhi nahi milta, to 644 banta hai. Ab teen khaas bits, jo ls -l mein kabhi kabhi x ki jagah dikhte hain. Pehla SUID, owner wale hisse mein chhota s. Aisi program file ko jo bhi chalaye, wo program file ke owner ki power se chalta hai. ls -l /usr/bin/passwd dekho. Password badalne par /etc/shadow badalti hai, jise sirf root likh sakta hai. passwd root ka hai aur uspar SUID hai, isliye aam user bhi apna password badal paata hai. Doosra SGID, group wale hisse mein s. Directory par lage to uske andar bani har nayi file us directory ke group ki ho jaati hai. Team ke shared folder par chmod g+s isi kaam aata hai. Teesra sticky bit, others wale hisse mein t. ls -ld /tmp dekho. /tmp mein koi bhi file rakh sakta hai, par delete sirf uska owner, ya root, kar sakta hai.

## Lab: Script Chalao aur Secret Chhupao

Lab. echo 'echo hello devops' > hello.sh se script banao, ./hello.sh chalao, "Permission denied" aayega kyunki execute ka haq nahi hai. chmod u+x hello.sh ke baad chalega. Ab ek secret.txt banao, chmod 600 secret.txt lagao, yaani sirf owner padh aur likh sakta hai, aur doosre user se cat karke dekho, access nahi milega. Aakhir mein umask chalao, ek nayi file aur ek naya folder banao, aur ls -l se dekho ki umask ka hisaab mila ya nahi. Ye principle of least privilege ka pehla abhyas hai: har user ko utna hi haq jitna uske kaam ke liye chahiye. Ek baat aage ke liye yaad rakho: jab hum Git seekhenge, to git diff mein file ke mode ki line, jaise 100644 aur 100755, dikhegi. 755 mein execute ka haq hai. Agar deploy.sh repository mein bina execute bit ke commit hui, to doosre developer ke laptop par wo Permission denied degi, aur ilaaj wahi chmod u+x hai.

## Recap aur Bridge

Recap: user, group aur others, read, write aur execute, number ka hisaab, chmod aur chown, umask, aur teen khaas bits: SUID, SGID aur sticky bit. Files ab safe hain. Par aap server tak pahunchte kaise ho? SSH se, aur uska sabse safe tareeka hai SSH keys. Agle episode mein. Kahaani mein agla kadam: hall ka back door, aur us par ek aisa taala jiski chaabi sirf aapki jeb mein rehti hai.

---

# EPISODE 3: SSH Keys

## Hall ka Back Door (sirf kahaani)

Hall mein kai darwaze hain, aur har darwaze ka ek number hai. Duty manager ke aane ka darwaza hai back door, number 22. Ye public road ki taraf khulta hai, aur us par ek keypad laga hai. Road se guzarne wala koi bhi keypad par code try kar sakta hai, aur log din raat yahi karte hain. Code kitna bhi accha ho, kabhi na kabhi guess ya leak ho sakta hai. Isliye keypad hata kar ek naya intezaam lagate hain. Ek taala, jiski copy aap kitne bhi halls ke back door par lagwa sakte ho, aur use sabko dikhane mein koi dikkat nahi. Aur ek chaabi, jo sirf aapki jeb mein rehti hai. Aap aate ho to darwaza ek sawaal poochhta hai. Us sawaal ka sahi jawab sirf aapki chaabi de sakti hai, aur chaabi kabhi jeb se bahar nikalti hi nahi. Ab asli naam.

## Ab Asli Naam: SSH, Port 22, Public aur Private Key

Back door SSH hai, jo port 22 par sunta hai, aur keypad password login hai. Internet par jo bhi server khula hai, uspar kuch hi minute mein anjaan IPs se password guess karne ke attempts shuru ho jaate hain. SSH keys iska behtar jawab hain: ek lambi key jodi jise guess karna lagbhag namumkin hai, aur jiska ek hissa kabhi network par jaata hi nahi. Jo taala copy ho sakta hai, wo public key hai. Use aap kitne bhi servers par rakh sakte ho, aur use dikhane mein koi khatra nahi. Jeb wali chaabi private key hai, jo sirf aapke laptop par rehti hai. Login ke waqt server ek challenge bhejta hai, aapka laptop private key se uspar sign karta hai, aur server public key se check kar leta hai. Private key kabhi network par nahi jaati. Isliye use kabhi share mat karo, aur uspar ek passphrase bhi lagao.

## Key Banana aur Server par Lagana

ssh-keygen -t ed25519 -C "asha@laptop" ek modern key jodi banata hai: id_ed25519 private hai aur id_ed25519.pub public. Public key server par ~/.ssh/authorized_keys file mein jaati hai, jisme har line ek allowed public key hai. ssh-copy-id user@server ye kaam aapke liye kar deta hai. Uske baad ssh user@server bina password ke login karta hai. Yahi key jodi aage Git wale session mein GitHub par bhi kaam aayegi: aap cat ~/.ssh/id_ed25519.pub ka text GitHub ki settings mein rakhoge, aur GitHub aapko isi key se pehchanega. Public hissa hi jaata hai, private kabhi nahi. Aur pichhle episode ki permissions yahan bhi kaam aati hain: ~/.ssh 700 aur private key 600 honi chahiye, warna SSH khud mana kar deta hai.

## Lab: Password Login Band Karo

Ab password login band karte hain, taaki login sirf key se ho. Lab: pehle key se login kaam karta hai ye pakka karo. Phir /etc/ssh/sshd_config mein PasswordAuthentication no aur PermitRootLogin no karo, aur sudo systemctl reload ssh chalao. Phir sudo sshd -T | grep -i passwordauthentication se asli value dekho. /etc/ssh/sshd_config.d/ ke chhote files pehle padhe jaate hain aur pehli value jeet jaati hai, aur kai cloud images wahan PasswordAuthentication yes rakhte hain. Humne ek aisi file banakar dekha: main file mein no hote hue bhi password login chalta raha. Doosri setting ka matlab: root seedha SSH se login nahi karta. Har koi apne user se aata hai, aur zaroorat par sudo leta hai. Bahut zaroori: ek SSH session khula rakho, aur doosre terminal se naya login test karo. Agar kuch galat hua to aap bahar nahi hoge. Ye chhoti si setting server ko brute-force se kaafi bacha leti hai.

## Recap aur Bridge

Recap: key jodi, public server par, private aapke paas, permissions sahi, aur password login band. Ab aap server par login kar sakte ho aur files safe hain. Agla sawaal: server par naya software kaise aata hai, aur server boot kaise hota hai? Agle episode mein. Kahaani mein agla kadam: event company ka supply catalogue, aur hall ka subah ka opening routine.

---

# EPISODE 4: Packages aur Boot Process

## Supply Catalogue aur Opening Routine (sirf kahaani)

Event team ka koi bhi insaan bazaar se apni marzi ka saaman utha kar nahi laata. Sab kuch company ke supply catalogue se mangwaya jaata hai, aur har cheez apni zaroori fittings ke saath aati hai. Har event company ka catalogue aur mangwane ka tareeka thoda alag hai, par kaam ek hi hai. Aur har subah hall ek tay kram mein khulta hai. Pehle bijli ki jaanch. Phir aaj ki playbook chuni jaati hai. Phir team ka core control office jaagta hai. Phir shift supervisor aata hai, aur wo departments ko sahi kram mein kholta hai. Sabse aakhir mein back door khulta hai, aur duty manager andar aa sakta hai. Jis din hall nahi khulta, us din yahi sawaal hota hai: routine ka kaun sa kadam atka? Ab asli naam.

## Ab Asli Naam: Package Manager aur Boot ki Chain

Supply catalogue repository hai, mangwane ka tareeka package manager, aur fittings dependencies. Package manager software dhoondhta hai, dependencies ke saath download karta hai, aur install, update, remove sab sambhalta hai. Server par kabhi kisi website se installer download karke nahi chalate. Hamesha package manager se. Opening routine boot process hai. Bijli ki jaanch firmware hai, playbook chunna bootloader, control office ka jaagna kernel ka load hona, shift supervisor systemd, departments services, aur back door ka khulna sshd aur login. Dono ab detail mein.

## apt aur dnf

Ubuntu aur Debian mein apt. sudo apt update repository ki taaza package list laata hai. sudo apt install nginx software install karta hai, apt search dhoondhta hai, sudo apt remove hatata hai. Red Hat family mein dnf, yaani sudo dnf install nginx. Wahan purana naam yum tha, aur aaj bhi yum likho to wo dnf hi chalata hai. Tool alag hai, idea ek. Security ke liye regular updates zaroori hain, aur production par update karne se pehle test environment mein try karo.

## Linux Boot Process

Server ON kaise hota hai? Ek tay kram mein. Pehle firmware, BIOS ya UEFI, hardware check karta hai. Phir bootloader, GRUB, tay karta hai kaun sa kernel uthana hai aur use memory mein load karta hai. Kernel ke saath ek chhota temporary root bhi load hota hai, initramfs, jisme disk tak pahunchne ke drivers hote hain. Phir kernel hardware chalu karta hai aur pehla process, systemd, start karta hai, jiska PID 1 hota hai. systemd baaki services ko sahi kram mein start karta hai, jaise networking aur SSH. Aakhir mein login aata hai. Purane systems mein systemd ki jagah init tha, jo run levels se kaam karta tha: 3 yaani bina graphics ke poora multi-user mode, 5 yaani graphical. systemd mein inhe targets kehte hain: multi-user.target aur graphical.target. systemctl get-default batata hai ki aapka server kis target tak boot hota hai. Jab server boot nahi hota, to is chain ka kaun sa kadam atka hai ye pehchaan kar hi aap sahi jagah dekh paate ho.

## Lab: nginx Install aur Check

Lab. sudo apt update && sudo apt install -y nginx chalao. nginx ek web server hai, jo port 80 par browser ki requests ka jawab deta hai. systemctl status nginx se systemd se poochho ki ye service chal rahi hai ya nahi. curl -I localhost se HTTP response header aayega, 200 OK. systemctl get-default bhi chala kar dekho: Ubuntu par aksar graphical.target dikhta hai, humare test mein wahi tha, aur multi-user.target bhi aam hai; dono mein server bina screen ke bhi chalta hai. Agar aapka VM cloud mein hai to uska public IP browser mein kholo aur nginx ka welcome page dekho. Agar na dikhe to firewall ya cloud ka security group rok raha ho sakta hai, jo hum cloud sessions mein detail se dekhenge.

## Recap aur Bridge

Recap: software package manager se, boot ki chain firmware se login tak, aur ek chalti nginx service. Ab server par users hain, permissions hain, key se login hai, aur pehla web server chal raha hai. Agle session mein system administration aur troubleshooting: jab server dheema ho, disk bhar jaye ya service toote, to use kaise dekhein aur theek karein. Kahaani mein agla kadam: duty manager ka roz ka round, aur phir ek bura din.
