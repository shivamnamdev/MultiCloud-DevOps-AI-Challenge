# ✍️ 02: SCRIPT — SESSION-06: Bash Scripting
### *DevOps with AI: Build, Ship, Fix — Original Hinglish Script (Faceless Production Edition)*
*Rules (technical-first, 2026-12-11): open each episode on a real problem; problem → command → read the output → next step; hands-on lab in every episode; binge bridge. No story or decoder scenes, no analogy beside commands. Outputs come from the tested runs recorded in `03_lab_guide.md` (Ubuntu practice container; scripts in `lab_files/`).*

## 🎯 Production Metadata
- **Script ID:** `DEVOPS-S06`
- **Focus:** Shebang, variables, quoting, arguments, command substitution, conditions (`if`, `case`), loops (`for`, `while`), functions, safe mode (`set -euo pipefail`, `trap`), exit codes, cron, a backup script
- **Lab project:** the booking website folder `atithi-booking` from Session 16 is used as the thing to protect and back up. If students have not reached Session 16 yet, any folder with a few files works.
- **Builds on:** the `healthcheck.sh` written in Session 05, which is improved here.
- **Episodes:**
  - Episode 1: Pehli Script: Shebang, Variables aur Arguments
  - Episode 2: Faisle aur Doharav: if, case, for, while
  - Episode 3: Safe Script: Functions, set -euo pipefail aur trap
  - Episode 4: cron aur Booking Site ka Backup

---

# 📺 EPISODE 1: Pehli Script

### [00:00 – 00:20] Scene 1: Wahi Paanch Commands, Roz
**[VISUAL: A shell history with the same five commands repeated over several days; on one day `df -h` is missing, and the next morning an alert: "disk full".]**

**(Voiceover):**
Har subah wahi paanch commands: `uptime`, `free -h`, `df -h`, `systemctl is-active`, `journalctl`. Ek din `df` chhoot gayi, aur usi din disk bhar gayi. Jo kaam baar baar haath se karte ho, use ek file mein likh do. Wahi bash script hai.

### [00:20 – 01:05] Scene 2: Shebang, Chalana aur Variables
**[VISUAL: `hello.sh`; terminal, real output; a red cross on `name = "Asha"`.]**
```text
$ chmod u+x hello.sh && ./hello.sh
Hello Asha
Single: Hello $name
$ ./bad.sh
bad.sh: line 2: name: command not found
Hello
```

**(Voiceover):**
Pehli line shebang: `#!/usr/bin/env bash`, jo batati hai file ko bash chalayega. `chmod u+x`, phir `./hello.sh`. Variable `name="Asha"`, aur `=` ke aas paas space nahi. Space diya to bash `name` ko command samajhta hai, wahi error neeche dikh raha hai. Output mein doosra farq: double quotes mein `$name` ki value aati hai, single quotes mein jo likha wahi. Aur variable hamesha double quotes mein, `"$name"`. Folder ka naam `booking site` ho aur quotes na ho, to bash use do alag naam samajhta hai.

### [01:05 – 01:35] Scene 3: Arguments, Command ka Output aur Input
**[VISUAL: Terminal, real output.]**
```text
$ ./greet.sh Asha 25
script=./greet.sh first=Asha second=25 count=2 all=Asha 25
today=2026-11-18 old-style=2026-11-18 nested=inner 2026
Name: Bimal
read gave: Bimal
```

**(Voiceover):**
Script ko bahar se value dene ke liye arguments. `$0` script ka naam, `$1` pehla, `$2` doosra, `$#` ginti, `$@` sab. Command ka output variable mein chahiye to `$( )`: `today=$(date +%F)`. Purane scripts mein backticks dikhenge, kaam wahi hai, par `$( )` padhne mein saaf hai aur ek ke andar doosra aa sakta hai. Insaan se poochna ho to `read -p`.

### [01:35 – 02:15] Scene 4: Redirect aur Pipe
**[VISUAL: Terminal, one idea per line: `>`, `>>`, `2>`, `> out.txt 2>&1`, `| wc -l`, `> /dev/null`.]**

