# 🎙️ 02a: TELEPROMPTER / READ-ALOUD SCRIPT: SESSION-31_capstone-cicd-pipeline

*Extracted word-for-word from `02_script.md` by `tools/teleprompter/extract.py` (voiceover prose only; [VISUAL] directives, code fences and metadata removed; markdown stripped). If you edit spoken text, edit the script first, then re-run extraction. `teleprompter/` videos are built from this file.*

**Spoken words:** ~3,734 · **Episodes:** 4

---

# EPISODE 1: Capstone ka Plan

## Pehli Grand Opening (sirf kahaani)

Ab tak Atithi ne alag alag cheezein seekhi: hall ke andar event team, passages, vault, foreman ka workshop, stalls aur control room. Aaj pehli grand opening, sab ek saath. Ek designer housekeeping ke blueprint ki ek line badalta hai, aur kuch minute baad wo badlaav ek guest ke phone par. Beech mein koi haath se kuch nahi karta, aur kuch toota to guest tak pahunchne se pehle ruk jaata hai. Guest ki visit asli kram mein: phone directory se ek baar address poochta hai aur yaad rakhta hai; sadak aur junction; Atithi ke passages ka main gate; marshal khule hall mein bhejta hai; door guard darwaza 443 se andar aane deta hai; ek stall serve karti hai; stall records office aur warehouse se baat karti hai; aur jawab usi raaste wapas. Control room bagal se dekhta hai, wo raaste ka padaav nahi. Phir team ke niyam. Har badlaav ek draft par, ek review request, chief architect ka review, conveyor ki hari batti, master par taala, aur master mein milne ke baad hi ghanti. Ek maalikon ki list batati hai ki conveyor ki sheet ko kaun review karega. Deewar par "kaam pura kab" ki soochi. Halls ya to haath se book, ya master plan se book aur setup crew se set up. Aur app hall ke back door ki chaabi foreman ki key cabinet mein. Ab asli naam.

## Ab Asli Naam: Capstone, Journey, Team Flow

Grand opening hai capstone: code se production tak poori CI/CD pipeline. Guest ki visit hai DNS, internet, internet gateway, load balancer, security group, container, database aur storage, aur wapas response; monitoring bagal se dekhti hai. Team ke niyam hain branch, pull request, review, required check, branch protection aur webhook. Maalikon ki list hai CODEOWNERS, aur "kaam pura kab" hai Definition of Done.

## Ab Tak Ke Tukde, Ab Poori Kahani

Ab tak humne alag alag cheezein seekhi: Linux, AWS, Git aur GitHub, Jenkins, Docker, aur monitoring. Aaj sab ek saath. Ek developer ek line badalta hai, aur kuch minute baad wo badlaav ek asli server par, ek asli container mein, ek asli user ko dikh raha hota hai. Beech mein koi haath se kuch nahi karta, aur agar kuch toota to user tak pahunchne se pehle ruk jaata hai. Ye Build, Ship, Fix ki poori kahani hai. Is session ka ek naya niyam: naya kuch seekhna nahi, jo seekha hai wahi jodna hai.

## Request ka Raasta

Ek request ka raasta. Browser DNS se address leta hai, ek baar, aur cache karta hai. Request internet ke routers se guzarti hai. VPC ke internet gateway tak pahunchti hai. Load balancer use ek healthy target par bhejta hai. Security group port 443 allow karta hai. Ek container app chalata hai. App database aur S3 se baat karti hai. Aur response usi raaste wapas jaata hai. Monitoring ye sab bagal se dekhti hai, raaste mein nahi hoti. Aaj hum ek container banate hain, use deploy karte hain, aur dekhte hain ki app wala hissa sach mein kaam karta hai. Network ka hissa Session 14 ka hi rahega.

## Pehle Team ka Niyam, Phir Webhook

Sabse pehli galti jo hum capstone mein rokte hain: seedha main par push. Session 16B ki branch protection yaad hai. Isliye capstone ka pehla kadam code nahi, team ka niyam hai. Har badlaav ek branch par, jaise feature/room-count. GitHub par push, aur ek pull request. Reviewer dekhta hai. Jenkins ka required check, yaani test aur scan, hara hona chahiye. Tabhi main mein merge. Aur sirf merge hone par webhook bajega, aur naya version deploy hoga. Branch protection mein ye teen niyam rakho: review zaroori, check zaroori, seedha push band. Ek CODEOWNERS file mein likho ki Jenkinsfile aur deploy/ ka maalik kaun hai, taaki pipeline ke niyam bina us maalik ke review ke na badlein. Isse pipeline ki apni suraksha banti hai.

