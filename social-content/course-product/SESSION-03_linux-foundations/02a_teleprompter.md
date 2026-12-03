# 🎙️ 02a: TELEPROMPTER / READ-ALOUD SCRIPT: SESSION-03_linux-foundations

*Extracted word-for-word from `02_script.md` by `tools/teleprompter/extract.py` (voiceover prose only; [VISUAL] directives, code fences and metadata removed; markdown stripped). If you edit spoken text, edit the script first, then re-run extraction. `teleprompter/` videos are built from this file.*

**Spoken words:** ~2,948 · **Episodes:** 4

---

# EPISODE 1: Linux kyun?

## Khaali Hall aur Event Team (sirf kahaani)

Session 1 mein tay hua tha ki Atithi Hotels apni building nahi banayega. Landlord se zaroorat ke hisaab se hall book karega. Aaj pehla hall book ho gaya. Par khaali hall kuch nahi karta. Na lights ka control, na saaman rakhne ki jagah, na koi niyam. Isliye har hall ke saath ek event team aati hai. Ye team Atithi ki apni nahi hai. Ye ek bahari event company ki team hai, jo hall ke andar sab kuch chalati hai: kaun andar aayega, saaman kahan rakha jaayega, aur roz ka hisaab kis logbook mein likha jaayega. Hall book karte waqt hi chunna padta hai ki kaun si company ki team aayegi. Jab tak team nahi aati, hall sirf chaar deewarein hai. Is session ke baad aap is team ke saath itne aaraam se kaam karoge ki kisi bhi hall mein jaao, ghabraoge nahi.

## Control Office aur Instruction Desk (sirf kahaani)

Ab hall ke andar chalte hain. Bijli, lights, AC aur store ki machinery ko koi seedha haath nahi lagata. Unhe team ka core control office chalata hai. Aap Atithi ke engineer ho, aur is hall mein aapka role duty manager ka hai. Aap control office mein ghuskar switch nahi dabaate. Aap ek instruction desk par apni baat likhte ho. Desk us baat ko control office tak pahunchata hai, control office machinery se kaam karwata hai, aur jawab wapas desk par aata hai. Team ka ek manager bhi hai, jiske paas master key hai; uski poori kahaani agle session mein. Aur event companies ek nahi, kai hain. Sabka control office lagbhag ek jaisa hai, par har company ka saaman mangwane ka apna catalogue aur apna tareeka hai. Ek company ka kaam seekh liya, to doosri company mein catalogue badalta hai, kaam ka dhancha nahi. Ab ye kahaani asli naamon mein kholte hain.

## Ab Asli Naam: Linux, Kernel, Shell aur Distributions

Hall asal mein ek VM hai, cloud ki virtual machine. Event team us VM ka operating system hai, aur cloud mein zyadatar wo Linux hota hai. AWS ke servers, Google ke servers, Kubernetes ke nodes, Docker ke containers: inke andar zyadatar Linux chal raha hai. Isliye DevOps mein Linux optional nahi hai. Core control office kernel hai. Memory, CPU, disk aur processes wahi sambhalta hai, aur hardware se seedhi baat sirf wahi karta hai. Instruction desk shell hai, jaise Bash. Aap ls likhte ho, shell use kernel tak pahunchata hai, aur nateeja aapko dikhata hai. Master key wala manager root user hai. Alag event companies distributions hain. Linux asal mein sirf kernel hai; usme tools aur ek package manager jodkar jo poora system banta hai, use distribution kehte hain. Debian family mein Ubuntu hai, jo apt use karta hai. Red Hat family mein RHEL, Rocky aur Fedora hain, jo dnf ya purana yum use karte hain. Alpine bahut chhota hai aur containers mein aam hai. Amazon Linux AWS ke liye bana hai. Concepts sab mein ek jaise hain; fark mostly package manager aur kuch paths ka hai. Jaise hall book karte waqt team chunte ho, waise VM banate waqt ek image chunte ho, aur wahi tay karti hai ki kaun sa distribution chalega. Ye sab open source hai, to koi bhi code padh sakta hai. Interview mein poochha jaaye ki kernel aur shell mein kya fark hai, to jawab: kernel hardware aur processes sambhalta hai, shell user ki commands kernel tak le jaata hai.

