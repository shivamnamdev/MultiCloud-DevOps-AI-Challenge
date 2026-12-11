# 🎙️ 02a: TELEPROMPTER / READ-ALOUD SCRIPT: SESSION-05_linux-sysadmin-and-troubleshooting

*Extracted word-for-word from `02_script.md` by `tools/teleprompter/extract.py` (voiceover prose only; [VISUAL] directives, code fences and metadata removed; markdown stripped). If you edit spoken text, edit the script first, then re-run extraction. `teleprompter/` videos are built from this file.*

**Spoken words:** ~1,763 · **Episodes:** 4

---

# EPISODE 1: Server ki Sehat

## Incident

Booking API ka response 200 millisecond se 8 second ho gaya hai. Aap server par SSH karte ho. Pehla khayal aata hai: reboot. Mat karo. Reboot se symptom kuch der ke liye jaata hai aur saboot bhi chala jaata hai. Pehle chaar cheezein dekhni hain: CPU, memory, disk, aur kaun sa process. Isi order mein chalte hain.

## CPU aur load average

uptime ke aakhri teen number load average hain: pichhle 1, 5 aur 15 minute. Load matlab wo tasks jo chal rahe hain ya CPU ka intezaar kar rahe hain, aur Linux isme disk I/O par atke tasks bhi ginta hai. Akela number kuch nahi batata, use nproc se milao. Yahan 4 CPU hain aur load 7.82 hai, yaani CPU ki capacity se lagbhag dugna kaam. Ab trend padho: 3.10 se 6.40 se 7.82. Problem purani nahi hai, pichhle pandrah minute mein badhi hai. Matlab sawaal banta hai: pandrah minute pehle kya badla?

Load high hai, par kyun? top ki CPU line dekho. us application code hai, sy kernel, id khaali, aur wa disk ka intezaar. Yahan us 91 hai: CPU sach mein application ke kaam mein laga hai. Agar load high hota aur wa high hota, to CPU nahi, disk dhoondhte. Ek hi load average, do bilkul alag problems.

## Memory

Naye engineer yahan ghabra jaate hain: free sirf 212 MB! Par Linux khaali RAM ko file cache mein use karta hai, aur zaroorat padne par wapas de deta hai. Dekhne wala column available hai: 2.3 GB. Swap zero used hai. Memory problem nahi hai. Agar available bahut kam hota aur swap lagataar bhar raha hota, tab memory suspect hoti, aur journalctl -k mein "Out of memory: Killed process" dhoondhte.

## Disk

df -h mein root partition 63 percent par hai, theek hai. Do baatein yaad rakho. Ek: 100 percent par applications likh nahi paati aur error aata hai "No space left on device". Do: kabhi jagah khaali dikhti hai phir bhi yahi error aata hai, kyunki inodes khatam ho gaye hote hain, lakhon chhoti files se. Wo df -i se dikhta hai. Bhaari folder dhoondhna ho to sudo du -xh /var | sort -h | tail.

## Process

Ab mujrim dhoondhte hain. PID process ka number hai, PPID uske parent ka. Sabse upar report_export.py: 187 percent CPU, yaani lagbhag do poore core, aur 14 minute 52 second se chal raha hai. Wahi pandrah minute jo load average ne dikhaye the. Aur uska PPID 1201 hai, yaani use hamari booking app ne hi shuru kiya hai. Kisi ne report export dabaya, aur wo API wale server par hi chal raha hai.

STAT column bhi padho. R chal raha hai. S kisi cheez ka intezaar kar raha hai. D disk jaise I/O mein atka hai, aur wo signal par bhi tab tak nahi rukta jab tak I/O lautta nahi. Z zombie hai: process khatam ho chuka, parent ne exit status padha nahi. Zombie ko kill -9 se nahi hata sakte, parent ko theek karna padta hai.

Rokne se pehle pata karo ye kya hai aur rokne se kya tootega. Report dobara ban sakti hai, to kill 18342. Ye SIGTERM hai: process saaf-safai karke band ho sakta hai. Na maane tabhi kill -9, jo SIGKILL hai aur process ko koi mauka nahi deta. Phir uptime dobara: 1 minute wala load girna chahiye, aur API response wapas normal. Incident abhi khatam nahi hua. Asli fix ye hai ki report export API server par chale hi nahi, ya uski CPU limit ho. Wahi aapke handover note ki aakhri line hai.

