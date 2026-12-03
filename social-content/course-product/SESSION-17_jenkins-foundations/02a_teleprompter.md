# 🎙️ 02a: TELEPROMPTER / READ-ALOUD SCRIPT: SESSION-17_jenkins-foundations

*Extracted word-for-word from `02_script.md` by `tools/teleprompter/extract.py` (voiceover prose only; [VISUAL] directives, code fences and metadata removed; markdown stripped). If you edit spoken text, edit the script first, then re-run extraction. `teleprompter/` videos are built from this file.*

**Spoken words:** ~3,263 · **Episodes:** 4

---

# EPISODE 1: Jenkins kyun

## Friday Shaam ki Milaai (sirf kahaani)

Atithi ke paanch designers do hafte tak apne apne draft par booking site ka kaam karte hain. Release ki Friday ko sab drafts master mein milaaye jaate hain. Ek ka naya rate table, doosre ka naya payment button, teesre ka naya form. Kuch bhi saath nahi chalta, aur Friday ki shaam ek bhi booking jaanchi nahi ja pati. Isliye head office vault ke bagal mein ek workshop kholta hai. Har naya revision vault mein aate hi workshop use uthati hai, usse ek finished unit fabricate karti hai, inspector use jaanchta hai, aur poori team ke screen par hari ya laal batti jalti hai. Minute mein jawab, din mein nahi. Workshop mein ek foreman hai. Uske daftar mein schedule board aur attachments ki shelf hai, par asli fabrication workbenches par hoti hai. Ek designer apne laptop par khud bhi jaanch chala sakta hai, par wo jaanch sirf uski hai, aur wo use band bhi kar sakta hai. Workshop ki jaanch sab ke liye ek jaisi hai, koi chhod nahi sakta. Aage chal kar vault khud workshop ki ghanti bajayega. Ab asli naam.

## Ab Asli Naam: CI, Jenkins, Controller, Agent

Roz, balki din mein kai baar, code milana aur har baar automatic build aur test chalana, iska naam hai Continuous Integration, yaani CI. Workshop aur foreman hain Jenkins, ek open source automation server. Foreman ka daftar hai Jenkins controller, workbenches hain agents, aur attachments hain plugins. Fabrication hai build, inspection hai automated tests, aur finished unit hai artifact. Designer ki apni jaanch hai local Git hook, aur vault ki ghanti hai webhook, jo Session 18 mein judegi.

## CI ka Matlab: Roz Milao, Roz Jaancho

CI ka matlab hai: developer apna commit GitHub par push karta hai, aur Jenkins turant use uthata hai, build karta hai, tests chalata hai, aur team ko batata hai ki sab theek hai ya kuch toota. Teen faayde. Galtiyan jaldi pakdi jaati hain, jab unka kaaran chhota aur taaza hota hai, kyunki ek hi change ki jaanch hai, paanch hafton ki nahi. Build har baar ek jaise saaf mahaul mein hota hai, "mere laptop par to chal raha tha" wali baat nahi. Aur team ko release se darr nahi lagta. CI ek tool ka naam nahi, ek aadat ka naam hai. Jenkins uske liye ek bahut purana aur bharosemand tool hai.

## Controller, Agent aur Plugins

Jenkins Java mein bana hai. Uska controller UI dikhata hai, jobs ko schedule karta hai, aur plugins sambhalta hai. Asli build agents par hota hai. Chhote setup mein controller khud bhi build chala leta hai, par production mein controller sirf plan banata hai aur agents kaam karte hain. Isse hum Session 19 mein dekhenge. Jenkins ki taakat uske hazaaron plugins hain. Par har plugin ek aur cheez hai jise update aur surakshit rakhna padta hai. Isiliye jo zaroori ho wahi lagao.

## Local Hook se Webhook tak

