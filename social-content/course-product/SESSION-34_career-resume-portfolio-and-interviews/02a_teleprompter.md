# 🎙️ 02a: TELEPROMPTER / READ-ALOUD SCRIPT: SESSION-34_career-resume-portfolio-and-interviews

*Extracted word-for-word from `02_script.md` by `tools/teleprompter/extract.py` (voiceover prose only; [VISUAL] directives, code fences and metadata removed; markdown stripped). If you edit spoken text, edit the script first, then re-run extraction. `teleprompter/` videos are built from this file.*

**Spoken words:** ~2,829 · **Episodes:** 4

---

# EPISODE 1: Apna Kaam Ginti Mein

## Handover Pack (sirf kahaani)

Atithi chal raha hai. Halls, passages, stalls, control room, sab jal rahe hain. Ab Mrs. Mehta kehti hain: "Ek handover pack chahiye, jise agla engineer padh sake aur jis par bharosa kar sake." Aap apni shelf kholte ho. Har session ka ek handover card, aur har card ke do hisse: kya bana, aur kya nahi hua. Paas mein paanch mohar. Landlord ke yahan sach mein kiya. Apne laptop par kiya. Ek nakli landlord ke saamne kiya. Sirf kaagaz par padha. Aur aadha hua. Har cheez par ek mohar. Pack mein pehli do seedhe jaati hain. Nakli landlord wali saaf note ke saath. Aur kaagaz wali bahar. Jis card par likha hai "standby office ka switch dekha nahi", wo line pack mein "kiya" bankar kabhi nahi jaati. Ab asli naam.

## Ab Asli Naam: Evidence Ledger

Handover pack hai aapka career pack: evidence ledger, resume, LinkedIn, portfolio aur do minute ka walk-through. Shelf ke cards hain teentis handover notes, aur unke do hisse Built aur Known gaps. Paanch mohar hain ledger.csv ke paanch status: real, local, emulator, paper aur partial. Nakli landlord hai moto jaisa emulator. Aur standby office ka switch hai RDS ka Multi-AZ failover.

## Kya Aapne Ye Sach Mein Kiya Hai?

Interview mein ek line par gol nishaan lagta hai: "production EKS clusters manage kiye." Interviewer poochta hai: "kitne node? upgrade kaise kiya?" Agar aapne EKS sirf padha tha, to wahi ek line puri resume ka bharosa tod deti hai. Ab doosra candidate: uski line mein ek number hai, aur wo bata sakta hai kaise check kiya. Is course ke teentis kadam ke baad aapke paas ek khazana hai jo bahut kam logon ke paas hota hai: har session ka handover note. Aaj hum use ek evidence ledger mein badlenge, aur ek chhota checker aapki resume ko wahi jhooth pakadne denge jo interviewer pakadega.

## Teentis Handover Notes, Ek Khazana

Har guide ke ant mein aapne ek handover note likha: Ticket, Built, Known gaps, Next ticket. Dhyan se dekho. Built wo hai jo aap sach mein bana chuke ho: wahi aap claim kar sakte ho. Known gaps wo hai jo nahi hua, ya jisme kuch chhoota: wahi aap claim nahi kar sakte, ya sirf qualifier ke saath. Jaise Session thirteen ka note kehta hai ki Multi-AZ failover dekha nahi gaya. To resume mein "Multi-AZ failover configure kiya" likhna jhooth hai, bhale hi aapne RDS chalaya ho. Mrs. Mehta ka ticket yahi hai: ye sab ek jagah chahiye, jo koi naya engineer padh sake aur jis par bharosa kar sake.

## Paanch Status: Real Se Paper Tak

Ledger mein har tool ka ek status hota hai. Real: aapne use asli cloud account ya asli service par chalaya. Local: aapne use apne laptop ya containers mein asli roop se chalaya. Emulator: aapne use nakli AWS jaise moto ke saamne chalaya, aur wo likhna padega. Paper: aapne sirf padha ya likha. Aur partial: kuch chala, kuch nahi, jaise ek registry jahan sab kuch asli token ke saath test nahi hua. Resume mein real aur local likh sakte ho, number ke saath. Emulator ho to saaf likho. Paper nahi likhna. Aur is course ne kuch tools asli roop se chalaye hi nahi: EKS, Kafka, aur asli Claude API call. Ye ledger mein paper hain, chahe job description unhe maange.