## Command ka Dhancha aur Madad Kahan Milti Hai

Terminal kholte hi ek line dikhti hai, jaise asha@atithi-web1:~. Usme user ka naam, machine ka naam yaani hostname, abhi aap kis directory mein ho, ~ matlab home, aur aakhir mein . Dollar ka matlab hai aap normal user ho. Agar # dikhe, to aap root ho, aur har galti bhaari padti hai. Har command ka dhancha ek hi hota hai: command, option, argument. ls -l /etc: ls kaam hai, -l kaam ka tareeka, /etc kis par. Chhote options ek saath likh sakte ho, jaise -la. Ab sabse zaroori aadat: madad kahan milti hai. ls --help chhota summary deta hai. man ls poora manual, jisse q dabakar nikalte ho. Tab key naam poora kar deti hai. Upar ka arrow pichhli command laata hai, history poori list, aur Ctrl+R se purani command ka koi hissa type karke use dhoondh lo. Command atak jaaye to Ctrl+C. Ye chhoti aadatein hi Linux par tez banati hain, aur Session 2 ka assistant bhi yahin kaam aata hai: use poocho ki ye command kya karti hai, phir man se jaanch lo.

## Apna Practice Ground: Teen Raaste

Practice ke liye Linux chahiye, aur teen raaste hain. Ek: cloud ki VM. Isse AWS ya GCP ke free tier se le sakte ho, par free offers ke rules badalte rehte hain aur VM ghante ke hisaab se bill hoti hai, isliye lab ke baad band karna ya hatana yaad rakho. Do: laptop par VM, jaise VirtualBox ya UTM, jo bilkul free hai aur internet ke bina bhi chalti hai. Teen: Windows par WSL, jo ek asli Linux ka hissa deta hai. Mac ka terminal Linux ka kareebi rishtedaar hai, par bilkul wahi nahi: kuch commands ke options alag hain. Isliye is course ke labs ke liye ek Ubuntu VM lo. Teeno raaste theek hain, par ek rakhna, aur uska ek snapshot ya notes rakhna, taaki beech mein bigad jaaye to wapas aa sako.

## Lab: Pehli Command

Lab. Terminal kholo. whoami batata hai aap kaun ho. hostname machine ka naam. uname -a kernel ki jaankari. cat /etc/os-release batata hai kaun sa distribution aur version chal raha hai. Phir ls --help aur man ls kholkar dekho. Ye chaaron commands har naye server par sabse pehle chalte hain, kyunki kisi bhi machine par kaam karne se pehle pata hona chahiye ki aap kahan ho. Screenshot lo aur apni notebook mein output likh lo.

Is session ka ticket, ATITHI-003. Mrs. Mehta kehti hain: "Pehla Linux server mil gaya hai. Mujhe bharosa chahiye ki aap isme ghoom-phir sakte ho, kaam ki cheezein dhoondh sakte ho, aur galti se kuch mita nahi doge." Done when: demo folder bane, cp aur cp -i ka fark tumne dekha ho, naam mein space wali galti samajh aaye, aur log mein se do ERROR wali line grep, sort aur uniq se nikle. Ant mein handover note likhna: abhi asli VM par nahi, container mein kiya hai, ye gap likh dena.

## Recap aur Bridge

Recap: Linux cloud ka base hai. Kernel hardware aur processes sambhalta hai, shell aapki commands kernel tak le jaata hai, aur distributions ek hi kernel ki alag packaging hain. Aur ab aapke paas command ka dhancha, madad ke teen tareeke, aur ek practice ground bhi hai. Ab is machine ka naksha chahiye. Linux ka filesystem Windows se bilkul alag dikhta hai, aur agla episode usi ka naksha hai.

---

# EPISODE 2: Filesystem ka Naksha

## Team ki Ek Master Almari (sirf kahaani)