Session 16 ke hooks yaad hain? Developer apne laptop par ek pre-push hook se tests chala sakta tha. Wo local jaanch hai: sirf us developer ke liye, aur wo use --no-verify se chhod bhi sakta hai. CI uska shared roop hai. GitHub par commit aate hi GitHub Jenkins ko ek webhook bhejta hai, aur Jenkins sab ke liye ek hi tarah ki jaanch chalata hai, jise koi chhod nahi sakta. Webhook hum Session 18 mein jodenge. Aaj ke liye bas itna: pehle haath se Jenkins mein job chalana seekhenge, phir use webhook se jodenge.

## Lab: Jenkins Server Taiyaar Karo

Lab ki taiyaari. Ek Ubuntu server lo, EC2 instance ya apni VM, kam se kam do GB RAM, jaise t3.small. Naam ka tag jenkins-lab lagao, Session 8 ki tarah. sudo apt update && sudo apt install -y openjdk-17-jre git maven chalao (Jenkins ke naye versions Java 17 ya 21 maangte hain, Java ka version Jenkins ke docs se milao), aur java -version aur mvn -v se check karo. Jenkins ke supported Java versions release ke saath badalte hain, isliye install se pehle official documentation dekh lo. Jenkins ka default port 8080 hai. Security group mein 8080 sirf apne IP se kholo, poori duniya ke liye nahi. Session 14 ka niyam yahan bhi: admin port sab ke liye mat kholo.

Is session ka ticket, ATITHI-017. Mrs. Mehta kehti hain: "Naya feature jaldi aaye, par site tootay nahi. Har baar koi insaan haath se build aur test chalaye, ye mujhe nahi chalega." Done when: Jenkins chale aur root par na chale, booking-service ka build do tests ke saath pass ho aur jar bane, ek toota hua test build ko laal kare aur revert use hara, aur poori pipeline Jenkinsfile mein likhi ho. Ant mein handover note likhna.

## Recap aur Bridge

Recap: CI ek aadat hai, Jenkins uska ek tool. Controller plan karta hai, agents build karte hain. Ab Jenkins install karte hain: pehla unlock aur pehla job. Kahaani mein agla kadam: foreman ki hiring, aur uske daftar ka mazboot darwaza.

---

# EPISODE 2: Jenkins Install aur Pehla Job

## Foreman ki Hiring (sirf kahaani)

Foreman ko hire karne mein kitna samay lagta hai? Aaj ke tools ke saath, pandrah minute. Foreman ka daftar ek booked hall mein khulta hai. Pehle din use ek baar ki joining key milti hai, jo ek hi baar chalti hai, phir wo apni khud ki key banata hai. Par ek chetavni: is daftar se blueprints, vault ke pass, aur halls tak ka raasta, sab chhua ja sakta hai. Daftar ka darwaza kamzor raha, to poora head office khule mein hai. Foreman event team ka ek khaas sadasya hai: ek hi kaam, uniform mein, aur wo kabhi insaan ki tarah login nahi karta. Uska apna kamra hai, jahan saare job cards, attachments aur pass rehte hain. Pehla job card simple hai: "hello bolo, aur tareekh likho." Har baar jab job chalti hai, us run ko ek number aur logbook ka ek panna milta hai. Kaam ho gaya to hari batti, toota to laal. Aur foreman sirf ek cheez dekhta hai: kaam ke ant mein mila signal zero tha ya nahi. Ab asli naam.

## Ab Asli Naam: Install, jenkins User, Job aur Exit Code

Foreman ka daftar hai Jenkins controller, jo ek EC2 instance ya VM par chalta hai. Joining key hai initialAdminPassword. Uniform wala, bina login ka sadasya hai jenkins system user, aur uska kamra hai JENKINS_HOME. Job card hai Jenkins job, har run ek build hai jiska build number hota hai, aur logbook ka panna Console Output. Aur signal hai exit code: zero matlab pass.

## Install: Official Raaste se

