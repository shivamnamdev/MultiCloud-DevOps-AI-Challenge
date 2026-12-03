# ✍️ 02: SCRIPT — SESSION-05: Linux SysAdmin & Troubleshooting
### *DevOps with AI: Build, Ship, Fix — Original Hinglish Script (Faceless Production Edition)*
*Rules: 3s visual hook + promise + course story (Atithi Hotels) + hands-on lab in every episode + binge bridge. Topic map: `SYLLABUS_BLUEPRINT.md` (original wording). Story words: `ANALOGY_STORY.md` (version 2). Story scenes use story words only; real names come in a separate "Ab asli naam" scene; teaching and lab scenes use real names only.*

## 🎯 Production Metadata
- **Script ID:** `DEVOPS-S05`
- **Story version:** v2 (2026-12-03). Linux module roll-out.
- **Focus:** Resource monitoring, process lifecycle and states, signals, services (systemd), logs (`journalctl`, `/var/log`, `logrotate`), networking commands, static IP, firewall basics, a troubleshooting method, health-check script
- **Author's notes woven in:** `Linux-Handwritten-Notes.md` sections 7 to 10 (map: `NOTES_INTEGRATION_MAP_LINUX_K8S.md`)
- **Distribution:** Ubuntu is the main line (`ufw`, netplan); the Red Hat family equivalent (`firewalld`, `nmcli`, `nmtui`) is named here and practised in Session 05B
- **Story position:** Zoom level 1, inside one hall. Duty manager ka roz ka round, aur phir ek bura din.
- **Story words introduced:** workforce, work desks aur overflow room (CPU, RAM, swap), storage space (disk), work order (process), token number (PID), supervisor jisne kaam diya (parent process), shift supervisor (systemd), always-on department (service), shift supervisor ki subah wali list (enabled at boot), logbook folder aur do clerk (`/var/log`, rsyslog, journald), purane registers ka archive (`logrotate`), directory (DNS), hall ka address (IP address), junctions (route, gateway), numbered door (port), door guard (firewall)
- **Episodes:**
  - Episode 1: Server ki Sehat: CPU, Memory, Disk aur Processes
  - Episode 2: Services aur Logs: systemd, journalctl aur logrotate
  - Episode 3: Network ke Sawaal: IP, Port, Firewall aur DNS
  - Episode 4: Troubleshooting ka Tareeka aur Health-Check Script

---

# 📺 EPISODE 1: Server ki Sehat