Event team apna saara kaam ek hi jagah se chalati hai: ek master almari. Do almariyan nahi, alag alag godown nahi. Sab kuch isi ek almari mein hai, folder ke andar folder, aur aakhir mein kaagaz. Almari kholo to sabse pehle kuch bade folders dikhte hain. Team ke har member ka ek personal folder. Ek rulebook folder, jahan har kaam ke niyam likhe hain. Ek logbook folder, jahan roz ka hisaab likha jaata hai. Ek tools folder, jahan kaam ke auzaar rakhe hain. Ek lost-and-found tray, jahan cheezein thodi der ke liye rakhi jaati hain. Manager ka apna alag folder. Ek switch panel, jisse hall ke equipment tak baat pahunchti hai. Aur ek live status board, jo kaagaz nahi hai: wo us pal ka haal dikhata hai. Team ka niyam seedha hai. Kuch kharab ho to logbook dekho. Koi setting badalni ho to rulebook.

## Ab Asli Naam: / se Shuru Hone Wala Filesystem

Windows mein C drive, D drive hote hain. Linux mein koi drive letter nahi. Master almari Linux ka root directory hai, jise / likhte hain. Har file, har directory, har disk aur device usi / ke neeche kahin judta hai. Folder ko Linux mein directory kehte hain, aur kaagaz file hai. Ab har folder ka asli path. Personal folders /home hain, jaise /home/asha. Rulebook folder /etc hai, jahan configuration files rehti hain. Logbook folder /var/log hai; /var mein wo data rehta hai jo badalta rehta hai. Tools folder /usr/bin hai, jahan commands ke programs hain, aur /bin usi ka shortcut. Lost-and-found tray /tmp hai, temporary files ke liye. Manager ka folder /root hai, yaani root user ka home. Ise / mat samajh lena: dono alag cheezein hain, bas naam milta hai. Switch panel /dev hai, jahan devices files ki shakal mein dikhte hain. Aur live status board /proc hai: disk par koi asli file nahi, kernel wahan us pal ki processes ki jaankari dikhata hai. Rule of thumb: kuch kharab ho to /var/log, setting badalni ho to /etc.

## Absolute vs Relative Path, aur Special Symbols

Path do tarah ke hote hain. Absolute path / se shuru hota hai, yaani root se poora raasta, jaise /home/asha/projects. Relative path wahan se shuru hota hai jahan aap abhi khade ho, jaise projects/app. Teen symbols yaad rakho. Ek dot matlab yahin ki directory. Do dots matlab ek level upar. Aur ~ matlab aapka home directory. Aur ek zaroori baat: Linux case-sensitive hai, to App aur app do alag cheezein hain.

## ls -l ko Padhna: Type, Size aur Shortcut

ls sirf naam dikhata hai. ls -l poori kahani. Har line ka pehla akshar batata hai ki ye kya hai: - normal file, d directory, l link yaani shortcut, c device. Phir nau akshar permissions ke, jo agle session mein padhenge. Phir owner aur group, size, tareekh aur naam. ls -lh size ko 4.0K ya 1.2M jaisa padhne layak banata hai. ls -a chhupi files dikhata hai, jinka naam dot se shuru hota hai, jaise .bashrc. Ek chhoti hairat: naye distributions mein ls -l / par bin -> usr/bin dikhta hai. Matlab /bin asli directory nahi, /usr/bin ka shortcut hai, aur tir ke baad wahi asli cheez hai. Programs ki jagah ek hi hai, bas naam do.

## Baaki Directories: /opt, /srv, /mnt aur /boot

/ ke neeche kuch aur directories, jo server par roz milti hain. /opt mein wo software jo distribution ka hissa nahi, jaise kisi bade vendor ka package. /usr/local mein wo tools jo aapne khud lagaye. /srv mein wo data jo ye server bahar serve karta hai, jaise web ki files. /mnt ek khaali jagah hai jahan doosra disk kuch der ke liye jodte hain, yaani mount karte hain; Session 5B mein disk ka poora kaam aayega. /boot mein kernel aur boot ki files hain, aur usse tab tak mat chhedo jab tak pata na ho. Ye sab ek hi rule ka nateeja hai: har cheez ki ek tay jagah, taaki naya admin bhi pehchaan le.

## Lab: Filesystem mein Ghoomo