Jenkins aisa server hai jo aapka code, cloud ki keys aur production tak ka raasta chhoo sakta hai. Isliye install ke saath hi security ki soch shuru hoti hai, baad mein nahi. Install ke liye Jenkins ki official documentation ke commands use karo, kyunki repository aur signing key ke details badalte rehte hain. Install ke baad sudo systemctl enable --now jenkins, aur systemctl status jenkins se dekho ki chal raha hai. Pehla password sudo cat /var/lib/jenkins/secrets/initialAdminPassword mein hota hai. Browser mein http://SERVER_IP:8080 kholo, password daalo, "Install suggested plugins" chuno, aur apna admin user banao. Uske baad wo pehla password dobara kaam nahi aata, apna user istemaal karo. Aur agar page nahi khulta, to Session 5 ka kram: ss -tlnp | grep 8080 se service sun rahi hai ya nahi, phir security group.

## Jenkins ek Service Hai, aur ek User

Ab dekho ki Jenkins asli mein hai kya. Wo ek systemd service hai, bilkul Session 5 ki apache ya nginx ki tarah. Aur wo jenkins naam ke ek system user ke naam par chalta hai, Session 4 ke service users jaisa: ek hi kaam, koi interactive login nahi. Uska home /var/lib/jenkins hai, jise JENKINS_HOME kehte hain, aur uski ownership jenkins ke paas hai. Saare jobs, plugins, users aur credentials wahin rehte hain. Iska ek seedha matlab: jab Jenkins koi command chalata hai, wo jenkins user ki tarah chalti hai. Agar kisi tool ka PATH ya permission jenkins ke liye theek nahi, to haath se sudo -u jenkins mvn -v chalakar dekho. Aur Jenkins ke logs journalctl -u jenkins mein hain.

## Job aur Freestyle Job

Job Jenkins ko diya hua ek kaam ka vivaran hai. Freestyle job sabse saral hai: ek form mein aap batate ho ki code kahan se aayega aur kaun si commands chalani hain. "Execute shell" step mein echo "Hello from Jenkins" aur date. "Build Now" dabao, aur Console Output mein dekho. Har run ko ek build number milta hai, aur Jenkins uska log aur result yaad rakhta hai. Nila ya hara matlab pass, laal matlab fail. Har job ka apna workspace folder hota hai, JENKINS_HOME/workspace/hello-job, jahan code utarta hai. Freestyle seekhne ke liye achha hai, par ek kamzori jaldi dikhegi, jo Episode 4 mein hal hogi.

## Exit Code aur Parameter

Ek job ko ek hi kaam mein bandh kar rakhna zaroori nahi. "This project is parameterised" mein ek String parameter NAME jodo, aur shell step mein echo "Hello, $NAME" likho. "Build with Parameters" se chalao, aur har baar alag naam do. Ab ek build jaan boojh kar fail karo, exit 1 likhkar, aur dekho ki ball laal ho gaya. Session 6 ka sabak yahan seedhe kaam aata hai: Jenkins shell step ke exit code ko dekhta hai. Zero matlab pass, koi bhi aur number matlab fail. Isliye hamari bash scripts jo galti par non-zero exit karti hain, wahi Jenkins ko batati hain ki kuch toota. Aur set -e ya set -euo pipefail ki aadat yahan kaam aati hai.

## Lab: Pehla Job aur Parameter

Lab. Ek freestyle job hello-job banao, parameter NAME, aur shell step mein echo "Hello, $NAME"; hostname; whoami. "Build with Parameters" se chalao. Log mein server ka hostname dikhega, aur whoami ka jawab jenkins hoga, jo Scene 4 ki baat pakki karta hai. Ab step mein ls /root jodo aur dekho ki kyun fail hota hai: jenkins user ko wahan ki ijaazat nahi, aur wahi least privilege hai. Aakhir mein ek build exit 1 se fail karo aur Console Output padhna seekho: sabse neeche se, ek line upar. Aur kaam ke baad instance ko stop kar do, terminate nahi.

## Recap aur Bridge