## Lab: Ledger aur Jhooth Pakadne Wala Checker

Is session ka ticket, ATITHI-034. Mrs. Mehta kehti hain: "Ye sab kaam ek jagah chahiye, jo koi bhi naya engineer padh sake, aur jis par bharosa kar sake." Done when: ledger imaandaar ho, ek theek ki hui resume checker se paas ho, keywords sirf sach bolkar badhein, portfolio mein koi raaz na ho, aur aap ek ticket do minute mein samjha sakein. Ant mein handover note likhna: koi asli applicant tracking system, LinkedIn ya interview test nahi hua, ye gap likh dena. Ab lab. lab_files mein ledger.csv, ek nakli resume aur claims_check.py. Pehle selfcheck.sh chalao: chaudah PASS. Phir checker ko nakli resume par chalao. Aath bullets, sirf teen paas. Dhyan do kyun fail hue. Ek: EKS, Kafka aur Claude API ledger mein paper hain, to checker naam leke batata hai. Do: "worked on Terraform and various other tools" mein na number hai, na kuch pakka. Teen: "Set up Jenkins pipelines" mein koi number nahi. Phir resume_fixed.md chalao: chhah mein se chhah paas, exit code zero. Dekho humne kya kiya: Kafka ko dhundhla nahi kiya, hata diya, aur wo bullets daale jo hum bacha sakte hain.

## Recap aur Bridge

Yaad rakho: handover note ka Built claim hai, Known gaps wo jo nahi kar sakte. Ledger mein paanch status. Aur checker sirf utna jaanta hai jitna ledger bolta hai, isliye ledger sach likhna zaroori hai. Ab agla sawaal: ek bullet kaise likhein ki padhne wala usse check kar sake, aur ek keyword filter use kaise padhta hai? Episode do mein. Kahaani mein agla kadam: pack ka pehla panna, aur shabd-list wala clerk.

---

# EPISODE 2: Resume Jo Padhi Jaaye

## Pack ka Pehla Panna (sirf kahaani)

Pack Mrs. Mehta tak pahunchne se pehle unke office ka ek clerk pehla panna naukri ke notice ke saath rakhta hai, aur har wo shabd ginta hai jo dono mein hai. Phir Mrs. Mehta panna kuch hi second dekhti hain, aur sirf wo numbers dhundhti hain jo wo jaanch sakein: "ek hall rok diya, nabbe second mein naya aa gaya". Ab socho, kisi ne panne mein wo shabd bhar diya jo usne kabhi kiya hi nahi. Clerk ki ginti badh gayi. Par Mrs. Mehta ne usi line par ek sawaal poocha, aur poore panne ka bharosa gaya. Ab asli naam.

## Ab Asli Naam: Resume aur ATS

Pehla panna hai aapki resume. Shabd-list wala clerk hai applicant tracking system, yaani keyword filter, aur naukri ka notice job description. Jaanchne layak number hai bullet ka number, jaise Session eleven mein EC2 instance rokne wala test. Aur bhara hua shabd hai jhootha keyword.

## Kuch Hi Second Ka Pehla Nazar

Jo bhi aapki resume padhta hai, wo kuch hi der dekhta hai, aur wo number dhundhta hai. "Kai tools par kaam kiya" se kuch pata nahi chalta. "Das resources ka AWS network Terraform se lagbhag chhabbees second mein banaya, phir doosra plan chalaya aur No changes aaya" se bahut kuch pata chalta hai. Ye wahi line hai jo Session twenty-seven ke Done when se aayi. Aapko nayi cheezein ghadhni nahi hain: aapke tickets mein pehle se number likhe hain, aur wo sach hain.

## Bullet ka Formula

Bullet ka formula: past tense ka kaam wala shabd, aapne kya banaya, aur ek number jo koi check kar sake. Number kahan se? Done when table se. Load balancer ka ticket: ek instance rok diya, lagbhag nabbe second baad group ne use badal diya. Bullet: "Application Load Balancer banaya, do EC2 instances ke saath, aur ek failed instance lagbhag nabbe second mein replace hote dekha." Prometheus ka alert ek sau ikkasath second mein fire hua. GKE autoscaler do se paanch replicas mein lagbhag chaalees second mein gaya. Teen bullet apne notes se likho, har ek tees shabd se kam. Aur dhyan: "Responsible for", "worked on", "various", "expert" jaise shabd bullet ko kamzor karte hain.

