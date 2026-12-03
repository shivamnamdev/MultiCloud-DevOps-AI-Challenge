# ✍️ 02: SCRIPT — SESSION-17: Jenkins Foundations
### *DevOps with AI: Build, Ship, Fix — Original Hinglish Script (Faceless Production Edition)*
*Rules: 3s visual hook + promise + course story (Atithi Hotels) + hands-on lab in every episode + binge bridge. Topic map: `SYLLABUS_BLUEPRINT.md` (original wording). Story words: `ANALOGY_STORY.md` (version 2). Story scenes use story words only; real names come in a separate "Ab asli naam" scene; teaching and lab scenes use real names only.*

## 🎯 Production Metadata
- **Script ID:** `DEVOPS-S17`
- **Story version:** v2 (2026-12-03). Git and Jenkins module roll-out.
- **Focus:** Continuous Integration as a habit, Jenkins controller and agents, installing Jenkins on a Linux server (service user, `JENKINS_HOME`, port, first unlock), freestyle job, exit codes, parameters, Git source, Maven build lifecycle, test reports, archiving the artifact, the first Jenkinsfile (declarative pipeline), `post`, "Pipeline script from SCM"
- **Builds on:** Session 04 (system users, ownership, SSH key), Session 05 (`systemctl`, `journalctl`, `ss`), Session 06 (exit codes), Session 08 (EC2, security group, stop vs terminate), Session 14 (do not open admin ports to the world), Session 16 and 16B (Git, hooks, GitHub, pull request review)
- **Story position:** Zoom level 3, head office. Designers aur vault ke baad ab workshop aati hai. Ek foreman hire hota hai, jo har naye revision ko fabricate karta hai, inspect karta hai, aur finished unit shelf par rakhta hai.
- **Story words introduced:** workshop aur foreman (Jenkins), foreman ka daftar (controller), workbench (agent), attachment (plugin), job card (job), fabricate (build), inspect (test), finished unit (artifact), shelf par mohar (fingerprint), workshop ke aujaar (Maven), saamaan ki soochi (`pom.xml`), foreman ka vault pass (credentials, deploy key), conveyor (pipeline), station (stage), conveyor ke nirdesh (Jenkinsfile), workshop ki ghanti (webhook, preview). Blueprint, vault, revision, chief architect ka review Session 16 se.
- **Lab project:** Atithi's `booking-service`, a small Java service built with Maven: first with a freestyle job, then with a `Jenkinsfile` kept in the GitHub repo beside the code.
- **Cost rule (AWS):** the Jenkins server is a running EC2 instance and is billed while it runs. Stop (do not terminate) it at the end of each lab day, and terminate it when the course is done. Do not open port 8080 to the world.
- **Episodes:**
  - Episode 1: Jenkins kyun: Continuous Integration ka Matlab
  - Episode 2: Jenkins Install aur Pehla Job
  - Episode 3: Code se Artifact: Git aur Maven
  - Episode 4: Pipeline as Code: Pehla Jenkinsfile

---

# 📺 EPISODE 1: Jenkins kyun

