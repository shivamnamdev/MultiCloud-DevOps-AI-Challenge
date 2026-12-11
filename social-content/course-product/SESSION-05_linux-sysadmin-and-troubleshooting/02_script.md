# ✍️ 02: SCRIPT — SESSION-05: Linux SysAdmin & Troubleshooting
### *DevOps with AI: Build, Ship, Fix — Original Hinglish Script (Faceless Production Edition)*
*Rules (technical-first, 2026-12-11): open each episode on a real problem; problem → command → read the output → next step; hands-on lab in every episode; binge bridge. No story or decoder scenes, no analogy beside commands. Terminal outputs in Episodes 2 to 4 were captured on 2026-12-11 in an Ubuntu 24.04 systemd container (long lines trimmed); the incident outputs in Episode 1 are illustrative.*

## 🎯 Production Metadata
- **Script ID:** `DEVOPS-S05`
- **Focus:** Resource monitoring, process lifecycle and states, signals, services (systemd), logs (`journalctl`, `/var/log`, `logrotate`), networking commands, static IP, firewall basics, a troubleshooting method, health-check script
- **Author's notes woven in:** `Linux-Handwritten-Notes.md` sections 7 to 10 (map: `NOTES_INTEGRATION_MAP_LINUX_K8S.md`)
- **Distribution:** Ubuntu is the main line (`ufw`, netplan); the Red Hat family equivalent (`firewalld`, `nmcli`, `nmtui`) is named here and practised in Session 05B
- **Episodes:**
  - Episode 1: Server ki Sehat: CPU, Memory, Disk aur Processes
  - Episode 2: Services aur Logs: systemd, journalctl aur logrotate
  - Episode 3: Network ke Sawaal: IP, Port, Firewall aur DNS
  - Episode 4: Troubleshooting ka Tareeka aur Health-Check Script

---

# 📺 EPISODE 1: Server ki Sehat

### [00:00 – 00:30] Scene 1: Incident
**[VISUAL: A chat message: "Booking API 8 second le raha hai. Normal 200 ms hai." A terminal: `ssh ubuntu@app-server`. A hand hovers over `sudo reboot`; the command is deleted.]**

**(Voiceover):**
Booking API ka response 200 millisecond se 8 second ho gaya hai. Aap server par SSH karte ho. Pehla khayal aata hai: reboot. Mat karo. Reboot se symptom kuch der ke liye jaata hai aur saboot bhi chala jaata hai. Pehle chaar cheezein dekhni hain: CPU, memory, disk, aur kaun sa process. Isi order mein chalte hain.

### [00:30 – 02:00] Scene 2: CPU aur load average
**[VISUAL: Terminal, example output:]**
```text
$ uptime
 09:02:11 up 41 days,  3:17,  2 users,  load average: 7.82, 6.40, 3.10
$ nproc
4
```

**(Voiceover):**
`uptime` ke aakhri teen number load average hain: pichhle 1, 5 aur 15 minute. Load matlab wo tasks jo chal rahe hain ya CPU ka intezaar kar rahe hain, aur Linux isme disk I/O par atke tasks bhi ginta hai. Akela number kuch nahi batata, use `nproc` se milao. Yahan 4 CPU hain aur load 7.82 hai, yaani CPU ki capacity se lagbhag dugna kaam. Ab trend padho: 3.10 se 6.40 se 7.82. Problem purani nahi hai, pichhle pandrah minute mein badhi hai. Matlab sawaal banta hai: pandrah minute pehle kya badla?

**[VISUAL: Terminal, example output, `%Cpu(s)` line highlighted:]**
```text
$ top
%Cpu(s): 91.3 us,  5.1 sy,  0.0 ni,  2.9 id,  0.4 wa
```

**(Voiceover):**
Load high hai, par kyun? `top` ki CPU line dekho. `us` application code hai, `sy` kernel, `id` khaali, aur `wa` disk ka intezaar. Yahan `us` 91 hai: CPU sach mein application ke kaam mein laga hai. Agar load high hota aur `wa` high hota, to CPU nahi, disk dhoondhte. Ek hi load average, do bilkul alag problems.