**(Voiceover):**
Output do raaston se aata hai: normal output aur errors. `>` file mein likhta hai aur purana mita deta hai. `>>` aakhir mein jodta hai, log file ke liye yahi. `2>` sirf errors. `> out.txt 2>&1` dono ek file mein. `|` ek command ka output doosri ko deta hai, jaise `ls | wc -l`. Aur `/dev/null` mein bheja output phenk diya jaata hai. Cron wale episode mein `>> log 2>&1` isi se banega.

### [02:15 – 04:45] Scene 5: Lab: Server ki Report Script
**[VISUAL: `info.sh` in the editor, then the real output with a folder argument.]**
```bash
#!/usr/bin/env bash
host=$(hostname)
user=$(whoami)
today=$(date +%F)
echo "Host: $host | User: $user | Date: $today"
df -h / | tail -1
du -sh "$1"
```
```text
$ ./info.sh "booking site"
Host: atithi-web1 | User: ubuntu | Date: 2026-11-18
overlay         453G   27G  403G   7% /
4.0K    booking site
```

**(Voiceover):**
Lab. Ye `info.sh` likho, `chmod u+x` karo aur ek folder ke naam ke saath chalao. Output mein host, user, tareekh, root disk, aur us folder ka size. `"$1"` quotes mein hai, isliye space wala naam bhi chala. Ab bina argument chalao: `du: invalid zero-length file name`. Script ne poochha hi nahi ki argument mila ya nahi. Iska ilaaj Episode 3 mein.

Is session ka ticket, ATITHI-006. Mrs. Mehta kehti hain: "Roz ke kaam mujhe haath se na karne padein. Raat ko backup apne aap bane, par ek galat backup mere achhe backup ko mita na de." Done when: script pehle failure par ruke, backup ka tar listing sahi file dikhaye, cron se backup chale aur uska log mile, aur do run ek saath na chalein. Ant mein handover note likhna: cron ka environment alag hota hai, ye zaroor likhna.

### [04:45 – 05:00] Scene 6: Recap aur Bridge
**[VISUAL: A card: "#! · var=value · \"$var\" · $1 $@ $# · $(cmd) · > >> 2>&1".]**

**(Voiceover):**
Recap: shebang, variables, quotes, arguments, command substitution aur redirect. Abhi script har haal mein ek hi raasta chalti hai. Agle episode mein use faisle lena sikhate hain.

---

# 📺 EPISODE 2: Faisle aur Doharav

### [00:00 – 00:25] Scene 1: Folder Tha Hi Nahi
**[VISUAL: `tar -czf archive.tar.gz records/` with `records/` missing; the script carries on to "Backup done".]**

**(Voiceover):**
Script ne likha "Backup done", par jis folder ka backup lena tha wo tha hi nahi. Script ne poochha hi nahi. Achhi script pehle jaanchti hai: file hai? server jawab de raha hai? disk mein jagah hai? Iske liye conditions, aur kai cheezon par wahi jaanch chalane ke liye loops.

### [00:25 – 01:15] Scene 2: if, test aur case
**[VISUAL: An `if [ -f "$file" ]` block with flags; a `case` block with `start)`, `stop)`, `*)`; then a real trap.]**
```text
$ [[ 95 > 100 ]] && echo true
true
$ [ "$disk" -gt abc ]
[: abc: integer expression expected
```

**(Voiceover):**
`if [ condition ]; then ... fi`, aur brackets ke andar spaces zaroori, kyunki `[` khud ek command hai. `-f` file, `-d` folder, `-z` khaali string. Numbers ke liye `-eq`, `-gt`, `-lt`; strings ke liye `==`. Output dekho: `95 > 100` sach nikla, kyunki `>` text ki tarah tulna karta hai aur "95", "100" ke baad aata hai. Disk percent jaanchte waqt ye galti alert ko ulta kar degi. Numbers ke liye `-gt`. Aur jab kai raaste hon, jaise `start`, `stop`, `restart`, to `case`, har raaste ke ant mein `;;`, aur `*)` default.

