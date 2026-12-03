# 🎙️ 02a: TELEPROMPTER / READ-ALOUD SCRIPT: SESSION-06_bash-scripting

*Extracted word-for-word from `02_script.md` by `tools/teleprompter/extract.py` (voiceover prose only; [VISUAL] directives, code fences and metadata removed; markdown stripped). If you edit spoken text, edit the script first, then re-run extraction. `teleprompter/` videos are built from this file.*

**Spoken words:** ~3,115 · **Episodes:** 4

---

# EPISODE 1: Pehli Script

## Wahi Paanch Baatein, Roz (sirf kahaani)

Pichhle do sessions mein duty manager ka round seekha: kaam kitna hai, desks kitni bhari hain, jagah kitni bachi hai, department chal raha hai ya nahi, aur logbook mein kya likha hai. Duty manager roz subah instruction desk par jaakar wahi paanch baatein bolta hai. Kisi din ek bhool gaya, to round adhoora reh gaya, aur kisi ko pata bhi nahi chala. Ab socho wo ye paanch baatein ek parchi par likh de, aur desk parchi padh kar ek ek line poori kare. Parchi sirf seedhi line mein nahi chalti. Usme likha ja sakta hai, "agar ye ho to wo karo", aur "list ke har naam ke liye ye dohrao". Aur ek din aisa bhi aayega jab parchi raat ko chalni hai, jab aap so rahe ho. Uske liye deewar par ek timetable lagega. Ab asli naam.

## Ab Asli Naam: Shell, Script aur cron

Instruction desk shell hai, aur is course mein wo bash hai. Parchi bash script hai: ek file jisme commands likhi hain, aur wo ek ke baad ek chal jaati hain. "Agar ye ho to" conditions hain, jaise if aur case, aur "har ek ke liye dohrao" loops hain, jaise for aur while. Inhi se ek seedhi list ek chhota program ban jaati hai. Aur deewar ka timetable cron hai, jo Episode 4 mein aayega. Session 5 ke round ki paanch commands, uptime, free -h, df -h, systemctl is-active aur journalctl, ek file mein likh do, aur wo aapki pehli script hai. Is episode mein: shebang, variables, arguments, aur output kahan jaata hai.

## Shebang, Chalana aur Variables

Script ki pehli line shebang hoti hai: #!/usr/bin/env bash. Ye batati hai ki is file ko kaun sa program chalayega: bash. Phir wahi cheez jo Session 4 mein seekhi thi: script par execute ka haq do, chmod u+x hello.sh, aur chalao ./hello.sh. Variable ek naam wala dabba hai. name="Asha" mein = ke dono taraf space nahi hota. Space daala to bash socha ki name koi command hai. Dabba kholne ke liye name. Double quotes ke andar dabba khul jaata hai, single quotes mein nahi, wahan jo likha hai wahi print hota hai. Aur ek aadat abhi se: variable ko hamesha double quotes mein likho, "name". Warna agar uski value mein space ho, jaise ek folder ka naam booking site, to bash use do tukdon mein tod deta hai aur command galat chal jaati hai.

## Arguments, Output aur Input

Script ko bahar se kuch dena ho to arguments. ./greet.sh Asha 25 mein 0 script ka apna naam hai, 1 Asha, 2 25. # batata hai kitne arguments aaye, aur @ sabhi arguments ek saath. Kisi command ka jawab dabbe mein rakhna ho to ( ) lagao: today=(date +%F) aaj ki tareekh ek variable mein rakh deta hai. Purane scripts mein aap ulte quote, yaani backticks, bhi dekhoge, wahi kaam karte hain, par ( ) padhna aasaan hai aur uske andar $( ) bhi aa sakta hai. Aur agar script chalate waqt insaan se kuch poochna ho to read -p "Name: " name. In teen cheezon, argument, command ka output aur input, se ek hi script alag alag kaam ke liye chal jaati hai. Har baar usse badalna nahi padta.

## Jawab ka Raasta: Redirect aur Pipe