### [02:00 – 02:45] Scene 3: Memory
**[VISUAL: Terminal, example output, `available` highlighted:]**
```text
$ free -h
               total        used        free      shared  buff/cache   available
Mem:           7.7Gi       5.1Gi       212Mi        98Mi       2.4Gi       2.3Gi
Swap:          2.0Gi          0B       2.0Gi
```

**(Voiceover):**
Naye engineer yahan ghabra jaate hain: free sirf 212 MB! Par Linux khaali RAM ko file cache mein use karta hai, aur zaroorat padne par wapas de deta hai. Dekhne wala column `available` hai: 2.3 GB. Swap zero used hai. Memory problem nahi hai. Agar `available` bahut kam hota aur swap lagataar bhar raha hota, tab memory suspect hoti, aur `journalctl -k` mein "Out of memory: Killed process" dhoondhte.

### [02:45 – 03:30] Scene 4: Disk
**[VISUAL: Terminal, example output:]**
```text
$ df -h /
Filesystem      Size  Used Avail Use% Mounted on
/dev/root        29G   18G   11G  63% /
```

**(Voiceover):**
`df -h` mein root partition 63 percent par hai, theek hai. Do baatein yaad rakho. Ek: 100 percent par applications likh nahi paati aur error aata hai "No space left on device". Do: kabhi jagah khaali dikhti hai phir bhi yahi error aata hai, kyunki inodes khatam ho gaye hote hain, lakhon chhoti files se. Wo `df -i` se dikhta hai. Bhaari folder dhoondhna ho to `sudo du -xh /var | sort -h | tail`.

### [03:30 – 05:45] Scene 5: Process
**[VISUAL: Terminal, example output, top two rows highlighted:]**
```text
$ ps -eo pid,ppid,stat,%cpu,%mem,etime,cmd --sort=-%cpu | head -4
    PID    PPID STAT %CPU %MEM     ELAPSED CMD
  18342    1201 R    187  3.1       14:52 python3 /opt/booking/report_export.py
   1201       1 Ssl   12  6.4  41-03:16:40 python3 /opt/booking/app.py
    912       1 Ss     0  0.1  41-03:17:02 sshd: /usr/sbin/sshd -D
```

**(Voiceover):**
Ab mujrim dhoondhte hain. PID process ka number hai, PPID uske parent ka. Sabse upar `report_export.py`: 187 percent CPU, yaani lagbhag do poore core, aur 14 minute 52 second se chal raha hai. Wahi pandrah minute jo load average ne dikhaye the. Aur uska PPID 1201 hai, yaani use hamari booking app ne hi shuru kiya hai. Kisi ne report export dabaya, aur wo API wale server par hi chal raha hai.

`STAT` column bhi padho. `R` chal raha hai. `S` kisi cheez ka intezaar kar raha hai. `D` disk jaise I/O mein atka hai, aur wo signal par bhi tab tak nahi rukta jab tak I/O lautta nahi. `Z` zombie hai: process khatam ho chuka, parent ne exit status padha nahi. Zombie ko `kill -9` se nahi hata sakte, parent ko theek karna padta hai.

**[VISUAL: `kill 18342`, then `uptime` showing the 1-minute load falling; then a ticket note: "Fix: report export ko alag worker par chalao".]**

**(Voiceover):**
Rokne se pehle pata karo ye kya hai aur rokne se kya tootega. Report dobara ban sakti hai, to `kill 18342`. Ye SIGTERM hai: process saaf-safai karke band ho sakta hai. Na maane tabhi `kill -9`, jo SIGKILL hai aur process ko koi mauka nahi deta. Phir `uptime` dobara: 1 minute wala load girna chahiye, aur API response wapas normal. Incident abhi khatam nahi hua. Asli fix ye hai ki report export API server par chale hi nahi, ya uski CPU limit ho. Wahi aapke handover note ki aakhri line hai.

### [05:45 – 08:45] Scene 6: Lab: CPU Chadhao, Pakdo, Roko
**[VISUAL: Terminal 1 runs `yes > /dev/null &`. Terminal 2 shows `top` with `yes` at ~100% CPU, then `ps -o pid,ppid,stat,cmd -C yes`. User runs `kill -STOP <PID>` (STAT becomes T), `kill -CONT <PID>` (R again), then `kill <PID>`; CPU drops.]**