### [01:15 – 01:50] Scene 3: for aur while
**[VISUAL: `for f in *.log`, `for i in {1..5}`, `while read -r line; do ...; done < list.txt`. A warning: "ssh ke saath -n".]**

**(Voiceover):**
`for f in *.log` har log file par ek ek baar. `for i in {1..5}` ginti ke liye. File ki har line par kaam ho to `while read -r line` aur `done < list.txt`; `-r` backslash ko jaisa hai waisa rakhta hai. Ek jaal: loop ke andar `ssh` chalaoge to wo baaki lines khud padh leta hai aur loop pehle server ke baad khatam. `ssh -n` lagao.

### [01:50 – 02:25] Scene 4: &&, || aur Double Bracket
**[VISUAL: `mkdir releases && cd releases`; `ping -c1 8.8.8.8 || echo "no network"`; `[[ $name == a* ]]`.]**

**(Voiceover):**
`&&`: pehli command safal ho tabhi doosri. `||`: pehli fail ho tabhi doosri. Chhoti baat ke liye theek, lambi ho to saaf `if` likho. `[[ ]]` bash ka apna test hai: pattern milata hai, jaise `[[ $name == a* ]]`, quotes ki chinta kam, aur andar `&&` chalta hai. Script sirf bash par chalni hai to `[[ ]]`, har shell par to `[ ]`.

### [02:25 – 04:55] Scene 5: Lab: Servers ka Roll Call
**[VISUAL: `servers.txt`, `rollcall.sh`, then real output.]**
```bash
#!/usr/bin/env bash
down=0
while read -r host; do
  if ping -c1 -W1 "$host" >/dev/null 2>&1; then
    echo "UP   $host"
  else
    echo "DOWN $host"
    down=$((down + 1))
  fi
done < servers.txt
echo "Not answering: $down"
```
```text
$ ./rollcall.sh
UP   localhost
UP   8.8.8.8
DOWN not-a-server.invalid
Not answering: 1
```

**(Voiceover):**
Lab. `servers.txt` mein teen naam: `localhost`, `8.8.8.8`, aur ek jhootha. Script har line par ping karti hai. `>/dev/null 2>&1` se ping ka apna output chhup jaata hai, sirf humara UP ya DOWN dikhta hai. `$((down + 1))` ginti badhata hai. Output padhne mein dhyaan: kuch servers ping ka jawab dete hi nahi, to DOWN ka matlab "ping ka jawab nahi", server band hai ye pakka nahi.

### [04:55 – 05:10] Scene 6: Recap aur Bridge
**[VISUAL: A card: "if / case · -f -d -z · -gt vs == · for · while read -r · && ||".]**

**(Voiceover):**
Recap: conditions aur loops. Ek sawaal baaki hai: beech ka koi kadam fail ho jaaye, to kya script aage chalti rahegi? Agle episode mein, aur jawab achha nahi hai.

---

# 📺 EPISODE 3: Safe Script

### [00:00 – 00:25] Scene 1: Fail Hua, Phir Bhi Purana Release Hata Diya
**[VISUAL: Terminal, real output; the third line turns red.]**
```text
$ ./release_unsafe.sh ; echo exit=$?
1 copy new site files
2 check them
3 remove the old release
(old release removed)
exit=0
```

**(Voiceover):**
Teen kadam: nayi files copy karo, jaancho, purana release hatao. Pehle do fail ho gaye, kyunki source folder tha hi nahi. Phir bhi teesra chala, purana release gaya, aur exit code 0, yaani "sab theek". Bash apne aap error par rukta nahi. Isliye har script safe mode mein.