## Design ke Faisle aur Definition of Done

Ab faisle likh lo, kyunki jo likha nahi, wo beech mein badalta hai. Registry: GHCR ya ECR. Deploy target: ek app server, jahan Docker chal raha hai, kyunki hum simple rakhte hain. Image tag: Git SHA ke pehle saat akshar, taaki har container se ek exact commit milaya ja sake. Secrets: Jenkins credentials mein, kisi file mein nahi. Rollback: pichhla image tag. Aur Definition of Done: main mein merge se production tak sab automatic, test fail ho to image banti hi nahi, scan fail ho to registry mein nahi jaati, health check fail ho to purana container wapas, aur har deploy ka record. Ye likhe hone se project ke beech mein bhatakna nahi padta, aur interview mein isse achha jawab nahi: "mera success criteria ye tha, aur ye maine kaise saabit kiya".

## Infra: Terraform aur Ansible se

Infra ke do raaste hain. Seedha raasta: do chhote Ubuntu servers, jenkins aur app, haath se. Bonus raasta: Session 27 aur 28 ka Terraform instances aur security groups banaye, aur Session 29 ka Ansible dono mein Docker lagaye, aur ek mein Java aur Jenkins. Jo bhi raasta lo, niyam wahi. Jenkins ka port 8080 sirf aapke IP se. App server par port 22 sirf Jenkins server ke security group se. Aur app ka port, jaise 8081, aapke IP se aaj ke test ke liye. Jenkins server se app server par bina password ke SSH key chalao, aur wo private key Jenkins credentials mein SSH credential ke type se rakho, kisi file mein nahi. Session 17 ka jenkins user aur Session 4 ka key permission 600 yaad rakho.

## Lab: Repo, Rules aur Pehla Check

Is capstone ka ticket, ATITHI-031. Mrs. Mehta kehti hain: "Naya feature jaldi aaye, par site tootay nahi." Done when: review aur check ke bina kuch main mein merge na ho, merge hote hi tests chalein aur naya version app tak pahunche, aur ek jaan-boojh kar toota hua release apne aap wapas ho jaye. Lab: GitHub par atithi-rooms repo banao. Branch protection on karo: pull request zaroori, ek review, status checks zaroori, aur force push band. .gitignore mein __pycache__/, .venv/ aur .env. CODEOWNERS mein Jenkinsfile aur deploy/ ka maalik likho. Phir ek chhota test: ek branch banao, README mein ek line jodo, push karo, pull request kholo, aur dekho ki merge button tab tak band hai jab tak review aur check na ho. Abhi check koi nahi hai, to ye agle episodes mein aayega. Bas dekh lo ki main par seedha push sach mein rukta hai. Agar kisi ek account ko bypass milta hai, to uski wajah likho aur band karo.

## Recap aur Bridge

Recap: request ka raasta, team ka niyam, faisle aur infra. Ab service aur uski image. Kahaani mein agla kadam: chhoti housekeeping stall, uski jaanch, aur uska set-up sheet.

---

# EPISODE 2: Service aur Image

## Chhoti Stall, Badi Seekh (sirf kahaani)

Grand opening mein stall chhoti rakhte hain, kyunki seekhne ki cheez conveyor hai. Housekeeping ki stall, teen counter ke saath. Ek: rooms ki list. Do: "open" sign, jo bas kehta hai "haan, zinda hoon", records office ko phone kiye bina. Teen: meters ka panna, jisme counter ke naam se ginti hai, kabhi guest ke naam se nahi. Inspector ki do jaanch sabse pehle: kya rooms ki list aati hai, aur kya open sign jawab deta hai? Stall ki set-up sheet wahi jo Session 22 mein likhi: base design, workshop wala hissa peeche, bina master key ka kaarigar, trained counter crew, stall desk ki dastak, aur ek "mat bhejo" list jo passwords ki file ko bahar rakhe. Deewar par ek seedhi: pehle apne laptop par. Inspector ki jaanch, stall lagao, teeno counter par dastak; tabhi review request. Aur ek doosre laptop par koi designer vault se taazi copy leta hai, aur wahi stall banti hai. Na bane, to koi cheez vault mein gayi hi nahi thi. Ab asli naam.

## Ab Asli Naam: Tests, Health, Metrics, Dockerfile

