# 🎙️ 02a: TELEPROMPTER / READ-ALOUD SCRIPT: SESSION-05_linux-sysadmin-and-troubleshooting

*Extracted word-for-word from `02_script.md` by `tools/teleprompter/extract.py` (voiceover prose only; [VISUAL] directives, code fences and metadata removed; markdown stripped). If you edit spoken text, edit the script first, then re-run extraction. `teleprompter/` videos are built from this file.*

**Spoken words:** ~3,152 · **Episodes:** 4

---

# EPISODE 1: Server ki Sehat

## Duty Manager ka Round (sirf kahaani)

Pichhle session mein hall ki event team ko ID cards mile, folders par taale lage, aur back door par aapki apni chaabi lagi. Aaj subah subah phone aaya: guests keh rahe hain sab kuch bahut dheema hai. Sabse aasaan lagta hai poore hall ki bijli band karke dobara chalu kar dena. Par isse wajah kabhi pata nahi chalti, aur kal wahi problem phir aayegi. Achha duty manager pehle round lagata hai. Workforce kitni busy hai, aur kitna kaam line mein khada hai? Work desks bhari hain ya khaali? Jab saari desks bhar jaati hain, kaam ek dheeme overflow room mein bheja jaata hai; wo room to nahi bhar raha? Aur saaman rakhne ki jagah kitni bachi hai? Is session mein hum ye round seekhenge, aur phir ek bure din ko sambhalna. Ab asli naam.

## Ab Asli Naam: CPU, RAM, Swap, Disk aur Round ki Commands

Bijli band karke chalu karna server ka reboot hai. Workforce CPU hai, work desks RAM, overflow room swap, aur saaman ki jagah disk. Server par round ki pehli command uptime. Ye batati hai server kitni der se chal raha hai, aur load average: kitne processes chal rahe hain ya CPU ka intezaar kar rahe hain. Linux mein disk ka intezaar karne wale processes bhi isme gine jaate hain. nproc batata hai kitne CPU hain: load average ko isse milao, kyunki chaar CPU par load chaar ka matlab poora bhara, par ek CPU par wahi load chaar ka matlab teen kaam intezaar mein. top ek live board hai: kaun sa process sabse zyada CPU ya memory kha raha hai, wo sabse upar dikhta hai. free -h memory ka hisaab hai. Yahan "available" asli aankda hai, sirf "free" nahi. Usi mein swap ki line bhi hai: swap disk par bani dheemi memory hai, jo RAM bharne par kaam aati hai. Swap bharne lage to samjho RAM kam pad rahi hai. df -h batata hai disk mein jagah kitni bachi hai, aur du -sh * dikhata hai kaun sa folder bhaari hai. Disk sau percent bhar jaye to bahut saari cheezein ek saath toot jaati hain.

## Work Orders aur Token Numbers (sirf kahaani)

Hall mein har chalta kaam ek work order hai. Har work order ka ek token number hota hai, aur us supervisor ka token bhi, jisne ye kaam diya. Supervisor kaam aage baant bhi sakta hai, to work orders ka ek ped ban jaata hai, aur sabse upar shift supervisor hai, token number ek. Kaam khatm hone par worker apna nateeja supervisor ko deta hai, aur supervisor us work order ko register se kaat deta hai. Kabhi kaam ho jaata hai par supervisor us work order ko uthata hi nahi. Wo work order ab kuch kaam nahi karta, bas register mein ek line ghere rehta hai. Aur agar supervisor pehle chala jaaye, to uske adhoore kaam shift supervisor apne haath mein le leta hai. Kaam rokna ho to pehle kandhe par haath rakh kar kehte hain, "kaam samet lo". Na maane, to use usi pal desk se hata diya jaata hai, chahe kaam adhoora reh jaaye. Ab asli naam.

## Ab Asli Naam: Process, PID, PPID aur States