### [00:00 – 01:50] Scene 1: Friday Shaam ki Milaai (sirf kahaani)
**[VISUAL: Five designers each work for two weeks on their own draft of the booking blueprint. On release Friday, the drafts are joined into the master. A giant red cloud of clashes, a broken room-booking counter, and a clock at 6 PM. Then a workshop opens down the corridor from the vault: a foreman's office with a schedule board and a shelf of attachments, workbenches on the floor, and a shelf of finished units. A new revision arrives; the workshop picks it up, fabricates a unit, an inspector checks it, and a green or red light shows on a screen the whole team can see. A side picture: one designer's own check on a laptop, which that designer can switch off, beside the workshop's check that runs for everyone.]**

**(Voiceover):**
Atithi ke paanch designers do hafte tak apne apne draft par booking site ka kaam karte hain. Release ki Friday ko sab drafts master mein milaaye jaate hain. Ek ka naya rate table, doosre ka naya payment button, teesre ka naya form. Kuch bhi saath nahi chalta, aur Friday ki shaam ek bhi booking jaanchi nahi ja pati. Isliye head office vault ke bagal mein ek workshop kholta hai. Har naya revision vault mein aate hi workshop use uthati hai, usse ek finished unit fabricate karti hai, inspector use jaanchta hai, aur poori team ke screen par hari ya laal batti jalti hai. Minute mein jawab, din mein nahi. Workshop mein ek foreman hai. Uske daftar mein schedule board aur attachments ki shelf hai, par asli fabrication workbenches par hoti hai. Ek designer apne laptop par khud bhi jaanch chala sakta hai, par wo jaanch sirf uski hai, aur wo use band bhi kar sakta hai. Workshop ki jaanch sab ke liye ek jaisi hai, koi chhod nahi sakta. Aage chal kar vault khud workshop ki ghanti bajayega. Ab asli naam.

### [01:50 – 02:35] Scene 2: Ab Asli Naam: CI, Jenkins, Controller, Agent
**[VISUAL: A decoder card: joining drafts often and checking every time → Continuous Integration (CI); the workshop and its foreman → Jenkins, an automation server; the foreman's office → the Jenkins controller; workbenches → agents; attachments → plugins; fabricating a unit → a build; the inspector → automated tests; the finished unit → an artifact (here a `.jar`); a designer's own laptop check → a local Git hook (`pre-push`); the vault ringing the workshop bell → a webhook (Session 18).]**

**(Voiceover):**
Roz, balki din mein kai baar, code milana aur har baar automatic build aur test chalana, iska naam hai Continuous Integration, yaani CI. Workshop aur foreman hain Jenkins, ek open source automation server. Foreman ka daftar hai Jenkins controller, workbenches hain agents, aur attachments hain plugins. Fabrication hai build, inspection hai automated tests, aur finished unit hai artifact. Designer ki apni jaanch hai local Git hook, aur vault ki ghanti hai webhook, jo Session 18 mein judegi.

### [02:35 – 05:40] Scene 3: CI ka Matlab: Roz Milao, Roz Jaancho
**[VISUAL: A loop: developer pushes a commit → GitHub → Jenkins fetches the new commit → build → tests → result on the team's screen. A badge: "minutes, not days".]**

**(Voiceover):**
CI ka matlab hai: developer apna commit GitHub par push karta hai, aur Jenkins turant use uthata hai, build karta hai, tests chalata hai, aur team ko batata hai ki sab theek hai ya kuch toota. Teen faayde. Galtiyan jaldi pakdi jaati hain, jab unka kaaran chhota aur taaza hota hai, kyunki ek hi change ki jaanch hai, paanch hafton ki nahi. Build har baar ek jaise saaf mahaul mein hota hai, "mere laptop par to chal raha tha" wali baat nahi. Aur team ko release se darr nahi lagta. CI ek tool ka naam nahi, ek aadat ka naam hai. Jenkins uske liye ek bahut purana aur bharosemand tool hai.

### [05:40 – 06:30] Scene 4: Controller, Agent aur Plugins
**[VISUAL: A diagram. The Jenkins controller with a schedule board and a plugin shelf. Agents with a "Java" sign. A queue of jobs waiting. A caption: "controller plans, agents build".]**

**(Voiceover):**
Jenkins Java mein bana hai. Uska controller UI dikhata hai, jobs ko schedule karta hai, aur plugins sambhalta hai. Asli build agents par hota hai. Chhote setup mein controller khud bhi build chala leta hai, par production mein controller sirf plan banata hai aur agents kaam karte hain. Isse hum Session 19 mein dekhenge. Jenkins ki taakat uske hazaaron plugins hain. Par har plugin ek aur cheez hai jise update aur surakshit rakhna padta hai. Isiliye jo zaroori ho wahi lagao.

### [06:30 – 07:25] Scene 5: Local Hook se Webhook tak
**[VISUAL: Left: the `pre-push` hook from Session 16 running tests on one developer's laptop. Right: GitHub sending a webhook, and Jenkins starting a build for everyone. A line between them: "the same idea, shared".]**

**(Voiceover):**
Session 16 ke hooks yaad hain? Developer apne laptop par ek `pre-push` hook se tests chala sakta tha. Wo local jaanch hai: sirf us developer ke liye, aur wo use `--no-verify` se chhod bhi sakta hai. CI uska shared roop hai. GitHub par commit aate hi GitHub Jenkins ko ek webhook bhejta hai, aur Jenkins sab ke liye ek hi tarah ki jaanch chalata hai, jise koi chhod nahi sakta. Webhook hum Session 18 mein jodenge. Aaj ke liye bas itna: pehle haath se Jenkins mein job chalana seekhenge, phir use webhook se jodenge.

### [07:25 – 11:20] Scene 6: Lab: Jenkins Server Taiyaar Karo
**[VISUAL: A checklist: Ubuntu server (an EC2 instance or a local VM), at least 2 GB RAM, Java installed, `java -version`, Git, a security group with 8080 open only to "my IP", and a Name tag `jenkins-lab`.]**

**(Voiceover):**
Lab ki taiyaari. Ek Ubuntu server lo, EC2 instance ya apni VM, kam se kam do GB RAM, jaise `t3.small`. Naam ka tag `jenkins-lab` lagao, Session 8 ki tarah. `sudo apt update && sudo apt install -y openjdk-17-jre git maven` chalao (Jenkins ke naye versions Java 17 ya 21 maangte hain, Java ka version Jenkins ke docs se milao), aur `java -version` aur `mvn -v` se check karo. Jenkins ke supported Java versions release ke saath badalte hain, isliye install se pehle official documentation dekh lo. Jenkins ka default port 8080 hai. Security group mein 8080 sirf apne IP se kholo, poori duniya ke liye nahi. Session 14 ka niyam yahan bhi: admin port sab ke liye mat kholo.

Is session ka ticket, ATITHI-017. Mrs. Mehta kehti hain: "Naya feature jaldi aaye, par site tootay nahi. Har baar koi insaan haath se build aur test chalaye, ye mujhe nahi chalega." Done when: Jenkins chale aur root par na chale, booking-service ka build do tests ke saath pass ho aur jar bane, ek toota hua test build ko laal kare aur revert use hara, aur poori pipeline Jenkinsfile mein likhi ho. Ant mein handover note likhna.

### [11:20 – 11:45] Scene 7: Recap aur Bridge
**[VISUAL: A card: "CI = merge often + auto build + test · hook = local, CI = shared · controller plans, agents build · plugins: only what you need".]**

**(Voiceover):**
Recap: CI ek aadat hai, Jenkins uska ek tool. Controller plan karta hai, agents build karte hain. Ab Jenkins install karte hain: pehla unlock aur pehla job. Kahaani mein agla kadam: foreman ki hiring, aur uske daftar ka mazboot darwaza.

---

# 📺 EPISODE 2: Jenkins Install aur Pehla Job

### [00:00 – 01:45] Scene 1: Foreman ki Hiring (sirf kahaani)
**[VISUAL: A timer from 15:00 counting down while the foreman's office is set up in a rented hall. The foreman gets a one-time joining key, uses it once, then gets a personal key. A warning on the office wall: "Yahan se blueprints, vault ke pass aur halls tak ka raasta, sab dikhta hai." The foreman wears a uniform with one job and no visitor badge; the foreman's own room holds the job cards, attachments and passes. A job card on the board: "say hello, print the date". Each run gets a number and a logbook page. Green light for done, red light for failed. One run is told to stop with a non-zero signal and turns red.]**

**(Voiceover):**
Foreman ko hire karne mein kitna samay lagta hai? Aaj ke tools ke saath, pandrah minute. Foreman ka daftar ek booked hall mein khulta hai. Pehle din use ek baar ki joining key milti hai, jo ek hi baar chalti hai, phir wo apni khud ki key banata hai. Par ek chetavni: is daftar se blueprints, vault ke pass, aur halls tak ka raasta, sab chhua ja sakta hai. Daftar ka darwaza kamzor raha, to poora head office khule mein hai. Foreman event team ka ek khaas sadasya hai: ek hi kaam, uniform mein, aur wo kabhi insaan ki tarah login nahi karta. Uska apna kamra hai, jahan saare job cards, attachments aur pass rehte hain. Pehla job card simple hai: "hello bolo, aur tareekh likho." Har baar jab job chalti hai, us run ko ek number aur logbook ka ek panna milta hai. Kaam ho gaya to hari batti, toota to laal. Aur foreman sirf ek cheez dekhta hai: kaam ke ant mein mila signal zero tha ya nahi. Ab asli naam.

### [01:45 – 02:25] Scene 2: Ab Asli Naam: Install, `jenkins` User, Job aur Exit Code
**[VISUAL: A decoder card: the foreman's office in a booked hall → the Jenkins controller on an EC2 instance or VM; the one-time joining key → `initialAdminPassword`; the foreman's uniform, one job, no login → the `jenkins` system user; the foreman's own room → `JENKINS_HOME` (`/var/lib/jenkins`); a job card → a Jenkins job (freestyle); a numbered run → a build with a build number; its logbook page → Console Output; green / red light → success / failure; the signal at the end → the exit code.]**

**(Voiceover):**
Foreman ka daftar hai Jenkins controller, jo ek EC2 instance ya VM par chalta hai. Joining key hai `initialAdminPassword`. Uniform wala, bina login ka sadasya hai `jenkins` system user, aur uska kamra hai `JENKINS_HOME`. Job card hai Jenkins job, har run ek build hai jiska build number hota hai, aur logbook ka panna Console Output. Aur signal hai exit code: zero matlab pass.

### [02:25 – 03:45] Scene 3: Install: Official Raaste se
**[VISUAL: Terminal. Add the Jenkins package repository and its signing key as shown in the official docs, `sudo apt install jenkins`, `sudo systemctl enable --now jenkins`, `systemctl status jenkins`, `sudo cat /var/lib/jenkins/secrets/initialAdminPassword`. Browser: Unlock Jenkins at `http://SERVER_IP:8080`.]**

**(Voiceover):**
Jenkins aisa server hai jo aapka code, cloud ki keys aur production tak ka raasta chhoo sakta hai. Isliye install ke saath hi security ki soch shuru hoti hai, baad mein nahi. Install ke liye Jenkins ki official documentation ke commands use karo, kyunki repository aur signing key ke details badalte rehte hain. Install ke baad `sudo systemctl enable --now jenkins`, aur `systemctl status jenkins` se dekho ki chal raha hai. Pehla password `sudo cat /var/lib/jenkins/secrets/initialAdminPassword` mein hota hai. Browser mein `http://SERVER_IP:8080` kholo, password daalo, "Install suggested plugins" chuno, aur apna admin user banao. Uske baad wo pehla password dobara kaam nahi aata, apna user istemaal karo. Aur agar page nahi khulta, to Session 5 ka kram: `ss -tlnp | grep 8080` se service sun rahi hai ya nahi, phir security group.

### [03:45 – 04:55] Scene 4: Jenkins ek Service Hai, aur ek User
**[VISUAL: `ps -o user,pid,cmd -C java` showing user `jenkins`. `ls -ld /var/lib/jenkins` showing owner `jenkins`. `journalctl -u jenkins -n 20`. A tree of `JENKINS_HOME` with `jobs/`, `plugins/`, `secrets/`, `workspace/`.]**

**(Voiceover):**
Ab dekho ki Jenkins asli mein hai kya. Wo ek systemd service hai, bilkul Session 5 ki `apache` ya `nginx` ki tarah. Aur wo `jenkins` naam ke ek system user ke naam par chalta hai, Session 4 ke service users jaisa: ek hi kaam, koi interactive login nahi. Uska home `/var/lib/jenkins` hai, jise `JENKINS_HOME` kehte hain, aur uski ownership `jenkins` ke paas hai. Saare jobs, plugins, users aur credentials wahin rehte hain. Iska ek seedha matlab: jab Jenkins koi command chalata hai, wo `jenkins` user ki tarah chalti hai. Agar kisi tool ka PATH ya permission `jenkins` ke liye theek nahi, to haath se `sudo -u jenkins mvn -v` chalakar dekho. Aur Jenkins ke logs `journalctl -u jenkins` mein hain.

### [04:55 – 06:00] Scene 5: Job aur Freestyle Job
**[VISUAL: Jenkins "New Item" → Freestyle project `hello-job`. An "Execute shell" build step with `echo "Hello from Jenkins"` and `date`. Build Now, a blue ball, Console Output, a build history list with build numbers.]**

**(Voiceover):**
Job Jenkins ko diya hua ek kaam ka vivaran hai. Freestyle job sabse saral hai: ek form mein aap batate ho ki code kahan se aayega aur kaun si commands chalani hain. "Execute shell" step mein `echo "Hello from Jenkins"` aur `date`. "Build Now" dabao, aur Console Output mein dekho. Har run ko ek build number milta hai, aur Jenkins uska log aur result yaad rakhta hai. Nila ya hara matlab pass, laal matlab fail. Har job ka apna workspace folder hota hai, `JENKINS_HOME/workspace/hello-job`, jahan code utarta hai. Freestyle seekhne ke liye achha hai, par ek kamzori jaldi dikhegi, jo Episode 4 mein hal hogi.

### [06:00 – 07:10] Scene 6: Exit Code aur Parameter
**[VISUAL: A job with a string parameter `NAME`. Shell step `echo "Hello, $NAME"`. "Build with Parameters" asks for a value. A second build with `exit 1` turns the ball red. A card: "exit 0 = pass, anything else = fail".]**

**(Voiceover):**
Ek job ko ek hi kaam mein bandh kar rakhna zaroori nahi. "This project is parameterised" mein ek String parameter `NAME` jodo, aur shell step mein `echo "Hello, $NAME"` likho. "Build with Parameters" se chalao, aur har baar alag naam do. Ab ek build jaan boojh kar fail karo, `exit 1` likhkar, aur dekho ki ball laal ho gaya. Session 6 ka sabak yahan seedhe kaam aata hai: Jenkins shell step ke exit code ko dekhta hai. Zero matlab pass, koi bhi aur number matlab fail. Isliye hamari bash scripts jo galti par non-zero exit karti hain, wahi Jenkins ko batati hain ki kuch toota. Aur `set -e` ya `set -euo pipefail` ki aadat yahan kaam aati hai.

### [07:10 – 10:10] Scene 7: Lab: Pehla Job aur Parameter
**[VISUAL: Terminal on the Jenkins server and the browser side by side. Jenkins job `hello-job` with parameter `NAME`, shell step `echo "Hello, $NAME"; hostname; whoami`. The log shows the hostname of the server and the user `jenkins`. Then a failing step turns red.]**

**(Voiceover):**
Lab. Ek freestyle job `hello-job` banao, parameter `NAME`, aur shell step mein `echo "Hello, $NAME"; hostname; whoami`. "Build with Parameters" se chalao. Log mein server ka hostname dikhega, aur `whoami` ka jawab `jenkins` hoga, jo Scene 4 ki baat pakki karta hai. Ab step mein `ls /root` jodo aur dekho ki kyun fail hota hai: `jenkins` user ko wahan ki ijaazat nahi, aur wahi least privilege hai. Aakhir mein ek build `exit 1` se fail karo aur Console Output padhna seekho: sabse neeche se, ek line upar. Aur kaam ke baad instance ko stop kar do, terminate nahi.

### [10:10 – 10:30] Scene 8: Recap aur Bridge
**[VISUAL: A card: "install from official docs · unlock once · jenkins user + JENKINS_HOME · freestyle job · exit 0 = pass · stop the instance after the lab".]**

**(Voiceover):**
Recap: Jenkins install, `jenkins` user, freestyle job aur exit code. Ab asli kaam: GitHub se code uthakar usse ek artifact banana. Kahaani mein agla kadam: workshop ke aujaar, aur blueprint se pehli finished unit.

---

# 📺 EPISODE 3: Code se Artifact

### [00:00 – 01:40] Scene 1: Blueprint se Finished Unit (sirf kahaani)
**[VISUAL: The booking blueprint arrives at the workshop. A set of workshop tools reads a materials list kept with the blueprint, fetches the materials it names, fabricates the parts, runs the inspector's checks, and packs one finished unit. The inspector's report goes on a wall chart: green bars, one yellow bar for "some checks failed but the run was told to carry on". The finished unit goes on a shelf with a stamp saying which run made it. The workbench is swept clean after the run, the shelf is not. The foreman shows a vault pass at the vault door; the pass is read-only and never written on the job card. The foreman walks to the vault every five minutes to ask "kuch naya?", each job at its own minute so they do not all arrive together.]**

**(Voiceover):**
Ab workshop ko asli kaam milta hai: booking ka blueprint. Blueprint ke saath ek saamaan ki soochi rakhi hai. Workshop ke aujaar wo soochi padhte hain, jo saamaan likha hai wo laate hain, parts banate hain, inspector ki jaanch chalate hain, aur ek finished unit pack karte hain. Inspector ki report ek chart par lagti hai: kaun si jaanch kab tootni shuru hui. Kabhi kabhi run ko kaha jaata hai "jaanch tooti to bhi aage chalo", tab batti peeli hoti hai. Finished unit ek shelf par rakhi jaati hai, aur us par mohar lagti hai ki kis run ne banayi. Workbench run ke baad saaf ho sakti hai, shelf nahi. Vault se blueprint laane ke liye foreman ke paas ek vault pass hai, jo sirf padhne deta hai, aur wo pass job card par kabhi likha nahi jaata. Abhi foreman har paanch minute mein vault jaakar poochhta hai: kuch naya? Har job apne alag minute par, taaki sab ek saath na pahunchen. Ab asli naam.

### [01:40 – 02:20] Scene 2: Ab Asli Naam: Maven, `pom.xml`, Artifact aur Credentials
**[VISUAL: A decoder card: workshop tools → Maven (the build tool); the materials list → `pom.xml` (dependencies); fetching materials → dependency download; fabricate, inspect, pack → the lifecycle `compile`, `test`, `package`; the finished unit → the artifact `booking-service-1.0.jar`; the wall chart → the JUnit test report trend; yellow light → unstable; the shelf and its stamp → "Archive the artifacts" with fingerprint; sweeping the workbench → the workspace can be wiped; the vault pass → a deploy key or token in Jenkins Credentials; asking every five minutes → Poll SCM `H/5 * * * *`.]**

**(Voiceover):**
Workshop ke aujaar hain Maven, aur saamaan ki soochi hai `pom.xml`. Fabricate, inspect aur pack hain Maven lifecycle ke phases: compile, test, package. Finished unit hai artifact, yahan ek `.jar`. Chart hai JUnit report, peeli batti unstable build, aur shelf ki mohar hai archive ke saath fingerprint. Vault pass hai Jenkins Credentials mein rakhi deploy key ya token. Aur har paanch minute poochhna hai Poll SCM.

### [02:20 – 03:20] Scene 3: Java Service Banti Kaise Hai
**[VISUAL: Java source files → compile → test → package into `booking-service.jar`. A gear labelled "Maven" drives each step. Beside it, a small card for Python: "pip install, pytest" with a note "same pipeline, different tools".]**

**(Voiceover):**
Atithi ki `booking-service` Java mein hai. Java service ko chalne layak banana ek chhota kaam nahi: code compile karo, tests chalao, dependencies jodo, aur ek `.jar` file banao. Maven ye sab ek standard tareeke se karta hai, aur ek hi file se, `pom.xml`. Jenkins aur Maven ki jodi Java projects mein bahut aam hai. Agar aapka project Python mein hai, to wahi pipeline chalegi: `pip install -r requirements.txt`, phir `pytest`, jo humne Session 7 mein seekha tha. Tool alag, pipeline wahi. Isliye is session ki jo baatein Maven ke naam par hain, unhe apne tool par laagu karna aasaan hai.

### [03:20 – 04:25] Scene 4: pom.xml aur Lifecycle
**[VISUAL: A trimmed `pom.xml` with groupId, artifactId, version, one dependency and a JUnit test dependency. A lifecycle ribbon: validate → compile → test → package → verify. Command `mvn -B clean package`. A `target/` folder with `booking-service-1.0.jar` and `surefire-reports/`.]**

**(Voiceover):**
`pom.xml` mein project ka naam, version aur dependencies likhi hoti hain. Maven dependencies khud download karta hai. Build ka ek tay kram hai, jise lifecycle kehte hain: compile, test, package aur aage. `mvn clean package` purane build ko saaf karta hai, aur phir naya `.jar` banata hai, aur agar koi test fail ho to wahin ruk jaata hai. Output `target/` folder mein milta hai: `.jar` aur `surefire-reports/`, jisme har test ka result hota hai. `-B` ka matlab batch mode, jisme progress ke bar nahi aate aur log saaf rehta hai. `-DskipTests` ek option hai, par CI mein tests chhod dena aam taur par buri aadat hai.

### [04:25 – 05:55] Scene 5: Git se Code, Credentials se Key
**[VISUAL: Job config: Source Code Management → Git, repository URL, credentials dropdown, branch `*/main`. A private repo with a read-only deploy key whose public half sits on GitHub and the private half in Jenkins Credentials. A red cross over a token typed into the URL.]**

**(Voiceover):**
Job mein Source Code Management mein Git chuno aur GitHub repo ka URL aur branch do. Agar repository private hai, to Jenkins ko access chahiye. Do saaf tareeke hain. Ek, personal access token, jise Credentials mein rakho. Do, ek deploy key: ek SSH key ka joda, jisme public hissa GitHub repo par read-only lagta hai, aur private hissa Jenkins ke Credentials mein. Ye Session 4 ki SSH key ka hi dusra roop hai. Dono mein ek rule: key ya token URL mein ya Jenkinsfile mein kabhi nahi likhte. Aur ek chhoti baat: Jenkins ko ye bhi tay karna padta hai ki kab check kare. Abhi ke liye "Poll SCM" mein `H/5 * * * *`, jiska matlab hai har paanch minute mein, par `H` ek hash hai jo har job ko apna alag minute deta hai, taaki saari jobs ek hi pal mein na chalein. Webhook Session 18 mein.

### [05:55 – 07:00] Scene 6: Test Report aur Artifact
**[VISUAL: A Jenkins build page with a "Test Result" trend chart: green bars, one yellow bar. Post-build actions: "Publish JUnit test result report" with `target/surefire-reports/*.xml` and "Archive the artifacts" with `target/*.jar`. A fingerprint icon next to the jar.]**

**(Voiceover):**
Build ka mat sirf "pass ya fail" nahi hota. Jenkins ek JUnit report utha sakta hai: `target/surefire-reports/*.xml`. Isse build page par test result ka graph aata hai, aur kaun sa test kab tootna shuru hua, ye dikhta hai. Ek nuance: agar report publish ho par kuch tests fail hon, aur build ko `-Dmaven.test.failure.ignore` ke saath chalayein, to Jenkins use peela maanta hai, yaani unstable. Seedhe Maven fail ho jaaye, to laal. Aur artifact ko sambhal kar rakhne ke liye "Archive the artifacts" mein `target/*.jar`. Fingerprint on rakho, taaki baad mein pata chale ki ye jar kis build se bani thi. Workspace to kabhi bhi saaf ho sakta hai, archived artifact nahi.

### [07:00 – 10:10] Scene 7: Lab: booking-service ka Pehla Build
**[VISUAL: A sample Maven repo with two unit tests. Job `booking-build`: Git source, shell step `mvn -B clean package`, JUnit report, archive `target/*.jar`. The first build is blue. A test is changed to `assertEquals(3, nights)`, the build turns red, the log shows the failing test name and line.]**

**(Voiceover):**
Lab. GitHub par ek chhota Maven repo lo, jisme kuch unit tests hon, jaise ek function jo check-in aur check-out se raaton ki ginti nikaale. Agar aapke paas apna nahi hai, to ek sample repo fork karo, jaise Session 16B mein fork karna seekha tha. Freestyle job `booking-build` banao, Git source, aur shell step `mvn -B clean package`. Post-build mein JUnit report aur `target/*.jar` archive karo. Pehla build chalao, jar dekho. Phir ek test jaan boojh kar tod do: `assertEquals(3, nights)` ko galat value de do, push karo, aur build dobara chalao. Build laal hoga, aur Console Output mein test ka naam aur line likhi hogi. Isi tarah CI aapki galti commit ke turant baad pakadta hai.

### [10:10 – 10:40] Scene 8: Recap aur Bridge
**[VISUAL: A card: "pom.xml + lifecycle · target/ (jar, reports) · Git source + deploy key · JUnit trend · archive + fingerprint · red build tells you the line".]**

**(Voiceover):**
Recap: Git se code, Maven se artifact, aur test ki report. Par ek kamzori bachi hai: ye saari settings Jenkins ke form mein chhupi hain. Agle episode mein hum pipeline ko code ke saath, repo mein hi rakhna seekhenge. Kahaani mein agla kadam: conveyor ke nirdesh, blueprint ke bagal mein.

---

# 📺 EPISODE 4: Pipeline as Code

### [00:00 – 01:40] Scene 1: Kisi ne Ek Checkbox Badal Diya (sirf kahaani)
**[VISUAL: The foreman's job card form with twenty boxes. Someone un-ticks one box; the next run breaks. Another person asks "kisne badla, kab?" and nobody knows. Then the new way: a conveyor with stations in a row, Build, Test, Package, and an "at the end" step that always runs, with one note for success and one for failure. The conveyor's instructions are written on a sheet that sits in the vault beside the blueprint. A designer changes the sheet in a draft; the chief architect reviews it; after it joins the master, the next run follows the new sheet. A "try once" button runs an old run again with a small change, without writing it into the book.]**

**(Voiceover):**
Ek subah run toot gaya. Kal tak theek tha. Pata chala ki kisi ne foreman ke job card ka ek box badal diya. Kisne, kab aur kyun, kuch nahi pata, kyunki wo form mein chhupa tha, revision book mein nahi. Aur agar foreman ka daftar kharab ho jaaye, to ye saari settings bhi gayi. Hal: workshop ab ek conveyor chalati hai, jisme stations ek line mein hain: banao, jaancho, pack karo. Aur ant mein ek kadam jo hamesha chalta hai, saath mein ek note kaam bana to, ek note toota to. Conveyor ke nirdesh ek sheet par likhe hain, aur wo sheet vault mein blueprint ke bagal mein rehti hai. Ab us sheet ki bhi revisions hoti hain, chief architect use review karta hai, aur galti ho to sudhaar entry se purani halat. Foreman har run se pehle vault se taazi sheet padhta hai. Aur ek "ek baar aazmao" button hai, jo purane run ko thoda badal kar dobara chalata hai, book mein likhe bina. Ab asli naam.

### [01:40 – 02:15] Scene 2: Ab Asli Naam: Jenkinsfile, Pipeline, Stages aur Post
**[VISUAL: A decoder card: the conveyor → a Jenkins pipeline; its stations → `stage`s; the work at a station → `steps`; the "at the end" step → `post` with `always`, `success`, `failure`; the instruction sheet in the vault → the `Jenkinsfile` in the Git repo; reading the sheet before each run → "Pipeline script from SCM"; "try once" → Replay; reviewing the sheet → a pull request on the `Jenkinsfile`.]**

**(Voiceover):**
Conveyor hai Jenkins pipeline, stations hain `stage`, aur station ka kaam hai `steps`. Ant mein hamesha chalne wala kadam hai `post`. Nirdesh ki sheet hai `Jenkinsfile`, jo Git repo mein code ke bagal mein rehti hai, aur Jenkins use "Pipeline script from SCM" se padhta hai. "Ek baar aazmao" hai Replay. Is tareeke ko pipeline as code kehte hain.

### [02:15 – 03:15] Scene 3: Declarative Pipeline ka Dhancha
**[VISUAL: A Jenkinsfile on screen. `pipeline { agent any; options {...}; stages { stage('Build') { steps { sh '...' } } ... }; post { always {...}; failure {...} } }`. Each block is highlighted in turn with a one-word label.]**

**(Voiceover):**
Declarative pipeline ka dhancha seekho. Sabse bahar `pipeline`. Uske andar `agent`, jo batata hai kaun se agent par chalega. `options` mein timeout jaise settings. `stages` mein kai `stage`, aur har stage ke andar `steps`, jo asli commands hain, jaise `sh 'mvn -B test'`. Aur aakhir mein `post`, jo build ke ant mein chalta hai: `always`, `success`, `failure`. Do aur blocks hain: `environment` variables ke liye, aur `parameters`, jaise freestyle ka parameter. Ek aadat: har stage ka naam aisa rakho ki sirf naam padhkar pata chale ki kahan atka. "Build" laal ho to compile mein dikkat hai, "Test" laal ho to test mein.

### [03:15 – 04:15] Scene 4: Pipeline Job, aur Jenkinsfile Repo Se
**[VISUAL: Jenkins "New Item → Pipeline", Definition "Pipeline script from SCM", SCM Git, repo URL, branch, Script Path `Jenkinsfile`. Beside it, the `Jenkinsfile` sitting in the repo root next to `pom.xml`. A "Replay" button and the Pipeline Syntax snippet generator are pointed to.]**

**(Voiceover):**
Ab pipeline job banao, aur Definition mein "Pipeline script from SCM" chuno. Repo ka URL, branch, aur Script Path `Jenkinsfile` do. Is tarah Jenkinsfile Jenkins ke form mein nahi, repo ke andar rehti hai, `pom.xml` ke bagal mein. Jenkins har build se pehle use Git se uthata hai. Do madadgar cheezein. Pipeline Syntax ka snippet generator: aap form mein kuch chuno, aur wo ek step ka sahi code bana deta hai. Aur Replay: purane build ko thoda badal kar dobara chalane ka tareeka, bina commit kiye. Replay sirf try karne ke liye hai. Jo kaam kare, use Jenkinsfile mein commit karo.

### [04:15 – 05:25] Scene 5: Secrets aur Quotes ka Jaal
**[VISUAL: Two snippets. 1: `sh 'echo $TOKEN'` (single quotes, the shell expands it). 2: `sh "echo $TOKEN"` (double quotes, Jenkins interpolates and the secret leaks into the log, with a warning). A line with `withCredentials` is shown instead.]**

**(Voiceover):**
Pipeline mein ek chhota jaal hai, jise sab seekhte waqt pakadte hain. Jenkinsfile Groovy mein hai, aur Groovy mein double quote wali string ke andar `$` ka matlab Jenkins ka apna substitution hota hai. Isliye `sh "echo $TOKEN"` mein Jenkins khud secret ko command mein likh deta hai, aur wo log mein aa sakta hai. Single quote mein, `sh 'echo $TOKEN'`, Jenkins kuch nahi badalta aur shell variable ko sambhalta hai. Isliye secrets hamesha single quotes ke saath, aur `credentials()` ya `withCredentials` se lo, plain text mein kabhi nahi. Ye hum Session 19 mein Jenkins ki security ke saath poori tarah dekhenge. Aaj bas yaad rakho: secret ek, quote ek, aur kabhi print nahi.

### [05:25 – 08:55] Scene 6: Lab: Build, Test, Package aur Archive
**[VISUAL: The `Jenkinsfile` in the repo root. Stage View: Build, Test, Package all green, with timing. A failing test turns the Test stage red; Package is skipped. Archived jar visible on the build page.]**

**(Voiceover):**
Lab. Apne `booking-service` repo ke root mein ye `Jenkinsfile` rakho:
```groovy
pipeline {
  agent any
  options { timeout(time: 15, unit: 'MINUTES') }
  stages {
    stage('Build')   { steps { sh 'mvn -B -DskipTests clean compile' } }
    stage('Test')    { steps { sh 'mvn -B test' } }
    stage('Package') { steps { sh 'mvn -B -DskipTests package' } }
  }
  post {
    always  { junit allowEmptyResults: true, testResults: 'target/surefire-reports/*.xml' }
    success { archiveArtifacts artifacts: 'target/*.jar', fingerprint: true }
    failure { echo 'Build failed. Look at the red stage first.' }
  }
}
```
Commit karke GitHub par push karo. Pipeline job banao, "Pipeline script from SCM" ke saath, aur chalao. Stage View mein har stage dekho. Phir ek test tod kar dekho: Test laal hoga, Package skip hoga, aur `post failure` ka message chalega. Test ko theek karke push karo aur dekho ki naya build hara hota hai.

### [08:55 – 09:55] Scene 7: Pull Request ke Saath Jenkinsfile
**[VISUAL: A pull request that changes `Jenkinsfile` to add a lint stage. A reviewer reviews it on GitHub like any other file. A merged commit and a build using the new pipeline. A history list of `Jenkinsfile` changes with authors and dates.]**

**(Voiceover):**
Ab Jenkinsfile bhi code ka hissa hai, to wahi niyam. Ek naya stage jodna ho, jaise lint, to ek branch banao, `Jenkinsfile` badlo, aur pull request kholo. Reviewer use review karta hai, jaise kisi bhi file ko. Merge hone ke baad agla build nayi pipeline se chalega. Aur agar naye stage ne sab toda, to Session 16 ki aadat: `git revert` se purani halat wapas. Har badlaav ki history hai: kisne, kab, kyun. Ye wahi cheez hai jo freestyle ke form mein nahi thi. Yahi pipeline as code hai, aur ye agle sessions ki neev hai.

### [09:55 – 10:40] Scene 8: Recap aur Bridge
**[VISUAL: A card: "Jenkinsfile lives in the repo · pipeline / agent / stages / post · Script from SCM · single quotes for secrets · change it by pull request".]**

**(Voiceover):**
Recap: Jenkinsfile, declarative pipeline, stages aur post. Pipeline ab code ke saath rehti hai, aur uske badlaav bhi review hote hain. Par abhi bhi koi insaan Build Now dabata hai ya Jenkins har paanch minute mein poll karta hai. Agle session mein GitHub khud webhook bhejega, aur pipeline mein parallel stages, plugins aur ek shared library aayenge. Kahaani mein agla kadam: vault ki ghanti, saath saath chalti stations, aur workshop ka standard manual.

---

# 📎 Student handout: Session 17 cheat sheet
*Not spoken. Shown on screen at the end, or given as a download.*

| Cheez | Yaad rakho |
|---|---|
| CI | Roz milao, har baar automatic build aur test, turant jawab |
| Hook vs CI | Hook = local, chhod sakte ho. CI = shared, sab par laagu |
| Controller / agent | Controller plan karta hai; agent build karta hai |
| Install | Official docs ke commands; `systemctl status jenkins`; `initialAdminPassword` |
| Jenkins ka user | `jenkins` system user; `JENKINS_HOME` = `/var/lib/jenkins`; logs `journalctl -u jenkins` |
| Port | 8080, sirf apne IP se; `ss -tlnp | grep 8080` |
| Freestyle job | Form mein setting; build number; workspace; hara = pass, laal = fail |
| Exit code | 0 = pass, baaki sab fail; `set -e` |
| Poll SCM | `H/5 * * * *`; asli trigger webhook, Session 18 |
| Maven | `pom.xml`; `mvn -B clean package`; `target/*.jar`; `surefire-reports/` |
| JUnit report | Trend graph; test fail + ignore = unstable (peela) |
| Artifact | `archiveArtifacts` + `fingerprint` |
| Jenkinsfile | `pipeline` / `agent` / `stages` / `steps` / `post` |
| Script from SCM | Jenkinsfile repo mein, `pom.xml` ke bagal mein |
| Secrets | Single quotes; `credentials()` ya `withCredentials`; kabhi print nahi |
| Badlaav | Branch, pull request, review, revert; Replay sirf try karne ke liye |
| Safai | Instance stop (terminate nahi); course ke baad terminate |

**Kahaani se asli naam (notebook ke liye):**

| Kahaani | Asli naam |
|---|---|
| Workshop aur foreman | Jenkins |
| Foreman ka daftar, workbench | Controller, agent |
| Attachment | Plugin |
| Job card, har run ka number, logbook ka panna | Job, build number, Console Output |
| Uniform wala, bina login ka sadasya; uska kamra | `jenkins` system user; `JENKINS_HOME` |
| Joining key | `initialAdminPassword` |
| Fabricate, inspect | Build, test |
| Workshop ke aujaar, saamaan ki soochi | Maven, `pom.xml` |
| Finished unit, shelf par mohar | Artifact, fingerprint |
| Foreman ka vault pass | Deploy key ya token in Jenkins Credentials |
| Har paanch minute vault jaana | Poll SCM |
| Conveyor, stations, station ka kaam | Pipeline, stages, steps |
| Ant mein hamesha chalne wala kadam | `post` |
| Conveyor ke nirdesh, blueprint ke bagal mein | `Jenkinsfile` in the Git repo |
| "Ek baar aazmao" | Replay |
| Vault ki ghanti (agla session) | Webhook |