Housekeeping stall hai rooms-service. Rooms ki list hai /rooms, open sign /health, aur meters ka panna /metrics. Inspector ki jaanch hain pytest tests. Set-up sheet hai Dockerfile, aur "mat bhejo" list .dockerignore.

## Pipeline ka Kaam, Service ka Nahi

Capstone mein service chhoti rakhenge, kyunki seekhne ki cheez pipeline hai. Hum Session 22 ki rooms-service lete hain: Flask ki ek app, jo room ki list deti hai, /health par zinda hone ka jawab deti hai, aur Session 26 ke baad /metrics bhi deti hai. Aap apni Node ya Java app se bhi yahi kar sakte ho: concept wahi.

## Service, Tests aur Health

Ek chhoti app:

Aur ek test:

Ek chhoti pytest.ini bhi rakho, [pytest] aur pythonpath = ., warna tests folder se from app import app nahi milta. pytest -q chalao. Pipeline ki sabse pehli suraksha yahi tests hain. /health halka rakho, aur database tak na jaao, taaki load balancer aur deploy ka check database ki dikkat par poori fleet ko beemar na dikhaye. /metrics Session 26 se aata hai, to wahi code yahan jod do, aur label mein route rakho, room ya guest ki ID nahi.

## Dockerfile

Dockerfile wahi jo Session 22 mein banayi thi:

Ek hi baat ka dhyaan: requirements.txt pehle copy hota hai, taaki naya code aane par bhi libraries ki layer cache se aaye. Non-root user, gunicorn, 0.0.0.0, health check: sab Session 22 se. .dockerignore mein .git, .env aur .venv zaroor, warna secret image mein ghus sakta hai. Production ke liye base image ko version par pin karo.

## Pehle Local, Phir Pipeline

Ek purana niyam: jo laptop par nahi chalta, use pipeline par mat chalao. Pehle pytest. Phir docker build -t rooms:local ., docker run -d -p 8081:5000 rooms:local, aur curl localhost:8081/health, /rooms, /metrics. Jab teeno sahi, tab pull request. Aur ek aadat: pipeline mein jo bhi command hai, wo pehle haath se chal chuki ho. Isse jab pipeline laal hoti hai, to aap jaante ho ki galti pipeline mein hai, app mein nahi.

## Lab: Pehla Pull Request

Lab: ek branch banao, jaise feature/first-service. Upar ki saari files rakho. pytest -q, docker build, docker run, aur teen curl. Phir commit, push, aur pull request. Kisi doosre se, ya khud ek doosre account se, review karwao: kam se kam ek comment Dockerfile par, jaise "base image pin karo". Review ke baad merge. Ek aur laptop par, ya nayi folder mein, git clone karke docker build chalao, aur dekho ki bina aapke laptop ki kisi cheez ke wahi image banti hai. Agar nahi banti, to koi file repo mein jaana bhool gayi, aur abhi pakadna sasta hai.

## Recap aur Bridge

Recap: service, tests, image aur pehla pull request. Ab Jenkins pipeline, jo ye sab khud chalaye. Kahaani mein agla kadam: ghanti, foreman ki conveyor, aur jaan-boojh ke teen haadse.

---

# EPISODE 3: Jenkins Pipeline

## Milao, Baaki Conveyor Karegi (sirf kahaani)

Ab wo kaam jo haath se hota tha, foreman ko. Draft master mein mila, aur vault ne workshop ki ghanti bajayi. Foreman ki conveyor station ba station jalti hai. Inspector ki jaanch. Stall design banta hai. X-ray. Aur sirf master ke liye, design supplier ke catalogue mein jaata hai, edition label ke saath, jo revision number ke pehle saat akshar se banta hai. Review request par sirf jaanch aur X-ray chalte hain, kyunki unse milane ka faisla hota hai. Koi jaanch toot jaaye to wo station laal aur aage ke sab grey. X-ray mein fail design catalogue tak pahunchta hi nahi. Zyadatar kamzoriyan base design mein hoti hain, Atithi ke apne maal mein nahi. Jiska abhi koi ilaaj nahi, use alag rakho; jiska ilaaj aa gaya, wo le lo. Key cabinet mein do entry, aisi drawer mein jise sirf yahi conveyor khol sake: catalogue ka pass, jo sirf packages likh sake, aur app hall ke back door ki chaabi. Vault ke delivery page par ghanti ka hara nishaan; aur har kuch minute ek dheemi jaanch, jo chhooti hui ghanti pakad le. Phir jaan-boojh ke teen haadse: inspector ki jaanch todo, purana base design rakho jisme kamzori ho, aur catalogue ka galat pass. Har baar ek station laal, aur logbook batata hai kahan. Ab asli naam.