Work order process hai, token number PID, aur supervisor ka token PPID, yaani parent process ID. Shift supervisor systemd hai, jiska PID 1 hai. ps -ef mein PID aur PPID dono columns dikhte hain. Aapka bash bhi ek process hai, aur usme chalayi har command uska child banti hai. Zindagi aisi chalti hai: parent ek child banata hai, child kaam karta hai, khatm hone par apna exit status parent ko deta hai, aur parent use padh kar process table se hata deta hai. ps aux mein STAT column haalat batata hai: R yaani chal raha hai, S yaani so raha hai aur kisi cheez ka intezaar kar raha hai, D yaani disk jaise kaam ka intezaar jo beech mein toota nahi ja sakta, T yaani roka gaya hai, aur Z yaani zombie. Zombie wo process hai jo khatm ho chuka hai, par parent ne abhi uska exit status padha nahi. Wo CPU ya memory nahi khaata, bas process table mein ek entry ghere rehta hai. Use kill nahi kar sakte, kyunki wo pehle hi khatm ho chuka hai; theek uske parent ko karna padta hai. Aur agar parent pehle khatm ho jaye to child orphan ban jaata hai, aur use PID 1 apna leta hai. Ye saari jaankari kernel /proc mein dikhata hai.

## Signals: Pehle TERM, Phir KILL

Process ko rokna ho to use signal bheja jaata hai. ps aux | grep nginx se process dhoondho aur PID lo. kill PID SIGTERM bhejta hai, signal number 15. Process use pakad kar saaf-safai karke band ho sakta hai. Agar na maane to kill -9 PID, SIGKILL, signal number 9. Ise process pakad hi nahi sakta; kernel use turant khatm kar deta hai, aur kaam adhoora chhoot sakta hai. Pehle TERM, phir KILL, ye order yaad rakho. PID ki jagah naam se rokna ho to killall aur command ka naam. Aur ps ki TTY column batati hai process kis terminal se juda hai. Wahan sawaaliya nishaan ho to wo background ka process hai, jiska koi terminal nahi.

## Lab: CPU Chadhao, Pakdo, Roko

Lab. Ek terminal mein yes > /dev/null & chalao. Ye ek process background mein CPU khaata rahega. Doosre terminal mein top kholo aur yes ko sabse upar dekho. Ab ps -o pid,ppid,stat,cmd -C yes chalao: PID, PPID aur haalat, teeno ek line mein. Haalat R hogi. kill -STOP PID chalao aur wahi ps dobara dekho, ab T hai, process ruka hua hai aur CPU neeche aa gaya. kill -CONT PID se wo phir chal padta hai. Aakhir mein kill PID se use band karo. Ab aapne ek load ko dekha, pehchana, roka aur khatm kiya. Ye ek mini incident hai. Dhyaan rahe: production par kisi bhi process ko kill karne se pehle pata karo wo kya hai aur uska parent kaun hai.

Is session ka ticket, ATITHI-005. Mrs. Mehta kehti hain: "Kabhi site na khule ya bahut dheemi chale, to aap batao ki kyun, aur ek chhoti jaanch roz chale jo pehle hi bata de." Done when: CPU chadhane wala process R se T se R hokar band ho, zombie ko kill -9 se nahi, parent ko rokne se hataya jaaye, nginx ki toote hue config log se pakdi jaaye, aur health-check script theek par exit zero, kharab par exit one de. Ant mein handover note likhna: asli VM par memory pressure abhi nahi dekha, ye gap likh dena.

## Recap aur Bridge

Recap: uptime, top, free aur df se sehat, process, PID aur PPID, process ki haalat, aur signals se control. Ab un programs ki baat jo hamesha chalte rehte hain: services, aur unke logs. Kahaani mein agla kadam: raat ko bijli gayi, aur subah sab khula, sirf front-of-house band.

---

# EPISODE 2: Services aur Logs

## Subah Front-of-House Band (sirf kahaani)

Raat ko bijli gayi. Subah hall dobara khula, shift supervisor ne apni list se departments khole, par front-of-house band pada hai. Wajah: kal kisi ne use haath se khola tha, par shift supervisor ki subah wali list mein uska naam likha hi nahi. Kuch departments hamesha khule rehne chahiye, aur unka naam us list mein hona zaroori hai. Duty manager sabse pehle do jagah dekhta hai: department ka haal, aur uski logbook. Logbook folder mein do clerk kaam karte hain. Ek seedhe-saade notebooks likhta hai, jo koi bhi khol kar padh le. Doosra ek seal band binder mein likhta hai, jo sirf ek khaas khidki se padha jaata hai. Aur logbooks bharti rahein to folder bhar jaayega, isliye har hafte naya register shuru hota hai, chaar purane rakhe jaate hain, aur paanchwa aate hi sabse purana hata diya jaata hai. Ab asli naam.