## Keyword Filter, Aur Ek Imaandaari

Kai companies resume pehle ek software se guzaarti hain, jise applicant tracking system kehte hain. Ek seedhi si baat: wo shabd dhundhta hai. Agar job description mein "Kubernetes" hai aur aapki resume mein wo shabd nahi, to wo aapke liye anjaan hai, chahe aapne kind par teen node ka cluster chalaya ho. Par ek imaandaari: alag alag system alag tarah kaam karte hain, aur humne asli ATS test nahi kiya. Hamara keyword_match.py sirf idea dikhata hai: kitne shabd match hue, kaun se missing. Plain layout rakho: ek page, simple headings. Do column, table aur image ke andar likha text kai parsers ko ulajhata hai. Ye aadat hai, naapa hua niyam nahi.

## Lab: Sach Se Numbers Badhao

Lab. keyword_match.py ko job description aur resume_fixed.md par chalao: unnees mein se saat, saintalees percent. Missing mein bash, Kubernetes, Linux, Python, S3 jaise naam. Par ye sab skills course ne sikhaye aur chalaye. To resume_full.md chalao, jisme har ek ke liye ek sacchi bullet hai: pehle checker se tera mein se tera bullet paas, phir keyword saintalees se badhkar unaanve percent, yaani unnees mein se satrah. Bache sirf do: EKS aur Kafka. Wo course ne chalaye nahi, isliye wo missing hi rahenge. Aur ek sabak: nakli resume ka bhi score saintalees percent tha, kyunki jhoothi EKS aur Kafka ki lines match gina gayin. Jhooth se number badhta hai, par resume kharab hoti hai, kyunki interviewer us line ke baare mein poochega. Agar kisi job mein koi skill maangi hai jo aapne nahi chalayi, to ek chhoti sachchi line likho, jaise "Learning: Amazon EKS", aur sirf tab jab wo sach ho.

## Recap aur Bridge

Bullet: kaam wala shabd, kya banaya, ek number. Keyword: sirf sach se badhao. Ab resume ek jagah hai, par log aapko LinkedIn par bhi dhundhenge, aur aapka GitHub folder bhi dekhenge. Wahan ek galti sab kuch bigaad sakti hai: ek chhooti hui key. Episode teen mein. Kahaani mein agla kadam: dukaan ki khidki, aur peeche ka band kamra.

---

# EPISODE 3: LinkedIn aur Portfolio

## Dukaan ki Khidki (sirf kahaani)

Atithi ke saamne ek dukaan ki khidki. Usme teen saaf cheezein: ek naam ka board, aapke baare mein teen chhoti lines, aur aapke pasandida tickets se teen card. Board par ek line saaf kehti hai ki aapne kya abhi tak nahi kiya. Khidki ke peeche ek band kamra: chaabiyan, landlord ka account number, as-built map, aur staff ID ke password. Khidki kholne se pehle aap torch lekar poori khidki ka chakkar lagate ho, ki peeche ke kamre se kuch bahar to nahi aa gaya. Aur agar kabhi ek chaabi khidki mein reh gayi thi, to pehle taala badlo, phir khidki ki purani tasveerein saaf karo, kyunki kisi ne shayad tasveer pehle hi le li ho. Ab asli naam.

## Ab Asli Naam: LinkedIn, Portfolio aur Secrets

Dukaan ki khidki hai aapka LinkedIn profile aur GitHub portfolio repo. Naam ka board hai headline, teen lines summary, aur teen card project cards. Band kamra hai secrets: keys, account numbers, Terraform state, .env aur kubeconfig. Torch ka chakkar hai portfolio_scan.py aur Session twenty ka pre-commit hook. Aur "pehle taala badlo, phir tasveerein saaf karo" ka matlab hai pehle key rotate karo, phir Git history saaf karo.

## Headline aur Summary

