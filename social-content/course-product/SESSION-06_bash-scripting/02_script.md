# ✍️ 02: SCRIPT — SESSION-06: Bash Scripting
### *DevOps with AI: Build, Ship, Fix — Original Hinglish Script (Faceless Production Edition)*
*Rules: 3s visual hook + promise + course story (Atithi Hotels) + hands-on lab in every episode + binge bridge. Topic map: `SYLLABUS_BLUEPRINT.md` (original wording). Story words: `ANALOGY_STORY.md` (version 2). Story scenes use story words only; real names come in a separate "Ab asli naam" scene; teaching and lab scenes use real names only.*

## 🎯 Production Metadata
- **Script ID:** `DEVOPS-S06`
- **Story version:** v2 (2026-12-03). Linux module roll-out.
- **Focus:** Shebang, variables, quoting, arguments, command substitution, conditions (`if`, `case`), loops (`for`, `while`), functions, safe mode (`set -euo pipefail`, `trap`), exit codes, cron, a backup script
- **Story position:** Zoom level 1, inside one hall. Duty manager roz instruction desk par wahi baatein bolta hai; ab wo ek likhi hui parchi ban jaati hai, aur deewar par ek timetable lagta hai.
- **Story words introduced:** likhi hui parchi (script), "agar ye ho to" aur "har ek ke liye dohrao" (conditions aur loops), deewar ka timetable (cron), alag storeroom mein copy (backup on a different disk). Instruction desk (shell) Session 3 se.
- **Lab project:** the booking website folder `atithi-booking` from Session 16 is used as the thing to protect and back up. If students have not reached Session 16 yet, any folder with a few files works.
- **Builds on:** the `healthcheck.sh` written in Session 05, which is improved here.
- **Episodes:**
  - Episode 1: Pehli Script: Shebang, Variables aur Arguments
  - Episode 2: Faisle aur Doharav: if, case, for, while
  - Episode 3: Safe Script: Functions, set -euo pipefail aur trap
  - Episode 4: cron aur Booking Site ka Backup

---

# 📺 EPISODE 1: Pehli Script