**(Voiceover):**
Lab. Ek terminal mein `yes > /dev/null &` chalao. Ye ek process background mein CPU khaata rahega. Doosre terminal mein `top` kholo aur `yes` ko sabse upar dekho. Ab `ps -o pid,ppid,stat,cmd -C yes` chalao: PID, PPID aur haalat, teeno ek line mein. Haalat `R` hogi. `kill -STOP PID` chalao aur wahi `ps` dobara dekho, ab `T` hai, process ruka hua hai aur CPU neeche aa gaya. `kill -CONT PID` se wo phir chal padta hai. Aakhir mein `kill PID` se use band karo. Ab aapne ek load ko dekha, pehchana, roka aur khatm kiya. Ye ek mini incident hai. Dhyaan rahe: production par kisi bhi process ko kill karne se pehle pata karo wo kya hai aur uska parent kaun hai.

Is session ka ticket, ATITHI-005. Mrs. Mehta kehti hain: "Kabhi site na khule ya bahut dheemi chale, to aap batao ki kyun, aur ek chhoti jaanch roz chale jo pehle hi bata de." Done when: CPU chadhane wala process R se T se R hokar band ho, zombie ko kill -9 se nahi, parent ko rokne se hataya jaaye, nginx ki toote hue config log se pakdi jaaye, aur health-check script theek par exit zero, kharab par exit one de. Ant mein handover note likhna: asli VM par memory pressure abhi nahi dekha, ye gap likh dena.

### [08:45 – 09:10] Scene 7: Recap aur Bridge
**[VISUAL: A health card: uptime/load · top · free -h · df -h · ps (PID, PPID, STAT) · kill. Then a terminal after reboot: curl returns connection refused.]**

**(Voiceover):**
Recap: `uptime`, `top`, `free` aur `df` se sehat, process, PID aur PPID, process ki haalat, aur signals se control. Ab un programs ki baat jo hamesha chalte rehte hain: services, aur unke logs. Agla sawaal: server reboot hua aur website wapas nahi aayi. Kyun?

---

# 📺 EPISODE 2: Services aur Logs

### [00:00 – 00:35] Scene 1: Reboot ke Baad Website Gayab
**[VISUAL: A ticket: "Raat ko server reboot hua, website band hai." Terminal, real output:]**
```text
$ curl -sS http://localhost
curl: (7) Failed to connect to localhost port 80 after 0 ms: Couldn't connect to server
$ systemctl status nginx --no-pager
○ nginx.service - A high performance web server and a reverse proxy server
     Loaded: loaded (/usr/lib/systemd/system/nginx.service; disabled; preset: enabled)
     Active: inactive (dead)
```

**(Voiceover):**
Raat ko server reboot hua, aur website wapas nahi aayi. `curl` kehta hai port 80 par koi nahi hai. `systemctl status nginx` do baatein batata hai. `Active: inactive`, yaani abhi band. Aur `Loaded` line mein `disabled`, yaani boot par apne aap chalu nahi hoga. Yahi asli wajah hai: kisi ne ise haath se start kiya tha, enable nahi kiya.

### [00:35 – 01:10] Scene 2: systemctl: Start aur Enable
**[VISUAL: Terminal, real output:]**
```text
$ sudo systemctl enable --now nginx
Created symlink /etc/systemd/system/multi-user.target.wants/nginx.service → /usr/lib/systemd/system/nginx.service.
$ systemctl status nginx --no-pager
● nginx.service - A high performance web server and a reverse proxy server
     Loaded: loaded (/usr/lib/systemd/system/nginx.service; enabled; preset: enabled)
     Active: active (running)
```

**(Voiceover):**
`systemd` services ko chalata hai aur `systemctl` usse baat karne ka tareeka hai. `start` abhi chalata hai, `enable` boot par chalne ke liye set karta hai, aur `enable --now` dono ek saath. `stop`, `restart` aur `reload` bhi yahin se. `reload` bina band kiye nayi config padhwata hai, isliye production mein jahan chale, wahi behtar. `systemctl is-enabled` se hamesha confirm karo.

### [01:10 – 01:50] Scene 3: Config Toot Gayi: Test aur Logs
**[VISUAL: Terminal, real output after removing one `;` from nginx.conf:]**
```text
$ sudo nginx -t
[emerg] invalid number of arguments in "worker_processes" directive in /etc/nginx/nginx.conf:3
nginx: configuration file /etc/nginx/nginx.conf test failed
$ sudo systemctl restart nginx
Job for nginx.service failed because the control process exited with error code.
$ journalctl -u nginx -n 4 --no-pager
... nginx.service: Control process exited, code=exited, status=1/FAILURE
... nginx.service: Failed with result 'exit-code'.
```

