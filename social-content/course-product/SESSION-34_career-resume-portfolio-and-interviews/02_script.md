# ✍️ 02: SCRIPT — SESSION-34: Career: Resume, Portfolio and Interviews
### *DevOps with AI: Build, Ship, Fix — Original Hinglish Script (Faceless Production Edition)*
*Rules: 3s visual hook + promise + course story (Atithi Hotels) + hands-on lab in every episode + binge bridge. Topic map: `SYLLABUS_BLUEPRINT.md` (original wording). Story words: `ANALOGY_STORY.md` (version 2). Story scenes use story words only; real names come in a separate "Ab asli naam" scene; teaching and lab scenes use real names only.*

## 🎯 Production Metadata
- **Script ID:** `DEVOPS-S34`
- **Story version:** v2 (2026-12-03). Career module roll-out.
- **Focus:** Turning the work of Sessions 1 to 33 into checkable evidence: the evidence ledger (real, local, emulator, paper, partial), resume bullets (verb, what, one number), how a keyword filter reads a resume and why a false claim is a worse resume, LinkedIn headline and summary that say what you have not done, project cards from tickets, a portfolio folder that scans clean (what never gets published), the two-minute walk-through of a ticket, failure stories, the honest "I have not done that" answer, and a small weekly routine. No salary, placement or hiring promises anywhere.
- **Builds on:** every session, through its handover note. Especially Session 8 and 20 (never show account numbers or keys), Session 16 (removing a file does not remove it from history), Session 20 (secret-scan hook), Session 31 (the capstone as the portfolio's centre) and Session 33 (the course's last lesson).
- **Story position:** All zoom levels. Atithi chal raha hai. Mrs. Mehta ab ek **handover pack** maangti hain, jise agla engineer padh sake aur jis par bharosa kar sake. Aapke apne handover cards hi wo pack hain. Is session mein kahaani halki hai: har episode mein ek chhota story scene aur ek decoder, baaki sab asli naam.
- **Story words introduced:** handover pack (the career pack: evidence ledger, resume, LinkedIn, portfolio, walk-through), handover cards ki shelf (the 33 handover notes), paanch mohar (the statuses real, local, emulator, paper, partial), nakli landlord (an emulator such as moto), pack ka pehla panna (the resume), shabd-list wala clerk (an applicant tracking system), naukri ka notice (the job description), dukaan ki khidki (LinkedIn and the portfolio repo), peeche ka band kamra (secrets that are never published), torch ke saath chakkar (`portfolio_scan.py`), Mrs. Mehta ka "ek ticket samjhao" (the two-minute walk-through). The word "ledger" stays out of story scenes, because the story's ledger is the SQL database (Session 13); "evidence ledger" is the real name of the file `ledger.csv`. Landlord, practice on your laptop, as-built map, staff ID, master plan pichhle sessions se.
- **Lab project:** an evidence ledger, a resume that passes `claims_check.py`, a keyword comparison, a portfolio folder that passes `portfolio_scan.py`, and a recorded two-minute walk-through.
- **Cost rule:** free. Python 3 only. No cloud account is needed. Never paste a real key, account number or subscription ID into a sample, a chat or a public repo.
- **Episodes:**
  - Episode 1: Apna Kaam Ginti Mein: Evidence Ledger
  - Episode 2: Resume Jo Padhi Jaaye: Bullets aur Keywords
  - Episode 3: LinkedIn aur Portfolio: Sach Dikhao, Raaz Chhupao
  - Episode 4: Do Minute Mein Ek Ticket aur Hafte ka Rutine

---

# 📺 EPISODE 1: Apna Kaam Ginti Mein