### [00:25 – 01:15] Scene 2: set -euo pipefail, Exit Code aur trap
**[VISUAL: Terminal, real results: the safe version stops; `unbound variable`; pipefail 0 vs 1.]**
```text
$ ./release_safe.sh ; echo exit=$?
1 copy new site files
exit=1
DIR: unbound variable
no pipefail: 0     pipefail: 1
$ ./trapdemo.sh fail
working
cleanup ran (exit code 1)
```

**(Voiceover):**
`set -euo pipefail`. `-e`: command fail to script ruko; ab pehle kadam par hi ruk gayi. `-u`: jo variable bana hi nahi use chhua to error. Ye `rm -rf "$DIR/"` ko khaali `DIR` ke saath root par chalne se rokta hai. `pipefail`: pipe ka koi bhi hissa fail to poora pipe fail. Exit code `$?` mein, 0 matlab theek. `-e` ki seema bhi jaano: `if` ya `||` ke andar fail hone wali command script ko nahi rokti. Aur `trap '...' EXIT` har haal mein chalta hai, safal ho ya fail, safai ke liye yahi jagah.

### [01:15 – 01:55] Scene 3: Functions
**[VISUAL: `log()`, `check_disk()` with `local`, `main "$@"`; the capture trap and its fix.]**
```bash
log() { echo "[$(date +%T)] $*" >&2; }
check_disk() { log "checking"; echo 42; }
pct=$(check_disk)
```

**(Voiceover):**
Jo block baar baar likhna pade, use function banao. Arguments yahan bhi `$1`, `$2`. `local` variable ko function ke andar rakhta hai. `return` sirf status code deta hai; text chahiye to `echo` karo aur `$( )` se pakdo. Isi mein jaal hai: `log` stdout par likhe to `pct` mein log ki line aur number dono aa jaate hain. Isliye `log` ko `>&2` par bhejo. Aur badi script mein sab kuch `main()` mein, neeche `main "$@"`.

### [01:55 – 02:30] Scene 4: Debugging: bash -n, bash -x aur shellcheck
**[VISUAL: Terminal, real results.]**
```text
$ bash -n syntax_bad.sh
syntax_bad.sh: line 4: syntax error: unexpected end of file
$ bash -x hello.sh
+ name=Asha
$ shellcheck sloppy.sh
SC2086 ... quote $file
SC2154 ... x is referenced but not assigned
```

**(Voiceover):**
`bash -n` script chalaye bina syntax jaanchta hai. `bash -x` har command ko `+` ke saath dikhata hai, variable ki asli value bhi. Sirf kuch lines trace karni hon to `set -x` aur `set +x`. `shellcheck` script padh kar galtiyan batata hai, yahan bina quotes wala `$file` aur kabhi na bana `x`. `sudo apt install shellcheck`, aur har nayi script par ek baar chalao.

### [02:30 – 05:00] Scene 5: Lab: Health-Check Script ko Sudharo
**[VISUAL: The improved `healthcheck.sh`, then real results.]**
```bash
#!/usr/bin/env bash
set -euo pipefail

log()   { echo "[$(date +%T)] $*"; }
usage() { echo "Usage: $0 <service> [disk-limit-percent]"; exit 1; }

[ $# -ge 1 ] || usage
service="$1"
limit="${2:-90}"
fail=0

disk=$(df / --output=pcent | tail -1 | tr -dc '0-9')
if [ "$disk" -ge "$limit" ]; then log "FAIL disk ${disk}%"; fail=1; else log "OK   disk ${disk}%"; fi

if systemctl is-active --quiet "$service"; then log "OK   $service"; else log "FAIL $service"; fail=1; fi

exit "$fail"
```
```text
$ ./healthcheck.sh nginx      # OK disk 7%, OK nginx      exit=0
$ ./healthcheck.sh nginx 1    # FAIL disk 7%, OK nginx    exit=1
$ ./healthcheck.sh nosuch     # OK disk 7%, FAIL nosuch   exit=1
```

