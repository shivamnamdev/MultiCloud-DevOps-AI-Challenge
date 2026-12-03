# ✍️ 02: SCRIPT — SESSION-18: Jenkins Pipelines and Plugins
### *DevOps with AI: Build, Ship, Fix — Original Hinglish Script (Faceless Production Edition)*
*Rules: 3s visual hook + promise + course story (Atithi Hotels) + hands-on lab in every episode + binge bridge. Topic map: `SYLLABUS_BLUEPRINT.md` (original wording). Story words: `ANALOGY_STORY.md` (version 2). Story scenes use story words only; real names come in a separate "Ab asli naam" scene; teaching and lab scenes use real names only.*

## 🎯 Production Metadata
- **Script ID:** `DEVOPS-S18`
- **Story version:** v2 (2026-12-03). Git and Jenkins module roll-out.
- **Focus:** Pipeline depth (parameters, environment, `options`, `when`, parallel stages, `input`, `post` conditions, `retry` and `timeout`), minimal Groovy, GitHub webhook and how to expose Jenkins safely, plugins (what to install, how to keep them safe), notifications, quality gate, a Docker stage and its risk, shared libraries
- **Builds on:** Session 04 (groups), Session 11 (ALB with HTTPS in front of a service), Session 14 (security group rules, source ranges), Session 15 (SNS topic `ops-alerts`, role), Session 16 and 16B (hooks, GitHub, review), Session 17 (Jenkinsfile, `post`, secrets and quotes)
- **Story position:** Zoom level 3, head office. Conveyor ab smart banti hai: kuch stations saath chalte hain, kuch sirf master par, vault khud ghanti bajata hai, foreman ke paas attachments aate hain, aur ek standard manual sab conveyors ko ek jaisa rakhta hai.
- **Story words introduced:** job card par chunav (parameter), conveyor ke niyam (options), saath saath stations (parallel stages), "haan" ka gate (`input`), "theek ho gaya" note (`post fixed`), sheet ki pehle jaanch (Jenkinsfile linter), workshop ki ghanti (webhook), ghanti ka darwaza (the webhook endpoint), blueprint inspector aur uska gate (SonarQube, quality gate), workshop ka standard manual aur uske edition (shared library, version tags). Foreman, conveyor, station, attachment, workbench, vault Session 16 aur 17 se; public-address board (SNS), duty badge (IAM role) Session 9 aur 15 se.
- **Lab project:** Atithi's `booking-service` pipeline with a parameter, parallel tests, an approval gate, a GitHub webhook, a notification on failure, and a shared library.
- **Cost rule (AWS):** the lab Jenkins server is billed while it runs. Stop it after each lab day. A tunnel or load balancer used for the webhook is billed too; delete it after the lab.
- **Episodes:**
  - Episode 1: Smart Pipeline: Parameter, Parallel aur Approval
  - Episode 2: GitHub Webhook aur Surakshit Raasta
  - Episode 3: Plugins, Alert aur Quality Gate
  - Episode 4: Shared Library

---

# 📺 EPISODE 1: Smart Pipeline