## Ab Asli Naam: Jenkinsfile Stages, Gate, Credentials, Webhook

Ghanti hai GitHub webhook, aur conveyor Jenkins ki multibranch pipeline. Stations hain Test, Build image, Scan aur Push, aur "sirf master" hai when { branch 'main' }. Edition label hai Git SHA se bana image tag. X-ray hai Trivy, aur catalogue GHCR. Key cabinet ki do entry hain Jenkins credentials ghcr aur app-server-key.

## Merge Karo, Baaki Pipeline Karegi

Ab wo kaam jo aap haath se karte ho, test, image banana, scan, registry mein bhejna, Jenkins ko do. Hum ek Jenkinsfile likhenge jo test se registry tak jaaye. Pull request par sirf test aur scan chalega, kyunki unse merge ka faisla hota hai. main par merge ke baad image registry mein bhi jaayegi. Deploy agle episode mein.

## Jenkinsfile

Jenkinsfile:

Image tag Git SHA ke pehle saat akshar: registry mein jo image dikhe, GitHub par uska exact commit mile. when { branch 'main' } sirf multibranch project mein chalta hai, jo Session 19 mein dekha. Aur Push stage ke andar hi credentials khulte hain, poori pipeline mein nahi.

## Gate: Jo Kharab Hai Wo Aage Nahi Jaata

Pipeline ka asli kaam rokna hai. Test fail hua to aage ke stages skip, image banegi hi nahi. Trivy ne HIGH ya CRITICAL kamzori dekhi to scan laal, aur image registry tak nahi pahunchti. Kamzori aksar aapke code mein nahi, kisi aur ke base image ya library mein hoti hai. Humare test mein python:3.12-slim par pehli hi baar mein 48 HIGH ya CRITICAL mile, jinme se sirf ek ka fix aaya tha. Isliye scan mein --ignore-unfixed lagta hai, jo wo kamzori chhodta hai jiska abhi koi fix nahi, aur Dockerfile ki apt-get upgrade wali line wo fix le leti hai jo aa chuka hai. Pehli baar Trivy apna database download karta hai, jisme ek-do minute lagte hain. Phir kya karna hai: base image update, ya library upgrade, ya jaan-boojh kar ek chhoti ignore list, jiske saath likha ho ki kyun. Pull request par jo checks dikhte hain, wahi branch protection ke required checks hain. Ek hara nishaan ka matlab hai ki Jenkins ne jaancha, aur tabhi reviewer merge ka button dabata hai. Aur agar scan ya build mein bahut samay lagta hai, to Docker layer cache aur pip cache agent par rakho.

## Credentials aur Webhook

Do cheezein Jenkins credentials mein: ghcr ka username aur token, jise sirf packages likhne ki ijaazat ho, aur app-server-key, wahi SSH key. Dono aise scope mein ki sirf is project ki pipeline unhe dekh sake. Multibranch project mein GitHub ko source banao. Repo mein webhook lagao, jo Jenkins ke /github-webhook/ par jaata hai. GitHub ki delivery page par ek hara nishaan dekho. Agar webhook nahi pahunch raha, to aksar teen kaaran: Jenkins tak raasta nahi (security group ya URL), webhook mein galat URL, ya Jenkins mein GitHub plugin ka setting. Ek periodic scan bhi rakho, taaki koi chhoota hua webhook pakda jaye. Fork wale pull request ke liye trust setting wahi: Everyone nahi.

## Teen Jaan-boojh ke Haadse

Ab teen jaan-boojh ke haadse, kyunki pipeline par bharosa tab banta hai jab aapne use todkar dekha ho. Pehla: ek test tod do, to Test laal. Doosra: Dockerfile mein ek purana base image rakho jisme kamzori ho, to Scan laal. Teesra: registry ka token galat kar do, to Push laal. Har laal stage ke log mein dhoondho ki kaaran kahan likha hai. Ye wahi debugging hai jo asli team har hafte karti hai. Ek aur: pull request par Push stage chalta hi nahi, kyunki wo sirf main ke liye hai. Ye bhi jaanch lo.

## Lab: Pipeline Chalao