**(Voiceover):**
Doosra aam case: config mein typo. `nginx -t` file aur line number batata hai. Line 3 likha hai, jabki semicolon line 2 se gaya tha, isliye ek line upar bhi dekho. Restart fail hota hai, aur wajah `journalctl -u nginx` mein hai. Aadat ye rakho: pehle config test, phir restart. Chalte server par bina test ke restart kiya to jo chal raha tha wo bhi band.

### [01:50 – 02:25] Scene 4: journalctl, /var/log aur logrotate
**[VISUAL: Terminal: `journalctl -u nginx -f`, `journalctl -p err --since "1 hour ago"`, `ls /var/log`, then real output:]**
```text
$ grep -E '^(weekly|rotate)' /etc/logrotate.conf
weekly
rotate 4
```

**(Voiceover):**
`journalctl` systemd ka journal padhta hai: `-u` ek service, `-f` live, `-p err` sirf errors, `--since` samay ka filter. `/var/log` mein text files bhi hain, jaise `syslog` aur `auth.log`; Red Hat family mein `messages` aur `secure`. Logs badhte rahe to disk bharti hai, isliye `logrotate` unhe ghumata hai. Yahan `weekly` aur `rotate 4`: har hafte nayi file, chaar purani rakho.

### [02:25 – 05:25] Scene 5: Lab: Service ko Todo aur Theek Karo
**[VISUAL: Remove one `;`, `nginx -t` fails, restart fails, read logs, fix, test, start.]**

**(Voiceover):**
Lab. Pehle config ka backup lo. Phir `/etc/nginx/nginx.conf` mein ek line ke ant ka `;` hatao. `sudo nginx -t`, phir `sudo systemctl restart nginx`, fail hoga. `systemctl status nginx` aur `journalctl -u nginx -n 20` mein wajah padho. Theek karo, `nginx -t` pass karao, restart karo. Aakhir mein `systemctl is-enabled nginx`.

### [05:25 – 05:40] Scene 6: Recap aur Bridge
**[VISUAL: A card: "status → logs → fix → test → reload · enable for boot".]**

**(Voiceover):**
Recap: status, logs, config test, phir restart. `start` aur `enable` alag hain. Ab agla case: service chal rahi hai, par bahar se koi pahunch nahi pa raha.

---

# 📺 EPISODE 3: Network ke Sawaal

### [00:00 – 00:35] Scene 1: Server Par Chalta Hai, Bahar Se Nahi
**[VISUAL: Left terminal on the server, right terminal on a laptop. Real output:]**
```text
server$ curl -sI http://localhost
HTTP/1.1 200 OK
laptop$ curl -sS -m 5 http://172.17.0.2
curl: (28) Connection timed out after 5003 milliseconds
```

**(Voiceover):**
Server ke andar `200 OK`, bahar se timeout. Matlab application theek hai, problem raaste mein hai. Hum andar se bahar chalenge: app, port, firewall, route, DNS. Aur ek farak yaad rakho. Turant `Couldn't connect` aaye to aksar us port par koi sun nahi raha. Der tak atak kar `timed out` aaye to aksar firewall packet gira raha hai.

### [00:35 – 01:00] Scene 2: Port: Kaun Sun Raha Hai?
**[VISUAL: Terminal, real output (process list trimmed):]**
```text
$ sudo ss -tulpn | grep :80
tcp LISTEN 0 511 0.0.0.0:80  0.0.0.0:*  users:(("nginx",pid=301,fd=5),...)
tcp LISTEN 0 511    [::]:80     [::]:*  users:(("nginx",pid=301,fd=6),...)
```

**(Voiceover):**
`ss -tulpn` batata hai kaun sa process kis port par LISTEN kar raha hai. `0.0.0.0:80` matlab har interface par. Agar yahan `127.0.0.1` dikhe, to app sirf isi machine se baat karega, bahar se kabhi nahi, chahe firewall khula ho. Common ports: 22 SSH, 80 HTTP, 443 HTTPS.