## Ab Asli Naam: systemd, Services aur Logs

Hamesha khula department ek service hai, aur front-of-house yahan web server, nginx. Shift supervisor systemd hai, aur usse baat karne ka tareeka hai systemctl. Haath se kholna systemctl start hai, aur subah ki list mein naam likhna systemctl enable. Server par yahi hota hai: reboot hua aur website wapas nahi aayi, kyunki service haath se start hui thi, boot par chalne ke liye enable nahi thi. Logbook folder /var/log hai. Notebook wala clerk rsyslog hai, aur seal wale binder wala systemd-journald, jise journalctl se padhte hain. Har hafte ka archive logrotate hai. Teeno ab detail mein.

## systemctl ki Commands

systemctl status nginx batata hai service chal rahi hai ya nahi, uska main PID kya hai, aur neeche uske aakhri kuch log lines. start aur stop chalu aur band. restart band karke chalu karta hai. reload bina band kiye nayi config padhwata hai, jo production ke liye behtar hai kyunki chalu connections nahi toot-te. Aur do alag cheezein yaad rakho: start service ko abhi chalata hai, enable use boot par chalne ke liye set karta hai. Dono alag hain, isliye aksar sudo systemctl enable --now nginx ek saath use hota hai. Yahi tareeka har service par chalta hai: sudo systemctl restart ssh SSH service ko dobara chalata hai. Red Hat family mein usi service ka naam sshd hai.

## journalctl, /var/log aur logrotate

/var/log mein do tarah ke logs milte hain. rsyslog seedhi text files likhta hai. Kaun si baat kis file mein jaati hai, ye /etc/rsyslog.conf mein likha hai. Ubuntu par login ki entries auth.log mein milti hain, Red Hat family mein secure mein. systemd-journald ka journal text nahi hota, isliye use cat se nahi, journalctl se padhte hain. journalctl -u nginx -n 50 us service ki aakhri pachaas lines dikhata hai, -f live follow karta hai, -p err sirf errors, aur --since "1 hour ago" samay ka filter hai. Ek baat aur: journal agar /run/log/journal mein likha ja raha hai to reboot par chala jaata hai. /var/log/journal folder ho to disk par bachta hai, aur Ubuntu par aam taur par aisa hi hota hai. Ab logs bharte rahe to disk bhar jayegi. Isliye logrotate purane logs ko rotate karta hai. /etc/logrotate.conf mein do lines dekho: weekly, yaani har hafte nayi file, aur rotate 4, yaani chaar purani rakho. Paanchwi bante hi sabse purani hat jaati hai. Pehle service ka status, phir uska log: ye jodi aapko zyadatar problems ka jawab degi.

## Lab: Service ko Todo aur Theek Karo

Lab: nginx ki config mein jaan-boojh kar ek galti karo, jaise /etc/nginx/nginx.conf mein ek line ke aakhir ka ; hata do. sudo nginx -t se config test karo, wo file aur line number ke saath error batayega. Dhyaan: line number aksar us line ke agli line ka hota hai jahan ; chhoota; humare test mein doosri line tooti to error teesri line par aaya. Ab sudo systemctl restart nginx chalao, fail hoga. systemctl status nginx mein laal "failed" dikhega, aur journalctl -u nginx -n 20 mein wajah. Galti theek karo, nginx -t pass hoga, aur restart chalega. Seekh: pehle config test, phir restart, aur production mein reload ko prefer karo. Aur systemctl is-enabled nginx se pakka kar lo ki service boot par chalegi.

## Recap aur Bridge

Recap: systemctl se control, start aur enable ka farq, journalctl aur /var/log se jaanch, logrotate se purane logs ka hisaab, aur config test se bachav. Ab network: jab service chal rahi ho par bahar se koi pahunch na paaye. Kahaani mein agla kadam: front-of-house khula hai, par guest hall tak pahunch hi nahi pa raha.

---

# EPISODE 3: Network ke Sawaal

## Guest Pahunch Nahi Pa Raha (sirf kahaani)

