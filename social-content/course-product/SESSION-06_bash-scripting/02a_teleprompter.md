# 🎙️ 02a: TELEPROMPTER / READ-ALOUD SCRIPT: SESSION-06_bash-scripting

*Extracted word-for-word from `02_script.md` by `tools/teleprompter/extract.py` (voiceover prose only; [VISUAL] directives, code fences and metadata removed; markdown stripped). If you edit spoken text, edit the script first, then re-run extraction. `teleprompter/` videos are built from this file.*

**Spoken words:** ~1,604 · **Episodes:** 4

---

# EPISODE 1: Pehli Script

## Wahi Paanch Commands, Roz

Har subah wahi paanch commands: uptime, free -h, df -h, systemctl is-active, journalctl. Ek din df chhoot gayi, aur usi din disk bhar gayi. Jo kaam baar baar haath se karte ho, use ek file mein likh do. Wahi bash script hai.

## Shebang, Chalana aur Variables

Pehli line shebang: #!/usr/bin/env bash, jo batati hai file ko bash chalayega. chmod u+x, phir ./hello.sh. Variable name="Asha", aur = ke aas paas space nahi. Space diya to bash name ko command samajhta hai, wahi error neeche dikh raha hai. Output mein doosra farq: double quotes mein name ki value aati hai, single quotes mein jo likha wahi. Aur variable hamesha double quotes mein, "name". Folder ka naam booking site ho aur quotes na ho, to bash use do alag naam samajhta hai.

## Arguments, Command ka Output aur Input

Script ko bahar se value dene ke liye arguments. 0 script ka naam, 1 pehla, 2 doosra, # ginti, @ sab. Command ka output variable mein chahiye to ( ): today=(date +%F). Purane scripts mein backticks dikhenge, kaam wahi hai, par ( ) padhne mein saaf hai aur ek ke andar doosra aa sakta hai. Insaan se poochna ho to read -p.

## Redirect aur Pipe

Output do raaston se aata hai: normal output aur errors. > file mein likhta hai aur purana mita deta hai. >> aakhir mein jodta hai, log file ke liye yahi. 2> sirf errors. > out.txt 2>&1 dono ek file mein. | ek command ka output doosri ko deta hai, jaise ls | wc -l. Aur /dev/null mein bheja output phenk diya jaata hai. Cron wale episode mein >> log 2>&1 isi se banega.

## Lab: Server ki Report Script

Lab. Ye info.sh likho, chmod u+x karo aur ek folder ke naam ke saath chalao. Output mein host, user, tareekh, root disk, aur us folder ka size. "$1" quotes mein hai, isliye space wala naam bhi chala. Ab bina argument chalao: du: invalid zero-length file name. Script ne poochha hi nahi ki argument mila ya nahi. Iska ilaaj Episode 3 mein.

Is session ka ticket, ATITHI-006. Mrs. Mehta kehti hain: "Roz ke kaam mujhe haath se na karne padein. Raat ko backup apne aap bane, par ek galat backup mere achhe backup ko mita na de." Done when: script pehle failure par ruke, backup ka tar listing sahi file dikhaye, cron se backup chale aur uska log mile, aur do run ek saath na chalein. Ant mein handover note likhna: cron ka environment alag hota hai, ye zaroor likhna.

## Recap aur Bridge

Recap: shebang, variables, quotes, arguments, command substitution aur redirect. Abhi script har haal mein ek hi raasta chalti hai. Agle episode mein use faisle lena sikhate hain.

---

# EPISODE 2: Faisle aur Doharav

## Folder Tha Hi Nahi

Script ne likha "Backup done", par jis folder ka backup lena tha wo tha hi nahi. Script ne poochha hi nahi. Achhi script pehle jaanchti hai: file hai? server jawab de raha hai? disk mein jagah hai? Iske liye conditions, aur kai cheezon par wahi jaanch chalane ke liye loops.

## if, test aur case