### [00:00 – 01:20] Scene 1: Wahi Paanch Baatein, Roz (sirf kahaani)
**[VISUAL: The duty manager at the hall's instruction desk each morning, saying the same five instructions aloud. A calendar flips: Mon, Tue, Wed. On Thursday one instruction is forgotten and a gap appears in the round. Then the duty manager writes the five on a slip and hands it over; the desk follows the slip line by line. Small icons on the slip: "agar ye ho to...", "har ek ke liye dohrao". On the wall, an empty timetable board.]**

**(Voiceover):**
Pichhle do sessions mein duty manager ka round seekha: kaam kitna hai, desks kitni bhari hain, jagah kitni bachi hai, department chal raha hai ya nahi, aur logbook mein kya likha hai. Duty manager roz subah instruction desk par jaakar wahi paanch baatein bolta hai. Kisi din ek bhool gaya, to round adhoora reh gaya, aur kisi ko pata bhi nahi chala. Ab socho wo ye paanch baatein ek parchi par likh de, aur desk parchi padh kar ek ek line poori kare. Parchi sirf seedhi line mein nahi chalti. Usme likha ja sakta hai, "agar ye ho to wo karo", aur "list ke har naam ke liye ye dohrao". Aur ek din aisa bhi aayega jab parchi raat ko chalni hai, jab aap so rahe ho. Uske liye deewar par ek timetable lagega. Ab asli naam.

### [01:20 – 02:25] Scene 2: Ab Asli Naam: Shell, Script aur cron
**[VISUAL: A decoder card: instruction desk → shell (bash); the written slip → a bash script (a file of commands); "agar ye ho to..." → conditions (`if`, `case`); "har ek ke liye dohrao" → loops (`for`, `while`); the timetable on the wall → cron (Episode 4). Then a file `round.sh` with five commands: `uptime`, `free -h`, `df -h /`, `systemctl is-active nginx`, `journalctl -p err -n 5`.]**

**(Voiceover):**
Instruction desk shell hai, aur is course mein wo bash hai. Parchi bash script hai: ek file jisme commands likhi hain, aur wo ek ke baad ek chal jaati hain. "Agar ye ho to" conditions hain, jaise `if` aur `case`, aur "har ek ke liye dohrao" loops hain, jaise `for` aur `while`. Inhi se ek seedhi list ek chhota program ban jaati hai. Aur deewar ka timetable cron hai, jo Episode 4 mein aayega. Session 5 ke round ki paanch commands, `uptime`, `free -h`, `df -h`, `systemctl is-active` aur `journalctl`, ek file mein likh do, aur wo aapki pehli script hai. Is episode mein: shebang, variables, arguments, aur output kahan jaata hai.

### [02:25 – 03:45] Scene 3: Shebang, Chalana aur Variables
**[VISUAL: A file `hello.sh` with the first line `#!/usr/bin/env bash` highlighted. Terminal: `chmod u+x hello.sh`, `./hello.sh`. Then two variable lines: `name="Asha"` and `echo "Hello $name"`, with a red cross on `name = "Asha"`. Quote types compared: double quotes expand, single quotes do not.]**

**(Voiceover):**
Script ki pehli line shebang hoti hai: `#!/usr/bin/env bash`. Ye batati hai ki is file ko kaun sa program chalayega: bash. Phir wahi cheez jo Session 4 mein seekhi thi: script par execute ka haq do, `chmod u+x hello.sh`, aur chalao `./hello.sh`. Variable ek naam wala dabba hai. `name="Asha"` mein `=` ke dono taraf space nahi hota. Space daala to bash socha ki `name` koi command hai. Dabba kholne ke liye `$name`. Double quotes ke andar dabba khul jaata hai, single quotes mein nahi, wahan jo likha hai wahi print hota hai. Aur ek aadat abhi se: variable ko hamesha double quotes mein likho, `"$name"`. Warna agar uski value mein space ho, jaise ek folder ka naam `booking site`, to bash use do tukdon mein tod deta hai aur command galat chal jaati hai.

### [03:45 – 05:05] Scene 4: Arguments, Output aur Input
**[VISUAL: `./greet.sh Asha 25` with a diagram: `$0` = script name, `$1` = Asha, `$2` = 25, `$#` = 2, `$@` = all. Then `today=$(date +%F)`. Then a prompt: `read -p "Name: " name`. A card: "backtick `date` = old style, `$( )` = use this".]**

**(Voiceover):**
Script ko bahar se kuch dena ho to arguments. `./greet.sh Asha 25` mein `$0` script ka apna naam hai, `$1` Asha, `$2` 25. `$#` batata hai kitne arguments aaye, aur `$@` sabhi arguments ek saath. Kisi command ka jawab dabbe mein rakhna ho to `$( )` lagao: `today=$(date +%F)` aaj ki tareekh ek variable mein rakh deta hai. Purane scripts mein aap ulte quote, yaani backticks, bhi dekhoge, wahi kaam karte hain, par `$( )` padhna aasaan hai aur uske andar `$( )` bhi aa sakta hai. Aur agar script chalate waqt insaan se kuch poochna ho to `read -p "Name: " name`. In teen cheezon, argument, command ka output aur input, se ek hi script alag alag kaam ke liye chal jaati hai. Har baar usse badalna nahi padta.

### [05:05 – 06:40] Scene 5: Jawab ka Raasta: Redirect aur Pipe
**[VISUAL: Terminal, one idea per line: `ls > list.txt`, `echo "entry" >> log.txt`, `grep ERROR app.log 2> errors.txt`, `./run.sh > out.txt 2>&1`, `ls | wc -l`, `./noisy.sh > /dev/null`. A drain labelled `/dev/null`.]**

**(Voiceover):**
Script jo bhi kare, uska jawab kahin na kahin jaata hai, aur ye raaste samajhna zaroori hai. Normal jawab ek raaste se aata hai, aur galtiyan ek alag raaste se, jise error stream kehte hain. `>` jawab ko ek file mein likhta hai, aur purani file mita deta hai. `>>` purani file ke aakhir mein jodta hai, jo log file ke liye sahi hai. Galtiyon ko alag file mein bhejna ho to `2>`. Aur `> out.txt 2>&1` ka matlab hai: normal jawab bhi aur galtiyan bhi, dono ek hi file mein. Pipe, yaani `|`, jo Session 3 mein dekha tha, ek command ka jawab seedha doosri command ko haath mein de deta hai: `ls | wc -l` folder ki files ginta hai. Aur `/dev/null` ek nali hai jisme jo bhi dalo gayab ho jaata hai. Cron wale episode mein `>> log 2>&1` isi ka seedha upyog hoga: script ka har jawab, galtiyon ke saath, ek log file mein.

### [06:40 – 10:40] Scene 6: Lab: Server ki Report Script
**[VISUAL: `info.sh` in an editor; terminal prints one line with hostname, user and date, then the disk line. Then the same script run with a folder argument and a size line appears.]**

**(Voiceover):**
Lab. Ye script likho aur `info.sh` naam se save karo:

Is session ka ticket, ATITHI-006. Mrs. Mehta kehti hain: "Roz ke kaam mujhe haath se na karne padein. Raat ko backup apne aap bane, par ek galat backup mere achhe backup ko mita na de." Done when: script pehle failure par ruke, backup ka tar listing sahi file dikhaye, cron se backup chale aur uska log mile, aur do run ek saath na chalein. Ant mein handover note likhna: cron ka environment alag hota hai, ye zaroor likhna.
```bash
#!/usr/bin/env bash
host=$(hostname)
user=$(whoami)
today=$(date +%F)
echo "Host: $host | User: $user | Date: $today"
df -h / | tail -1
```
`chmod u+x info.sh` karo aur `./info.sh` chalao. Ab ek badlaav: script ko ek folder ka naam argument mein do, aur wo us folder ka size bhi print kare. Isliye aakhir mein ek line jodo: `du -sh "$1"`. Chalao `./info.sh ~/atithi-booking`. Agar abhi Session 16 nahi hua to koi bhi folder chalega. Ek script, do tarah ke kaam, aur is baar `"$1"` quotes mein hai, to space wale folder ke naam par bhi chalegi. Bina argument chalaoge to `du: invalid zero-length file name` aayega; uska ilaaj Episode 3 mein hai.

### [10:40 – 11:00] Scene 7: Recap aur Bridge
**[VISUAL: A card: "#! · var=value · \"$var\" · $1 $@ $# · $(cmd) · read". ]**

**(Voiceover):**
Recap: shebang, variables, quotes, arguments, command ka output aur input. Abhi hamari script sirf seedhi line mein chalti hai. Ab use faisle lena sikhate hain: agar ye ho to wo, warna kuch aur.

---

# 📺 EPISODE 2: Faisle aur Doharav

### [00:00 – 00:45] Scene 1: Script Soch Sake To?
**[VISUAL: A script with one line, `tar -czf archive.tar.gz records/`. The folder `records/` is missing; the script still "finishes" and an archive with nothing useful appears. Red stamp. Then a second script that begins with `if [ -d records ]; then`.]**

**(Voiceover):**
Ek script jo bina dekhe chale, chhoti galti par bada nuksaan karti hai. Script kehti hai records ka folder archive karo, aur folder hai hi nahi. Script phir bhi aage badh jaati hai, kaam ki koi cheez archive mein nahi jaati, aur kisi ko pata bhi nahi chalta. Achhi script pehle poochhti hai: file hai? Server jawab de raha hai? Disk bhari to nahi? Faisle ke liye conditions hain, aur ek kaam baar baar karne ke liye loops.

### [00:45 – 02:30] Scene 2: if, test aur case
**[VISUAL: An `if [ -f "$file" ]; then ... else ... fi` block, with test flags beside it: `-f` file, `-d` directory, `-z` empty string, `-eq -gt -lt` numbers, `==` strings. A second panel: a `case` block with `start)`, `stop)`, `restart)` and a `*)` default.]**

**(Voiceover):**
Faisle ka dhaancha hai `if [ condition ]; then ... fi`. Square brackets ke andar spaces zaroori hain. Ek `[` bhi darasal ek chhoti command hai, isliye uske baad space chahiye. File hai ya nahi, ye `-f` se. Folder ke liye `-d`, khaali string ke liye `-z`. Numbers ki tulna `-eq`, `-gt`, `-lt` se, aur strings ki `==` se. Ye dono alag hain, aur isi mein aksar galti hoti hai. `[[ 95 > 100 ]]` bhi sach nikalta hai, kyunki `>` akshar ke kram se tulna karta hai; numbers ke liye `-gt`. Aur `[ -f$f ]` bina space ke chupchap sach ho jaata hai, jabki `[-f` seedha "command not found" deta hai. Ab wo galti: `[ "$disk" -gt 90 ]` number ki tulna hai, `[ "$cmd" == "start" ]` string ki. Agar kai alag raaste hon, jaise `start`, `stop`, `restart`, to lambi `if` ki chain ki jagah `case` saaf padhta hai. Har raaste ke aakhir mein do semicolon, aur sabse neeche `*)`, yaani jo kisi mein na aaye uska default jawab.

### [02:30 – 03:55] Scene 3: for aur while
**[VISUAL: A loop `for f in *.log; do echo "$f"; done` highlighting each file in turn. A counter loop `for i in {1..5}`. A `while read -r line; do ...; done < file.txt` streaming lines from a file. A warning card: "ssh inside a while-read loop? use `ssh -n`".]**

**(Voiceover):**
`for f in *.log; do echo "$f"; done` har log file par ek ek kaam karta hai. Ginti ke liye `for i in {1..5}`. Aur ek file ki har line par kaam ho, jaise servers ki list, to `while read -r line; do ...; done < list.txt`. `-r` ka matlab hai ki backslash ko jaisa hai waisa rehne do. Ek chhoti sachchai: us loop ke andar agar koi command, jaise `ssh`, bhi input padhne lage to wo file ki baaki lines nigal leta hai, aur loop do line mein hi khatam ho jaata hai. Us command par `-n` lagao, `ssh -n`, aur kaam chalega. Loop ke andar conditions bhi laga sakte ho, jaise sirf bade files pakadna. Aur DevOps ki roz ki sachchai: servers ki list par ek loop chalana, har ek ko jaanchna, yahi automation ki shuruaat hai.

### [03:55 – 05:30] Scene 4: && aur ||, aur Double Bracket
**[VISUAL: Terminal: `mkdir releases && cd releases`, `ping -c1 8.8.8.8 || echo "no network"`. Then a comparison card: `[ ... ]` works in every shell, `[[ ... ]]` is bash only and understands patterns: `[[ $name == a* ]]`, `[[ -f $f && -r $f ]]`.]**

**(Voiceover):**
Do chhote jodne wale nishaan bahut kaam aate hain. `&&` ka matlab: pehli command theek chali to hi doosri chalao. `mkdir releases && cd releases`: folder bana to andar jao. `||` ka matlab: pehli command fail hui to hi doosri chalao. `ping -c1 8.8.8.8 || echo "no network"`. Dono ko ek lambi script ki jagah ek line mein likha ja sakta hai, par line lambi ho to saaf `if` hi behtar hai. Ab ek aur hissa. Bash mein `[ ]` ke alawa double bracket `[[ ]]` bhi hai. Wo sirf bash mein chalta hai, par uske do faayde hain: isme pattern milaye ja sakte hain, jaise `[[ $name == a* ]]`, aur isme variable ke quotes ki utni chinta nahi. Wo ek hi line mein `&&` bhi samajhta hai: `[[ -f $f && -r $f ]]`. Seedhi baat: agar script sirf bash par chalegi, to `[[ ]]` use karo. Agar sab shells par chalani ho, to `[ ]`.

### [05:30 – 08:40] Scene 5: Lab: Servers ka Roll Call
**[VISUAL: A `servers.txt` with three names: `localhost`, `8.8.8.8` and a made-up name. The script loops and prints UP/DOWN with a count at the end.]**

**(Voiceover):**
Lab. Maan lo Atithi ke kai servers hain. Ek file `servers.txt` mein unke naam likho: `localhost`, `8.8.8.8` aur ek galat naam. Phir ye script:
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
Chalao aur UP aur DOWN dekho. `>/dev/null 2>&1` ka matlab: ping ka apna shor chhupao, taaki sirf humara message dikhe. Aakhir mein jo ginti aati hai, wo agle episode mein kaam aayegi. Dhyaan rahe: kuch servers ping ka jawab hi nahi dete, to DOWN ka matlab pakka band hona nahi, "ping ka jawab nahi" hai.

### [08:40 – 09:05] Scene 6: Recap aur Bridge
**[VISUAL: A card: "if / case · test flags · numbers vs strings · for · while read -r". ]**

**(Voiceover):**
Recap: faisle aur dohrav. Par ek sawaal baaki hai. Ye script agar beech mein kisi kadam par fail ho jaaye, to kya wo aage chalti rahegi? Agla episode isi ke baare mein hai: script ko surakshit kaise banate hain.

---

# 📺 EPISODE 3: Safe Script

### [00:00 – 00:45] Scene 1: Script Jo Galti ke Baad Bhi Chalti Rahi
**[VISUAL: A release script with three steps: "1 copy new site files, 2 check them, 3 remove the old release". Step 2 fails silently; step 3 still runs and the old release goes into the shredder. The booking page goes blank. Red alarm.]**

**(Voiceover):**
Ek release ki script mein teen kadam hain: nayi website ki files rakho, unhe jaancho, aur purana release hata do. Kadam do fail ho gaya, par script ruki nahi. Teen chalu hua aur purana release bhi chala gaya. Ab na naya hai, na purana, aur users ko khaali page dikh raha hai. Bash by default galti par rukta nahi, wo agli line par badh jaata hai. Isliye bash ki sabse zaroori seekh: script ko safe mode mein likho.

### [00:45 – 02:20] Scene 2: set -euo pipefail aur Exit Code
**[VISUAL: Three flags animated one by one: `-e` stops on error, `-u` fails on an unset variable (with `rm -rf "$DIR/"` going red when `$DIR` is empty), `-o pipefail` fails if any stage of a pipe fails. Then `echo $?` printing 0 and 1. A trap line: `trap 'echo cleanup' EXIT`.]**

**(Voiceover):**
Script ki shuruaat mein ek line likho: `set -euo pipefail`. `-e` ka matlab: koi command fail ho to script wahin ruk jaaye. `-u` ka matlab: jo variable kabhi bana hi nahi, use chhoo to error do. Ye `rm -rf "$DIR/"` jaisi bhayanak galti se bachata hai, jahan `DIR` khaali ho aur command seedhi jad par chal jaaye. `pipefail` ka matlab: pipe ke beech ka koi hissa fail ho to bhi poora pipe fail maano. Har command ke baad uska status `$?` mein hota hai, aur zero ka matlab sab theek. `echo $?` se khud dekh lo. Ek chhoti sachchai: `-e` ki ek seema hai. `if` ke andar ya `||` ke saath chalayi gayi command ke fail hone par wo script nahi rokta, kyunki wahan fail hona ek jawab hai, galti nahi. Aur safai ke liye `trap 'echo cleanup' EXIT` ek aisa kaam hai jo script ke har tarah se khatam hone par chalta hai, chahe sab theek ho ya na ho.

### [02:20 – 04:00] Scene 3: Functions: Ek Baar Likho, Baar Baar Use Karo
**[VISUAL: A function `log() { echo "[$(date +%T)] $*"; }` called from several lines of a script. Another function `check_disk()` with a `local` variable and a `return 1`. At the end, a `main "$@"` line.]**

**(Voiceover):**
Jo kaam script mein baar baar likhna pade, use function bana do: `log() { echo "[$(date +%T)] $*"; }`. Ab har jagah sirf `log "disk check"` likho. Function ke arguments bhi `$1`, `$2` hote hain, script ke apne arguments ki tarah. `local` lagane se variable function ke andar tak rehta hai aur bahar ki cheezein kharab nahi karta. `return` ek status code deta hai, yaani zero ya non-zero, text nahi. Text wapas chahiye to function usse `echo` kare aur bahar `$( )` use karo. Ek jaal: jis function ka jawab `$( )` se pakadna ho, uske andar ka `log` agar stdout par likhe, to wo bhi pakda jaata hai; humne `pct=$(check_disk)` mein log ki line aur number dono ek saath paaye. `log` ko `>&2` par bhejo, to sirf number aata hai. Aur ek achha dhancha: poori script `main()` function mein rakho, aur sabse neeche ek line `main "$@"`. Padhne wale ko upar se hi pata chal jaata hai ki script kya kya karti hai.

### [04:00 – 05:20] Scene 4: Script Galat Chale to: bash -x aur shellcheck
**[VISUAL: A script that prints the wrong thing. Terminal: `bash -n script.sh` (syntax check only), `bash -x script.sh` showing each command with a `+` prefix before it runs, `set -x` / `set +x` around three lines, then `shellcheck script.sh` underlining an unquoted `$file` with a warning code.]**

**(Voiceover):**
Script galat chale to ghabrane ki zaroorat nahi, bash khud batata hai ki wo kya kar raha hai. `bash -n script.sh` script ko chalaye bina sirf uska vyakaran jaanchta hai. `bash -x script.sh` har command ko chalane se pehle ek plus ke saath dikha deta hai, aur variable ki asli value bhi. Isse turant dikh jaata hai ki kaun si line mein galat value aayi. Poori script nahi, sirf teen lines ko dekhna ho to un se pehle `set -x` aur baad mein `set +x` likho. Doosra aujaar hai shellcheck. `sudo apt install shellcheck`, phir `shellcheck script.sh`, aur wo script padh kar bata deta hai ki kahan quotes chhoot gaye, kahan variable galat hai. Ye script ka grammar-checker hai, aur ek achhi aadat hai ki har naye script par ek baar chalao.

### [05:20 – 09:00] Scene 5: Lab: Session 05 ki Health-Check Script ko Sudharo
**[VISUAL: The earlier `healthcheck.sh` opens on the left; on the right, the improved version using functions, safe mode and a usage message. Running it without arguments shows the usage line; running with a bad service name shows FAIL and exit code 1.]**

**(Voiceover):**
Lab. Session 5 ki `healthcheck.sh` yaad hai? Aaj use asli script banate hain.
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
Bina argument chalao: saaf usage message aata hai. `./healthcheck.sh nginx` chalao: dono OK. Ab `./healthcheck.sh nginx 1` chalao, disk ki limit ek percent, to FAIL aayega aur `echo $?` mein 1. Ek nayi cheez dekho: `${2:-90}` ka matlab hai doosra argument diya ho to wo, warna 90. Ek ek jagah ek hi kaam, aur script ka aakhri jawab exit code mein. Isi tarah ki script ko cron aur monitoring bina insaan ke padh sakte hain.

### [09:00 – 09:35] Scene 6: Recap aur Bridge
**[VISUAL: A card: "set -euo pipefail · trap · functions · local · ${var:-default} · exit codes". Then a teaser frame from the story: a clock at 2:00 AM on the hall's wall and a timetable board beside it.]**

**(Voiceover):**
Recap: safe mode, functions, default values aur exit codes. Ab ek script ban gayi jo bharosemand hai. Par wo abhi bhi tabhi chalti hai jab aap khud use chalao. Agla episode: script ko schedule par chalana, aur ek asli backup. Kahaani mein agla kadam: raat do baje, deewar ka timetable, aur aapke bina chalti script.

---

# 📺 EPISODE 4: cron aur Backup

### [00:00 – 01:15] Scene 1: Raat Do Baje Kaun Jaage? (sirf kahaani)
**[VISUAL: A clock at 2:00 AM on the hall's wall. The duty manager is asleep at home. A timetable board beside the clock clicks over; the instruction desk picks up the backup slip and follows it: the event's records are packed into a box with today's date and time on it, the box is opened once to check it, boxes older than a week are thrown out, and one line is written in the logbook. The box is carried to a separate storeroom, not left next to the originals.]**

**(Voiceover):**
Event ke records ki copy roz raat do baje banani hai, jab hall mein sabse kam bheed hoti hai. Duty manager to us waqt ghar par so raha hoga. Isliye deewar par ek timetable laga hai. Tay waqt par timetable ghanti bajata hai, aur desk ek likhi hui parchi uthakar uske hisaab se kaam karta hai. Parchi paanch baatein kehti hai. Records ek dabbe mein band karo, aur dabbe par aaj ki tareekh aur samay likho. Dabba ek baar khol kar dekho ki saaman sach mein andar hai. Hafte bhar se purane dabbe hata do. Logbook mein ek line likho. Aur dabba asli records ke bagal mein mat rakho: agar wo storeroom hi kharab ho gaya, to asli bhi gaya aur copy bhi. Ab asli naam.

### [01:15 – 02:25] Scene 2: Ab Asli Naam: cron aur Backup
**[VISUAL: A decoder card: the timetable on the wall → cron (`crontab`); the slip it picks up → a script, called by its full path; the dated box → a `.tar.gz` with the date in its name; opening it once → `tar -tzf`; throwing out old boxes → `find ... -mtime +7 -delete`; the line in the logbook → `>> backup.log 2>&1`; a separate storeroom → a different disk, or cloud storage (S3, later). Text: "cron".]**

**(Voiceover):**
Deewar ka timetable cron hai: Linux ki ek service jo tay samay par commands aur scripts chalati hai, chahe aap logged in ho ya na ho. Parchi ek backup script hai. Dabba ek `tar.gz` archive hai, jiske naam mein tareekh aur samay hai. Dabba khol kar dekhna `tar -tzf` hai, purane dabbe hatana `find` ke saath `-mtime` aur `-delete`, aur logbook ki line ek log file. Alag storeroom ka matlab hai backup kisi doosri disk par, ya cloud storage mein, jo hum S3 ke session mein karenge. Booking website ka backup raat do baje chahiye. Aaj ke episode ka maksad: ek script likhna jo booking website ka backup le, purane backups hataye, aur cron se khud chale.

### [02:25 – 03:40] Scene 3: cron ka Syntax
**[VISUAL: A crontab line with five time fields labelled minute, hour, day of month, month, day of week, then the command. Examples highlighted one by one: `0 2 * * *`, `*/15 * * * *`, `0 9 * * 1`. Terminal: `crontab -e`, `crontab -l`.]**

**(Voiceover):**
`crontab -e` se aap apna crontab likhte ho, aur `crontab -l` use dikhata hai. Har line mein paanch time ke khaane aate hain, aur uske baad command. Khaane hain: minute, ghanta, mahine ka din, mahina, aur hafte ka din. Sitara matlab "har". To `0 2 * * *` matlab har din ke do baje, zero minute par. `*/15 * * * *` har paandrah minute mein. `0 9 * * 1` har somvaar subah nau baje. Ek zaroori baat: cron ka apna environment bahut chhota hota hai. Aapka login wala PATH wahan nahi hota. Isliye script ka poora path likho, jaise `/home/ubuntu/backup.sh`, aur uska jawab ek log file mein bhejo: `>> /var/log/backup.log 2>&1`. Warna agar kuch toota to kahin likha hi nahi milega.

### [03:40 – 04:45] Scene 4: Backup Script ka Design
**[VISUAL: A flowchart: check the source folder exists → create `backup-YYYYMMDD-HHMM.tar.gz` → list its contents to verify → delete backups older than 7 days → log result. A side card: "never keep the backup on the same disk as the data".]**

**(Voiceover):**
Achhi backup script paanch kaam karti hai. Pehla, source folder hai ya nahi, ye jaanchna. Doosra, `tar.gz` banana, jisme naam mein tareekh aur samay ho, taaki har baar alag file bane. Teesra, jaanchna ki archive sahi bani hai: `tar -tzf` uske andar ki files ki list deta hai, aur list na aaye to archive kharab hai. Chautha, purane backups hatana, jaise `find /backups -name "backup-*.tar.gz" -mtime +7 -delete`, yaani saat din se purane. Paanchwa, ek line log mein likhna. Aur ek rule jo is script se bhi bada hai: backup kabhi usi disk par mat rakho jahan asli data hai. Disk gayi to dono gaye.

### [04:45 – 08:35] Scene 5: Lab: Booking Site ka Backup aur cron
**[VISUAL: The script runs against `~/atithi-booking`; a `.tar.gz` appears in `/tmp/backups`. `crontab -l` shows the two-minute test schedule. Two minutes later a second archive appears and the log file shows two OK lines.]**

**(Voiceover):**
Lab. Ye script `backup.sh` mein likho:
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
`chmod u+x backup.sh` karo aur chalao `./backup.sh ~/atithi-booking`. Ek `.tar.gz` banegi. Ab cron: `crontab -e` mein ye line jodo, apna poora path likh kar: `*/2 * * * * /home/aap/backup.sh /home/aap/atithi-booking >> /tmp/backup.log 2>&1`. Do minute baad doosra backup aur log mein nayi line dikhegi. Dhyaan rahe, `/tmp` sirf abhyas ke liye hai, asli backup kisi doosri jagah, jaise cloud storage mein jaana chahiye, jo hum S3 ke session mein karenge. Test ke baad crontab se do-minute wali line zaroor hata do, warna folder bharta jayega. Ek kami humne pakdi: isi minute dobara chalane par agar source galat ho, to `tar -czf` pehle se bani achhi file ko 20 byte ki khaali file bana deta hai, aur `tar -tzf` use bhi theek maanta hai. Ilaaj: pehle `file.part` naam par banao, jaancho, aur tabhi `mv` se asli naam do.

### [08:35 – 10:30] Scene 6: cron Gadbad Kare to
**[VISUAL: A crontab line that did not run. Terminal: `grep CRON /var/log/syslog | tail`, `journalctl -u cron -n 20`, a crontab with `SHELL=/bin/bash` and `PATH=/usr/local/bin:/usr/bin:/bin` at the top, a line using `\%` in a date format, and a lock wrapper: `flock -n /tmp/backup.lock ./backup.sh ...`.]**

**(Voiceover):**
Crontab mein line daal di, aur kuch chala hi nahi. Pehle dekho cron ne script uthayi ya nahi. Ubuntu par `grep CRON /var/log/syslog` ya `journalctl -u cron` uska log hai. Red Hat family mein wahi service `crond` hai aur uska log `/var/log/cron` mein. Agar cron ne script uthayi par wo fail hui, to teen aam wajah hain. Ek, relative path: script ke andar `./data` likha hai, par cron ka kaam karne ka folder alag hota hai. Poora path do. Do, PATH: cron ke paas aapka login wala PATH nahi hota. Crontab ke upar `PATH=` aur `SHELL=/bin/bash` likh sakte ho. Teen, percent ka nishaan. Crontab ki line ke andar `%` ka matlab nayi line hota hai, isliye `date +%F` seedha crontab mein likhna ho to `\%F` likhna padta hai. Isliye date wali cheezein script ke andar rakho, crontab mein nahi. Ek aur khatra: agar ek backup abhi chal raha hai aur cron doosra shuru kar de, to dono bhidte hain. `flock -n /tmp/backup.lock ./backup.sh ...` doosre ko chalne hi nahi deta. Aur `@reboot` ya `@daily` jaise chhote naam bhi hote hain, jo aam mauqon par saaf padhe jaate hain.

### [10:30 – 11:25] Scene 7: Recap aur Bridge
**[VISUAL: A card: "cron: 5 fields · full paths · log the output · verify the archive · delete old ones". Then a teaser frame from the story: the instruction desk struggling with a long, messy slip full of nested quotes; a trained operations officer steps in with a phone line to the landlord's office and a list of many halls.]**

**(Voiceover):**
Recap: bash se aap Linux ke roz ke kaam ko automate kar sakte ho. Script likhna, use surakshit banana, aur cron par chadhana. Par jab script mein JSON padhna ho, cloud ki API se baat karni ho, ya logic bada ho jaaye, to bash mushkil ho jaata hai. Agle session mein Python, aur AWS se baat karne ki library, boto3. Kahaani mein agla kadam: parchi kaafi nahi rehti, aur ek trained operations officer aata hai, jo landlord ke office ko phone karke kai halls par ek saath kaam kar sakta hai.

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
| Default value | `${2:-90}` |
| File / folder jaanch | `[ -f file ]`, `[ -d dir ]`, `[ -z "$s" ]` |
| Number tulna | `-eq -ne -gt -ge -lt -le` |
| String tulna | `==`, `!=` |
| Loop | `for f in *.log; do ...; done`, `while read -r line; do ...; done < file` |
| Safe mode | `set -euo pipefail` |
| Safai | `trap 'cleanup' EXIT` |
| Exit code | `exit 0` theek, `exit 1` galti, `echo $?` dekhne ke liye |
| Function | `name() { ...; }`, `local var=...`, `main "$@"` |
| cron | `crontab -e`, `crontab -l`; `m h dom mon dow command` |
| cron ke liye | poora path, `>> log 2>&1` |
| Backup | `tar -czf out.tar.gz -C src .`, `tar -tzf out.tar.gz`, `find dir -mtime +7 -delete` |

**Kahaani se asli naam (notebook ke liye):**

| Kahaani | Asli naam |
|---|---|
| Instruction desk | Shell (bash) |
| Likhi hui parchi | Bash script |
| "Agar ye ho to", "har ek ke liye dohrao" | Conditions (`if`, `case`), loops (`for`, `while`) |
| Deewar ka timetable | cron (`crontab`) |
| Tareekh wala dabba, use khol kar dekhna | `.tar.gz` archive, `tar -tzf` |
| Hafte bhar se purane dabbe hatana | `find ... -mtime +7 -delete` |
| Logbook ki ek line | `>> backup.log 2>&1` |
| Alag storeroom | Doosri disk, ya cloud storage (S3) |