## Lab: CPU Chadhao, Pakdo, Roko

Lab. Ek terminal mein yes > /dev/null & chalao. Ye ek process background mein CPU khaata rahega. Doosre terminal mein top kholo aur yes ko sabse upar dekho. Ab ps -o pid,ppid,stat,cmd -C yes chalao: PID, PPID aur haalat, teeno ek line mein. Haalat R hogi. kill -STOP PID chalao aur wahi ps dobara dekho, ab T hai, process ruka hua hai aur CPU neeche aa gaya. kill -CONT PID se wo phir chal padta hai. Aakhir mein kill PID se use band karo. Ab aapne ek load ko dekha, pehchana, roka aur khatm kiya. Ye ek mini incident hai. Dhyaan rahe: production par kisi bhi process ko kill karne se pehle pata karo wo kya hai aur uska parent kaun hai.

Is session ka ticket, ATITHI-005. Mrs. Mehta kehti hain: "Kabhi site na khule ya bahut dheemi chale, to aap batao ki kyun, aur ek chhoti jaanch roz chale jo pehle hi bata de." Done when: CPU chadhane wala process R se T se R hokar band ho, zombie ko kill -9 se nahi, parent ko rokne se hataya jaaye, nginx ki toote hue config log se pakdi jaaye, aur health-check script theek par exit zero, kharab par exit one de. Ant mein handover note likhna: asli VM par memory pressure abhi nahi dekha, ye gap likh dena.

## Recap aur Bridge

Recap: uptime, top, free aur df se sehat, process, PID aur PPID, process ki haalat, aur signals se control. Ab un programs ki baat jo hamesha chalte rehte hain: services, aur unke logs. Agla sawaal: server reboot hua aur website wapas nahi aayi. Kyun?

---

# EPISODE 2: Services aur Logs

## Reboot ke Baad Website Gayab

Raat ko server reboot hua, aur website wapas nahi aayi. curl kehta hai port 80 par koi nahi hai. systemctl status nginx do baatein batata hai. Active: inactive, yaani abhi band. Aur Loaded line mein disabled, yaani boot par apne aap chalu nahi hoga. Yahi asli wajah hai: kisi ne ise haath se start kiya tha, enable nahi kiya.

## systemctl: Start aur Enable

systemd services ko chalata hai aur systemctl usse baat karne ka tareeka hai. start abhi chalata hai, enable boot par chalne ke liye set karta hai, aur enable --now dono ek saath. stop, restart aur reload bhi yahin se. reload bina band kiye nayi config padhwata hai, isliye production mein jahan chale, wahi behtar. systemctl is-enabled se hamesha confirm karo.

## Config Toot Gayi: Test aur Logs

Doosra aam case: config mein typo. nginx -t file aur line number batata hai. Line 3 likha hai, jabki semicolon line 2 se gaya tha, isliye ek line upar bhi dekho. Restart fail hota hai, aur wajah journalctl -u nginx mein hai. Aadat ye rakho: pehle config test, phir restart. Chalte server par bina test ke restart kiya to jo chal raha tha wo bhi band.

## journalctl, /var/log aur logrotate

journalctl systemd ka journal padhta hai: -u ek service, -f live, -p err sirf errors, --since samay ka filter. /var/log mein text files bhi hain, jaise syslog aur auth.log; Red Hat family mein messages aur secure. Logs badhte rahe to disk bharti hai, isliye logrotate unhe ghumata hai. Yahan weekly aur rotate 4: har hafte nayi file, chaar purani rakho.

## Lab: Service ko Todo aur Theek Karo

Lab. Pehle config ka backup lo. Phir /etc/nginx/nginx.conf mein ek line ke ant ka ; hatao. sudo nginx -t, phir sudo systemctl restart nginx, fail hoga. systemctl status nginx aur journalctl -u nginx -n 20 mein wajah padho. Theek karo, nginx -t pass karao, restart karo. Aakhir mein systemctl is-enabled nginx.

## Recap aur Bridge

Recap: status, logs, config test, phir restart. start aur enable alag hain. Ab agla case: service chal rahi hai, par bahar se koi pahunch nahi pa raha.

---

# EPISODE 3: Network ke Sawaal

## Server Par Chalta Hai, Bahar Se Nahi