Script jo bhi kare, uska jawab kahin na kahin jaata hai, aur ye raaste samajhna zaroori hai. Normal jawab ek raaste se aata hai, aur galtiyan ek alag raaste se, jise error stream kehte hain. > jawab ko ek file mein likhta hai, aur purani file mita deta hai. >> purani file ke aakhir mein jodta hai, jo log file ke liye sahi hai. Galtiyon ko alag file mein bhejna ho to 2>. Aur > out.txt 2>&1 ka matlab hai: normal jawab bhi aur galtiyan bhi, dono ek hi file mein. Pipe, yaani |, jo Session 3 mein dekha tha, ek command ka jawab seedha doosri command ko haath mein de deta hai: ls | wc -l folder ki files ginta hai. Aur /dev/null ek nali hai jisme jo bhi dalo gayab ho jaata hai. Cron wale episode mein >> log 2>&1 isi ka seedha upyog hoga: script ka har jawab, galtiyon ke saath, ek log file mein.

## Lab: Server ki Report Script

Lab. Ye script likho aur info.sh naam se save karo:

Is session ka ticket, ATITHI-006. Mrs. Mehta kehti hain: "Roz ke kaam mujhe haath se na karne padein. Raat ko backup apne aap bane, par ek galat backup mere achhe backup ko mita na de." Done when: script pehle failure par ruke, backup ka tar listing sahi file dikhaye, cron se backup chale aur uska log mile, aur do run ek saath na chalein. Ant mein handover note likhna: cron ka environment alag hota hai, ye zaroor likhna.

chmod u+x info.sh karo aur ./info.sh chalao. Ab ek badlaav: script ko ek folder ka naam argument mein do, aur wo us folder ka size bhi print kare. Isliye aakhir mein ek line jodo: du -sh "1". Chalao ./info.sh ~/atithi-booking. Agar abhi Session 16 nahi hua to koi bhi folder chalega. Ek script, do tarah ke kaam, aur is baar "1" quotes mein hai, to space wale folder ke naam par bhi chalegi. Bina argument chalaoge to du: invalid zero-length file name aayega; uska ilaaj Episode 3 mein hai.

## Recap aur Bridge

Recap: shebang, variables, quotes, arguments, command ka output aur input. Abhi hamari script sirf seedhi line mein chalti hai. Ab use faisle lena sikhate hain: agar ye ho to wo, warna kuch aur.

---

# EPISODE 2: Faisle aur Doharav

## Script Soch Sake To?

Ek script jo bina dekhe chale, chhoti galti par bada nuksaan karti hai. Script kehti hai records ka folder archive karo, aur folder hai hi nahi. Script phir bhi aage badh jaati hai, kaam ki koi cheez archive mein nahi jaati, aur kisi ko pata bhi nahi chalta. Achhi script pehle poochhti hai: file hai? Server jawab de raha hai? Disk bhari to nahi? Faisle ke liye conditions hain, aur ek kaam baar baar karne ke liye loops.

## if, test aur case