Headline mein role aur do ya teen tools likho jo ledger mein real ya local hain. Summary teen chhoti lines ki: maine kya banaya, kaise check kiya, aur main kya dhundh raha hoon. Ek cheez jo log kam likhte hain: apni seema. "Maine EKS aur Kafka nahi chalaye." Sunne mein ajeeb lagta hai, par isse baaki sab zyada bharosemand lagta hai, kyunki aap saaf bata rahe ho ki kahan tak gaye. Ye bilkul wahi hai jo aap handover note ke Known gaps mein likhte aaye ho.

## Project Card: Ticket Chaar Line Mein

Project card ek ticket hai chaar line mein. Problem, Built, Checked, Next. Misaal: Session twenty. Problem: deploy karne wali pipeline ke paas aksar ek secret key hoti hai, jo leak ho sakti hai. Built: GitHub Actions workflow, ek required check, ek approval wala environment, aur AWS ka OIDC role. Checked: deploy bina kisi stored key ke chala, aur doosri branch se chalane par role ne mana kar diya. Next: role ko branch ki jagah environment tak seemit karna, jo humne abhi test nahi kiya. Dekho, Next mein ek asli known gap hai. Ye likhna theek hai, aur imaandaar lagta hai. Teen aise card likho, apne pasandida tickets se.

## Portfolio aur Jo Kabhi Nahi Jaana Chahiye

Portfolio ek repo ho: README mein user ki request ke aath kadam, DNS se database tak aur wapas, ek architecture diagram jo aapne khud banaya, ek kharab release ka rollback record, aur handover notes ke links. Course ki files ko jyon ka tyon mat copy karo: unka link do aur apne results jodo. Aur jo kabhi nahi jaana chahiye: state files, .env, private keys, kubeconfig, access keys, AWS account number, Azure subscription aur tenant ID, aur wo screenshot jisme ye dikhte hon. Agar kabhi asli cheez commit ho gayi, to use leak maano: key badlo, phir history saaf karo. Sirf file hata dena kaafi nahi, jaisa Session sixteen mein dikha. Aur Session twenty ka pre-commit hook lagao taaki dobara na ho.

## Lab: Scan Karo, Phir Chhaapo

Lab. make_sample_portfolio.sh do folder banata hai: ek mein nakli raaz lagaye hue, ek saaf. Dhyan rakho: ye raaz nakle hain, kabhi asli mat daalna. Ab portfolio_scan.py bure folder par chalao: paanch cheezein milti hain: ek .env file, ek password wali line, ek state file, ek access key, aur ek ARN mein account number. Aur ek zaroori baat: scanner har value chhupa kar dikhata hai, AKIA ke baad teen taare, taaki uska output khud safe ho. Exit code ek. Achhe folder par zero findings, exit code zero. Ab apne portfolio par chalao. Agar kuch mile, to pehle use theek karo, phir kisi ko link bhejo. Aur yaad rakho: ye scanner chhe tarah ke pattern jaanta hai, sab nahi. Isliye Session twenty ka hook bhi rakho.

## Recap aur Bridge

Recap: headline aur summary mein sirf real aur local, saath mein apni seema. Project card chaar line ka. Portfolio scan zero par, tab hi link bhejo. Ab aakhri kadam: interview mein ek ticket do minute mein. Kahaani mein agla kadam: Mrs. Mehta ka sawaal, "ek ticket samjhao", aur pack saunpna.

---

# EPISODE 4: Do Minute Mein Ek Ticket

## Pack Saunpna (sirf kahaani)

Mrs. Mehta pack kholti hain aur kehti hain: "Ek ticket samjhao, do minute mein." Aap chhe hisson mein batate ho: ticket kya tha, kya banaya, kaise jaancha, kya toota, kya abhi bhi baaki hai, aur agla kadam. Phir wo ek aisi cheez poochti hain jo aapne kabhi ki hi nahi. Aap seedha kehte ho: "ye maine nahi kiya, par maine ye kiya, aur main pehle ye dekhunga." Wo sir hilati hain aur pack rakh leti hain. Aapne ek khaali kiraye ke hall se shuru kiya tha. Aaj expo, control room aur service hatch tak sab jal raha hai, aur pack saunpa ja chuka hai. Ab asli naam.