**(Voiceover):**
Lab. Session 5 wali `healthcheck.sh` ko aisa banao. Bina argument chalao: usage message, jo Episode 1 wali dikkat ka ilaaj hai. `${2:-90}` matlab doosra argument mila to wo, warna 90. Teen runs dekho: sab theek par 0; limit 1 percent do to disk FAIL aur 1; galat service par FAIL aur 1. Insaan messages padhta hai, cron aur monitoring exit code. Phir `shellcheck` se pass karao.

### [05:00 – 05:15] Scene 6: Recap aur Bridge
**[VISUAL: A card: "set -euo pipefail · trap · functions · ${var:-default} · exit codes · shellcheck". Then a clock at 02:00.]**

**(Voiceover):**
Recap: safe mode, trap, functions, debugging aur exit codes. Script bharosemand ho gayi, par chalti tabhi hai jab aap chalao. Backup raat do baje chahiye. Agle episode mein cron.

---

# 📺 EPISODE 4: cron aur Backup

### [00:00 – 00:20] Scene 1: Backup Kab Liya Tha?
**[VISUAL: A deleted folder. A chat: "Last backup?" Reply: "Shayad pichhle hafte..."]**

**(Voiceover):**
Booking site ki files delete ho gayi. Sawaal: aakhri backup kab ka hai? Jawab: "shayad pichhle hafte". Haath se hone wala backup bhool jaata hai. Raat do baje, apne aap, jaancha hua, aur log ke saath, ye is episode ka kaam hai.

### [00:20 – 00:55] Scene 2: cron ka Syntax
**[VISUAL: Five fields labelled minute, hour, day of month, month, day of week.]**
```text
0 2 * * *      roz 02:00
*/15 * * * *   har 15 minute
0 9 * * 1      somvaar 09:00
```

**(Voiceover):**
cron wo service hai jo tay time par commands chalati hai, aap logged in ho ya na ho. `crontab -e` se likho, `crontab -l` se dekho. Paanch khaane: minute, ghanta, mahine ka din, mahina, hafte ka din; `*` matlab har. Sabse zaroori baat: cron ka environment bahut chhota hai. Aapka PATH wahan nahi hai. Poora path likho, aur output log mein bhejo: `>> backup.log 2>&1`.

### [00:55 – 03:25] Scene 3: Lab: Backup Script
**[VISUAL: `backup.sh`, then real output.]**
```bash
#!/usr/bin/env bash
set -euo pipefail
src="${1:?usage: backup.sh <folder>}"
dest="/tmp/backups"
mkdir -p "$dest"
file="$dest/backup-$(date +%Y%m%d-%H%M).tar.gz"
tar -czf "$file" -C "$src" .
tar -tzf "$file" >/dev/null
find "$dest" -name 'backup-*.tar.gz' -mtime +7 -delete
echo "$(date +%T) OK $file"
```
```text
$ ./backup.sh ~/atithi-booking
20:30:51 OK /tmp/backups/backup-20261118-2030.tar.gz
```

**(Voiceover):**
Lab. Script paanch kaam karti hai. Source argument nahi mila to usage ke saath ruk jaati hai. Archive ke naam mein tareekh aur samay. `tar -tzf` se jaanch ki archive padhi ja sakti hai. `find -mtime +7 -delete` se purane backups saaf. Aur ek log line. Chalao, aur `tar -tzf` se list khud bhi dekho. `/tmp` sirf practice ke liye; asli backup doosri disk ya cloud storage par, kyunki disk gayi to data aur backup dono gaye.

### [03:25 – 04:05] Scene 4: Galat Backup, Achhe Backup Par
**[VISUAL: Terminal, real result: file size drops from 211 bytes to 20 bytes, and `tar -tzf` still exits 0.]**
```text
pehle:        211 bytes
failed run:    20 bytes     tar -tzf  exit=0
```

**(Voiceover):**
Ye humne test mein pakda. Usi minute mein script dobara chali aur source galat tha. `tar` fail hua, par jaate jaate usi naam wali achhi file ko 20 byte ka khaali archive bana gaya. Aur `tar -tzf` use theek maanta hai. Ilaaj `backup2.sh` mein: pehle `file.part` banao, jaancho ki andar kam se kam ek entry hai, tabhi `mv` se asli naam do, aur `trap` se adhoori file hatao. Iske baad failed run se achha backup 211 bytes hi raha.