### [00:00 – 01:20] Scene 1: Duty Manager ka Round (sirf kahaani)
**[VISUAL: The Atithi hall at 9 am. A phone buzzes: "Guests keh rahe hain sab bahut dheema hai!!". A panicked hand reaches for the hall's main power switch. The duty manager stops the hand, picks up a clipboard and starts walking. The clipboard has four rows: workforce, work desks, overflow room, storage space.]**

**(Voiceover):**
Pichhle session mein hall ki event team ko ID cards mile, folders par taale lage, aur back door par aapki apni chaabi lagi. Aaj subah subah phone aaya: guests keh rahe hain sab kuch bahut dheema hai. Sabse aasaan lagta hai poore hall ki bijli band karke dobara chalu kar dena. Par isse wajah kabhi pata nahi chalti, aur kal wahi problem phir aayegi. Achha duty manager pehle round lagata hai. Workforce kitni busy hai, aur kitna kaam line mein khada hai? Work desks bhari hain ya khaali? Jab saari desks bhar jaati hain, kaam ek dheeme overflow room mein bheja jaata hai; wo room to nahi bhar raha? Aur saaman rakhne ki jagah kitni bachi hai? Is session mein hum ye round seekhenge, aur phir ek bure din ko sambhalna. Ab asli naam.

### [01:20 – 03:20] Scene 2: Ab Asli Naam: CPU, RAM, Swap, Disk aur Round ki Commands
**[VISUAL: A decoder card: pulling the main switch → rebooting the server; workforce → CPU; work desks → RAM; overflow room → swap; storage space → disk. Then each row turns into a terminal panel: `uptime` with load average, `top` with the process list, `free -h` with the "available" column highlighted, `df -h` with one line at 96%, `nproc` → `4`.]**

**(Voiceover):**
Bijli band karke chalu karna server ka reboot hai. Workforce CPU hai, work desks RAM, overflow room swap, aur saaman ki jagah disk. Server par round ki pehli command `uptime`. Ye batati hai server kitni der se chal raha hai, aur load average: kitne processes chal rahe hain ya CPU ka intezaar kar rahe hain. Linux mein disk ka intezaar karne wale processes bhi isme gine jaate hain. `nproc` batata hai kitne CPU hain: load average ko isse milao, kyunki chaar CPU par load chaar ka matlab poora bhara, par ek CPU par wahi load chaar ka matlab teen kaam intezaar mein. `top` ek live board hai: kaun sa process sabse zyada CPU ya memory kha raha hai, wo sabse upar dikhta hai. `free -h` memory ka hisaab hai. Yahan "available" asli aankda hai, sirf "free" nahi. Usi mein swap ki line bhi hai: swap disk par bani dheemi memory hai, jo RAM bharne par kaam aati hai. Swap bharne lage to samjho RAM kam pad rahi hai. `df -h` batata hai disk mein jagah kitni bachi hai, aur `du -sh *` dikhata hai kaun sa folder bhaari hai. Disk sau percent bhar jaye to bahut saari cheezein ek saath toot jaati hain.

### [03:20 – 04:50] Scene 3: Work Orders aur Token Numbers (sirf kahaani)
**[VISUAL: A work order with a token number and the token of the supervisor who issued it. A tree of work orders: the shift supervisor (token 1) → a desk clerk → a helper. One work order stamped "done" still lies on the supervisor's desk, uncollected. Another helper whose supervisor has gone home is taken over by the shift supervisor. Then the duty manager taps a worker on the shoulder: "kaam samet lo". If ignored, the worker is removed from the desk on the spot.]**

**(Voiceover):**
Hall mein har chalta kaam ek work order hai. Har work order ka ek token number hota hai, aur us supervisor ka token bhi, jisne ye kaam diya. Supervisor kaam aage baant bhi sakta hai, to work orders ka ek ped ban jaata hai, aur sabse upar shift supervisor hai, token number ek. Kaam khatm hone par worker apna nateeja supervisor ko deta hai, aur supervisor us work order ko register se kaat deta hai. Kabhi kaam ho jaata hai par supervisor us work order ko uthata hi nahi. Wo work order ab kuch kaam nahi karta, bas register mein ek line ghere rehta hai. Aur agar supervisor pehle chala jaaye, to uske adhoore kaam shift supervisor apne haath mein le leta hai. Kaam rokna ho to pehle kandhe par haath rakh kar kehte hain, "kaam samet lo". Na maane, to use usi pal desk se hata diya jaata hai, chahe kaam adhoora reh jaaye. Ab asli naam.

### [04:50 – 07:00] Scene 4: Ab Asli Naam: Process, PID, PPID aur States
**[VISUAL: A decoder card: work order → process; token number → PID; supervisor's token → PPID; shift supervisor → `systemd` (PID 1); a done work order nobody collected → zombie; taken over by the shift supervisor → orphan adopted by PID 1. Then a tree: systemd (1) → sshd → bash → python app. Terminal: `ps -ef` with the PID and PPID columns highlighted, then `ps aux` with the STAT column highlighted. A small legend: R running, S sleeping, D waiting on disk, T stopped, Z zombie.]**

**(Voiceover):**
Work order process hai, token number PID, aur supervisor ka token PPID, yaani parent process ID. Shift supervisor `systemd` hai, jiska PID 1 hai. `ps -ef` mein PID aur PPID dono columns dikhte hain. Aapka `bash` bhi ek process hai, aur usme chalayi har command uska child banti hai. Zindagi aisi chalti hai: parent ek child banata hai, child kaam karta hai, khatm hone par apna exit status parent ko deta hai, aur parent use padh kar process table se hata deta hai. `ps aux` mein `STAT` column haalat batata hai: `R` yaani chal raha hai, `S` yaani so raha hai aur kisi cheez ka intezaar kar raha hai, `D` yaani disk jaise kaam ka intezaar jo beech mein toota nahi ja sakta, `T` yaani roka gaya hai, aur `Z` yaani zombie. Zombie wo process hai jo khatm ho chuka hai, par parent ne abhi uska exit status padha nahi. Wo CPU ya memory nahi khaata, bas process table mein ek entry ghere rehta hai. Use kill nahi kar sakte, kyunki wo pehle hi khatm ho chuka hai; theek uske parent ko karna padta hai. Aur agar parent pehle khatm ho jaye to child orphan ban jaata hai, aur use PID 1 apna leta hai. Ye saari jaankari kernel `/proc` mein dikhata hai.

### [07:00 – 08:10] Scene 5: Signals: Pehle TERM, Phir KILL
**[VISUAL: Terminal: `ps aux | grep nginx`, `kill 4321` (SIGTERM, 15), `kill -9 4321` (SIGKILL, 9), `killall yes`. A `ps` line with `?` in the TTY column highlighted.]**

**(Voiceover):**
Process ko rokna ho to use signal bheja jaata hai. `ps aux | grep nginx` se process dhoondho aur PID lo. `kill PID` SIGTERM bhejta hai, signal number 15. Process use pakad kar saaf-safai karke band ho sakta hai. Agar na maane to `kill -9 PID`, SIGKILL, signal number 9. Ise process pakad hi nahi sakta; kernel use turant khatm kar deta hai, aur kaam adhoora chhoot sakta hai. Pehle TERM, phir KILL, ye order yaad rakho. PID ki jagah naam se rokna ho to `killall` aur command ka naam. Aur `ps` ki `TTY` column batati hai process kis terminal se juda hai. Wahan sawaaliya nishaan ho to wo background ka process hai, jiska koi terminal nahi.

### [08:10 – 12:20] Scene 6: Lab: CPU Chadhao, Pakdo, Roko
**[VISUAL: Terminal 1 runs `yes > /dev/null &`. Terminal 2 shows `top` with `yes` at ~100% CPU, then `ps -o pid,ppid,stat,cmd -C yes`. User runs `kill -STOP <PID>` (STAT becomes T), `kill -CONT <PID>` (R again), then `kill <PID>`; CPU drops.]**

**(Voiceover):**
Lab. Ek terminal mein `yes > /dev/null &` chalao. Ye ek process background mein CPU khaata rahega. Doosre terminal mein `top` kholo aur `yes` ko sabse upar dekho. Ab `ps -o pid,ppid,stat,cmd -C yes` chalao: PID, PPID aur haalat, teeno ek line mein. Haalat `R` hogi. `kill -STOP PID` chalao aur wahi `ps` dobara dekho, ab `T` hai, process ruka hua hai aur CPU neeche aa gaya. `kill -CONT PID` se wo phir chal padta hai. Aakhir mein `kill PID` se use band karo. Ab aapne ek load ko dekha, pehchana, roka aur khatm kiya. Ye ek mini incident hai. Dhyaan rahe: production par kisi bhi process ko kill karne se pehle pata karo wo kya hai aur uska parent kaun hai.

Is session ka ticket, ATITHI-005. Mrs. Mehta kehti hain: "Kabhi site na khule ya bahut dheemi chale, to aap batao ki kyun, aur ek chhoti jaanch roz chale jo pehle hi bata de." Done when: CPU chadhane wala process R se T se R hokar band ho, zombie ko kill -9 se nahi, parent ko rokne se hataya jaaye, nginx ki toote hue config log se pakdi jaaye, aur health-check script theek par exit zero, kharab par exit one de. Ant mein handover note likhna: asli VM par memory pressure abhi nahi dekha, ye gap likh dena.

### [12:20 – 12:50] Scene 7: Recap aur Bridge
**[VISUAL: A health card: uptime/load · top · free -h · df -h · ps (PID, PPID, STAT) · kill. Then a teaser frame from the story: the hall reopening after a power cut, every department lit except front-of-house.]**

**(Voiceover):**
Recap: `uptime`, `top`, `free` aur `df` se sehat, process, PID aur PPID, process ki haalat, aur signals se control. Ab un programs ki baat jo hamesha chalte rehte hain: services, aur unke logs. Kahaani mein agla kadam: raat ko bijli gayi, aur subah sab khula, sirf front-of-house band.

---

# 📺 EPISODE 2: Services aur Logs

### [00:00 – 01:25] Scene 1: Subah Front-of-House Band (sirf kahaani)
**[VISUAL: The hall reopens after a power cut. The shift supervisor opens departments from a morning list; front-of-house is not on it and stays dark. Then the logbook folder of the master almari: two clerks. One writes in plain notebooks; the other writes in a sealed binder that opens only through a window. On the top shelf, four dated old registers; a fifth arrives and the oldest goes out.]**

**(Voiceover):**
Raat ko bijli gayi. Subah hall dobara khula, shift supervisor ne apni list se departments khole, par front-of-house band pada hai. Wajah: kal kisi ne use haath se khola tha, par shift supervisor ki subah wali list mein uska naam likha hi nahi. Kuch departments hamesha khule rehne chahiye, aur unka naam us list mein hona zaroori hai. Duty manager sabse pehle do jagah dekhta hai: department ka haal, aur uski logbook. Logbook folder mein do clerk kaam karte hain. Ek seedhe-saade notebooks likhta hai, jo koi bhi khol kar padh le. Doosra ek seal band binder mein likhta hai, jo sirf ek khaas khidki se padha jaata hai. Aur logbooks bharti rahein to folder bhar jaayega, isliye har hafte naya register shuru hota hai, chaar purane rakhe jaate hain, aur paanchwa aate hi sabse purana hata diya jaata hai. Ab asli naam.

### [01:25 – 02:25] Scene 2: Ab Asli Naam: systemd, Services aur Logs
**[VISUAL: A decoder card: always-on department → service; front-of-house → a web server (nginx here); shift supervisor → `systemd`; opening it by hand → `systemctl start`; the morning list → `systemctl enable`; logbook folder → `/var/log`; notebook clerk → `rsyslog`; sealed-binder clerk → `systemd-journald`, read with `journalctl`; weekly archive → `logrotate`. Then a server after reboot: the website returns "connection refused". Text: "Service not enabled at boot".]**

**(Voiceover):**
Hamesha khula department ek service hai, aur front-of-house yahan web server, nginx. Shift supervisor `systemd` hai, aur usse baat karne ka tareeka hai `systemctl`. Haath se kholna `systemctl start` hai, aur subah ki list mein naam likhna `systemctl enable`. Server par yahi hota hai: reboot hua aur website wapas nahi aayi, kyunki service haath se start hui thi, boot par chalne ke liye enable nahi thi. Logbook folder `/var/log` hai. Notebook wala clerk `rsyslog` hai, aur seal wale binder wala `systemd-journald`, jise `journalctl` se padhte hain. Har hafte ka archive `logrotate` hai. Teeno ab detail mein.

### [02:25 – 03:35] Scene 3: systemctl ki Commands
**[VISUAL: Terminal: `systemctl status nginx`, `start`, `stop`, `restart`, `reload`, `enable`, `disable`, `is-active`. Status shows "active (running)" in green and "enabled" highlighted on the Loaded line. A side note: "start = run now · enable = run at boot".]**

**(Voiceover):**
`systemctl status nginx` batata hai service chal rahi hai ya nahi, uska main PID kya hai, aur neeche uske aakhri kuch log lines. `start` aur `stop` chalu aur band. `restart` band karke chalu karta hai. `reload` bina band kiye nayi config padhwata hai, jo production ke liye behtar hai kyunki chalu connections nahi toot-te. Aur do alag cheezein yaad rakho: `start` service ko abhi chalata hai, `enable` use boot par chalne ke liye set karta hai. Dono alag hain, isliye aksar `sudo systemctl enable --now nginx` ek saath use hota hai. Yahi tareeka har service par chalta hai: `sudo systemctl restart ssh` SSH service ko dobara chalata hai. Red Hat family mein usi service ka naam `sshd` hai.

### [03:35 – 05:25] Scene 4: journalctl, /var/log aur logrotate
**[VISUAL: `ls /var/log` with `syslog`, `auth.log`, `nginx/error.log` highlighted. Terminal: `journalctl -u nginx -n 50`, `journalctl -u nginx -f`, `journalctl -p err --since "1 hour ago"`. Then `cat /etc/logrotate.conf` with `weekly` and `rotate 4` highlighted, and `ls /var/log/syslog*` showing `.1`, `.2.gz`, `.3.gz`.]**

**(Voiceover):**
`/var/log` mein do tarah ke logs milte hain. `rsyslog` seedhi text files likhta hai. Kaun si baat kis file mein jaati hai, ye `/etc/rsyslog.conf` mein likha hai. Ubuntu par login ki entries `auth.log` mein milti hain, Red Hat family mein `secure` mein. `systemd-journald` ka journal text nahi hota, isliye use `cat` se nahi, `journalctl` se padhte hain. `journalctl -u nginx -n 50` us service ki aakhri pachaas lines dikhata hai, `-f` live follow karta hai, `-p err` sirf errors, aur `--since "1 hour ago"` samay ka filter hai. Ek baat aur: journal agar `/run/log/journal` mein likha ja raha hai to reboot par chala jaata hai. `/var/log/journal` folder ho to disk par bachta hai, aur Ubuntu par aam taur par aisa hi hota hai. Ab logs bharte rahe to disk bhar jayegi. Isliye `logrotate` purane logs ko rotate karta hai. `/etc/logrotate.conf` mein do lines dekho: `weekly`, yaani har hafte nayi file, aur `rotate 4`, yaani chaar purani rakho. Paanchwi bante hi sabse purani hat jaati hai. Pehle service ka status, phir uska log: ye jodi aapko zyadatar problems ka jawab degi.

### [05:25 – 08:40] Scene 5: Lab: Service ko Todo aur Theek Karo
**[VISUAL: Config edited to remove a `;`. `sudo nginx -t` reports a syntax error with a line number. `sudo systemctl restart nginx` fails; `systemctl status nginx` shows "failed" in red; `journalctl -u nginx -n 20` shows the same error; the typo is fixed; `nginx -t` passes; the service starts.]**

**(Voiceover):**
Lab: nginx ki config mein jaan-boojh kar ek galti karo, jaise `/etc/nginx/nginx.conf` mein ek line ke aakhir ka `;` hata do. `sudo nginx -t` se config test karo, wo file aur line number ke saath error batayega. Dhyaan: line number aksar us line ke agli line ka hota hai jahan `;` chhoota; humare test mein doosri line tooti to error teesri line par aaya. Ab `sudo systemctl restart nginx` chalao, fail hoga. `systemctl status nginx` mein laal "failed" dikhega, aur `journalctl -u nginx -n 20` mein wajah. Galti theek karo, `nginx -t` pass hoga, aur restart chalega. Seekh: pehle config test, phir restart, aur production mein `reload` ko prefer karo. Aur `systemctl is-enabled nginx` se pakka kar lo ki service boot par chalegi.

### [08:40 – 09:15] Scene 6: Recap aur Bridge
**[VISUAL: A card: "status → logs → fix → test config → reload · enable for boot · logrotate keeps the disk from filling". Then a teaser frame from the story: a guest's car on a public road, unable to find the hall.]**

**(Voiceover):**
Recap: systemctl se control, `start` aur `enable` ka farq, journalctl aur `/var/log` se jaanch, logrotate se purane logs ka hisaab, aur config test se bachav. Ab network: jab service chal rahi ho par bahar se koi pahunch na paaye. Kahaani mein agla kadam: front-of-house khula hai, par guest hall tak pahunch hi nahi pa raha.

---

# 📺 EPISODE 3: Network ke Sawaal

### [00:00 – 01:45] Scene 1: Guest Pahunch Nahi Pa Raha (sirf kahaani)
**[VISUAL: A guest's journey drawn as stops: the directory (look up Atithi's name, get an address) → public roads and junctions → the hall's address → the door guard with a list → door number 80 → front-of-house. A question mark on each stop. Then the hall's address plate changing every morning, and a fixed engraved plate replacing it. A small note: "In the landlord's campus, the landlord gives the address".]**

**(Voiceover):**
Front-of-house khula hai, team baithi hai, phir bhi guest nahi pahunch raha. Ab problem hall ke andar nahi, raaste mein ho sakti hai. Guest pehle ek directory mein Atithi ka naam dhoondhta hai aur hall ka address paata hai. Phir public roads aur junctions se hote hue us address tak aata hai. Hall ke darwaze par ek guard hai, jiske paas list hai ki kaun se darwaze tak aane ki ijaazat hai. Aur front-of-house ek tay darwaze ke peeche baitha hai, darwaza number 80. In mein se kahin bhi gadbad ho sakti hai, isliye duty manager andar se bahar ki taraf chalta hai. Pehle: front-of-house sahi darwaze par hai? Phir: guard rok to nahi raha? Phir: raasta theek hai? Aur aakhir mein: directory sahi address de rahi hai? Ek baat aur. Agar hall ka address har subah badal jaaye, to guest use dhoondhega kaise? Isliye kuch halls ko pakka address chahiye. Par landlord ke campus mein address landlord deta hai; andar se use badla to aap khud bahar reh jaoge. Ab asli naam.

### [01:45 – 02:40] Scene 2: Ab Asli Naam: DNS, IP, Route, Firewall aur Port
**[VISUAL: A decoder card: directory → DNS; hall's address → IP address; public roads and junctions → the internet, routes and the default gateway; door guard → firewall (`ufw`, `firewalld`); numbered door → port; front-of-house behind door 80 → nginx listening on port 80; an address that changes every morning → DHCP; a fixed plate → static IP. Then a browser: "This site can't be reached". Text: "app → port → firewall → route → DNS".]**

**(Voiceover):**
Directory DNS hai, jo naam ko IP address mein badalta hai. Hall ka address IP address hai. Roads aur junctions internet aur routes hain, aur hall se bahar nikalne ka pehla junction default gateway hai. Door guard firewall hai, aur numbered door port. Front-of-house nginx hai jo port 80 par sun raha hai. Roz badalne wala address DHCP se milta hai, aur pakka address static IP hai. Browser kehta hai "This site can't be reached", to hum isi order mein jaanch karte hain: app, port, firewall, route, DNS. Har kadam ki command ab.

### [02:40 – 03:35] Scene 3: ip, ss aur ping
**[VISUAL: Terminal: `ip a` with the interface name and IP highlighted, `ip route` with the "default via" line highlighted, `ss -tulpn` with the LISTEN column, `ping -c 3 8.8.8.8`.]**

**(Voiceover):**
`ip a` aapke interfaces aur unke IP addresses dikhata hai. `ip route` batata hai traffic kis raaste se bahar jayega. Usme `default via` wali line aapka default gateway hai. `ss -tulpn` dikhata hai kaun sa process kis port par LISTEN kar raha hai. Agar aapka app 8080 par sunna chahiye aur `ss` mein wo dikh hi nahi raha, to app ki problem hai, network ki nahi. `ping` batata hai ki doosri machine tak pahunch hai ya nahi. Lekin kai servers ping band rakhte hain, to ping na chale iska matlab hamesha down nahi hota.

### [03:35 – 05:20] Scene 4: Static IP
**[VISUAL: Two columns. Ubuntu: a file `/etc/netplan/01-config.yaml` with `addresses`, `routes`, `nameservers`, then `sudo netplan try`. Red Hat family: `nmtui` menu (Edit a connection → IPv4 → Manual), `nmcli con mod ...`, `nmcli con up ...`. A red banner: "Cloud VM par mat badlo".]**

**(Voiceover):**
Aam taur par machine ko IP address apne aap milta hai, DHCP se, aur wo badal bhi sakta hai. Server ka address badalta rahe to log use dhoondhenge kaise? Isliye server ko static IP dete hain. Iske liye teen cheezein chahiye: address, gateway, jo `ip route` se milta hai, aur DNS server. Ubuntu server par ye `/etc/netplan` ke andar ek YAML file mein likha jaata hai, aur `sudo netplan try` use lagata hai. `try` ki khoobi ye hai ki agar aapka connection toot jaye to wo kuch der mein purani setting wapas le aata hai. Red Hat family mein ye kaam NetworkManager karta hai, aur uske teen raaste hain: `nmtui`, jo ek menu wala screen hai; `nmcli`, jo command line hai; ya seedha connection ki config file badalna. Teeno ke baad connection ko dobara uthana padta hai, tabhi nayi setting lagti hai. Ek chetavni: ye abhyas sirf apne laptop ki local VM par karo. Cloud VM ka private IP cloud provider deta hai. Wahan andar se address badla to aapka SSH toot jayega aur aap khud bahar ho jaoge.

### [05:20 – 06:05] Scene 5: curl aur DNS
**[VISUAL: Terminal: `curl -I https://example.com`, `curl -v http://localhost:8080`, `dig example.com +short`. A side card: "22 SSH · 80 HTTP · 443 HTTPS".]**

**(Voiceover):**
`curl` se aap khud client ban kar server se baat kar sakte ho. `curl -I` sirf headers lata hai, `curl -v` poori baat-cheet dikhata hai. Agar app `localhost` par curl se chal raha hai par bahar se nahi, to firewall dekho. `dig example.com +short` domain ka IP batata hai. Agar IP galat ya khaali hai, to problem DNS ki hai, server ki nahi. Common ports yaad rakho: 22 SSH, 80 HTTP, aur 443 HTTPS.

### [06:05 – 09:45] Scene 6: Lab: Firewall aur Layer by Layer Debug
**[VISUAL: A checklist drawn while terminal commands run: 1 app listening? `ss` ✔ 2 local curl? ✔ 3 firewall? `sudo ufw status` 4 remote curl? ✘ → `sudo ufw allow 80/tcp` → ✔. A side card: "Ubuntu: ufw · Red Hat family: firewalld (`firewall-cmd`), zones, `--permanent` + `--reload`".]**

**(Voiceover):**
Ubuntu par firewall ka aasaan tool `ufw` hai. Lab: sabse pehle apna SSH bachao. `sudo ufw allow OpenSSH` chalao, phir `sudo ufw enable`, warna aap SSH se hi bahar ho sakte ho. Ab nginx chalu rakho aur andar se bahar chalo. Ek: `ss -tulpn | grep :80`, nginx port 80 par sun raha hai? Do: `curl localhost`, andar se jawab aata hai? Teen: `sudo ufw status`, list mein 80 hai? Chaar: apne laptop se `curl http://SERVER_IP`. Ye fail hoga. Ab `sudo ufw allow 80/tcp` chalao aur chautha kadam dobara karo, is baar chalega. Red Hat family mein firewall `firewalld` hai, aur uski command `firewall-cmd`. Wo interfaces aur sources ko zones mein baant-ta hai, aur har zone ke alag rules hote hain. Wahan ek aadat chahiye: `--permanent` ke saath rule likho, phir `--reload` karo, warna rule reload ya reboot par chala jaata hai. Use hum agle session, 05B, mein haath se chalayenge. Aur cloud par ek firewall aur hota hai, security group, jo VM ke bahar cloud provider chalata hai.

### [09:45 – 10:20] Scene 7: Recap aur Bridge
**[VISUAL: A card: "app → port → firewall → route → DNS". Then a teaser frame from the story: three phones ringing at once in the hall, and two duty managers reacting differently.]**

**(Voiceover):**
Recap: `ip` se address aur gateway, `ss` se ports, static IP, `curl` aur `dig` se bahar ki jaanch, aur firewall ke rules. Hamesha ek hi order: andar se bahar. Ab in sabko ek method mein baandhte hain, aur apni pehli health-check script likhte hain. Kahaani mein agla kadam: ek bura din, aur do duty managers.

---

# 📺 EPISODE 4: Troubleshooting ka Tareeka aur Health-Check Script

### [00:00 – 01:00] Scene 1: Ek Bura Din (sirf kahaani)
**[VISUAL: A bad day in the hall: three phones ringing. Two duty managers. One runs around flipping random switches. The other opens a notebook and writes: "What changed?". The second finds the cause first and writes down what fixed it, for next time.]**

**(Voiceover):**
Aaj Atithi ka bura din hai: guests shikayat kar rahe hain aur teen phone ek saath baj rahe hain. Ek duty manager ghabra kar idhar udhar daudta hai aur jo switch dikhe use dabata hai. Ek aur galti ho jaati hai. Doosra duty manager pehle notebook kholta hai aur likhta hai: kya dikh raha hai, kya badla, kahan se shuru karein. Wo ek baar mein ek hi cheez badalta hai, aur jo kaam aaya use likh leta hai, taaki agli baar kisi aur ko itni der na lage. Wajah pehle doosre ko milti hai. Ab asli naam.

### [01:00 – 02:55] Scene 2: Ab Asli Naam: 5-Step Troubleshooting Method
**[VISUAL: A decoder line: random switches → random commands; the notebook → incident notes, and later a runbook. Then five steps in the notebook: 1 Define the symptom, 2 Check what changed, 3 Look at logs and metrics, 4 Form one hypothesis and test it, 5 Fix, verify and document. Beside step 3, the commands from this session: `top`, `df -h`, `systemctl status`, `journalctl`, `ss`, `curl`.]**

**(Voiceover):**
Random switch dabana random commands chalana hai, aur notebook incident notes hain, jo baad mein runbook ban jaate hain. Method ke paanch kadam hain. Ek, symptom ko saaf shabdon mein likho: kya ho raha hai, kab se, aur kis par asar hai. "Site down hai" kaafi nahi; "checkout page do baje se 502 de raha hai" kaam ki baat hai. Do, pata karo kya badla: naya deploy, config, traffic, ya koi certificate jo expire ho gaya. Teen, logs aur metrics dekho. Yahan is session ka poora round kaam aata hai: `top` aur `df -h` se sehat, `systemctl status` aur `journalctl` se service, `ss` aur `curl` se network. Chaar, ek hi hypothesis chuno aur ek hi cheez badal kar test karo, ek saath kai cheezein nahi, warna pata nahi chalega kisse theek hua. Paanch, fix ke baad verify karo ki problem sach mein gayi, aur kya hua wo likh lo. Yahi likhi hui baat agli baar ka runbook ban jaati hai. Aur AI assistant yahan madad kar sakta hai: use log ki lines do aur poochho ki inka matlab kya ho sakta hai. Par command chalane se pehle use khud samjho.

### [02:55 – 03:35] Scene 3: Health-Check Script ka Design
**[VISUAL: The checklist from episode 1 turns into a script outline: header, checks (disk %, memory, service status, port open), output as OK/WARN/FAIL, exit code 0 or 1.]**

**(Voiceover):**
Jo checks aap roz haath se karte ho, unhe ek script mein likh do. Ek health-check script ye dekhegi: disk kitna bhara hai, memory kitni bachi hai, zaroori service chal rahi hai ya nahi, aur port khula hai ya nahi. Output saaf hona chahiye: OK, WARN ya FAIL. Aur exit code bhi, taaki monitoring ya cron ise apne aap samajh sake: sab theek hai to 0, warna non-zero.

### [03:35 – 06:35] Scene 4: Lab: Pehli Health-Check Script
**[VISUAL: An editor with `healthcheck.sh`. Terminal runs it and prints OK lines; nginx is stopped; the second run prints a FAIL line and `echo $?` prints 1.]**

**(Voiceover):**
Lab. Ye script likho:
```bash
#!/usr/bin/env bash
disk=$(df / --output=pcent | tail -1 | tr -dc '0-9')
if [ "$disk" -ge 90 ]; then echo "FAIL disk ${disk}%"; fail=1; else echo "OK   disk ${disk}%"; fi
if systemctl is-active --quiet nginx; then echo "OK   nginx"; else echo "FAIL nginx"; fail=1; fi
exit ${fail:-0}
```
`chmod +x healthcheck.sh` karke `./healthcheck.sh` chalao. Phir `sudo systemctl stop nginx` karke dobara chalao, ek FAIL dikhega aur exit code 1 hoga, `echo $?` se dekho. Aakhir mein nginx ko wapas start kar do. Aap Session 6 mein is script ko Bash ki poori taakat ke saath sudharoge.

### [06:35 – 07:35] Scene 5: Recap aur Bridge
**[VISUAL: A card: "method · logs · one change at a time · script it". Then a teaser frame from the story: a raw, empty storeroom with no walls or shelves, a front-of-house counter opening for guests, and a second guard checking badges instead of keys.]**

**(Voiceover):**
Recap: CPU, memory, disk, processes, services, logs aur network ki jaanch, aur bure din ke liye paanch kadam ka tareeka. Aur jo roz karo wo script mein daalo. Ab ek Linux server chalana aapko aata hai. Abhi teen cheezein baaki hain: naye disk ko kaam laayak kaise banate hain, yaani partitions, filesystems aur LVM; web server kaise chalate hain, yaani Apache; aur permissions ke upar ki doosri suraksha, yaani SELinux. Ye sab agle session, 05B, mein. Kahaani mein agla kadam: hall ki jagah khatm, ek khaali storeroom, guests ke liye front-of-house, aur ek doosra guard jo chaabi nahi, badge dekhta hai.

---

# 📎 Student handout: Session 05 command sheet
*Not spoken. Shown on screen at the end, or given as a download.*

| Kaam | Command |
|---|---|
| Load aur uptime | `uptime`, `nproc` |
| Live process board | `top` |
| Memory aur swap | `free -h` |
| Disk aur bhaari folders | `df -h`, `du -sh *` |
| Processes (PID, PPID) | `ps -ef` |
| Processes (CPU, memory, STAT) | `ps aux` |
| STAT codes | `R` running, `S` sleeping, `D` uninterruptible sleep, `T` stopped, `Z` zombie |
| Process rokna | `kill PID` (SIGTERM), `kill -9 PID` (SIGKILL), `killall name` |
| Service control | `sudo systemctl status/start/stop/restart/reload svc` |
| Boot par chalana | `sudo systemctl enable --now svc`, `systemctl is-enabled svc` |
| Journal padhna | `journalctl -u svc -n 50`, `-f`, `-p err`, `--since "1 hour ago"` |
| Log files | `ls /var/log`, `/etc/rsyslog.conf`, `/etc/logrotate.conf` |
| Address aur gateway | `ip a`, `ip route` |
| Sunte hue ports | `ss -tulpn` |
| HTTP aur DNS jaanch | `curl -I URL`, `curl -v URL`, `dig name +short` |
| Static IP (Ubuntu) | `/etc/netplan/*.yaml`, `sudo netplan try` |
| Static IP (Red Hat family) | `nmtui`, ya `nmcli con mod NAME ipv4.method manual ipv4.addresses IP/24 ipv4.gateway GW`, phir `nmcli con up NAME` |
| Firewall (Ubuntu) | `sudo ufw allow OpenSSH`, `sudo ufw enable`, `sudo ufw allow 80/tcp`, `sudo ufw status` |
| Firewall (Red Hat family) | `sudo firewall-cmd --add-service=http --permanent && sudo firewall-cmd --reload` |

**Kahaani se asli naam (notebook ke liye):**

| Kahaani | Asli naam |
|---|---|
| Workforce, work desks, overflow room | CPU, RAM, swap |
| Saaman ki jagah | Disk |
| Work order, token number | Process, PID |
| Kaam dene wale supervisor ka token | PPID (parent process ID) |
| Shift supervisor | `systemd` (PID 1) |
| Poora hua, par na uthaya gaya work order | Zombie process |
| Kandhe par haath / turant desk se hatana | SIGTERM (15) / SIGKILL (9) |
| Hamesha khula department | Service |
| Shift supervisor ki subah wali list | `systemctl enable` (boot par chalna) |
| Logbook folder, do clerk | `/var/log`, `rsyslog` aur `journald` |
| Har hafte naya register, chaar purane | `logrotate` (`weekly`, `rotate 4`) |
| Directory | DNS |
| Hall ka address, pakka address | IP address, static IP |
| Roads aur junctions | Internet, routes, default gateway |
| Door guard | Firewall (`ufw`, `firewalld`) |
| Numbered door | Port (22, 80, 443) |
| Front-of-house | Web server (yahan nginx) |
| Notebook | Incident notes, runbook |