### [01:00 – 01:40] Scene 3: Firewall
**[VISUAL: Terminal, real output:]**
```text
$ sudo ufw status
Status: active
$ sudo ufw allow 80/tcp
Rule added
laptop$ curl -sSI -m 5 http://172.17.0.2
HTTP/1.1 200 OK
```

**(Voiceover):**
Firewall chalu hai aur port 80 ki koi rule nahi, isliye packet gir rahe the. `ufw allow 80/tcp`, aur bahar se jawab aa gaya. Ubuntu par enable karne se pehle `ufw allow OpenSSH` zaroor, warna apna SSH band. Red Hat family mein `firewall-cmd` hai: rule `--permanent` ke saath, phir `--reload`. Aur cloud par VM ke bahar ek firewall aur hota hai, security group.

### [01:40 – 02:15] Scene 4: IP, Route aur DNS
**[VISUAL: Terminal, real output:]**
```text
$ ip -brief a
lo      UNKNOWN  127.0.0.1/8 ::1/128
eth0    UP       172.17.0.2/16
$ ip route
default via 172.17.0.1 dev eth0
$ dig example.com +short
104.20.23.154
172.66.147.243
```

**(Voiceover):**
`ip a` interfaces aur IP dikhata hai; dekho `UP` hai ya nahi. `ip route` ki `default via` line gateway hai, bahar jaane ka raasta; wo na ho to server internet tak nahi pahunchega. `dig +short` naam ka IP deta hai. Khaali ya galat jawab matlab DNS ki problem. `ping` se pahunch check hoti hai, par bahut servers ping band rakhte hain.

### [02:15 – 02:55] Scene 5: Static IP
**[VISUAL: `/etc/netplan/01-config.yaml` with `addresses`, `routes`, `nameservers`; `sudo netplan try`. Red Hat: `nmtui`, `nmcli`. A red banner: "Cloud VM par mat badlo".]**

**(Voiceover):**
IP DHCP se milta hai aur badal sakta hai. Local server ko pakka IP dena ho to address, gateway aur DNS chahiye. Ubuntu par `/etc/netplan` ki YAML file, aur `sudo netplan try`, jo connection tootne par purani setting wapas laata hai. Red Hat family mein `nmtui` ya `nmcli`. Ye sirf local VM par karo. Cloud VM ka IP provider deta hai; andar se badla to SSH gaya.

### [02:55 – 05:55] Scene 6: Lab: Layer by Layer Debug
**[VISUAL: Checklist: 1 listening? 2 local curl? 3 firewall? 4 remote curl?]**

**(Voiceover):**
Lab, apni local VM par. Pehle `sudo ufw allow OpenSSH`, phir `sudo ufw enable`. Ab chaar kadam: `ss -tulpn | grep :80`, `curl localhost`, `sudo ufw status`, aur apne laptop se `curl http://SERVER_IP`. Chautha fail hoga. `sudo ufw allow 80/tcp` karo aur dobara chalao.

### [05:55 – 06:10] Scene 7: Recap aur Bridge
**[VISUAL: A card: "app → port → firewall → route → DNS".]**

**(Voiceover):**
Recap: hamesha andar se bahar. `curl`, `ss`, `ufw`, `ip`, `dig`. Ab in sab ko ek method mein baandhte hain aur ek health-check script likhte hain.

---

# 📺 EPISODE 4: Troubleshooting ka Tareeka aur Health-Check Script

### [00:00 – 00:20] Scene 1: Site Down Hai
**[VISUAL: Three messages at once: "Site down hai!!" An engineer restarting random services; the commands scroll uselessly.]**

**(Voiceover):**
"Site down hai." Ghabrahat mein log random services restart karte hain, teen cheezein ek saath badalte hain, aur phir pata nahi chalta kisse theek hua ya aur bigda. Isliye paanch kadam, har incident par.

### [00:20 – 01:00] Scene 2: Paanch Kadam
**[VISUAL: Five steps appearing as a checklist, with the matching commands beside step 3.]**

**(Voiceover):**
Ek, symptom saaf likho: "checkout page do baje se 502 de raha hai", sirf "site down" nahi. Do, kya badla: deploy, config, traffic, ya expire hua certificate. Teen, logs aur metrics: `top`, `df -h`, `systemctl status`, `journalctl`, `ss`, `curl`. Chaar, ek hypothesis, ek badlaav, phir test. Paanch, verify karo aur likho. Wahi note agli baar ka runbook hai. AI assistant se log ka matlab poochh sakte ho, par command samajh kar hi chalao.