### [00:00 – 01:40] Scene 1: Ek Hi Line, Bees Minute (sirf kahaani)
**[VISUAL: A single straight conveyor with five stations, one after another, total 20 minutes; every revision, even a designer's half-done experiment, also passes the "send to halls" station. Next frame: the same conveyor where the two inspection stations run side by side and the "send to halls" station lights up only for the master. Total 9 minutes. On the job card a choice box: "kahan bhejna hai: dev ya staging". A rules board on the conveyor: time limit, a clock stamp on every log line, one run at a time, throw away old logbook pages. A station with a gate that waits for one named person's "haan", while no workbench stands idle waiting. A note pinned at the end: "pichhli baar toota tha, ab theek ho gaya". A clerk checks the conveyor's instruction sheet for a missing bracket before any run starts.]**

**(Voiceover):**
Session 17 ki conveyor har station ek ke baad ek chalati hai. Atithi ki booking service par ye bees minute leti hai. Aur har revision par, chahe wo kisi designer ka adhoora experiment ho, halls tak bhejne wala station bhi chal jaata hai. Ye dono galat hain. Jo jaanch ek doosre par nirbhar nahi, wo saath saath chalein. Jo kaam sirf master ka hai, wo sirf master par chale. Job card par ek chunav ho: kahan bhejna hai, dev ya staging. Conveyor ke apne niyam hon: samay ki seema, har line par ghadi ki mohar, ek waqt mein ek hi run, aur purane logbook panne phenkna. Halls tak bhejne se pehle ek gate, jo ek tay insaan ki "haan" ka intezaar kare, aur us beech koi workbench khaali khadi na rahe. Ant mein ek naya note bhi: "pichhli baar toota tha, ab theek ho gaya." Aur run shuru hone se pehle hi koi nirdesh ki sheet mein chhooti bracket pakad le. Ab asli naam.

### [01:40 – 02:15] Scene 2: Ab Asli Naam: parameters, options, when, parallel, input
**[VISUAL: A decoder card: the choice on the job card → `parameters` (`params.ENV`); the conveyor's rules → `options` (`timeout`, `timestamps`, `disableConcurrentBuilds`, `buildDiscarder`); a station only for the master → `when`; stations side by side → `parallel`; the gate waiting for "haan" → the `input` step, run with `agent none`; "ab theek ho gaya" → `post { fixed }`; checking the sheet first → the Jenkinsfile linter.]**

**(Voiceover):**
Job card ka chunav hai `parameters`. Conveyor ke niyam hain `options`. Station kab chale, ye `when` tay karta hai, aur saath saath stations hain `parallel`. "Haan" ka gate hai `input` step, jo kisi agent ko roke bina chalna chahiye. "Theek ho gaya" note hai `post` ka `fixed`. Aur sheet ki pehle jaanch hai Jenkinsfile linter.

### [02:15 – 03:25] Scene 3: Parameter, Environment aur Options
**[VISUAL: Jenkinsfile blocks: `parameters { choice(name: 'ENV', choices: ['dev','staging'], description: 'Target') }`, `environment { APP_NAME = 'booking-service' }`, `options { timeout(time: 20, unit: 'MINUTES'); timestamps(); disableConcurrentBuilds(); buildDiscarder(logRotator(numToKeepStr: '10')) }`.]**

**(Voiceover):**
Teen blocks ek pipeline ko flexible banate hain. `parameters` mein user chunta hai kahan deploy karna hai, jaise `ENV`, dev ya staging, aur wo `params.ENV` mein aata hai. `environment` mein poori pipeline ke variables, jaise `APP_NAME`. Aur `options` mein pipeline ke niyam: `timeout` taaki atki hui build raat bhar na chale, `timestamps` taaki log mein samay dikhe, `disableConcurrentBuilds` taaki do build ek saath ek hi jagah na likhein, aur `buildDiscarder` taaki purani builds ka kachra disk na bhare. Disk bharna ek sachchi pareshani hai, jo Session 5 se jaante ho. Aur ek aur step: `retry(3)` ek aise step ke aas paas, jo kabhi kabhi network ki wajah se tootta hai, jaise dependency download.

### [03:25 – 04:30] Scene 4: when: Kaun sa Stage Kab
**[VISUAL: Three `when` blocks. `when { branch 'main' }` with a note "only in a multibranch pipeline". `when { expression { env.GIT_BRANCH == 'origin/main' } }` for a single pipeline. `when { expression { params.ENV == 'staging' } }`. A small matrix showing which branch makes the deploy stage light up.]**

**(Voiceover):**
`when` condition tay karti hai ki stage chalega ya nahi. Ek jaal yahan pakda jaata hai. `when { branch 'main' }` sirf Multibranch Pipeline mein kaam karta hai, jo hum Session 19 mein banayenge, kyunki sirf wahan Jenkins ko branch ka naam pata hota hai. Aam pipeline job mein usi cheez ke liye `when { expression { env.GIT_BRANCH == 'origin/main' } }` likhte hain, ya parameter se: `when { expression { params.ENV == 'staging' } }`. Aur ek teesra tareeka: `when { changeRequest() }` sirf pull request ke build ke liye. Idea ek hi hai: chhote tests har commit par, aur deploy sirf `main` par aur sirf jab koi haan kahe.

### [04:30 – 05:45] Scene 5: Parallel Stages aur Thoda Groovy
**[VISUAL: A `parallel` block inside a stage called `Checks`: `Unit tests` and `Lint` side by side, with `failFast true`. A Gantt chart shows total time equal to the slower one. A tiny Groovy panel: `def x = 5`, `"Build ${env.BUILD_NUMBER}"`, a `script { }` block.]**

**(Voiceover):**
Parallel stages mein do independent checks saath chalte hain, jaise unit tests aur lint. Total samay unmein se jo dheema ho utna hota hai. `failFast true` laga do to ek fail hote hi doosra rok diya jaata hai. Parallel ke liye utne executors chahiye, ek agent par ya do agents par, aur yaad rakho, executors jitne hain utne hi saath chalenge. Declarative pipeline ke andar kabhi kabhi Groovy chahiye hota hai, jiske liye `script { }` block hai. Groovy mein `def x = 5`, string ke andar `"Build ${env.BUILD_NUMBER}"`, aur chhote functions. Rule: pipeline mein jitna kam Groovy, utna behtar. Zyada logic ho to use ek bash script mein daalo, jo Session 6 mein humne test karna seekha tha, ya shared library mein.

### [05:45 – 07:10] Scene 6: Approval Gate aur post ke Naye Shart
**[VISUAL: A deploy stage guarded by an `input` step: `input message: "Deploy to staging?", ok: "Deploy", submitter: "lead-developer"` inside `agent none`, wrapped in `timeout(time: 1, unit: 'HOURS')`. A `post` block with `always`, `success`, `failure`, `unstable`, `fixed`, `changed`.]**

**(Voiceover):**
Production jaise kaam ke pehle insaan ki haan chahiye. Iske liye `input` step hai: `input message: "Deploy to staging?", ok: "Deploy"`. Aur `submitter` se tay karo ki kaun haan kah sakta hai, jaise sirf lead developer. Ek galti: `input` ko kisi agent par chalte hue mat rakho, kyunki wo executor ghanton ruka rahega. Jenkinsfile ke sabse upar `agent none` rakho, kyunki upar `agent any` ho to `input` par bhi ek executor ruka rehta hai. `input` karo, phir jis stage ko agent chahiye wahan `agent any` likho. Ek niyam aur: jis stage mein `parallel` ho, us par `agent` nahi chalta, har branch par likho. Aur har `input` ko ek `timeout` mein lapeto. `post` ke bhi naye shart hain: `unstable` aur `fixed`, jisme pichhli build laal thi aur ab hari hui. Alert ke liye `fixed` bahut kaam ka hai: "Atithi ki build wapas hari ho gayi."

### [07:10 – 08:30] Scene 7: Jenkinsfile mein Galti Pehle Pakdo
**[VISUAL: A terminal: `curl -s -X POST -u USER:API_TOKEN -F "jenkinsfile=<Jenkinsfile" "$JENKINS_URL/pipeline-model-converter/validate"` printing "Jenkinsfile successfully validated." and, after a typo, an error with a line number. Beside it, a workspace cleanup step `cleanWs()` in `post`.]**

**(Voiceover):**
Jenkinsfile mein ek bracket chhoot jaaye, to tabhi pata chalta hai jab build chalti hai, aur wo pehle hi second mein tootti hai. Isse bachne ke do aasan tareeke hain. Ek, Jenkins ka apna linter: `curl -X POST -F "jenkinsfile=<Jenkinsfile" $JENKINS_URL/pipeline-model-converter/validate`, jo bina build chalaye batata hai ki structure theek hai ya nahi aur kis line par galti hai. Is call ke liye Jenkins ka API token lagta hai, jo aapka personal token hai aur kabhi Jenkinsfile mein nahi likhte. Do, Replay se chhote badlaav pehle try karo. Aur ek aur ghar ki safai: build ke baad `cleanWs()` ya `post { cleanup { cleanWs() } }` workspace saaf kar deta hai, taaki agle build mein purane build ki files na bachi rahein. Session 5 ke disk bharne ka darr yahin kam hota hai.

### [08:30 – 12:35] Scene 8: Lab: Smart Pipeline
**[VISUAL: A Jenkinsfile with a choice parameter, a `Checks` stage with parallel `Unit` and `Lint`, an approval `input`, and a `Deploy` stage guarded by `when`. Stage View shows two parallel boxes and a paused "Approval" stage waiting for a button.]**

**(Voiceover):**
Lab. Apni `Jenkinsfile` mein ye jodo. Ek `ENV` choice parameter. Dhyaan: Jenkins ko parameters pehli run ke baad hi pata chalte hain, to pehli build bina parameter ke chalegi, aur uske baad `Build with Parameters` dikhega. Ek `Checks` stage jisme `Unit` aur `Lint` `parallel` mein hon, `Lint` ke liye abhi `sh 'echo lint ok'` bhi chalega. Phir ek `Approval` stage: `agent none` ke saath `input` aur ek ghante ka timeout. Aur ek `Deploy` stage jo `when { expression { params.ENV == 'staging' } }` ke saath chale, aur abhi sirf `echo "deploying ${env.APP_NAME} to ${params.ENV}"` kare. Asli deploy hum capstone mein karenge. `Build with Parameters` se chalao, aur Stage View mein dekho ki parallel boxes saath chalte hain aur approval par pipeline ruk jaati hai. Dev chuno aur dekho ki Deploy skip hota hai.

Is session ka ticket, ATITHI-018. Mrs. Mehta kehti hain: "Koi code daale to build apne aap chale, aur toot jaye to mujhe pata chale, theek hone par bhi." Done when: parameter aur approval kaam karein aur staging par build rukkar insaan ka intezaar kare, push par build apne aap shuru ho, FAILED aur FIXED dono message aayein, aur shared library tag se pin ho. Ant mein handover note likhna: webhook ka secret abhi test nahi hua.

### [12:35 – 12:55] Scene 9: Recap aur Bridge
**[VISUAL: A card: "parameters · environment · options (timeout, discard) · when (branch only in multibranch) · parallel · input outside an agent · post fixed".]**

**(Voiceover):**
Recap: parameters, options, `when`, parallel aur approval gate. Ab trigger: koi insaan Build Now na dabaye, GitHub khud bataye. Kahaani mein agla kadam: vault ki ghanti, aur uska surakshit darwaza.

---

# 📺 EPISODE 2: GitHub Webhook

### [00:00 – 01:30] Scene 1: Build Now Dabane Wala Insaan (sirf kahaani)
**[VISUAL: A designer adds a revision to the vault, walks across the office to the foreman's screen and presses the start button. A sign hangs above: "Ye aadat nahi, rasm hai." Then two ways: the foreman phoning the vault every five minutes, answered "kuch nahi badla" nineteen times and "haan" once; and the vault ringing a bell in the workshop the moment a revision arrives, with a delivery tick on the vault's side. The bell has to reach the foreman's office from outside. Three doors to the office: a wide-open door showing the foreman's login desk to the whole street (red cross); a door with a sealed-envelope check that opens only for the vault's known addresses; and the marshal at the front, who lets through only the bell's path and nothing else.]**

**(Voiceover):**
Agar koi designer har revision ke baad jaakar foreman ka start button dabaye, to wo aadat nahi, ek rasm hai. Ek din wo bhool jaayega, aur ek kharab revision chupchap master mein baitha rahega. Do tareeke hain. Pehla, foreman har paanch minute mein vault ko phone kare: "kuch badla?" Zyadatar jawab "nahi", aur kabhi paanch minute ki deri. Doosra, vault khud workshop ki ghanti bajaye, usi pal jab revision aaye. Tez, sasta, aur sirf zaroorat par. Par ek shart: ghanti ko bahar se foreman ke daftar tak pahunchna hai. Daftar ka darwaza poori sadak ke liye khol diya, to har koi foreman ki login desk dekh sakta hai. Behtar raaste do hain: darwaza sirf vault ke jaane maane pate ke liye khule, sealed envelope ke saath. Ya marshal saamne khada ho, jo sirf ghanti ka raasta andar jaane de, aur baaki sab band. Ab asli naam.

### [01:30 – 02:05] Scene 2: Ab Asli Naam: Poll SCM, Webhook aur Endpoint
**[VISUAL: A decoder card: phoning every five minutes → Poll SCM; the vault ringing the bell → a GitHub webhook, an HTTP POST on push or pull request; the bell's path → `/github-webhook/`; the delivery tick → Recent Deliveries (200); the open door → port 8080 open to the internet; the vault's known addresses → GitHub's published webhook IP ranges (the `meta` API); the sealed envelope → HTTPS (TLS); the marshal → an Application Load Balancer with a path rule.]**

**(Voiceover):**
Har paanch minute phone karna hai Poll SCM. Vault ki ghanti hai GitHub webhook: push ya pull request par ek HTTP POST. Ghanti ka raasta hai `/github-webhook/`, aur delivery tick hai Recent Deliveries. Vault ke jaane maane pate hain GitHub ke published IP ranges, sealed envelope hai HTTPS, aur marshal hai ek ALB, jo sirf ek path aage bhejta hai.

### [02:05 – 03:05] Scene 3: Poll vs Webhook
**[VISUAL: Left: Jenkins polls GitHub every five minutes, answered "no change" nineteen times and "yes" once. Right: GitHub sends one HTTP POST at the moment of a push. A delivery tick on GitHub's side.]**

**(Voiceover):**
Poll mein Jenkins baar baar poochta hai, aur zyadatar jawab hota hai "kuch nahi badla". Bekaar traffic, aur kabhi kabhi paanch minute ki deri. Webhook mein GitHub ek HTTP POST bhejta hai, usi pal jab push hota hai. Tez, sasta, aur sirf zaroorat par. Ye Session 16 ke hook ka bada bhai hai: hook ek laptop par chalta tha, webhook poori team ke liye. Ek shart hai: GitHub ko Jenkins ka URL dikhna chahiye. Agar Jenkins ek private network ya laptop par hai, to GitHub wahan tak nahi pahunch sakta, aur tab ek tunnel ya reverse proxy chahiye.

### [03:05 – 04:05] Scene 4: Webhook Lagana
**[VISUAL: GitHub repo → Settings → Webhooks → Payload URL `https://JENKINS_HOST/github-webhook/` (with the trailing slash), content type `application/json`, event: push (and pull request). Jenkins job: "GitHub hook trigger for GITScm polling". Recent Deliveries shows a 200.]**

**(Voiceover):**
GitHub repo ki Settings mein Webhooks: Payload URL `https://JENKINS_HOST/github-webhook/`, aur aakhri slash zaroori hai. Content type JSON, aur events mein push, aur pull request chahiye ho to wo bhi. Jenkins mein job par "GitHub hook trigger for GITScm polling" on karo. Pipeline job ke liye Jenkinsfile mein `triggers { githubPush() }` bhi likh sakte ho, par wo pehli build ke baad register hota hai. GitHub plugin install hona chahiye. Aur deliveries ko GitHub ka webhook page "Recent Deliveries" mein dikhata hai: 200 matlab request Jenkins tak pahunchi. Wahin se "Redeliver" bhi dabaya ja sakta hai, jo debugging mein bahut kaam aata hai.

### [04:05 – 05:20] Scene 5: Webhook Endpoint Surakshit Rakho
**[VISUAL: Three options. Option 1, port 8080 open to the world (red cross). Option 2, security group allows 443 only from GitHub's published webhook ranges, with a reverse proxy and a certificate in front. Option 3, an ALB with an ACM certificate, plus a path rule `/github-webhook/` only. The Jenkins login page hidden from the world.]**

**(Voiceover):**
Webhook ke liye Jenkins ko internet par kholne ka matlab ho sakta hai ki puri duniya Jenkins ka login page dekh sake. Saaf tareeke teen hain. Ek, Jenkins ke aage ek reverse proxy aur HTTPS, jaise Session 5B ka web server, aur security group mein sirf GitHub ke webhook IP ranges allow, jo GitHub apne `meta` API par chhapta hai. Do, Session 11 ka load balancer: ek ALB, ACM certificate ke saath, jo sirf `/github-webhook/` ka path aage bhejta hai, aur baaki sab band. Teen, agar Jenkins private subnet mein hai, to ek chhota alag receiver ya tunnel. Ranges badal sakti hain, isliye unhe live API se dekhna. Aur webhook ke saath ek shared secret aur HTTPS lagao, jitna plugin support kare.

### [05:20 – 08:25] Scene 6: Lab: Push par Auto Build
**[VISUAL: A small change to `README.md` is committed and pushed. GitHub shows a green tick on the webhook. Jenkins starts a build within seconds. The log starts with "Started by GitHub push by ...".]**

**(Voiceover):**
Lab. Apne repo mein webhook lagao, aur Jenkins job par hook trigger on karo. Security group mein GitHub ke published ranges allow karo, ya agar Jenkins private hai to ek tunnel use karo. Sirf apna IP daalne se GitHub ki request andar nahi aayegi. Phir ek chhota change commit karo aur push karo. Kuch second mein Jenkins mein naya build shuru hoga, aur log mein "Started by GitHub push" dikhega. Agar na chale, to Session 14 ke kram se dekho: GitHub ke Recent Deliveries mein response code, phir security group, phir URL ka aakhri slash, phir Jenkins ka plugin. Kaam ke baad webhook delete karo aur security group ka rule hata do.

### [08:25 – 08:45] Scene 7: Recap aur Bridge
**[VISUAL: A card: "webhook > poll · /github-webhook/ with slash · expose only that path · HTTPS · check Recent Deliveries and Redeliver".]**

**(Voiceover):**
Recap: GitHub webhook, aur use surakshit tareeke se Jenkins tak laana. Ab plugins. Kahaani mein agla kadam: foreman ki attachments, unka bojh, aur blueprint inspector ka gate.

---

# 📺 EPISODE 3: Plugins, Alert aur Quality Gate

### [00:00 – 01:35] Scene 1: Foreman ki Taakat aur Bojh (sirf kahaani)
**[VISUAL: The foreman with many attachments clipped on: one for the vault, one for messages, one for the inspector. A caution tag: "har attachment = ek aur cheez jise update karna hai". One attachment has a red warning tag. A run fails; the foreman, wearing a duty badge that allows only announcements, speaks on the public-address board: "FAILED, run 42, yeh raha link". Later: "Theek ho gaya." A blueprint inspector reads the blueprint against rules and hands back a gate decision, pass or fail, through the inspector's own bell to the workshop; on fail the conveyor stops. Last, one station needs to run a press in the hall that makes stall designs; a sign on the press key: "is chaabi ki taakat hall ki master key jitni".]**

**(Voiceover):**
Foreman ke paas hazaaron attachments mil sakte hain, aur wahi uski taakat hai. Par har attachment ek aur cheez hai jise update aur surakshit rakhna padta hai, aur zyadatar khatre attachments se hi aate hain, foreman se nahi. Isliye sirf wahi attachment jo sach mein chahiye. Ab, run toota to team ko turant pata chale. Foreman ke paas ek duty badge hai jo sirf ek kaam ki ijaazat deta hai: public-address board par announcement. "FAILED, run bayalis, ye raha link." Aur theek hone par: "theek ho gaya." Phir blueprint inspector aata hai. Wo blueprint ko niyamon par padhta hai aur ek gate ka faisla deta hai, pass ya fail. Faisla wo apni ek ghanti se workshop ko wapas batata hai, aur fail par poori conveyor ruk jaati hai. Aakhir mein ek chetavni: ek station ko hall mein stall design banane wala press chalana hai, aur us press ki chaabi ki taakat hall ki master key jitni hai. Ab asli naam.

### [01:35 – 02:10] Scene 2: Ab Asli Naam: Plugins, SNS, SonarQube aur `docker` Group
**[VISUAL: A decoder card: attachments → Jenkins plugins (most security advisories are for plugins); the duty badge for announcements → an IAM role with only `sns:Publish`; the public-address board → the SNS topic `ops-alerts`; "theek ho gaya" → `post { fixed }`; the blueprint inspector → SonarQube; its gate decision → the quality gate (`waitForQualityGate`); the inspector's bell → SonarQube's webhook back to Jenkins; the press for stall designs → Docker on the agent (images come in Session 21); its key → membership of the `docker` group (root-level power on that machine).]**

**(Voiceover):**
Attachments hain plugins. Announcement ka duty badge hai ek IAM role jisme sirf `sns:Publish` ho, aur public-address board hai Session 15 ka SNS topic. Blueprint inspector hai SonarQube, uska faisla quality gate, aur uski ghanti SonarQube ka webhook jo Jenkins ko jawab deta hai. Press hai Docker, aur uski chaabi hai `docker` group, jo us machine par root jaisi taakat deta hai.

### [02:10 – 03:05] Scene 3: Plugins ki Taakat aur Bojh
**[VISUAL: Jenkins as a hub with spokes to many tool logos (Git, Docker, Slack, SonarQube, AWS). A caution tag on the hub: "every plugin = one more thing to update". A Plugin Manager screen showing "security warning" next to one plugin.]**

**(Voiceover):**
Jenkins ke paas hazaaron plugins hain, aur wahi uski taakat hai. Par har plugin ek aur cheez hai jise update aur surakshit rakhna padta hai, aur Jenkins ke zyadatar security advisories plugins ke hote hain, core ke nahi. Isliye teen niyam. Sirf wahi plugin jo sach mein chahiye. Jo plugin ab koi nahi use karta, use hatao. Aur updates ko aadat banao: Plugin Manager mein "Updates" aur security warnings dekho. Naye plugin ya bade update ko pehle test Jenkins par try karo, aur uske liye backup chahiye, jo hum Session 19 mein banayenge.

### [03:05 – 04:15] Scene 4: Zaroori Plugins
**[VISUAL: Plugin cards with one line each: Git and GitHub, Pipeline and Stage View, Credentials Binding, Docker Pipeline, Slack Notification, Email Extension, SonarQube Scanner, Timestamper, Configuration as Code, Role-based Authorization Strategy.]**

**(Voiceover):**
Pehchaan ek ek ki. Git aur GitHub plugin GitHub se code laate hain aur webhook sunte hain. Pipeline plugin Jenkinsfile ka poora support deta hai, aur Stage View stages ka dashboard. Credentials Binding secrets ko surakshit tareeke se pipeline tak pahunchata hai. Docker Pipeline Docker se build aur push mein madad karta hai. Slack aur Email plugin notifications bhejte hain. SonarQube Scanner SonarQube se baat karta hai. Timestamper log mein samay lagata hai. Configuration as Code aur Role-based Authorization Session 19 mein aayenge. Aur ek sabse sasta alert tareeka bina kisi plugin ke hai: Session 15 ka SNS topic. Jenkins agent par ek IAM role ho jisme `sns:Publish` ki ijaazat ho, aur step mein `aws sns publish`.

### [04:15 – 05:20] Scene 5: Alert: Build Toote to Pata Chale
**[VISUAL: A pipeline's `post { failure { sh 'aws sns publish --topic-arn $TOPIC --message "FAILED: booking-service #$BUILD_NUMBER $BUILD_URL"' } fixed { ... } }`. Beside it, a phone showing the same text from the `ops-alerts` topic. A second option: `slackSend(...)`.]**

**(Voiceover):**
Build tootne par team ko turant pata chalna chahiye, aur alert mein build ka URL zaroor ho. Pehla tareeka: `post { failure { sh 'aws sns publish --topic-arn "$TOPIC" --message "FAILED: booking-service #$BUILD_NUMBER $BUILD_URL"' } }`. Yahan single quotes aur shell variables dekho, Session 17 ke jaal ke hisaab se. Message wahi `ops-alerts` topic par jaata hai jo Session 15 mein banaya tha, aur phone par aa jaata hai. Doosra tareeka Slack: `slackSend(channel: '#ci', message: "FAILED: ${env.JOB_NAME} #${env.BUILD_NUMBER}")`, jisme Slack token Jenkins ki credentials mein rehta hai, aur double quotes yahan theek hain kyunki isme koi secret nahi. Aur `fixed` par ek alag, khushi wala message bhi bhejo.

### [05:20 – 06:20] Scene 6: SonarQube aur Quality Gate
**[VISUAL: A SonarQube dashboard with a Quality Gate: Passed or Failed, with bugs, vulnerabilities, coverage. A pipeline fragment: `withSonarQubeEnv('sonar') { sh 'mvn -B sonar:sonar' }`, then `timeout(time: 10, unit: 'MINUTES') { waitForQualityGate abortPipeline: true }`. A note: "SonarQube calls Jenkins back through a webhook".]**

**(Voiceover):**
Quality gate ka matlab: SonarQube code ko padhta hai, bugs, vulnerabilities aur test coverage ke niyamon par check karta hai, aur ek faisla deta hai: gate pass ya fail. Pipeline mein: `withSonarQubeEnv('sonar') { sh 'mvn -B sonar:sonar' }` analysis SonarQube ko bhejta hai. Phir `waitForQualityGate abortPipeline: true`, ek timeout ke andar, pipeline ko rok deta hai jab tak faisla na aaye, aur fail hone par poori pipeline band. Dhyaan: gate ka jawab SonarQube ek webhook se Jenkins ko wapas deta hai, to wo webhook bhi lagani padti hai. Isse kharab code production tak pahunchta hi nahi. Hum DevSecOps mein checks ko aur gehra dekhenge.

### [06:20 – 07:25] Scene 7: Docker Stage aur uska Khatra
**[VISUAL: A `Docker` stage: `sh 'docker build -t booking-service:${BUILD_NUMBER} .'`. A terminal showing `sudo usermod -aG docker jenkins` and then `id jenkins` with the group `docker`. A red tag on the group: "docker group = root on this machine".]**

**(Voiceover):**
Aapki repo mein Dockerfile ho, to ek stage `docker build -t booking-service:${BUILD_NUMBER} .` chala sakta hai. Iske liye `jenkins` user ko Docker chalane ki ijaazat chahiye, aur aam tareeka `sudo usermod -aG docker jenkins` hai. Yahan Session 4 ka groups wala sabak chetavni ban jaata hai. `docker` group mein hona, us machine par practically root hone ke barabar hai, kyunki Docker ke zariye koi bhi host ki files mount kar sakta hai. Isliye us agent par sirf wahi pipelines chalao jinpar aap bharosa karte ho, aur secrets us par na rakho. Docker ka poora kaam hum Session 21 aur 22 mein dekhenge, to abhi sirf stage ki jagah samajh lo.

### [07:25 – 10:30] Scene 8: Lab: Alert aur Gate
**[VISUAL: A Jenkinsfile with a `post { failure; fixed }` calling SNS, and an optional SonarQube stage. A test is broken, the build fails, the phone gets a message with the build link. The test is fixed, a second message arrives: "fixed".]**

**(Voiceover):**
Lab. Jenkins agent ko ek IAM role do jisme sirf `sns:Publish` ho, `ops-alerts` topic par. `post { failure { ... } fixed { ... } }` mein `aws sns publish` jodo, jisme `$BUILD_URL` ho. Ek test jaan boojh kar tod do. Build fail hoga, aur phone par message aayega. Test theek karo, aur `fixed` ka message aayega. Agar aapke paas SonarQube nahi hai, to ye optional hai: ek chhota SonarQube container chalao aur `withSonarQubeEnv` jodo. Aur ek Plugin Manager ki aadat: Installed plugins mein dekho ki kitne updates baki hain, aur kaun si plugin ab kaam mein nahi. Safai: topic ya role agar kisi aur kaam ke nahi, to hata do.

### [10:30 – 10:50] Scene 9: Recap aur Bridge
**[VISUAL: A card: "few plugins, updated · alert with build URL · fixed message · quality gate stops bad code · docker group = root · SNS needs no plugin". Then ten Jenkinsfiles with the same thirty lines fade in.]**

**(Voiceover):**
Recap: plugins, alerts, quality gate aur Docker group ka khatra. Ab ek aur pareshani: dus Jenkinsfiles mein wahi tees line dohrana. Iska hal shared library. Kahaani mein agla kadam: workshop ka standard manual.

---

# 📺 EPISODE 4: Shared Library

### [00:00 – 01:25] Scene 1: Dus Services, Ek Hi Nirdesh (sirf kahaani)
**[VISUAL: Ten conveyor instruction sheets, one per service (booking, payments, rooms, photos and more), each with the same thirty lines for sending announcements. A request: "message ka format badlo". Ten review requests appear. Then the fix: a workshop standard manual kept on its own shelf in the vault, with editions stamped "v1.0", "v1.1". Each conveyor sheet now says only: "standard manual, edition v1.0, follow karo". A new service's sheet is five lines long. A warning on the manual's cover: "is manual ke nirdesh foreman ki poori taakat se chalte hain; badlaav sirf review ke baad".]**

**(Voiceover):**
Atithi mein ab dus services hain: booking, payments, rooms, photos, aur baaki. Har ek ki conveyor sheet mein announcement bhejne wali wahi tees line. Message ka format badalna ho to dus jagah badlaav, dus review, aur ek jagah bhool gaye to alag alag message. Isliye workshop ek standard manual banata hai. Wo vault mein apni alag shelf par rehta hai, aur uske edition hote hain: v1.0, v1.1. Har conveyor sheet ab sirf itna kehti hai: "standard manual, edition v1.0, follow karo." Ek nayi service aaye, to uski sheet paanch line ki. Edition tay rakhna zaroori hai, warna manual ka ek badlaav ek saath saari conveyors tod sakta hai. Aur manual ke cover par chetavni: iske nirdesh foreman ki poori taakat se chalte hain, isliye badlaav sirf review ke baad, aur kam logon ke haath mein. Ab asli naam.

### [01:25 – 01:55] Scene 2: Ab Asli Naam: Shared Library aur Version
**[VISUAL: A decoder card: the standard manual → a Jenkins shared library (its own Git repo); its shelf in the vault → the `ci-lib` repo on GitHub; a page of the manual → a global step in `vars/`; an edition → a Git tag such as `v1.0`; "follow edition v1.0" → `@Library('ci-lib@v1.0') _`; "foreman's full authority" → a trusted global library runs outside the Groovy sandbox.]**

**(Voiceover):**
Standard manual hai Jenkins shared library, jo apne alag Git repo mein rehti hai. Manual ka ek panna hai `vars/` mein ek global step. Edition hai ek Git tag, jaise `v1.0`, aur "edition v1.0 follow karo" hai `@Library('ci-lib@v1.0') _`. Foreman ki poori taakat ka matlab: trusted global library Groovy sandbox ke bahar chalti hai.

### [01:55 – 02:50] Scene 3: Library ka Dhancha
**[VISUAL: A repo `ci-lib` with `vars/notifyBuild.groovy`, `vars/notifyBuild.txt`, `src/`, `resources/`. A Jenkins config page: Manage Jenkins → System → Global Trusted Pipeline Libraries (name `ci-lib`, default version `main`, Git source). A Jenkinsfile starting with `@Library('ci-lib@v1.0') _`.]**

**(Voiceover):**
Shared library ek alag Git repo hai, jisme `vars/` folder mein aapke global steps hote hain, jaise `vars/notifyBuild.groovy`, aur uske saath ek `.txt` mein uska dastavez. `src/` mein classes aur `resources/` mein files bhi aa sakti hain. Jenkins mein Global Trusted Pipeline Libraries mein library ka naam, default version aur repo URL do. Phir Jenkinsfile mein `@Library('ci-lib@v1.0') _` likho, aur `notifyBuild(status: 'FAILED')` ek step ki tarah bula lo. `@v1.0` ka matlab ek tay version. Library ko version dena zaroori hai, nahi to ek badlaav ek saath saari pipelines tod sakta hai.

### [02:50 – 03:55] Scene 4: Achhi Library ke Niyam
**[VISUAL: A checklist: small focused steps, documented parameters, defaults, tests for the library, version tags `v1.0`, pull request review, no secrets in the library, "trusted = runs outside the sandbox".]**

**(Voiceover):**
Ek achhi library ke niyam. Chhote, ek kaam karne wale steps. Har step ke parameters aur default dastavez mein. Library ko bhi code ki tarah test karo, kisi library test framework se, aur pull request se review karo, jaise Session 16B mein. Version tags jaise `v1.0`, aur pipelines ko tay version se jodo. Secrets library mein kabhi nahi, wo Jenkins credentials se aayein. Ek aur zaroori baat: trusted global library ka code Jenkins ke Groovy sandbox ke bahar chalta hai, matlab usme jo likha, wo Jenkins controller ki poori taakat se chalta hai. Isliye library mein badlaav karne ki ijaazat kam logon ko aur review ke saath hi.

### [03:55 – 04:55] Scene 5: Ek Naya Service, Paanch Line ki Jenkinsfile
**[VISUAL: A new service `rooms-service` whose entire Jenkinsfile is five lines: `@Library('ci-lib@v1.0') _`, then `standardJavaPipeline(app: 'rooms-service')`. The library does the stages, the alerts, the archive.]**

**(Voiceover):**
Library ka asli fayda tab dikhta hai jab ek naya service aaye. Agar library mein ek `standardJavaPipeline` step hai, jo build, test, package, archive aur alert, sab kar deta hai, to `rooms-service` ki poori Jenkinsfile paanch line ki ho sakti hai: library ka naam aur `standardJavaPipeline(app: 'rooms-service')`. Nayi service aati hai, to koi alag se pipeline nahi likhta. Aur jab standard badalna ho, jaise ek naya lint stage, to library mein ek badlaav aur ek naya version. Ye wahi soch hai jo Session 6 ke functions mein aur Session 7 ke modules mein thi: ek baar likho, kai baar bulao.

### [04:55 – 08:10] Scene 6: Lab: notifyBuild Library
**[VISUAL: A new repo `ci-lib` with `vars/notifyBuild.groovy`. The Jenkins global library config with name `ci-lib`. A Jenkinsfile calling `notifyBuild(status: currentBuild.currentResult)` in `post { always { ... } }`. The build log shows the message.]**

**(Voiceover):**
Lab. Ek naya repo `ci-lib` banao, aur `vars/notifyBuild.groovy` mein:
```groovy
def call(Map cfg = [:]) {
  def status = cfg.status ?: 'UNKNOWN'
  def line = "[${status}] ${env.JOB_NAME} #${env.BUILD_NUMBER} ${env.BUILD_URL}"
  echo line
  if (cfg.topic) {
    sh "aws sns publish --topic-arn '${cfg.topic}' --message '${line}'"
  }
}
```
Jenkins mein library jodo, naam `ci-lib`, version `main`. Tag `v1.0` lagao. Apni Jenkinsfile ke upar `@Library('ci-lib@v1.0') _` likho, aur `post { always { notifyBuild(status: currentBuild.currentResult) } }`. Build chalao aur log mein message dekho. Phir `topic` ka argument do aur phone par message dekho. Ab ek hi jagah badal kar saari pipelines ka message badal sakte ho. Is `sh` mein double quotes isliye theek hain ki isme koi secret nahi, sirf topic ka ARN aur build ki jaankari.

### [08:10 – 08:40] Scene 7: Recap aur Bridge
**[VISUAL: A card: "vars/ steps · @Library('ci-lib@v1.0') · version tags · tests + PR review · trusted = powerful · new service = five lines".]**

**(Voiceover):**
Recap: ek shared library, saari pipelines. Ab bade setup ki baatein: har branch ki apni pipeline, credentials ki suraksha, Jenkins ka backup, aur agents jo bhaari kaam uthayein. Agle session mein. Kahaani mein agla kadam: har draft ki apni conveyor, foreman ki taala-band chaabi almari, aur workbenches.

---

# 📎 Student handout: Session 18 cheat sheet
*Not spoken. Shown on screen at the end, or given as a download.*

| Cheez | Yaad rakho |
|---|---|
| `parameters` | User ka chunav; `params.NAME` |
| `options` | `timeout`, `timestamps`, `disableConcurrentBuilds`, `buildDiscarder` |
| `retry`, `timeout` | Kabhi kabhi tootne wale step par; atki build ko rokne ke liye |
| `when` | `branch` sirf multibranch mein; baaki jagah `expression { env.GIT_BRANCH == 'origin/main' }` |
| `parallel` | Jo dheema, utna total samay; `failFast true` |
| Groovy | Kam se kam; `script { }`; double quotes mein Jenkins ka substitution |
| `input` | `agent none` ke saath, `timeout` ke andar, `submitter` se haan kaun |
| `post` | `always`, `success`, `failure`, `unstable`, `fixed`, `changed` |
| Webhook | `/github-webhook/` (slash), JSON, push; Recent Deliveries, Redeliver |
| Webhook endpoint | HTTPS, sirf GitHub ke ranges ya ALB ka ek path; login page duniya ko nahi |
| Plugins | Kam se kam, update rakho, security warnings dekho, test Jenkins par pehle |
| Alert | `aws sns publish` (IAM role se) ya Slack; build URL zaroor |
| Quality gate | `waitForQualityGate abortPipeline: true`; SonarQube ka webhook bhi |
| Docker stage | `docker` group = us machine par root jaisa |
| Shared library | `vars/`, `@Library('ci-lib@v1.0') _`, version tags, review, trusted = powerful |

**Kahaani se asli naam (notebook ke liye):**

| Kahaani | Asli naam |
|---|---|
| Job card par chunav | `parameters` |
| Conveyor ke niyam | `options` |
| Station sirf master par | `when` |
| Saath saath stations | `parallel` |
| "Haan" ka gate | `input` (with `agent none`) |
| "Theek ho gaya" note | `post { fixed }` |
| Sheet ki pehle jaanch | Jenkinsfile linter |
| Vault ki ghanti, uska raasta | GitHub webhook, `/github-webhook/` |
| Vault ke jaane maane pate, sealed envelope, marshal | GitHub IP ranges, HTTPS, ALB path rule |
| Attachments | Plugins |
| Announcement ka duty badge, public-address board | IAM role with `sns:Publish`, SNS topic |
| Blueprint inspector, uska gate | SonarQube, quality gate |
| Stall design wale press ki chaabi | `docker` group |
| Standard manual, edition | Shared library, version tag |