## Ab Asli Naam: Walk-through aur Interview

"Ek ticket samjhao" hai interview ka sawaal, "apne kisi project ke baare mein batao". Chhe hisse hain ticket, built, checked, broke, gap aur next. Jo kabhi nahi kiya uska jawab hai imaandaar "maine ye use nahi kiya". Aur pack saunpna hai checked resume, saaf portfolio aur recorded walk-through ke saath apply karna.

## Ek Ticket, Do Minute

Interviewer kehta hai: "apne kisi project ke baare mein batao." Do minute. Agar aap ek ticket ko chhe hisson mein bata sakte ho, to aapko kabhi ghabrana nahi padega. Ye chhe hisse yaad rakho: ticket, maine kya banaya, kaise check kiya, kya toota, ek known gap, aur agla kadam.

## Ek Misaal, Asli Numbers Ke Saath

Misaal Session eleven. "Ticket ye tha ki ek instance girne par bhi traffic chalta rahe. Maine ek Application Load Balancer banaya, ek target group jo har tees second health check karta hai, aur uske peeche ek Auto Scaling group. Check ke liye das requests bheje, jo paanch aur paanch mein bante. Phir ek instance par nginx band kiya: lagbhag chaalees second tak kuch requests ko 502 mila, phir target unhealthy hua aur har request doosre instance se do sau aayi, aur band karne ke lagbhag nabbe second baad group ne instance badal diya. Maine TLS aur listener rules test nahi kiye. Agla kadam HTTPS jodna hota." Ek baar phone par record karo, ek baar suno, aur jo chhe hisson mein nahi aata use kaat do.

## Failure Kahaniyan

Interviewer poochta hai: "kuch galat hua to bataiye." Course ne aapko asli kahaniyan di hain. Session twenty-six: ServiceMonitor par release: monitoring label nahi tha, to na target bana na error aaya; silent failure. Session twenty: OIDC role har baar fail hua kyunki sub mein owner aur repo ke ID aate hain, naam nahi. Session ten: image hatane ke baad bhi snapshot bacha raha aur bill chalata raha. Session twenty-two: Docker layer mein gaya secret history mein rah gaya. Session thirty-one B: auto-sync on tha to argocd app rollback mana ho gaya, wapas jaane ka raasta Git revert tha. Do kahaniyan chuno, aur har ek teen vakya mein: kya socha tha, kya hua, maine kya badla.

## "Ye Maine Nahi Kiya"

Jab koi aisa tool poochhe jo aapne nahi chalaya, jaise EKS ya Kafka, bluff mat karo. Kaho: "Maine ise kisi project mein use nahi kiya. Wahi idea maine GKE par chalaya hai, aur main sabse pehle ye do cheezein dekhunga." Ye jawab sach hai, aur ye dikhata hai ki aap kaise sochte ho. Mock round ke liye apne paanch Done when row chuno aur har ek par ek vakya mein jawab do ki aapko kaise pata ki wo kaam karta hai. Jaise Session fourteen: "NAT ka route hataya to private instance se curl time out hua, route wapas lagaya to do sau aaya." Jo ek vakya mein na bata sako, wo lab dobara karne ki nishani hai.

## Lab: Record Karo, Aur Course ka Anth

Aakhri lab. Apne ek ticket ka do minute ka walk-through phone par record karo, saari chhe cheezein ke saath, aur ek baar suno. Phir ek chhota hafte ka rutine, jo humne test nahi kiya, bas suggestion hai: pehla din ek job description lo aur dono checks chalao. Doosre din record karo aur suno. Teesre din portfolio scan karo. Chauthe din kuch achhi tarah milti hui applications bhejo, har ek mein wahi resume jo checker se paas ho. Paanchve din ek lab dobara karo jo aap ek vakya mein nahi bata paaye. Aur ant mein handover note likho: koi asli ATS, LinkedIn ya interview test nahi hua, aur koi naukri ya tankhwah ka vaada nahi. Ab aapke paas hai ek imaandaar evidence ledger, ek resume jise koi bhi check kar sakta hai, ek saaf portfolio repo, ek chalti hui pipeline, aur do minute ka walk-through. Isi se aap engineer ki tarah apni baat rakhoge.