Lab: pwd se current directory dekho. ls -l / se root ke andar ki saari directories. cd /var/log karo aur ls chalao: yahan system ke logs milte hain. cd ~ se home par wapas. cd .. se ek level upar, aur cd - se pichli jagah par. Ab apne hi haath se /etc mein jaakar ls chalao. Aapko configuration files dikhengi. Phir ls -l / chalao aur bin -> usr/bin wali line dhoondho, ls -la ~ se chhupi files dekho, aur ls -lh /var/log mein sabse badi file ka size padho. Dhyaan: abhi kuch badalna nahi hai, sirf dekhna hai.

## Recap aur Bridge

Recap: ek hi tree, sab kuch / se shuru. Config /etc mein, logs /var/log mein, aur /root alag hai / se. Navigation aa gayi. Ab files banana, copy karna, hatana aur dhoondhna seekhte hain, aur wo bhi safely.

---

# EPISODE 3: Core Commands

## Ek Galti, Poora Server Gaya

Linux mein delete ka koi recycle bin nahi hota. Isliye ye episode commands sikhaata hai, lekin saath mein safe aadat bhi. Ek rule: jo command aap samjhe nahi, wo kabhi production par mat chalao. Aur rm -rf ke saath path hamesha do baar padho. Naye GNU rm ne rm -rf / ko khud rok diya hai, par rm -rf ~ ya khaali variable wale path ko nahi rokta.

## Banana, Copy, Move, Delete

mkdir nayi directory banata hai. touch ek khaali file. cp source dest copy karta hai, directory ke liye cp -r. mv move karta hai aur rename bhi, kyunki rename bas ek move hai. rm file hatata hai, aur rm -r directory ko andar ki cheezon ke saath. Safe aadat: pehle ls se dekho kya hatane wale ho, aur seekhte waqt rm -i ka use karo, jo har delete se pehle poochta hai.

## Overwrite ka Jaal: cp aur mv

Ek aur chup chaap jaal. cp b a agar a pehle se hai, to bina poochhe a ka purana content mita deta hai. mv b a bhi wahi karta hai. Recycle bin nahi, chetavani nahi. Safe aadat: cp -i aur mv -i har overwrite se pehle poochte hain. Jo file pehle se hai use chhodna ho, to cp --update=none, jo naye versions mein purane -n ki jagah hai. Aur folder copy karna ho to cp -r, nahi to cp: -r not specified; omitting directory ka message aata hai. Hamare test mein ye sab Ubuntu 24.04 par yahi nikla. Production par config file badalne se pehle hamesha cp app.conf app.conf.bak, jaise abhi lab mein kiya.

## Dhoondhna: find aur which

Server par file kahan hai? find se. find /var/log -name "*.log" naam se dhoondhta hai. find . -type f -mtime -1 pichle ek din mein badli hui files dikhata hai. which python3 batata hai ki command ka program kis path par hai. Ye teen cheezein roz kaam aati hain, khaaskar jab koi bole ki "kal se kuch toota hai", to pata karo ki kal kaun si file badli.

## Wildcard aur Text Editor

Ek ek naam likhne ki jagah pattern. * matlab kuch bhi, ? matlab ek akshar. ls .log saari log files, rm -i .bak saari backup files, har ek se poochkar. Dhyaan: wildcard ko shell kholta hai, command nahi, isliye rm * par do baar sochna. Jis naam mein space ho, use quotes mein likho: "My Notes.txt". Ab file ke andar badalna. Sabse aasaan nano app.conf: likho, Ctrl+O se save, Ctrl+X se bahar, aur neeche shortcut ki line hamesha dikhti rehti hai. Kabhi kisi server par sirf vi ya vim mile, to teen cheezein. i dabao to likh sakte ho. Esc dabao to likhna band. Phir :wq Enter se save aur bahar, ya :q! se bina save kiye bahar. Ye aakhri wala wahi hai jo har naya student ek baar zaroor dhoondhta hai.

## Lab: Ek Mini Project Folder

Lab. mkdir -p demo/{src,logs,config} ek hi command mein teen folders banata hai. touch demo/src/app.py demo/config/app.conf files banao. cp demo/config/app.conf demo/config/app.conf.bak se backup. mv demo/src/app.py demo/src/main.py se rename. ls -R demo se poora tree dekho. Phir echo new > b, cp b a, cat a se overwrite ka jaal khud dekho, aur cp -i se wahi dobara. Ab ls .conf se dono config files ek saath dekho, aur nano demo/config/app.conf mein ek line likhkar save karo. Aakhir mein rm -r demo se saaf karo, aur dhyaan se padho kya hata rahe ho.