Lab: Jenkinsfile ko ek pull request mein jodo. Multibranch project banao, webhook lagao, ghcr credential rakho. Pull request par Test aur Scan chalte dekho, aur Push ko skip hote. Branch protection mein Jenkins ke check ko required banao. Phir merge karo, aur main par Push chalte dekho. GHCR ke packages ke page par SHA wala tag dikhega. Teen haadse dobara karo, ek ek karke, aur har baar wapas theek karo. Agar agent par Docker ya Trivy nahi hai, to Session 18 aur 22 ka install wapas dekho. Trivy ka install official guide se, version apna dekh lo. Pehli baar do branch ek saath scan karein to Trivy ka database ek hi jagah download hota hai aur ek scan crash ho sakta hai: bas dobara chalao.

## Recap aur Bridge

Recap: CI poora ho gaya. Ab CD: container ko server par deploy karo, jaancho, aur zaroorat ho to wapas lo. Kahaani mein agla kadam: deploy ki slip, test kitchen, "haan" ka gate, aur control room.

---

# EPISODE 4: Deploy, Rollback aur Monitoring

## Lagao, Jaancho, Wapas Lo (sirf kahaani)

Nayi stall lagi, kisi ne nahi dekha, aur wo khulte hi band ho gayi. Bees minute tak guests ko error. Isliye deploy ki slip. Pehle purani stall ka edition label yaad rakho. Naya design laao, nayi stall lagao, aur uske open sign par bees baar dastak, har teen second par. Jawab mila, to deploy logbook mein ek line. Nahi mila, to nayi stall hatao, purani wapas lagao, logbook mein "FAILED", aur conveyor ka station laal. App hall ke paas catalogue ka pass pehle se hona chahiye. Stall badalte waqt kuch second ka viraam aata hai; kai halls aur expo coordinator ke saath stalls ek ek karke badli jaati hain. Production se pehle test kitchen, jahan pehle chakha jaata hai, phir "haan" ka gate, jo koi workbench nahi rokta, phir production. Deploy ke baad control room: screens par badlaav ke pal ek lakeer, edition label ke saath, aur ek alarm agar paanch minute tak sau mein se ek se zyada guests ko error dikhe. Wapas jaane ke teen raaste: slip ka apna swap, second mein; purana edition label dobara bhejna, minute mein; aur vault mein sudhaar entry, taaki book imaandar rahe. Ek chetavni: stall wapas laayi ja sakti hai, records office ka badlaav nahi. Aur aakhir mein safai ki soochi, aur bina kisi ka naam liye ek review. Ab asli naam.

## Ab Asli Naam: Deploy Script, Approval, Deploy Marker, Rollback

Deploy ki slip hai deploy.sh, aur dastak curl /health ka loop. Deploy logbook hai /var/log/atithi-deploys.log. Test kitchen hai staging, "haan" ka gate Jenkins ka input, aur screens ki lakeer Grafana ka deploy marker. Wapas jaane ke teen raaste hain script ka rollback, purana tag, aur git revert.

## Deploy Mein Sabse Zyada Galti

Deploy wo kadam hai jahan sabse zyada galtiyan hoti hain. Naya container chalu kiya, kisi ne check nahi kiya, aur bees minute tak users ko error dikha. Isliye deploy ke baad health check zaroori hai, aur dono, check aur rollback, automatic hone chahiye. Raat ke teen baje ke insaan se behtar ek script hai, jo har baar wahi kare.

## Deploy Script

App server par ek chhoti script, deploy/deploy.sh:

Pehle purani image ka naam yaad rakhti hai. Nayi image pull karti hai. Container chalati hai. Bees baar, har teen second par, health check. Pass to log mein ek line, fail to purana container wapas aur script exit 1, jisse Jenkins ka stage laal ho. Humne ise ek local registry aur ek toote hue release ke saath aazmaya: pehli deploy, upgrade aur rollback teeno sahi chale, aur log mein teeno line aayi. App server par ek baar registry ka docker login karo, warna pull par no basic auth credentials aayega. Ek chhoti baat: rollback ke turant baad purane container ko khud health check mein aane mein kuch second lagte hain, isliye rollback ke baad bhi ek baar health dekho. Ek sachchai: isme kuch second ke liye service ruk jaati hai. Kai servers ke saath rolling ya blue-green se ye bacha jaata hai, jo Kubernetes ka kaam hai. Ek server ke liye ye saaf aur seekhne layak hai.

## Pehle Staging, Phir Approval, Phir Production