Recap: Jenkins install, jenkins user, freestyle job aur exit code. Ab asli kaam: GitHub se code uthakar usse ek artifact banana. Kahaani mein agla kadam: workshop ke aujaar, aur blueprint se pehli finished unit.

---

# EPISODE 3: Code se Artifact

## Blueprint se Finished Unit (sirf kahaani)

Ab workshop ko asli kaam milta hai: booking ka blueprint. Blueprint ke saath ek saamaan ki soochi rakhi hai. Workshop ke aujaar wo soochi padhte hain, jo saamaan likha hai wo laate hain, parts banate hain, inspector ki jaanch chalate hain, aur ek finished unit pack karte hain. Inspector ki report ek chart par lagti hai: kaun si jaanch kab tootni shuru hui. Kabhi kabhi run ko kaha jaata hai "jaanch tooti to bhi aage chalo", tab batti peeli hoti hai. Finished unit ek shelf par rakhi jaati hai, aur us par mohar lagti hai ki kis run ne banayi. Workbench run ke baad saaf ho sakti hai, shelf nahi. Vault se blueprint laane ke liye foreman ke paas ek vault pass hai, jo sirf padhne deta hai, aur wo pass job card par kabhi likha nahi jaata. Abhi foreman har paanch minute mein vault jaakar poochhta hai: kuch naya? Har job apne alag minute par, taaki sab ek saath na pahunchen. Ab asli naam.

## Ab Asli Naam: Maven, pom.xml, Artifact aur Credentials

Workshop ke aujaar hain Maven, aur saamaan ki soochi hai pom.xml. Fabricate, inspect aur pack hain Maven lifecycle ke phases: compile, test, package. Finished unit hai artifact, yahan ek .jar. Chart hai JUnit report, peeli batti unstable build, aur shelf ki mohar hai archive ke saath fingerprint. Vault pass hai Jenkins Credentials mein rakhi deploy key ya token. Aur har paanch minute poochhna hai Poll SCM.

## Java Service Banti Kaise Hai

Atithi ki booking-service Java mein hai. Java service ko chalne layak banana ek chhota kaam nahi: code compile karo, tests chalao, dependencies jodo, aur ek .jar file banao. Maven ye sab ek standard tareeke se karta hai, aur ek hi file se, pom.xml. Jenkins aur Maven ki jodi Java projects mein bahut aam hai. Agar aapka project Python mein hai, to wahi pipeline chalegi: pip install -r requirements.txt, phir pytest, jo humne Session 7 mein seekha tha. Tool alag, pipeline wahi. Isliye is session ki jo baatein Maven ke naam par hain, unhe apne tool par laagu karna aasaan hai.

## pom.xml aur Lifecycle

pom.xml mein project ka naam, version aur dependencies likhi hoti hain. Maven dependencies khud download karta hai. Build ka ek tay kram hai, jise lifecycle kehte hain: compile, test, package aur aage. mvn clean package purane build ko saaf karta hai, aur phir naya .jar banata hai, aur agar koi test fail ho to wahin ruk jaata hai. Output target/ folder mein milta hai: .jar aur surefire-reports/, jisme har test ka result hota hai. -B ka matlab batch mode, jisme progress ke bar nahi aate aur log saaf rehta hai. -DskipTests ek option hai, par CI mein tests chhod dena aam taur par buri aadat hai.

## Git se Code, Credentials se Key

Job mein Source Code Management mein Git chuno aur GitHub repo ka URL aur branch do. Agar repository private hai, to Jenkins ko access chahiye. Do saaf tareeke hain. Ek, personal access token, jise Credentials mein rakho. Do, ek deploy key: ek SSH key ka joda, jisme public hissa GitHub repo par read-only lagta hai, aur private hissa Jenkins ke Credentials mein. Ye Session 4 ki SSH key ka hi dusra roop hai. Dono mein ek rule: key ya token URL mein ya Jenkinsfile mein kabhi nahi likhte. Aur ek chhoti baat: Jenkins ko ye bhi tay karna padta hai ki kab check kare. Abhi ke liye "Poll SCM" mein H/5 * * * *, jiska matlab hai har paanch minute mein, par H ek hash hai jo har job ko apna alag minute deta hai, taaki saari jobs ek hi pal mein na chalein. Webhook Session 18 mein.