### [00:00 – 01:15] Scene 1: Handover Pack (sirf kahaani)
**[VISUAL: Atithi is running: halls, passages, stalls, the control room, all lit. Mrs. Mehta at her desk: "Ek handover pack chahiye, jise agla engineer padh sake aur jis par bharosa kar sake." You open your shelf of handover cards, one card per session, each with two halves: "kya bana" and "kya nahi hua". Five stamps beside the shelf: done for real at the landlord's; done on your own laptop; done in front of a dummy landlord; only read on paper; half done. You stamp each item. Only the first two go into the pack plainly; the dummy-landlord ones go in with a clear note; the paper ones stay out. A card that says "kya nahi hua: standby office ka switch dekha nahi" means that line never goes into the pack as "done".]**

**(Voiceover):**
Atithi chal raha hai. Halls, passages, stalls, control room, sab jal rahe hain. Ab Mrs. Mehta kehti hain: "Ek handover pack chahiye, jise agla engineer padh sake aur jis par bharosa kar sake." Aap apni shelf kholte ho. Har session ka ek handover card, aur har card ke do hisse: kya bana, aur kya nahi hua. Paas mein paanch mohar. Landlord ke yahan sach mein kiya. Apne laptop par kiya. Ek nakli landlord ke saamne kiya. Sirf kaagaz par padha. Aur aadha hua. Har cheez par ek mohar. Pack mein pehli do seedhe jaati hain. Nakli landlord wali saaf note ke saath. Aur kaagaz wali bahar. Jis card par likha hai "standby office ka switch dekha nahi", wo line pack mein "kiya" bankar kabhi nahi jaati. Ab asli naam.

### [01:15 – 01:50] Scene 2: Ab Asli Naam: Evidence Ledger
**[VISUAL: A decoder card: the handover pack → your career pack (evidence ledger, resume, LinkedIn, portfolio, two-minute walk-through); the shelf of cards → the 33 handover notes (Ticket, Built, Known gaps, Next ticket); "kya bana" / "kya nahi hua" → Built / Known gaps; the five stamps → the statuses real, local, emulator, paper, partial in `ledger.csv`; the dummy landlord → an emulator such as moto; the standby office switch → RDS Multi-AZ failover (Session 13).]**

**(Voiceover):**
Handover pack hai aapka career pack: evidence ledger, resume, LinkedIn, portfolio aur do minute ka walk-through. Shelf ke cards hain teentis handover notes, aur unke do hisse Built aur Known gaps. Paanch mohar hain `ledger.csv` ke paanch status: real, local, emulator, paper aur partial. Nakli landlord hai moto jaisa emulator. Aur standby office ka switch hai RDS ka Multi-AZ failover.

### [01:50 – 02:50] Scene 3: Kya Aapne Ye Sach Mein Kiya Hai?
**[VISUAL: An interview table. The interviewer circles one line on a resume: "Managed production EKS clusters". A question mark grows over it. The candidate's smile freezes. Cut to a calm candidate pointing at a different line with a number beside it.]**

**(Voiceover):**
Interview mein ek line par gol nishaan lagta hai: "production EKS clusters manage kiye." Interviewer poochta hai: "kitne node? upgrade kaise kiya?" Agar aapne EKS sirf padha tha, to wahi ek line puri resume ka bharosa tod deti hai. Ab doosra candidate: uski line mein ek number hai, aur wo bata sakta hai kaise check kiya. Is course ke teentis kadam ke baad aapke paas ek khazana hai jo bahut kam logon ke paas hota hai: har session ka handover note. Aaj hum use ek evidence ledger mein badlenge, aur ek chhota checker aapki resume ko wahi jhooth pakadne denge jo interviewer pakadega.

### [02:50 – 03:55] Scene 4: Teentis Handover Notes, Ek Khazana
**[VISUAL: Thirty-three folders in a row, each with a card: Ticket, Built, Known gaps. Two cards zoom in side by side: "Built: ALB, target group, ASG with ELB health checks" and "Known gaps: TLS, listener rules not tested". A green bracket on Built, a red bracket on Known gaps.]**

**(Voiceover):**
Har guide ke ant mein aapne ek handover note likha: Ticket, Built, Known gaps, Next ticket. Dhyan se dekho. Built wo hai jo aap sach mein bana chuke ho: wahi aap claim kar sakte ho. Known gaps wo hai jo nahi hua, ya jisme kuch chhoota: wahi aap claim nahi kar sakte, ya sirf qualifier ke saath. Jaise Session thirteen ka note kehta hai ki Multi-AZ failover dekha nahi gaya. To resume mein "Multi-AZ failover configure kiya" likhna jhooth hai, bhale hi aapne RDS chalaya ho. Mrs. Mehta ka ticket yahi hai: ye sab ek jagah chahiye, jo koi naya engineer padh sake aur jis par bharosa kar sake.

### [03:55 – 05:05] Scene 5: Paanch Status: Real Se Paper Tak
**[VISUAL: Five coloured tags on a table of tools. real (green): EC2, ALB, RDS, GKE, Azure. local (blue): Docker, kind, Jenkins practice stack. emulator (yellow): boto3 against moto. partial (orange): GHCR. paper (red): EKS, Kafka, the real Claude API.]**

**(Voiceover):**
Ledger mein har tool ka ek status hota hai. Real: aapne use asli cloud account ya asli service par chalaya. Local: aapne use apne laptop ya containers mein asli roop se chalaya. Emulator: aapne use nakli AWS jaise moto ke saamne chalaya, aur wo likhna padega. Paper: aapne sirf padha ya likha. Aur partial: kuch chala, kuch nahi, jaise ek registry jahan sab kuch asli token ke saath test nahi hua. Resume mein real aur local likh sakte ho, number ke saath. Emulator ho to saaf likho. Paper nahi likhna. Aur is course ne kuch tools asli roop se chalaye hi nahi: EKS, Kafka, aur asli Claude API call. Ye ledger mein paper hain, chahe job description unhe maange.

### [05:05 – 08:55] Scene 6: Lab: Ledger aur Jhooth Pakadne Wala Checker
**[VISUAL: A terminal. `python3 claims_check.py ledger.csv sample_resume.md`. Eight bullets scroll: three green OK, five red WARN. Under three of them the lines "claims Amazon EKS but the ledger says paper", "claims Kafka ...", "claims Claude API ...". A final line: "3 of 8 bullets pass".]**

**(Voiceover):**
Is session ka ticket, ATITHI-034. Mrs. Mehta kehti hain: "Ye sab kaam ek jagah chahiye, jo koi bhi naya engineer padh sake, aur jis par bharosa kar sake." Done when: ledger imaandaar ho, ek theek ki hui resume checker se paas ho, keywords sirf sach bolkar badhein, portfolio mein koi raaz na ho, aur aap ek ticket do minute mein samjha sakein. Ant mein handover note likhna: koi asli applicant tracking system, LinkedIn ya interview test nahi hua, ye gap likh dena. Ab lab. `lab_files` mein `ledger.csv`, ek nakli resume aur `claims_check.py`. Pehle `selfcheck.sh` chalao: chaudah PASS. Phir checker ko nakli resume par chalao. Aath bullets, sirf teen paas. Dhyan do kyun fail hue. Ek: EKS, Kafka aur Claude API ledger mein paper hain, to checker naam leke batata hai. Do: "worked on Terraform and various other tools" mein na number hai, na kuch pakka. Teen: "Set up Jenkins pipelines" mein koi number nahi. Phir `resume_fixed.md` chalao: chhah mein se chhah paas, exit code zero. Dekho humne kya kiya: Kafka ko dhundhla nahi kiya, hata diya, aur wo bullets daale jo hum bacha sakte hain.

### [08:55 – 09:40] Scene 7: Recap aur Bridge
**[VISUAL: The handover notes feeding a ledger, the ledger feeding a green stamp on a resume line. A door ahead labelled "Episode 2: the resume a reader can check".]**

**(Voiceover):**
Yaad rakho: handover note ka Built claim hai, Known gaps wo jo nahi kar sakte. Ledger mein paanch status. Aur checker sirf utna jaanta hai jitna ledger bolta hai, isliye ledger sach likhna zaroori hai. Ab agla sawaal: ek bullet kaise likhein ki padhne wala usse check kar sake, aur ek keyword filter use kaise padhta hai? Episode do mein. Kahaani mein agla kadam: pack ka pehla panna, aur shabd-list wala clerk.

---

# 📺 EPISODE 2: Resume Jo Padhi Jaaye

### [00:00 – 01:00] Scene 1: Pack ka Pehla Panna (sirf kahaani)
**[VISUAL: Before the pack reaches Mrs. Mehta, a clerk at her office holds the first page next to a job notice and ticks every word that appears in both. Then Mrs. Mehta reads the page for a few seconds and looks only for numbers she can check: "ek hall rok diya, nabbe second mein naya aa gaya". A line padded with a word you never did passes the clerk, and then Mrs. Mehta asks one question about it and the whole page loses her trust.]**

**(Voiceover):**
Pack Mrs. Mehta tak pahunchne se pehle unke office ka ek clerk pehla panna naukri ke notice ke saath rakhta hai, aur har wo shabd ginta hai jo dono mein hai. Phir Mrs. Mehta panna kuch hi second dekhti hain, aur sirf wo numbers dhundhti hain jo wo jaanch sakein: "ek hall rok diya, nabbe second mein naya aa gaya". Ab socho, kisi ne panne mein wo shabd bhar diya jo usne kabhi kiya hi nahi. Clerk ki ginti badh gayi. Par Mrs. Mehta ne usi line par ek sawaal poocha, aur poore panne ka bharosa gaya. Ab asli naam.

### [01:00 – 01:25] Scene 2: Ab Asli Naam: Resume aur ATS
**[VISUAL: A decoder card: the first page → your resume; the clerk with a word list → an applicant tracking system (ATS) or keyword filter; the job notice → the job description; numbers she can check → a bullet with one checkable number; "ek hall rok diya" → the Session 11 load balancer test with EC2 instances; the padded word → a false keyword claim.]**

**(Voiceover):**
Pehla panna hai aapki resume. Shabd-list wala clerk hai applicant tracking system, yaani keyword filter, aur naukri ka notice job description. Jaanchne layak number hai bullet ka number, jaise Session eleven mein EC2 instance rokne wala test. Aur bhara hua shabd hai jhootha keyword.

### [01:25 – 02:15] Scene 3: Kuch Hi Second Ka Pehla Nazar
**[VISUAL: A resume under a stopwatch. Two bullets glow. One: "Worked on various tools". Other: "Provisioned a 10-resource AWS network with Terraform in about 26 seconds". The second gets a tick; the first fades.]**

**(Voiceover):**
Jo bhi aapki resume padhta hai, wo kuch hi der dekhta hai, aur wo number dhundhta hai. "Kai tools par kaam kiya" se kuch pata nahi chalta. "Das resources ka AWS network Terraform se lagbhag chhabbees second mein banaya, phir doosra plan chalaya aur No changes aaya" se bahut kuch pata chalta hai. Ye wahi line hai jo Session twenty-seven ke Done when se aayi. Aapko nayi cheezein ghadhni nahi hain: aapke tickets mein pehle se number likhe hain, aur wo sach hain.

### [02:15 – 03:25] Scene 4: Bullet ka Formula
**[VISUAL: A three-block formula: [past-tense verb] + [what you made] + [one number someone can check]. Below it, five handover lines turn into five bullets one by one: the load balancer (ninety seconds), Terraform (twenty-six seconds), the alert (one hundred sixty-one seconds), the model gate (precision zero point one zero), GKE autoscaler (two to five in about forty seconds).]**

**(Voiceover):**
Bullet ka formula: past tense ka kaam wala shabd, aapne kya banaya, aur ek number jo koi check kar sake. Number kahan se? Done when table se. Load balancer ka ticket: ek instance rok diya, lagbhag nabbe second baad group ne use badal diya. Bullet: "Application Load Balancer banaya, do EC2 instances ke saath, aur ek failed instance lagbhag nabbe second mein replace hote dekha." Prometheus ka alert ek sau ikkasath second mein fire hua. GKE autoscaler do se paanch replicas mein lagbhag chaalees second mein gaya. Teen bullet apne notes se likho, har ek tees shabd se kam. Aur dhyan: "Responsible for", "worked on", "various", "expert" jaise shabd bullet ko kamzor karte hain.

### [03:25 – 04:30] Scene 5: Keyword Filter, Aur Ek Imaandaari
**[VISUAL: A job description and a resume side by side; matching words light up. A counter: "7 of 19 skills". A banner: "Real systems differ. This is only the idea."]**

**(Voiceover):**
Kai companies resume pehle ek software se guzaarti hain, jise applicant tracking system kehte hain. Ek seedhi si baat: wo shabd dhundhta hai. Agar job description mein "Kubernetes" hai aur aapki resume mein wo shabd nahi, to wo aapke liye anjaan hai, chahe aapne kind par teen node ka cluster chalaya ho. Par ek imaandaari: alag alag system alag tarah kaam karte hain, aur humne asli ATS test nahi kiya. Hamara `keyword_match.py` sirf idea dikhata hai: kitne shabd match hue, kaun se missing. Plain layout rakho: ek page, simple headings. Do column, table aur image ke andar likha text kai parsers ko ulajhata hai. Ye aadat hai, naapa hua niyam nahi.

### [04:30 – 08:00] Scene 6: Lab: Sach Se Numbers Badhao
**[VISUAL: Terminal: `keyword_match.py ... resume_fixed.md` shows "7 of 19 (37%)", missing list. Then `resume_full.md`: "17 of 19 (89%)", missing: eks, kafka. A red stamp over EKS and Kafka: "do not add".]**

**(Voiceover):**
Lab. `keyword_match.py` ko job description aur `resume_fixed.md` par chalao: unnees mein se saat, saintalees percent. Missing mein bash, Kubernetes, Linux, Python, S3 jaise naam. Par ye sab skills course ne sikhaye aur chalaye. To `resume_full.md` chalao, jisme har ek ke liye ek sacchi bullet hai: pehle checker se tera mein se tera bullet paas, phir keyword saintalees se badhkar unaanve percent, yaani unnees mein se satrah. Bache sirf do: EKS aur Kafka. Wo course ne chalaye nahi, isliye wo missing hi rahenge. Aur ek sabak: nakli resume ka bhi score saintalees percent tha, kyunki jhoothi EKS aur Kafka ki lines match gina gayin. Jhooth se number badhta hai, par resume kharab hoti hai, kyunki interviewer us line ke baare mein poochega. Agar kisi job mein koi skill maangi hai jo aapne nahi chalayi, to ek chhoti sachchi line likho, jaise "Learning: Amazon EKS", aur sirf tab jab wo sach ho.

### [08:00 – 08:35] Scene 7: Recap aur Bridge
**[VISUAL: A resume page with green ticks; beside it an empty LinkedIn profile and an empty repository folder. A door: "Episode 3: LinkedIn and the portfolio".]**

**(Voiceover):**
Bullet: kaam wala shabd, kya banaya, ek number. Keyword: sirf sach se badhao. Ab resume ek jagah hai, par log aapko LinkedIn par bhi dhundhenge, aur aapka GitHub folder bhi dekhenge. Wahan ek galti sab kuch bigaad sakti hai: ek chhooti hui key. Episode teen mein. Kahaani mein agla kadam: dukaan ki khidki, aur peeche ka band kamra.

---

# 📺 EPISODE 3: LinkedIn aur Portfolio

### [00:00 – 01:10] Scene 1: Dukaan ki Khidki (sirf kahaani)
**[VISUAL: A shop window at the front of Atithi. In it three tidy items with labels: a name board, three short lines about you, three cards from your favourite tickets; one line on the board says plainly what you have not done yet. Behind the glass, a back room door, firmly locked: keys, the landlord account number, the as-built map, staff ID passwords. Before the window opens you walk the whole window with a torch, looking for anything from the back room that slipped out. A flashback: a key once lay in the window; the lock is changed first, then the window's old photos are cleaned, because people may already have photographed it.]**

**(Voiceover):**
Atithi ke saamne ek dukaan ki khidki. Usme teen saaf cheezein: ek naam ka board, aapke baare mein teen chhoti lines, aur aapke pasandida tickets se teen card. Board par ek line saaf kehti hai ki aapne kya abhi tak nahi kiya. Khidki ke peeche ek band kamra: chaabiyan, landlord ka account number, as-built map, aur staff ID ke password. Khidki kholne se pehle aap torch lekar poori khidki ka chakkar lagate ho, ki peeche ke kamre se kuch bahar to nahi aa gaya. Aur agar kabhi ek chaabi khidki mein reh gayi thi, to pehle taala badlo, phir khidki ki purani tasveerein saaf karo, kyunki kisi ne shayad tasveer pehle hi le li ho. Ab asli naam.

### [01:10 – 01:50] Scene 2: Ab Asli Naam: LinkedIn, Portfolio aur Secrets
**[VISUAL: A decoder card: the shop window → your LinkedIn profile and your GitHub portfolio repo; the name board → the headline; three short lines → the summary; three cards → project cards (Problem, Built, Checked, Next); the line about what you have not done → a stated limit, like "I have not run EKS or Kafka"; the back room → secrets that are never published (keys, account numbers, Terraform state files, `.env`, kubeconfig, passwords); the torch walk → `portfolio_scan.py` plus the Session 20 pre-commit hook; change the lock first → rotate the leaked key; clean the old photos → rewrite Git history (Session 16).]**

**(Voiceover):**
Dukaan ki khidki hai aapka LinkedIn profile aur GitHub portfolio repo. Naam ka board hai headline, teen lines summary, aur teen card project cards. Band kamra hai secrets: keys, account numbers, Terraform state, `.env` aur kubeconfig. Torch ka chakkar hai `portfolio_scan.py` aur Session twenty ka pre-commit hook. Aur "pehle taala badlo, phir tasveerein saaf karo" ka matlab hai pehle key rotate karo, phir Git history saaf karo.

### [01:50 – 02:40] Scene 3: Headline aur Summary
**[VISUAL: A headline card: "DevOps engineer in training: Linux, AWS, Terraform, Kubernetes, Prometheus (hands-on labs)". Below it a summary in three short lines; the third line, "I have not run EKS or Kafka", is highlighted.]**

**(Voiceover):**
Headline mein role aur do ya teen tools likho jo ledger mein real ya local hain. Summary teen chhoti lines ki: maine kya banaya, kaise check kiya, aur main kya dhundh raha hoon. Ek cheez jo log kam likhte hain: apni seema. "Maine EKS aur Kafka nahi chalaye." Sunne mein ajeeb lagta hai, par isse baaki sab zyada bharosemand lagta hai, kyunki aap saaf bata rahe ho ki kahan tak gaye. Ye bilkul wahi hai jo aap handover note ke Known gaps mein likhte aaye ho.

### [02:40 – 03:45] Scene 4: Project Card: Ticket Chaar Line Mein
**[VISUAL: A project card built from ATITHI-020: Problem, Built, Checked, Next. The "Next" line, "restrict the role to an environment (not tested yet)", is highlighted.]**

**(Voiceover):**
Project card ek ticket hai chaar line mein. Problem, Built, Checked, Next. Misaal: Session twenty. Problem: deploy karne wali pipeline ke paas aksar ek secret key hoti hai, jo leak ho sakti hai. Built: GitHub Actions workflow, ek required check, ek approval wala environment, aur AWS ka OIDC role. Checked: deploy bina kisi stored key ke chala, aur doosri branch se chalane par role ne mana kar diya. Next: role ko branch ki jagah environment tak seemit karna, jo humne abhi test nahi kiya. Dekho, Next mein ek asli known gap hai. Ye likhna theek hai, aur imaandaar lagta hai. Teen aise card likho, apne pasandida tickets se.

### [03:45 – 05:00] Scene 5: Portfolio aur Jo Kabhi Nahi Jaana Chahiye
**[VISUAL: A repository tree: README with the eight steps of a user's request, a diagram, a recorded rollback clip, links to handover notes. Beside it a red list: .env, terraform.tfstate, kubeconfig, id_rsa, access keys, account numbers, subscription IDs.]**

**(Voiceover):**
Portfolio ek repo ho: README mein user ki request ke aath kadam, DNS se database tak aur wapas, ek architecture diagram jo aapne khud banaya, ek kharab release ka rollback record, aur handover notes ke links. Course ki files ko jyon ka tyon mat copy karo: unka link do aur apne results jodo. Aur jo kabhi nahi jaana chahiye: state files, `.env`, private keys, kubeconfig, access keys, AWS account number, Azure subscription aur tenant ID, aur wo screenshot jisme ye dikhte hon. Agar kabhi asli cheez commit ho gayi, to use leak maano: key badlo, phir history saaf karo. Sirf file hata dena kaafi nahi, jaisa Session sixteen mein dikha. Aur Session twenty ka pre-commit hook lagao taaki dobara na ho.

### [05:00 – 08:15] Scene 6: Lab: Scan Karo, Phir Chhaapo
**[VISUAL: Terminal. `make_sample_portfolio.sh /tmp/s34`. `portfolio_scan.py /tmp/s34/bad` prints five FOUND lines: an .env file, a password assignment, a Terraform state file, an access key "AKIA***", an account number "1234***", then "5 finding(s)". `portfolio_scan.py /tmp/s34/good` prints "0 finding(s)".]**

**(Voiceover):**
Lab. `make_sample_portfolio.sh` do folder banata hai: ek mein nakli raaz lagaye hue, ek saaf. Dhyan rakho: ye raaz nakle hain, kabhi asli mat daalna. Ab `portfolio_scan.py` bure folder par chalao: paanch cheezein milti hain: ek `.env` file, ek password wali line, ek state file, ek access key, aur ek ARN mein account number. Aur ek zaroori baat: scanner har value chhupa kar dikhata hai, `AKIA` ke baad teen taare, taaki uska output khud safe ho. Exit code ek. Achhe folder par zero findings, exit code zero. Ab apne portfolio par chalao. Agar kuch mile, to pehle use theek karo, phir kisi ko link bhejo. Aur yaad rakho: ye scanner chhe tarah ke pattern jaanta hai, sab nahi. Isliye Session twenty ka hook bhi rakho.

### [08:15 – 08:45] Scene 7: Recap aur Bridge
**[VISUAL: A clean profile and a repo folder with a green "0 finding(s)". A door: "Episode 4: one ticket in two minutes".]**

**(Voiceover):**
Recap: headline aur summary mein sirf real aur local, saath mein apni seema. Project card chaar line ka. Portfolio scan zero par, tab hi link bhejo. Ab aakhri kadam: interview mein ek ticket do minute mein. Kahaani mein agla kadam: Mrs. Mehta ka sawaal, "ek ticket samjhao", aur pack saunpna.

---

# 📺 EPISODE 4: Do Minute Mein Ek Ticket

### [00:00 – 01:05] Scene 1: Pack Saunpna (sirf kahaani)
**[VISUAL: Mrs. Mehta opens the handover pack and says: "Ek ticket samjhao, do minute mein." A sand timer. Six cards drop into six slots: the ticket, what was made, how it was checked, what broke, what is still missing, the next step. Then she asks about something you never did; you say so plainly and say what you did instead. She nods, closes the pack and keeps it. A wide shot: the whole Atithi story from the first empty rented hall to the expo, the control room and the service hatch, all lit. The pack is handed over.]**

**(Voiceover):**
Mrs. Mehta pack kholti hain aur kehti hain: "Ek ticket samjhao, do minute mein." Aap chhe hisson mein batate ho: ticket kya tha, kya banaya, kaise jaancha, kya toota, kya abhi bhi baaki hai, aur agla kadam. Phir wo ek aisi cheez poochti hain jo aapne kabhi ki hi nahi. Aap seedha kehte ho: "ye maine nahi kiya, par maine ye kiya, aur main pehle ye dekhunga." Wo sir hilati hain aur pack rakh leti hain. Aapne ek khaali kiraye ke hall se shuru kiya tha. Aaj expo, control room aur service hatch tak sab jal raha hai, aur pack saunpa ja chuka hai. Ab asli naam.

### [01:05 – 01:35] Scene 2: Ab Asli Naam: Walk-through aur Interview
**[VISUAL: A decoder card: Mrs. Mehta's "ek ticket samjhao" → the interview question "tell me about a project"; the six slots → ticket, built, checked, broke, gap, next; the question about something you never did → "I have not used that"; handing over the pack → applying with a checked resume, a clean portfolio and a recorded walk-through.]**

**(Voiceover):**
"Ek ticket samjhao" hai interview ka sawaal, "apne kisi project ke baare mein batao". Chhe hisse hain ticket, built, checked, broke, gap aur next. Jo kabhi nahi kiya uska jawab hai imaandaar "maine ye use nahi kiya". Aur pack saunpna hai checked resume, saaf portfolio aur recorded walk-through ke saath apply karna.

### [01:35 – 02:05] Scene 3: Ek Ticket, Do Minute
**[VISUAL: A two-minute sand timer. Six cards drop into six slots in order: ticket, built, checked, broke, gap, next.]**

**(Voiceover):**
Interviewer kehta hai: "apne kisi project ke baare mein batao." Do minute. Agar aap ek ticket ko chhe hisson mein bata sakte ho, to aapko kabhi ghabrana nahi padega. Ye chhe hisse yaad rakho: ticket, maine kya banaya, kaise check kiya, kya toota, ek known gap, aur agla kadam.

### [02:05 – 03:20] Scene 4: Ek Misaal, Asli Numbers Ke Saath
**[VISUAL: The Session 11 diagram. A voice track plays over it: ticket, built, checked (five and five), broke (about forty seconds of 502, then healthy, then replaced about ninety seconds after the stop), gap (TLS not tested), next (add HTTPS).]**

**(Voiceover):**
Misaal Session eleven. "Ticket ye tha ki ek instance girne par bhi traffic chalta rahe. Maine ek Application Load Balancer banaya, ek target group jo har tees second health check karta hai, aur uske peeche ek Auto Scaling group. Check ke liye das requests bheje, jo paanch aur paanch mein bante. Phir ek instance par nginx band kiya: lagbhag chaalees second tak kuch requests ko 502 mila, phir target unhealthy hua aur har request doosre instance se do sau aayi, aur band karne ke lagbhag nabbe second baad group ne instance badal diya. Maine TLS aur listener rules test nahi kiye. Agla kadam HTTPS jodna hota." Ek baar phone par record karo, ek baar suno, aur jo chhe hisson mein nahi aata use kaat do.

### [03:20 – 04:30] Scene 5: Failure Kahaniyan
**[VISUAL: Six story cards on a table: label trap (26), OIDC sub (20), snapshot billing (10), secret in a layer (22), Argo rollback refused (31B), key inactive for five more seconds (9). Two cards get picked up and turned into three-line stories.]**

**(Voiceover):**
Interviewer poochta hai: "kuch galat hua to bataiye." Course ne aapko asli kahaniyan di hain. Session twenty-six: ServiceMonitor par `release: monitoring` label nahi tha, to na target bana na error aaya; silent failure. Session twenty: OIDC role har baar fail hua kyunki `sub` mein owner aur repo ke ID aate hain, naam nahi. Session ten: image hatane ke baad bhi snapshot bacha raha aur bill chalata raha. Session twenty-two: Docker layer mein gaya secret history mein rah gaya. Session thirty-one B: auto-sync on tha to `argocd app rollback` mana ho gaya, wapas jaane ka raasta Git revert tha. Do kahaniyan chuno, aur har ek teen vakya mein: kya socha tha, kya hua, maine kya badla.

### [04:30 – 05:40] Scene 6: "Ye Maine Nahi Kiya"
**[VISUAL: Two answers. A red one: a candidate talking confidently about EKS node groups, then a long silence. A green one: "I have not used EKS in a project. I ran the same idea on GKE, and here is what I would check first."]**

**(Voiceover):**
Jab koi aisa tool poochhe jo aapne nahi chalaya, jaise EKS ya Kafka, bluff mat karo. Kaho: "Maine ise kisi project mein use nahi kiya. Wahi idea maine GKE par chalaya hai, aur main sabse pehle ye do cheezein dekhunga." Ye jawab sach hai, aur ye dikhata hai ki aap kaise sochte ho. Mock round ke liye apne paanch Done when row chuno aur har ek par ek vakya mein jawab do ki aapko kaise pata ki wo kaam karta hai. Jaise Session fourteen: "NAT ka route hataya to private instance se curl time out hua, route wapas lagaya to do sau aaya." Jo ek vakya mein na bata sako, wo lab dobara karne ki nishani hai.

### [05:40 – 09:10] Scene 7: Lab: Record Karo, Aur Course ka Anth
**[VISUAL: A phone propped against a mug, a green recording dot. Then a weekly card: Day 1 job description and the two checks, Day 2 record and listen, Day 3 scan the portfolio, Day 4 a few well-matched applications, Day 5 repeat one lab. The final shot: a resume with green ticks, a portfolio repo with "0 finding(s)", and a recorded walk-through.]**

**(Voiceover):**
Aakhri lab. Apne ek ticket ka do minute ka walk-through phone par record karo, saari chhe cheezein ke saath, aur ek baar suno. Phir ek chhota hafte ka rutine, jo humne test nahi kiya, bas suggestion hai: pehla din ek job description lo aur dono checks chalao. Doosre din record karo aur suno. Teesre din portfolio scan karo. Chauthe din kuch achhi tarah milti hui applications bhejo, har ek mein wahi resume jo checker se paas ho. Paanchve din ek lab dobara karo jo aap ek vakya mein nahi bata paaye. Aur ant mein handover note likho: koi asli ATS, LinkedIn ya interview test nahi hua, aur koi naukri ya tankhwah ka vaada nahi. Ab aapke paas hai ek imaandaar evidence ledger, ek resume jise koi bhi check kar sakta hai, ek saaf portfolio repo, ek chalti hui pipeline, aur do minute ka walk-through. Isi se aap engineer ki tarah apni baat rakhoge.

---

# 📎 Student handout: Session 34 cheat sheet
*Not spoken. Shown on screen at the end, or given as a download.*

| Cheez | Yaad rakho |
|---|---|
| Handover note | Built = claim kar sakte ho. Known gaps = claim nahi, ya qualifier ke saath |
| Ledger status | real, local, emulator, paper, partial |
| Paper | resume mein nahi, chahe job maange |
| Bullet | past tense verb + kya banaya + ek number jo check ho sake |
| Number kahan se | Done when table se |
| Keywords | sirf sach se badhao; nakli line se count badhta hai, resume bigadti hai |
| Layout | ek page, simple headings, table aur image mein text nahi |
| Headline | role + do ya teen tools jo real ya local hain |
| Summary | kya banaya, kaise check kiya, kya dhundh rahe ho, aur kya nahi chalaya |
| Project card | Problem, Built, Checked, Next (Next mein asli gap) |
| Kabhi publish nahi | .env, state file, private key, kubeconfig, access key, account number, subscription ID |
| Leak ho gaya | key badlo, phir history saaf karo; file hatana kaafi nahi |
| Do minute | ticket, built, checked, broke, gap, next |
| "Maine nahi kiya" | sach bolo, phir wahi idea jo chalaya, aur do cheezein jo dekhoge |
| Checker ki seema | ledger jitna sach, utna sach; asli ATS test nahi hua |

**Kahaani se asli naam (notebook ke liye):**

| Kahaani | Asli naam |
|---|---|
| Handover pack | Career pack: evidence ledger, resume, LinkedIn, portfolio, walk-through |
| Handover cards ki shelf, "kya bana" / "kya nahi hua" | 33 handover notes, Built / Known gaps |
| Paanch mohar | Statuses in `ledger.csv`: real, local, emulator, paper, partial |
| Nakli landlord | Emulator such as moto |
| Pack ka pehla panna | Resume |
| Shabd-list wala clerk, naukri ka notice | Applicant tracking system (keyword filter), job description |
| Dukaan ki khidki, naam ka board | LinkedIn profile and GitHub portfolio repo, headline |
| Peeche ka band kamra | Secrets: keys, account numbers, state files, `.env`, kubeconfig |
| Torch ke saath chakkar | `portfolio_scan.py` and the pre-commit hook |
| Pehle taala badlo, phir purani tasveerein saaf karo | Rotate the leaked key, then rewrite Git history |
| "Ek ticket samjhao" | The two-minute walk-through (ticket, built, checked, broke, gap, next) |