if [ condition ]; then ... fi, aur brackets ke andar spaces zaroori, kyunki [ khud ek command hai. -f file, -d folder, -z khaali string. Numbers ke liye -eq, -gt, -lt; strings ke liye ==. Output dekho: 95 > 100 sach nikla, kyunki > text ki tarah tulna karta hai aur "95", "100" ke baad aata hai. Disk percent jaanchte waqt ye galti alert ko ulta kar degi. Numbers ke liye -gt. Aur jab kai raaste hon, jaise start, stop, restart, to case, har raaste ke ant mein ;;, aur *) default.

## for aur while

for f in *.log har log file par ek ek baar. for i in {1..5} ginti ke liye. File ki har line par kaam ho to while read -r line aur done < list.txt; -r backslash ko jaisa hai waisa rakhta hai. Ek jaal: loop ke andar ssh chalaoge to wo baaki lines khud padh leta hai aur loop pehle server ke baad khatam. ssh -n lagao.

## &&, || aur Double Bracket

&&: pehli command safal ho tabhi doosri. ||: pehli fail ho tabhi doosri. Chhoti baat ke liye theek, lambi ho to saaf if likho. [[ ]] bash ka apna test hai: pattern milata hai, jaise [[ $name == a* ]], quotes ki chinta kam, aur andar && chalta hai. Script sirf bash par chalni hai to [[ ]], har shell par to [ ].

## Lab: Servers ka Roll Call

Lab. servers.txt mein teen naam: localhost, 8.8.8.8, aur ek jhootha. Script har line par ping karti hai. >/dev/null 2>&1 se ping ka apna output chhup jaata hai, sirf humara UP ya DOWN dikhta hai. $((down + 1)) ginti badhata hai. Output padhne mein dhyaan: kuch servers ping ka jawab dete hi nahi, to DOWN ka matlab "ping ka jawab nahi", server band hai ye pakka nahi.

## Recap aur Bridge

Recap: conditions aur loops. Ek sawaal baaki hai: beech ka koi kadam fail ho jaaye, to kya script aage chalti rahegi? Agle episode mein, aur jawab achha nahi hai.

---

# EPISODE 3: Safe Script

## Fail Hua, Phir Bhi Purana Release Hata Diya

Teen kadam: nayi files copy karo, jaancho, purana release hatao. Pehle do fail ho gaye, kyunki source folder tha hi nahi. Phir bhi teesra chala, purana release gaya, aur exit code 0, yaani "sab theek". Bash apne aap error par rukta nahi. Isliye har script safe mode mein.

## set -euo pipefail, Exit Code aur trap

set -euo pipefail. -e: command fail to script ruko; ab pehle kadam par hi ruk gayi. -u: jo variable bana hi nahi use chhua to error. Ye rm -rf "DIR/" ko khaali DIR ke saath root par chalne se rokta hai. pipefail: pipe ka koi bhi hissa fail to poora pipe fail. Exit code ? mein, 0 matlab theek. -e ki seema bhi jaano: if ya || ke andar fail hone wali command script ko nahi rokti. Aur trap '...' EXIT har haal mein chalta hai, safal ho ya fail, safai ke liye yahi jagah.

## Functions

Jo block baar baar likhna pade, use function banao. Arguments yahan bhi 1, 2. local variable ko function ke andar rakhta hai. return sirf status code deta hai; text chahiye to echo karo aur ( ) se pakdo. Isi mein jaal hai: log stdout par likhe to pct mein log ki line aur number dono aa jaate hain. Isliye log ko >&2 par bhejo. Aur badi script mein sab kuch main() mein, neeche main "@".

## Debugging: bash -n, bash -x aur shellcheck

bash -n script chalaye bina syntax jaanchta hai. bash -x har command ko + ke saath dikhata hai, variable ki asli value bhi. Sirf kuch lines trace karni hon to set -x aur set +x. shellcheck script padh kar galtiyan batata hai, yahan bina quotes wala $file aur kabhi na bana x. sudo apt install shellcheck, aur har nayi script par ek baar chalao.