## Test Report aur Artifact

Build ka mat sirf "pass ya fail" nahi hota. Jenkins ek JUnit report utha sakta hai: target/surefire-reports/.xml. Isse build page par test result ka graph aata hai, aur kaun sa test kab tootna shuru hua, ye dikhta hai. Ek nuance: agar report publish ho par kuch tests fail hon, aur build ko -Dmaven.test.failure.ignore ke saath chalayein, to Jenkins use peela maanta hai, yaani unstable. Seedhe Maven fail ho jaaye, to laal. Aur artifact ko sambhal kar rakhne ke liye "Archive the artifacts" mein target/.jar. Fingerprint on rakho, taaki baad mein pata chale ki ye jar kis build se bani thi. Workspace to kabhi bhi saaf ho sakta hai, archived artifact nahi.

## Lab: booking-service ka Pehla Build

Lab. GitHub par ek chhota Maven repo lo, jisme kuch unit tests hon, jaise ek function jo check-in aur check-out se raaton ki ginti nikaale. Agar aapke paas apna nahi hai, to ek sample repo fork karo, jaise Session 16B mein fork karna seekha tha. Freestyle job booking-build banao, Git source, aur shell step mvn -B clean package. Post-build mein JUnit report aur target/*.jar archive karo. Pehla build chalao, jar dekho. Phir ek test jaan boojh kar tod do: assertEquals(3, nights) ko galat value de do, push karo, aur build dobara chalao. Build laal hoga, aur Console Output mein test ka naam aur line likhi hogi. Isi tarah CI aapki galti commit ke turant baad pakadta hai.

## Recap aur Bridge

Recap: Git se code, Maven se artifact, aur test ki report. Par ek kamzori bachi hai: ye saari settings Jenkins ke form mein chhupi hain. Agle episode mein hum pipeline ko code ke saath, repo mein hi rakhna seekhenge. Kahaani mein agla kadam: conveyor ke nirdesh, blueprint ke bagal mein.

---

# EPISODE 4: Pipeline as Code

## Kisi ne Ek Checkbox Badal Diya (sirf kahaani)

Ek subah run toot gaya. Kal tak theek tha. Pata chala ki kisi ne foreman ke job card ka ek box badal diya. Kisne, kab aur kyun, kuch nahi pata, kyunki wo form mein chhupa tha, revision book mein nahi. Aur agar foreman ka daftar kharab ho jaaye, to ye saari settings bhi gayi. Hal: workshop ab ek conveyor chalati hai, jisme stations ek line mein hain: banao, jaancho, pack karo. Aur ant mein ek kadam jo hamesha chalta hai, saath mein ek note kaam bana to, ek note toota to. Conveyor ke nirdesh ek sheet par likhe hain, aur wo sheet vault mein blueprint ke bagal mein rehti hai. Ab us sheet ki bhi revisions hoti hain, chief architect use review karta hai, aur galti ho to sudhaar entry se purani halat. Foreman har run se pehle vault se taazi sheet padhta hai. Aur ek "ek baar aazmao" button hai, jo purane run ko thoda badal kar dobara chalata hai, book mein likhe bina. Ab asli naam.

## Ab Asli Naam: Jenkinsfile, Pipeline, Stages aur Post

Conveyor hai Jenkins pipeline, stations hain stage, aur station ka kaam hai steps. Ant mein hamesha chalne wala kadam hai post. Nirdesh ki sheet hai Jenkinsfile, jo Git repo mein code ke bagal mein rehti hai, aur Jenkins use "Pipeline script from SCM" se padhta hai. "Ek baar aazmao" hai Replay. Is tareeke ko pipeline as code kehte hain.

## Declarative Pipeline ka Dhancha

Declarative pipeline ka dhancha seekho. Sabse bahar pipeline. Uske andar agent, jo batata hai kaun se agent par chalega. options mein timeout jaise settings. stages mein kai stage, aur har stage ke andar steps, jo asli commands hain, jaise sh 'mvn -B test'. Aur aakhir mein post, jo build ke ant mein chalta hai: always, success, failure. Do aur blocks hain: environment variables ke liye, aur parameters, jaise freestyle ka parameter. Ek aadat: har stage ka naam aisa rakho ki sirf naam padhkar pata chale ki kahan atka. "Build" laal ho to compile mein dikkat hai, "Test" laal ho to test mein.

## Pipeline Job, aur Jenkinsfile Repo Se

Ab pipeline job banao, aur Definition mein "Pipeline script from SCM" chuno. Repo ka URL, branch, aur Script Path Jenkinsfile do. Is tarah Jenkinsfile Jenkins ke form mein nahi, repo ke andar rehti hai, pom.xml ke bagal mein. Jenkins har build se pehle use Git se uthata hai. Do madadgar cheezein. Pipeline Syntax ka snippet generator: aap form mein kuch chuno, aur wo ek step ka sahi code bana deta hai. Aur Replay: purane build ko thoda badal kar dobara chalane ka tareeka, bina commit kiye. Replay sirf try karne ke liye hai. Jo kaam kare, use Jenkinsfile mein commit karo.

## Secrets aur Quotes ka Jaal

Pipeline mein ek chhota jaal hai, jise sab seekhte waqt pakadte hain. Jenkinsfile Groovy mein hai, aur Groovy mein double quote wali string ke andar ka matlab Jenkins ka apna substitution hota hai. Isliye sh "echo TOKEN" mein Jenkins khud secret ko command mein likh deta hai, aur wo log mein aa sakta hai. Single quote mein, sh 'echo $TOKEN', Jenkins kuch nahi badalta aur shell variable ko sambhalta hai. Isliye secrets hamesha single quotes ke saath, aur credentials() ya withCredentials se lo, plain text mein kabhi nahi. Ye hum Session 19 mein Jenkins ki security ke saath poori tarah dekhenge. Aaj bas yaad rakho: secret ek, quote ek, aur kabhi print nahi.

## Lab: Build, Test, Package aur Archive

Lab. Apne booking-service repo ke root mein ye Jenkinsfile rakho:

Commit karke GitHub par push karo. Pipeline job banao, "Pipeline script from SCM" ke saath, aur chalao. Stage View mein har stage dekho. Phir ek test tod kar dekho: Test laal hoga, Package skip hoga, aur post failure ka message chalega. Test ko theek karke push karo aur dekho ki naya build hara hota hai.

## Pull Request ke Saath Jenkinsfile

Ab Jenkinsfile bhi code ka hissa hai, to wahi niyam. Ek naya stage jodna ho, jaise lint, to ek branch banao, Jenkinsfile badlo, aur pull request kholo. Reviewer use review karta hai, jaise kisi bhi file ko. Merge hone ke baad agla build nayi pipeline se chalega. Aur agar naye stage ne sab toda, to Session 16 ki aadat: git revert se purani halat wapas. Har badlaav ki history hai: kisne, kab, kyun. Ye wahi cheez hai jo freestyle ke form mein nahi thi. Yahi pipeline as code hai, aur ye agle sessions ki neev hai.

## Recap aur Bridge

Recap: Jenkinsfile, declarative pipeline, stages aur post. Pipeline ab code ke saath rehti hai, aur uske badlaav bhi review hote hain. Par abhi bhi koi insaan Build Now dabata hai ya Jenkins har paanch minute mein poll karta hai. Agle session mein GitHub khud webhook bhejega, aur pipeline mein parallel stages, plugins aur ek shared library aayenge. Kahaani mein agla kadam: vault ki ghanti, saath saath chalti stations, aur workshop ka standard manual.