Asli setup mein pehle staging par deploy, phir ek chhota smoke test, jaise /rooms ka jawab. Uske baad approval ka stage, input, jisme "Production par bhejna hai?" poocha jaata hai. Session 18 ki baat: input ke samay agent rok kar mat rakho, yaani agent none aur ek timeout. Approval sirf ek tay group se, aur har approval ka naam record mein. Deploy stage mein SSH sshagent(['app-server-key']) se, aur script ko ssh ubuntu@APP_IP 'bash -s' -- "IMAGE:TAG" < deploy/deploy.sh ki tarah chalao, taaki script alag se copy na karni pade. Agar staging aur production alag servers hain, to bas IP ka farq hai. Wahi pipeline, wahi script.

## Deploy ke Baad Monitoring

Deploy khatam hone ka matlab kaam khatam nahi. Monitoring dekho. Session 26 ka Prometheus app server ke /metrics ko scrape karta hai. Grafana par request rate, errors aur latency. Deploy ke samay ek annotation lagao, jis par image tag likha ho, taaki graph par dikhe ki kab version badla. Agar errors us line ke baad badhe, to pehla shak naye release par. Ek alert bhi rakho: errors ek percent se zyada paanch minute tak. Ye script ke health check se alag hai: health check batata hai ki container zinda hai, aur monitoring batati hai ki users ko theek serve ho raha hai. Dono chahiye.

## Jab Rollback bhi Kam Pad Jaye

Rollback ke teen star hain. Pehla: script khud purana container wapas laati hai, kuch second mein. Doosra: koi release baad mein kharab nikla, to Jenkins se ek purane image tag ko dobara deploy karo. Teesra: kharab badlaav ko Git se bhi hatao, git revert se naya pull request, taaki history imaandar rahe, jaisa Session 16B mein dekha. Ek chetavani: container wapas laana aasaan hai, par agar naye release ne database mein kuch badal diya, to purana container us database ke saath nahi chal sakta. Isliye database ke badlaav chhote aur backward-compatible hon, pehle database, phir app, aur kabhi ek saath bada badlaav nahi.

## Lab: Poora Safar aur Toota Hua Release

Lab: Jenkinsfile mein Deploy stage jodo, jisme sshagent(['app-server-key']) ho. Pehle ek chhota badlaav: /rooms mein ek naya room type jodo, pull request, review, merge. Kuch minute mein curl http://APP_IP:8081/rooms mein naya data. Ab ek toota hua release: app ke shuru mein jaan-boojh kar ek exception daalo, jisse wo start par crash ho. Pull request par test shayad pass ho jaaye, aur isiliye pehle ye bhi dekho ki kaun sa check is haadse ko nahi pakadta: ek test jodo jo app ko import karke dekhe. Phir bhi, agar release chhoot gaya, to Deploy stage health check par laal hoga, script purana container wapas laayegi, site chalti rahegi, aur /var/log/atithi-deploys.log mein FAILED aur rollback ka record rahega. Wahi Fix wala hissa.

## Safai aur Post-Incident Review

Pehle handover note likho: kya banaya, kaise chalta hai, status kahan dikhta hai, kitna kharcha, undo kaise karte hain, aur known gaps. Yahan gaps ye hain: practice registry ki jagah asli registry ka push alag se jaanchna hai, aur deploy ek hi app server par hota hai. Safai ka checklist: dono servers band ya delete, registry token revoke, SSH key Jenkins credentials se hatao, test images delete, aur console mein dekho ki koi volume, public IP ya security group baaki to nahi. Aur ek chhota post-incident review likho, bina kisi par ilzaam ke: kya hua, kis check ne pakda, kis ne nahi pakda, aur ek badlaav jo agli baar rokega. Ye likhna asli teams ki aadat hai, aur interview mein bhi kaam aati hai. Aur ab peeche mudo: branch protection, webhook, Jenkins, image, registry, health check, rollback, monitoring. Capstone poora.

## Recap aur Bridge

Recap: aapne code se production tak ek poori, surakshit pipeline banayi, aur use jaan-boojh kar todkar dekha. Agle session mein AI: pehle ek LLM API jo har user ke sawaal par kaam aaye, phir ek trained model jo apne container mein chalta hai, aur kisi bhi service ki tarah naya version deploy hota hai. Kahaani mein agla kadam: head office ka bahut padha-likha assistant, phone par ek bahari expert, aur ek trained brain wali stall.