Front-of-house khula hai, team baithi hai, phir bhi guest nahi pahunch raha. Ab problem hall ke andar nahi, raaste mein ho sakti hai. Guest pehle ek directory mein Atithi ka naam dhoondhta hai aur hall ka address paata hai. Phir public roads aur junctions se hote hue us address tak aata hai. Hall ke darwaze par ek guard hai, jiske paas list hai ki kaun se darwaze tak aane ki ijaazat hai. Aur front-of-house ek tay darwaze ke peeche baitha hai, darwaza number 80. In mein se kahin bhi gadbad ho sakti hai, isliye duty manager andar se bahar ki taraf chalta hai. Pehle: front-of-house sahi darwaze par hai? Phir: guard rok to nahi raha? Phir: raasta theek hai? Aur aakhir mein: directory sahi address de rahi hai? Ek baat aur. Agar hall ka address har subah badal jaaye, to guest use dhoondhega kaise? Isliye kuch halls ko pakka address chahiye. Par landlord ke campus mein address landlord deta hai; andar se use badla to aap khud bahar reh jaoge. Ab asli naam.

## Ab Asli Naam: DNS, IP, Route, Firewall aur Port

Directory DNS hai, jo naam ko IP address mein badalta hai. Hall ka address IP address hai. Roads aur junctions internet aur routes hain, aur hall se bahar nikalne ka pehla junction default gateway hai. Door guard firewall hai, aur numbered door port. Front-of-house nginx hai jo port 80 par sun raha hai. Roz badalne wala address DHCP se milta hai, aur pakka address static IP hai. Browser kehta hai "This site can't be reached", to hum isi order mein jaanch karte hain: app, port, firewall, route, DNS. Har kadam ki command ab.

## ip, ss aur ping

ip a aapke interfaces aur unke IP addresses dikhata hai. ip route batata hai traffic kis raaste se bahar jayega. Usme default via wali line aapka default gateway hai. ss -tulpn dikhata hai kaun sa process kis port par LISTEN kar raha hai. Agar aapka app 8080 par sunna chahiye aur ss mein wo dikh hi nahi raha, to app ki problem hai, network ki nahi. ping batata hai ki doosri machine tak pahunch hai ya nahi. Lekin kai servers ping band rakhte hain, to ping na chale iska matlab hamesha down nahi hota.

## Static IP

Aam taur par machine ko IP address apne aap milta hai, DHCP se, aur wo badal bhi sakta hai. Server ka address badalta rahe to log use dhoondhenge kaise? Isliye server ko static IP dete hain. Iske liye teen cheezein chahiye: address, gateway, jo ip route se milta hai, aur DNS server. Ubuntu server par ye /etc/netplan ke andar ek YAML file mein likha jaata hai, aur sudo netplan try use lagata hai. try ki khoobi ye hai ki agar aapka connection toot jaye to wo kuch der mein purani setting wapas le aata hai. Red Hat family mein ye kaam NetworkManager karta hai, aur uske teen raaste hain: nmtui, jo ek menu wala screen hai; nmcli, jo command line hai; ya seedha connection ki config file badalna. Teeno ke baad connection ko dobara uthana padta hai, tabhi nayi setting lagti hai. Ek chetavni: ye abhyas sirf apne laptop ki local VM par karo. Cloud VM ka private IP cloud provider deta hai. Wahan andar se address badla to aapka SSH toot jayega aur aap khud bahar ho jaoge.

## curl aur DNS

curl se aap khud client ban kar server se baat kar sakte ho. curl -I sirf headers lata hai, curl -v poori baat-cheet dikhata hai. Agar app localhost par curl se chal raha hai par bahar se nahi, to firewall dekho. dig example.com +short domain ka IP batata hai. Agar IP galat ya khaali hai, to problem DNS ki hai, server ki nahi. Common ports yaad rakho: 22 SSH, 80 HTTP, aur 443 HTTPS.

## Lab: Firewall aur Layer by Layer Debug

Ubuntu par firewall ka aasaan tool ufw hai. Lab: sabse pehle apna SSH bachao. sudo ufw allow OpenSSH chalao, phir sudo ufw enable, warna aap SSH se hi bahar ho sakte ho. Ab nginx chalu rakho aur andar se bahar chalo. Ek: ss -tulpn | grep :80, nginx port 80 par sun raha hai? Do: curl localhost, andar se jawab aata hai? Teen: sudo ufw status, list mein 80 hai? Chaar: apne laptop se curl http://SERVER_IP. Ye fail hoga. Ab sudo ufw allow 80/tcp chalao aur chautha kadam dobara karo, is baar chalega. Red Hat family mein firewall firewalld hai, aur uski command firewall-cmd. Wo interfaces aur sources ko zones mein baant-ta hai, aur har zone ke alag rules hote hain. Wahan ek aadat chahiye: --permanent ke saath rule likho, phir --reload karo, warna rule reload ya reboot par chala jaata hai. Use hum agle session, 05B, mein haath se chalayenge. Aur cloud par ek firewall aur hota hai, security group, jo VM ke bahar cloud provider chalata hai.