## Lab: Health-Check Script ko Sudharo

Lab. Session 5 wali healthcheck.sh ko aisa banao. Bina argument chalao: usage message, jo Episode 1 wali dikkat ka ilaaj hai. ${2:-90} matlab doosra argument mila to wo, warna 90. Teen runs dekho: sab theek par 0; limit 1 percent do to disk FAIL aur 1; galat service par FAIL aur 1. Insaan messages padhta hai, cron aur monitoring exit code. Phir shellcheck se pass karao.

## Recap aur Bridge

Recap: safe mode, trap, functions, debugging aur exit codes. Script bharosemand ho gayi, par chalti tabhi hai jab aap chalao. Backup raat do baje chahiye. Agle episode mein cron.

---

# EPISODE 4: cron aur Backup

## Backup Kab Liya Tha?

Booking site ki files delete ho gayi. Sawaal: aakhri backup kab ka hai? Jawab: "shayad pichhle hafte". Haath se hone wala backup bhool jaata hai. Raat do baje, apne aap, jaancha hua, aur log ke saath, ye is episode ka kaam hai.

## cron ka Syntax

cron wo service hai jo tay time par commands chalati hai, aap logged in ho ya na ho. crontab -e se likho, crontab -l se dekho. Paanch khaane: minute, ghanta, mahine ka din, mahina, hafte ka din; * matlab har. Sabse zaroori baat: cron ka environment bahut chhota hai. Aapka PATH wahan nahi hai. Poora path likho, aur output log mein bhejo: >> backup.log 2>&1.

## Lab: Backup Script

Lab. Script paanch kaam karti hai. Source argument nahi mila to usage ke saath ruk jaati hai. Archive ke naam mein tareekh aur samay. tar -tzf se jaanch ki archive padhi ja sakti hai. find -mtime +7 -delete se purane backups saaf. Aur ek log line. Chalao, aur tar -tzf se list khud bhi dekho. /tmp sirf practice ke liye; asli backup doosri disk ya cloud storage par, kyunki disk gayi to data aur backup dono gaye.

## Galat Backup, Achhe Backup Par

Ye humne test mein pakda. Usi minute mein script dobara chali aur source galat tha. tar fail hua, par jaate jaate usi naam wali achhi file ko 20 byte ka khaali archive bana gaya. Aur tar -tzf use theek maanta hai. Ilaaj backup2.sh mein: pehle file.part banao, jaancho ki andar kam se kam ek entry hai, tabhi mv se asli naam do, aur trap se adhoori file hatao. Iske baad failed run se achha backup 211 bytes hi raha.

## Lab: cron par Chadhao

Test ke liye har do minute wali line, apne poore path ke saath. Thodi der mein backup.log dekho. Phir syslog ya journalctl -u cron: cron ne command uthayi ya nahi, yahin pata chalta hai. Red Hat family mein service crond aur log /var/log/cron. Test ke baad ye line hata do, warna folder bharta jaayega.

## cron Gadbad Kare to

Haath se chalta hai, cron se nahi? Teen aam wajah. Relative path: cron ka working folder alag hai, to ./data.txt nahi milega. PATH: crontab ke upar PATH= aur SHELL=/bin/bash likho. Percent: crontab line mein % ka matlab nayi line hai, to \%F likho, ya date script ke andar rakho. Chauthi dikkat: pichhla run chal hi raha ho aur naya shuru ho jaaye. flock -n /tmp/backup.lock lagao; humare test mein doosra run turant exit 1 ke saath lautaa.

## Recap aur Bridge

Recap: bash script likhi, safe banayi, aur cron par chadhayi. Par jab JSON padhna ho, cloud API se baat karni ho, ya logic bada ho jaaye, to bash mushkil ho jaata hai. Agle session mein Python aur boto3.