Faisle ka dhaancha hai if [ condition ]; then ... fi. Square brackets ke andar spaces zaroori hain. Ek [ bhi darasal ek chhoti command hai, isliye uske baad space chahiye. File hai ya nahi, ye -f se. Folder ke liye -d, khaali string ke liye -z. Numbers ki tulna -eq, -gt, -lt se, aur strings ki == se. Ye dono alag hain, aur isi mein aksar galti hoti hai. [[ 95 > 100 ]] bhi sach nikalta hai, kyunki > akshar ke kram se tulna karta hai; numbers ke liye -gt. Aur [ -ff ] bina space ke chupchap sach ho jaata hai, jabki [-f seedha "command not found" deta hai. Ab wo galti: [ "disk" -gt 90 ] number ki tulna hai, [ "$cmd" == "start" ] string ki. Agar kai alag raaste hon, jaise start, stop, restart, to lambi if ki chain ki jagah case saaf padhta hai. Har raaste ke aakhir mein do semicolon, aur sabse neeche *), yaani jo kisi mein na aaye uska default jawab.

## for aur while

for f in *.log; do echo "$f"; done har log file par ek ek kaam karta hai. Ginti ke liye for i in {1..5}. Aur ek file ki har line par kaam ho, jaise servers ki list, to while read -r line; do ...; done < list.txt. -r ka matlab hai ki backslash ko jaisa hai waisa rehne do. Ek chhoti sachchai: us loop ke andar agar koi command, jaise ssh, bhi input padhne lage to wo file ki baaki lines nigal leta hai, aur loop do line mein hi khatam ho jaata hai. Us command par -n lagao, ssh -n, aur kaam chalega. Loop ke andar conditions bhi laga sakte ho, jaise sirf bade files pakadna. Aur DevOps ki roz ki sachchai: servers ki list par ek loop chalana, har ek ko jaanchna, yahi automation ki shuruaat hai.

## && aur ||, aur Double Bracket

Do chhote jodne wale nishaan bahut kaam aate hain. && ka matlab: pehli command theek chali to hi doosri chalao. mkdir releases && cd releases: folder bana to andar jao. || ka matlab: pehli command fail hui to hi doosri chalao. ping -c1 8.8.8.8 || echo "no network". Dono ko ek lambi script ki jagah ek line mein likha ja sakta hai, par line lambi ho to saaf if hi behtar hai. Ab ek aur hissa. Bash mein [ ] ke alawa double bracket [[ ]] bhi hai. Wo sirf bash mein chalta hai, par uske do faayde hain: isme pattern milaye ja sakte hain, jaise [[ name == a* ]], aur isme variable ke quotes ki utni chinta nahi. Wo ek hi line mein && bhi samajhta hai: [[ -f f && -r $f ]]. Seedhi baat: agar script sirf bash par chalegi, to [[ ]] use karo. Agar sab shells par chalani ho, to [ ].

## Lab: Servers ka Roll Call

Lab. Maan lo Atithi ke kai servers hain. Ek file servers.txt mein unke naam likho: localhost, 8.8.8.8 aur ek galat naam. Phir ye script:

Chalao aur UP aur DOWN dekho. >/dev/null 2>&1 ka matlab: ping ka apna shor chhupao, taaki sirf humara message dikhe. Aakhir mein jo ginti aati hai, wo agle episode mein kaam aayegi. Dhyaan rahe: kuch servers ping ka jawab hi nahi dete, to DOWN ka matlab pakka band hona nahi, "ping ka jawab nahi" hai.

## Recap aur Bridge

Recap: faisle aur dohrav. Par ek sawaal baaki hai. Ye script agar beech mein kisi kadam par fail ho jaaye, to kya wo aage chalti rahegi? Agla episode isi ke baare mein hai: script ko surakshit kaise banate hain.

---

# EPISODE 3: Safe Script

## Script Jo Galti ke Baad Bhi Chalti Rahi

Ek release ki script mein teen kadam hain: nayi website ki files rakho, unhe jaancho, aur purana release hata do. Kadam do fail ho gaya, par script ruki nahi. Teen chalu hua aur purana release bhi chala gaya. Ab na naya hai, na purana, aur users ko khaali page dikh raha hai. Bash by default galti par rukta nahi, wo agli line par badh jaata hai. Isliye bash ki sabse zaroori seekh: script ko safe mode mein likho.

## set -euo pipefail aur Exit Code

Script ki shuruaat mein ek line likho: set -euo pipefail. -e ka matlab: koi command fail ho to script wahin ruk jaaye. -u ka matlab: jo variable kabhi bana hi nahi, use chhoo to error do. Ye rm -rf "DIR/" jaisi bhayanak galti se bachata hai, jahan DIR khaali ho aur command seedhi jad par chal jaaye. pipefail ka matlab: pipe ke beech ka koi hissa fail ho to bhi poora pipe fail maano. Har command ke baad uska status ? mein hota hai, aur zero ka matlab sab theek. echo $? se khud dekh lo. Ek chhoti sachchai: -e ki ek seema hai. if ke andar ya || ke saath chalayi gayi command ke fail hone par wo script nahi rokta, kyunki wahan fail hona ek jawab hai, galti nahi. Aur safai ke liye trap 'echo cleanup' EXIT ek aisa kaam hai jo script ke har tarah se khatam hone par chalta hai, chahe sab theek ho ya na ho.

## Functions: Ek Baar Likho, Baar Baar Use Karo

Jo kaam script mein baar baar likhna pade, use function bana do: log() { echo "[(date +%T)] *"; }. Ab har jagah sirf log "disk check" likho. Function ke arguments bhi 1, 2 hote hain, script ke apne arguments ki tarah. local lagane se variable function ke andar tak rehta hai aur bahar ki cheezein kharab nahi karta. return ek status code deta hai, yaani zero ya non-zero, text nahi. Text wapas chahiye to function usse echo kare aur bahar ( ) use karo. Ek jaal: jis function ka jawab ( ) se pakadna ho, uske andar ka log agar stdout par likhe, to wo bhi pakda jaata hai; humne pct=(check_disk) mein log ki line aur number dono ek saath paaye. log ko >&2 par bhejo, to sirf number aata hai. Aur ek achha dhancha: poori script main() function mein rakho, aur sabse neeche ek line main "@". Padhne wale ko upar se hi pata chal jaata hai ki script kya kya karti hai.

## Script Galat Chale to: bash -x aur shellcheck

Script galat chale to ghabrane ki zaroorat nahi, bash khud batata hai ki wo kya kar raha hai. bash -n script.sh script ko chalaye bina sirf uska vyakaran jaanchta hai. bash -x script.sh har command ko chalane se pehle ek plus ke saath dikha deta hai, aur variable ki asli value bhi. Isse turant dikh jaata hai ki kaun si line mein galat value aayi. Poori script nahi, sirf teen lines ko dekhna ho to un se pehle set -x aur baad mein set +x likho. Doosra aujaar hai shellcheck. sudo apt install shellcheck, phir shellcheck script.sh, aur wo script padh kar bata deta hai ki kahan quotes chhoot gaye, kahan variable galat hai. Ye script ka grammar-checker hai, aur ek achhi aadat hai ki har naye script par ek baar chalao.

## Lab: Session 05 ki Health-Check Script ko Sudharo

Lab. Session 5 ki healthcheck.sh yaad hai? Aaj use asli script banate hain.

Bina argument chalao: saaf usage message aata hai. ./healthcheck.sh nginx chalao: dono OK. Ab ./healthcheck.sh nginx 1 chalao, disk ki limit ek percent, to FAIL aayega aur echo ? mein 1. Ek nayi cheez dekho: {2:-90} ka matlab hai doosra argument diya ho to wo, warna 90. Ek ek jagah ek hi kaam, aur script ka aakhri jawab exit code mein. Isi tarah ki script ko cron aur monitoring bina insaan ke padh sakte hain.

## Recap aur Bridge

Recap: safe mode, functions, default values aur exit codes. Ab ek script ban gayi jo bharosemand hai. Par wo abhi bhi tabhi chalti hai jab aap khud use chalao. Agla episode: script ko schedule par chalana, aur ek asli backup. Kahaani mein agla kadam: raat do baje, deewar ka timetable, aur aapke bina chalti script.

---

# EPISODE 4: cron aur Backup

## Raat Do Baje Kaun Jaage? (sirf kahaani)

Event ke records ki copy roz raat do baje banani hai, jab hall mein sabse kam bheed hoti hai. Duty manager to us waqt ghar par so raha hoga. Isliye deewar par ek timetable laga hai. Tay waqt par timetable ghanti bajata hai, aur desk ek likhi hui parchi uthakar uske hisaab se kaam karta hai. Parchi paanch baatein kehti hai. Records ek dabbe mein band karo, aur dabbe par aaj ki tareekh aur samay likho. Dabba ek baar khol kar dekho ki saaman sach mein andar hai. Hafte bhar se purane dabbe hata do. Logbook mein ek line likho. Aur dabba asli records ke bagal mein mat rakho: agar wo storeroom hi kharab ho gaya, to asli bhi gaya aur copy bhi. Ab asli naam.

## Ab Asli Naam: cron aur Backup

Deewar ka timetable cron hai: Linux ki ek service jo tay samay par commands aur scripts chalati hai, chahe aap logged in ho ya na ho. Parchi ek backup script hai. Dabba ek tar.gz archive hai, jiske naam mein tareekh aur samay hai. Dabba khol kar dekhna tar -tzf hai, purane dabbe hatana find ke saath -mtime aur -delete, aur logbook ki line ek log file. Alag storeroom ka matlab hai backup kisi doosri disk par, ya cloud storage mein, jo hum S3 ke session mein karenge. Booking website ka backup raat do baje chahiye. Aaj ke episode ka maksad: ek script likhna jo booking website ka backup le, purane backups hataye, aur cron se khud chale.

## cron ka Syntax

crontab -e se aap apna crontab likhte ho, aur crontab -l use dikhata hai. Har line mein paanch time ke khaane aate hain, aur uske baad command. Khaane hain: minute, ghanta, mahine ka din, mahina, aur hafte ka din. Sitara matlab "har". To 0 2 * * * matlab har din ke do baje, zero minute par. /15 * * * har paandrah minute mein. 0 9 * * 1 har somvaar subah nau baje. Ek zaroori baat: cron ka apna environment bahut chhota hota hai. Aapka login wala PATH wahan nahi hota. Isliye script ka poora path likho, jaise /home/ubuntu/backup.sh, aur uska jawab ek log file mein bhejo: >> /var/log/backup.log 2>&1. Warna agar kuch toota to kahin likha hi nahi milega.

## Backup Script ka Design

Achhi backup script paanch kaam karti hai. Pehla, source folder hai ya nahi, ye jaanchna. Doosra, tar.gz banana, jisme naam mein tareekh aur samay ho, taaki har baar alag file bane. Teesra, jaanchna ki archive sahi bani hai: tar -tzf uske andar ki files ki list deta hai, aur list na aaye to archive kharab hai. Chautha, purane backups hatana, jaise find /backups -name "backup-*.tar.gz" -mtime +7 -delete, yaani saat din se purane. Paanchwa, ek line log mein likhna. Aur ek rule jo is script se bhi bada hai: backup kabhi usi disk par mat rakho jahan asli data hai. Disk gayi to dono gaye.

## Lab: Booking Site ka Backup aur cron

Lab. Ye script backup.sh mein likho:

chmod u+x backup.sh karo aur chalao ./backup.sh ~/atithi-booking. Ek .tar.gz banegi. Ab cron: crontab -e mein ye line jodo, apna poora path likh kar: /2 * * * /home/aap/backup.sh /home/aap/atithi-booking >> /tmp/backup.log 2>&1. Do minute baad doosra backup aur log mein nayi line dikhegi. Dhyaan rahe, /tmp sirf abhyas ke liye hai, asli backup kisi doosri jagah, jaise cloud storage mein jaana chahiye, jo hum S3 ke session mein karenge. Test ke baad crontab se do-minute wali line zaroor hata do, warna folder bharta jayega. Ek kami humne pakdi: isi minute dobara chalane par agar source galat ho, to tar -czf pehle se bani achhi file ko 20 byte ki khaali file bana deta hai, aur tar -tzf use bhi theek maanta hai. Ilaaj: pehle file.part naam par banao, jaancho, aur tabhi mv se asli naam do.

## cron Gadbad Kare to

Crontab mein line daal di, aur kuch chala hi nahi. Pehle dekho cron ne script uthayi ya nahi. Ubuntu par grep CRON /var/log/syslog ya journalctl -u cron uska log hai. Red Hat family mein wahi service crond hai aur uska log /var/log/cron mein. Agar cron ne script uthayi par wo fail hui, to teen aam wajah hain. Ek, relative path: script ke andar ./data likha hai, par cron ka kaam karne ka folder alag hota hai. Poora path do. Do, PATH: cron ke paas aapka login wala PATH nahi hota. Crontab ke upar PATH= aur SHELL=/bin/bash likh sakte ho. Teen, percent ka nishaan. Crontab ki line ke andar % ka matlab nayi line hota hai, isliye date +%F seedha crontab mein likhna ho to \%F likhna padta hai. Isliye date wali cheezein script ke andar rakho, crontab mein nahi. Ek aur khatra: agar ek backup abhi chal raha hai aur cron doosra shuru kar de, to dono bhidte hain. flock -n /tmp/backup.lock ./backup.sh ... doosre ko chalne hi nahi deta. Aur @reboot ya @daily jaise chhote naam bhi hote hain, jo aam mauqon par saaf padhe jaate hain.

## Recap aur Bridge

Recap: bash se aap Linux ke roz ke kaam ko automate kar sakte ho. Script likhna, use surakshit banana, aur cron par chadhana. Par jab script mein JSON padhna ho, cloud ki API se baat karni ho, ya logic bada ho jaaye, to bash mushkil ho jaata hai. Agle session mein Python, aur AWS se baat karne ki library, boto3. Kahaani mein agla kadam: parchi kaafi nahi rehti, aur ek trained operations officer aata hai, jo landlord ke office ko phone karke kai halls par ek saath kaam kar sakta hai.