## Recap aur Bridge

Recap: ip se address aur gateway, ss se ports, static IP, curl aur dig se bahar ki jaanch, aur firewall ke rules. Hamesha ek hi order: andar se bahar. Ab in sabko ek method mein baandhte hain, aur apni pehli health-check script likhte hain. Kahaani mein agla kadam: ek bura din, aur do duty managers.

---

# EPISODE 4: Troubleshooting ka Tareeka aur Health-Check Script

## Ek Bura Din (sirf kahaani)

Aaj Atithi ka bura din hai: guests shikayat kar rahe hain aur teen phone ek saath baj rahe hain. Ek duty manager ghabra kar idhar udhar daudta hai aur jo switch dikhe use dabata hai. Ek aur galti ho jaati hai. Doosra duty manager pehle notebook kholta hai aur likhta hai: kya dikh raha hai, kya badla, kahan se shuru karein. Wo ek baar mein ek hi cheez badalta hai, aur jo kaam aaya use likh leta hai, taaki agli baar kisi aur ko itni der na lage. Wajah pehle doosre ko milti hai. Ab asli naam.

## Ab Asli Naam: 5-Step Troubleshooting Method

Random switch dabana random commands chalana hai, aur notebook incident notes hain, jo baad mein runbook ban jaate hain. Method ke paanch kadam hain. Ek, symptom ko saaf shabdon mein likho: kya ho raha hai, kab se, aur kis par asar hai. "Site down hai" kaafi nahi; "checkout page do baje se 502 de raha hai" kaam ki baat hai. Do, pata karo kya badla: naya deploy, config, traffic, ya koi certificate jo expire ho gaya. Teen, logs aur metrics dekho. Yahan is session ka poora round kaam aata hai: top aur df -h se sehat, systemctl status aur journalctl se service, ss aur curl se network. Chaar, ek hi hypothesis chuno aur ek hi cheez badal kar test karo, ek saath kai cheezein nahi, warna pata nahi chalega kisse theek hua. Paanch, fix ke baad verify karo ki problem sach mein gayi, aur kya hua wo likh lo. Yahi likhi hui baat agli baar ka runbook ban jaati hai. Aur AI assistant yahan madad kar sakta hai: use log ki lines do aur poochho ki inka matlab kya ho sakta hai. Par command chalane se pehle use khud samjho.

## Health-Check Script ka Design

Jo checks aap roz haath se karte ho, unhe ek script mein likh do. Ek health-check script ye dekhegi: disk kitna bhara hai, memory kitni bachi hai, zaroori service chal rahi hai ya nahi, aur port khula hai ya nahi. Output saaf hona chahiye: OK, WARN ya FAIL. Aur exit code bhi, taaki monitoring ya cron ise apne aap samajh sake: sab theek hai to 0, warna non-zero.

## Lab: Pehli Health-Check Script

Lab. Ye script likho:

chmod +x healthcheck.sh karke ./healthcheck.sh chalao. Phir sudo systemctl stop nginx karke dobara chalao, ek FAIL dikhega aur exit code 1 hoga, echo $? se dekho. Aakhir mein nginx ko wapas start kar do. Aap Session 6 mein is script ko Bash ki poori taakat ke saath sudharoge.

## Recap aur Bridge

Recap: CPU, memory, disk, processes, services, logs aur network ki jaanch, aur bure din ke liye paanch kadam ka tareeka. Aur jo roz karo wo script mein daalo. Ab ek Linux server chalana aapko aata hai. Abhi teen cheezein baaki hain: naye disk ko kaam laayak kaise banate hain, yaani partitions, filesystems aur LVM; web server kaise chalate hain, yaani Apache; aur permissions ke upar ki doosri suraksha, yaani SELinux. Ye sab agle session, 05B, mein. Kahaani mein agla kadam: hall ki jagah khatm, ek khaali storeroom, guests ke liye front-of-house, aur ek doosra guard jo chaabi nahi, badge dekhta hai.