Server ke andar 200 OK, bahar se timeout. Matlab application theek hai, problem raaste mein hai. Hum andar se bahar chalenge: app, port, firewall, route, DNS. Aur ek farak yaad rakho. Turant Couldn't connect aaye to aksar us port par koi sun nahi raha. Der tak atak kar timed out aaye to aksar firewall packet gira raha hai.

## Port: Kaun Sun Raha Hai?

ss -tulpn batata hai kaun sa process kis port par LISTEN kar raha hai. 0.0.0.0:80 matlab har interface par. Agar yahan 127.0.0.1 dikhe, to app sirf isi machine se baat karega, bahar se kabhi nahi, chahe firewall khula ho. Common ports: 22 SSH, 80 HTTP, 443 HTTPS.

## Firewall

Firewall chalu hai aur port 80 ki koi rule nahi, isliye packet gir rahe the. ufw allow 80/tcp, aur bahar se jawab aa gaya. Ubuntu par enable karne se pehle ufw allow OpenSSH zaroor, warna apna SSH band. Red Hat family mein firewall-cmd hai: rule --permanent ke saath, phir --reload. Aur cloud par VM ke bahar ek firewall aur hota hai, security group.

## IP, Route aur DNS

ip a interfaces aur IP dikhata hai; dekho UP hai ya nahi. ip route ki default via line gateway hai, bahar jaane ka raasta; wo na ho to server internet tak nahi pahunchega. dig +short naam ka IP deta hai. Khaali ya galat jawab matlab DNS ki problem. ping se pahunch check hoti hai, par bahut servers ping band rakhte hain.

## Static IP

IP DHCP se milta hai aur badal sakta hai. Local server ko pakka IP dena ho to address, gateway aur DNS chahiye. Ubuntu par /etc/netplan ki YAML file, aur sudo netplan try, jo connection tootne par purani setting wapas laata hai. Red Hat family mein nmtui ya nmcli. Ye sirf local VM par karo. Cloud VM ka IP provider deta hai; andar se badla to SSH gaya.

## Lab: Layer by Layer Debug

Lab, apni local VM par. Pehle sudo ufw allow OpenSSH, phir sudo ufw enable. Ab chaar kadam: ss -tulpn | grep :80, curl localhost, sudo ufw status, aur apne laptop se curl http://SERVER_IP. Chautha fail hoga. sudo ufw allow 80/tcp karo aur dobara chalao.

## Recap aur Bridge

Recap: hamesha andar se bahar. curl, ss, ufw, ip, dig. Ab in sab ko ek method mein baandhte hain aur ek health-check script likhte hain.

---

# EPISODE 4: Troubleshooting ka Tareeka aur Health-Check Script

## Site Down Hai

"Site down hai." Ghabrahat mein log random services restart karte hain, teen cheezein ek saath badalte hain, aur phir pata nahi chalta kisse theek hua ya aur bigda. Isliye paanch kadam, har incident par.

## Paanch Kadam

Ek, symptom saaf likho: "checkout page do baje se 502 de raha hai", sirf "site down" nahi. Do, kya badla: deploy, config, traffic, ya expire hua certificate. Teen, logs aur metrics: top, df -h, systemctl status, journalctl, ss, curl. Chaar, ek hypothesis, ek badlaav, phir test. Paanch, verify karo aur likho. Wahi note agli baar ka runbook hai. AI assistant se log ka matlab poochh sakte ho, par command samajh kar hi chalao.

## Health-Check Script

Jo check roz haath se karte ho, use script bana do. Pehli line disk ka percent nikalti hai, 90 se upar ho to FAIL. Doosra check: nginx active hai ya nahi. Aur sabse zaroori aakhri line, exit code. Sab theek to 0, warna 1. Insaan output padhta hai; cron aur monitoring exit code padhte hain.

## Lab: Script Chalao aur Todo

Lab. Script likho, chmod +x healthcheck.sh, aur chalao. Phir nginx rok kar dobara chalao: ek FAIL aur exit code 1. Nginx wapas start karna mat bhoolna. Session 6 mein is script ko Bash ki poori taakat se sudharenge.

## Recap aur Bridge

Recap: process, service, logs aur network ki jaanch, paanch kadam, aur ek script. Teen cheezein baaki hain: naye disk ko LVM se taiyaar karna, Apache web server, aur SELinux. Wo sab agle session, 05B, mein.