### [01:00 – 01:35] Scene 3: Health-Check Script
**[VISUAL: `lab_files/healthcheck.sh` in an editor.]**
```bash
#!/usr/bin/env bash
disk=$(df / --output=pcent | tail -1 | tr -dc '0-9')
if [ "$disk" -ge 90 ]; then echo "FAIL disk ${disk}%"; fail=1; else echo "OK   disk ${disk}%"; fi
if systemctl is-active --quiet nginx; then echo "OK   nginx"; else echo "FAIL nginx"; fail=1; fi
exit ${fail:-0}
```

**(Voiceover):**
Jo check roz haath se karte ho, use script bana do. Pehli line disk ka percent nikalti hai, 90 se upar ho to FAIL. Doosra check: nginx active hai ya nahi. Aur sabse zaroori aakhri line, exit code. Sab theek to 0, warna 1. Insaan output padhta hai; cron aur monitoring exit code padhte hain.

### [01:35 – 04:35] Scene 4: Lab: Script Chalao aur Todo
**[VISUAL: Terminal, real output:]**
```text
$ ./healthcheck.sh; echo $?
OK   disk 10%
OK   nginx
0
$ sudo systemctl stop nginx; ./healthcheck.sh; echo $?
OK   disk 10%
FAIL nginx
1
```

**(Voiceover):**
Lab. Script likho, `chmod +x healthcheck.sh`, aur chalao. Phir nginx rok kar dobara chalao: ek FAIL aur exit code 1. Nginx wapas start karna mat bhoolna. Session 6 mein is script ko Bash ki poori taakat se sudharenge.

### [04:35 – 04:55] Scene 5: Recap aur Bridge
**[VISUAL: A card: "symptom → change → logs → one fix → verify · script it".]**

**(Voiceover):**
Recap: process, service, logs aur network ki jaanch, paanch kadam, aur ek script. Teen cheezein baaki hain: naye disk ko LVM se taiyaar karna, Apache web server, aur SELinux. Wo sab agle session, 05B, mein.

---

# 📎 Student handout: Session 05 command sheet
*Not spoken. Shown on screen at the end, or given as a download.*

| Kaam | Command |
|---|---|
| Load aur uptime | `uptime`, `nproc` |
| Live process board | `top` |
| Memory aur swap | `free -h` |
| Disk, inodes aur bhaari folders | `df -h`, `df -i`, `du -sh *` |
| Processes (PID, PPID) | `ps -ef` |
| Processes (CPU, memory, STAT) | `ps aux` |
| STAT codes | `R` running, `S` sleeping, `D` uninterruptible sleep, `T` stopped, `Z` zombie |
| Process rokna | `kill PID` (SIGTERM), `kill -9 PID` (SIGKILL), `killall name` |
| Service control | `sudo systemctl status/start/stop/restart/reload svc` |
| Boot par chalana | `sudo systemctl enable --now svc`, `systemctl is-enabled svc` |
| Config test | `sudo nginx -t` |
| Journal padhna | `journalctl -u svc -n 50`, `-f`, `-p err`, `--since "1 hour ago"` |
| Log files | `ls /var/log`, `/etc/rsyslog.conf`, `/etc/logrotate.conf` |
| Address aur gateway | `ip a`, `ip route` |
| Sunte hue ports | `ss -tulpn` |
| HTTP aur DNS jaanch | `curl -I URL`, `curl -v URL`, `dig name +short` |
| Static IP (Ubuntu) | `/etc/netplan/*.yaml`, `sudo netplan try` |
| Static IP (Red Hat family) | `nmtui`, ya `nmcli con mod NAME ipv4.method manual ipv4.addresses IP/24 ipv4.gateway GW`, phir `nmcli con up NAME` |
| Firewall (Ubuntu) | `sudo ufw allow OpenSSH`, `sudo ufw enable`, `sudo ufw allow 80/tcp`, `sudo ufw status` |
| Firewall (Red Hat family) | `sudo firewall-cmd --add-service=http --permanent && sudo firewall-cmd --reload` |