### [04:05 – 06:35] Scene 5: Lab: cron par Chadhao
**[VISUAL: `crontab -e` with a two-minute test line; the log; `syslog` lines.]**
```text
*/2 * * * * /home/ubuntu/backup.sh /home/ubuntu/atithi-booking >> /tmp/backup.log 2>&1
$ grep CRON /var/log/syslog | tail -1
CRON[723]: (ubuntu) CMD (/home/ubuntu/backup.sh ...)
```

**(Voiceover):**
Test ke liye har do minute wali line, apne poore path ke saath. Thodi der mein `backup.log` dekho. Phir `syslog` ya `journalctl -u cron`: cron ne command uthayi ya nahi, yahin pata chalta hai. Red Hat family mein service `crond` aur log `/var/log/cron`. Test ke baad ye line hata do, warna folder bharta jaayega.

### [06:35 – 07:15] Scene 6: cron Gadbad Kare to
**[VISUAL: A crontab that did not work; `PATH=` and `SHELL=/bin/bash` at the top; `\%F`; `flock`.]**

**(Voiceover):**
Haath se chalta hai, cron se nahi? Teen aam wajah. Relative path: cron ka working folder alag hai, to `./data.txt` nahi milega. PATH: crontab ke upar `PATH=` aur `SHELL=/bin/bash` likho. Percent: crontab line mein `%` ka matlab nayi line hai, to `\%F` likho, ya date script ke andar rakho. Chauthi dikkat: pichhla run chal hi raha ho aur naya shuru ho jaaye. `flock -n /tmp/backup.lock` lagao; humare test mein doosra run turant exit 1 ke saath lautaa.

### [07:15 – 07:35] Scene 7: Recap aur Bridge
**[VISUAL: A card: "5 fields · full paths · log output · verify, then mv · flock". Then a long bash script full of `jq` and nested quotes.]**

**(Voiceover):**
Recap: bash script likhi, safe banayi, aur cron par chadhayi. Par jab JSON padhna ho, cloud API se baat karni ho, ya logic bada ho jaaye, to bash mushkil ho jaata hai. Agle session mein Python aur boto3.

---

# 📎 Student handout: Session 06 cheat sheet
*Not spoken. Shown on screen at the end, or given as a download.*

| Cheez | Likhne ka tareeka |
|---|---|
| Shebang | `#!/usr/bin/env bash` |
| Chalana | `chmod u+x file.sh`, `./file.sh` |
| Variable | `name="Asha"`, padhna: `"$name"` |
| Arguments | `$1 $2`, `$#` ginti, `$@` sab, `$0` script ka naam |
| Command ka output | `today=$(date +%F)` |
| Input | `read -p "Name: " name` |
| Default / zaroori value | `${2:-90}`, `${1:?usage}` |
| File / folder jaanch | `[ -f file ]`, `[ -d dir ]`, `[ -z "$s" ]` |
| Number tulna | `-eq -ne -gt -ge -lt -le` |
| String tulna | `==`, `!=` |
| Loop | `for f in *.log; do ...; done`, `while read -r line; do ...; done < file` |
| Safe mode | `set -euo pipefail` |
| Safai | `trap 'cleanup' EXIT` |
| Exit code | `exit 0` theek, `exit 1` galti, `echo $?` dekhne ke liye |
| Function | `name() { ...; }`, `local var=...`, `main "$@"` |
| Debug | `bash -n`, `bash -x`, `shellcheck` |
| cron | `crontab -e`, `crontab -l`; `m h dom mon dow command` |
| cron ke liye | poora path, `>> log 2>&1`, `\%`, `flock -n` |
| Backup | `tar -czf out.tar.gz -C src .`, `tar -tzf out.tar.gz`, `find dir -mtime +7 -delete` |