## Recap aur Bridge

Recap: mkdir, touch, cp, mv, rm, find, which, wildcard aur nano. Overwrite ka jaal yaad rakho. Ab ye files ke andar kya hai wo padhna aur filter karna seekhte hain. Agle episode mein pipes ka jaadu hai.

---

# EPISODE 4: Text ka Jaadu aur Apni Linux VM

## Log File mein Ek Line Dhoondho

Atithi ki booking site har request ko log file mein likhti hai, aur jab search page dheemi chalti hai, to pehla sawaal wahi hota hai ki log mein kya likha hai. /var/log mein ek lakh lines ki file hai, aur usme ek error ki line dhoondhni hai. Notepad mein khol ke scroll karoge? Linux ne text ko ek power tool bana diya hai. Aaj hum seekhenge cat, less, head, tail, grep, aur sabse zaroori idea: pipe.

## Padhne ke Tools

cat poori file print karta hai. Badi files ke liye less, jisme upar neeche scroll karke q se bahar nikalte hain. head -n 5 shuru ki paanch lines, tail -n 5 aakhri paanch. Aur sabse popular, tail -f app.log: file ke ant mein jo nayi lines judti hain wo live dikhata hai. Deploy ke waqt isse logs dekhna DevOps ki roz ki aadat hai.

## grep aur Pipe

grep ERROR app.log sirf wo lines dikhata hai jisme ERROR hai. grep -i case ignore karta hai, grep -v ulta, grep -n line number ke saath. Ab pipe: |, jo ek command ka output doosri command ka input bana deta hai. grep ERROR app.log | sort | uniq -c batata hai ki kaun si error kitni baar aayi. Chhoti commands ko jod kar bada kaam, yahi Linux ka philosophy hai.

## Redirect aur Ginti ke Chhote Tools

Output sirf screen par kyun? > output ko file mein likhta hai, par purani file mita kar. >> file ke ant mein jodta hai. grep ERROR app.log > errors.txt. Errors ke liye alag raasta hai, 2>, jaise ls /nonexistent 2> err.txt. Ab chhote tools jo pipe mein kaam aate hain. wc -l lines gintata hai. sort -n numbers ko sahi kram mein lagata hai. cut -d, -f2 comma wali file ka doosra column nikalta hai. uniq -c gintata hai, par sirf paas paas ki repeat lines, isliye pehle sort. grep -c ERROR app.log seedha ginti deta hai. Badi file par chalane se pehle ek chhota sample banao aur socho ki kitna output aana chahiye. Phir asli file par chalao.

## Lab: Apni Linux VM aur Log Analysis

Lab. Ek Linux VM lo, VirtualBox ya cloud ki free-tier. Uspar SSH karo. SSH ek encrypted connection hai, jisse doosri machine ka terminal aapke laptop par chalta hai. Pehli baar SSH poochega ki is machine ki pehchaan par bharosa hai ya nahi, aur yes likhne par wo use yaad rakh leta hai. Keys ka poora kaam agle session mein hai. Ek sample log banao: printf "INFO start\nERROR db timeout\nERROR db timeout\nWARN slow\n" > app.log. Ab grep ERROR app.log | sort | uniq -c chalao, aur dekho ki "db timeout" do baar aaya hai. Phir grep ERROR app.log > errors.txt aur wc -l errors.txt se dekho ki do lines hain. Ye ek mini incident investigation hai, jo asli servers par bhi bilkul isi tarah hoti hai.

## Recap aur Bridge

Recap: padhna, filter karna, pipe se jodna, aur redirect se report file banana. Aapke paas ab Linux ki neev hai: filesystem ka naksha, navigation aur text tools. Agle session mein users, groups, permissions aur SSH keys: server ko safe kaise rakhte hain. Kahaani mein wahi agla kadam hai: event team ke ID cards, folders par taale, aur hall ka back door.
