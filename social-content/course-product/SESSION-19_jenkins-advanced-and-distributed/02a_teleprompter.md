# 🎙️ 02a: TELEPROMPTER / READ-ALOUD SCRIPT: SESSION-19_jenkins-advanced-and-distributed

*Extracted word-for-word from `02_script.md` by `tools/teleprompter/extract.py` (voiceover prose only; [VISUAL] directives, code fences and metadata removed; markdown stripped). If you edit spoken text, edit the script first, then re-run extraction. `teleprompter/` videos are built from this file.*

**Spoken words:** ~3,522 · **Episodes:** 4

---

# EPISODE 1: Har Branch ki Apni Pipeline

## Har Draft ke liye Naya Job Card? (sirf kahaani)

Session 16B mein Atithi ke designers har kaam ke liye alag draft banate hain. Agar har draft ke liye foreman ko haath se naya job card banana pade, aur kaam khatam hone par use hatana bhi yaad rakhna pade, to ek mahine mein chaalis purane cards ka kachra. Isliye foreman khud vault ki shelves dekhta hai. Jis draft ya review request mein conveyor ke nirdesh hain, uske liye ek alag conveyor. Draft gaya, to uski conveyor bhi gayi. Chief architect ke review page par ab conveyor ki batti jalti hai, laal ya hari. Aur master ke taale par ek nayi shart: hari batti ke bina milana mana. Ek khatra bhi hai. Baahar ka ek contractor apni review request mein conveyor ki sheet hi badal de, aur likh de "key cabinet ki chaabiyan zor se padho". Isliye darwaze par ek niyam: baahar walon ki sheet nahi, bharose wali sheet chalegi. Aur jab owner kisi panne par release ki mohar lagata hai, to ek alag Release station jalta hai. Ab asli naam.

## Ab Asli Naam: Multibranch, Status Check, Fork Trust

Shelves dekhne wala foreman hai Multibranch Pipeline, jo repo ko scan karta hai aur har branch aur har pull request ke liye ek job banata hai. Review page ki batti hai status check, aur hari batti ki shart hai branch protection mein required status check. Contractor ki request hai fork se aayi pull request, aur darwaze ka niyam hai fork trust setting. Release ki mohar se chalne wala station hai tag build.

## Multibranch Kaise Kaam Karta Hai

Multibranch project mein aap GitHub repo aur credentials batate ho, aur kaun si cheezein dhoondhni hain: branches, origin ke pull requests, aur forks ke pull requests. Jenkins har branch mein Jenkinsfile dhoondhta hai, aur jahan mile wahan ek pipeline job banata hai. Isme Jenkins ko branch ka naam pata hota hai, BRANCH_NAME, aur pull request ka number, CHANGE_ID. Isiliye ab when { branch 'main' } aur when { changeRequest() } chalte hain, jo Session 18 mein aam job mein kaam nahi karte the. Scan ko webhook se trigger karo, aur ek periodic scan bhi rakho, jo kisi chhoote hue webhook ko pakad le. Aur "Orphaned item strategy" se purani branches ke jobs ek tay samay baad apne aap saaf ho jaate hain.

## Pull Request par Check aur Required Status Check

Jenkins ka natija GitHub ke pull request par ek check ki tarah dikhta hai. Ab Session 16B ki branch protection ko is check se jodo. "Require status checks to pass before merging" on karo, aur Jenkins ka check chuno. Check ke naam console mein dikhte hain, jaise continuous-integration/jenkins/pr-merge. Phir jab tak pipeline hari na ho, merge ka button grey rahega. Yahi CI ka asli faayda hai: kharab commit main tak pahunchta hi nahi, aur reviewer ko pata hota hai ki tests pass ho chuke hain. Isse reviewer ka samay kaam ki cheezon mein jaata hai.

## Fork ka Khatra

Ek khaas khatra yaad rakho. Pull request ke saath uski Jenkinsfile bhi aati hai, aur Jenkins use chala sakta hai. Agar fork se aaye kisi contributor ne apni pull request mein Jenkinsfile badal di, aur usme credentials print karne wali line daal di, to Jenkins use chala sakta hai. Isliye forks ke liye trust setting ka dhyaan: sirf "Contributors" ya "Nobody" rakho, "Everyone" nahi. Aur pull request ki pipeline ko credentials mat do, jab tak wo bharosemand na ho. Ek aur surakshit tareeka: Jenkinsfile hamesha target branch se lo, yaani trusted commit se, pull request se nahi.

## Branch ke Hisaab se Behaviour

Multibranch ka ek aur faayda: ek hi Jenkinsfile alag alag branches par alag alag kaam kar sakti hai. Har branch aur pull request par sirf Build aur Test. main par Package aur staging ka Deploy. Aur Session 16B ka tag, jaise v1.2.0, when { tag 'v*' } se ek Release stage chala sakta hai. Isse jo kaam khatarnak hai, wo sirf bharose ki jagah par hota hai. Har branch ka apna job aur apna log hai, isliye ek branch ka kharab build doosri ki halat nahi bigaadta. Yahi tags aage Docker images ke tags banenge, jo hum Session 22 mein dekhenge.

## Lab: Multibranch Setup

Lab. Ek naya Multibranch Pipeline banao, source GitHub ka repo, credentials ke saath. "Scan Repository Now" dabao, aur dekho ki jitni branches hain, utne jobs ban gaye. Ab ek branch feature/demo banao, chhota change karo aur pull request kholo. Jenkins ka check pull request par dikhega. Ek test jaan boojh kar tod do, aur check laal hote dekho. Phir use theek karo aur check hara hote dekho. Ab branch protection mein ye check required karo, aur dekho ki laal check par merge nahi hota. Aakhir mein feature/demo ko merge karke hatao, aur dekho ki agli scan par Jenkins ke folder se uska job ghaib ho jaata hai.

Is session ka ticket, ATITHI-019. Mrs. Mehta kehti hain: "Agar Jenkins wala server gir jaye to sab kuch khatam na ho, aur chaabiyan kisi ko dikhni nahi chahiye." Done when: har branch ka apna job ho, secret mask ho par tum jaano ki mask sirf sahi text par lagta hai, backup ban kar restore ho jaye, aur controller par koi build na chale. Ant mein handover note likhna: secrets folder ke bina restore adhoora hai.

## Recap aur Bridge

Recap: multibranch, pull request ke checks, aur fork ka khatra. Ab credentials: Jenkins mein secrets aur Jenkins ki suraksha. Kahaani mein agla kadam: foreman ki key cabinet, uska parda, aur daftar ka taala.

---

# EPISODE 2: Credentials aur Jenkins ki Suraksha

## Chaabi Logbook mein Likh Di (sirf kahaani)

Ek kaarigar ne jaanch ke liye ek password zor se padh diya, aur wo run ke logbook panne mein sab ke liye likh gaya. Isliye foreman ke paas ek key cabinet hai. Har chaabi apni kism ke drawer mein, apne label ke saath: naam aur password, ek akela secret, back door ki chaabi, ek sealed file, ek certificate. Aur har drawer ki pahunch alag: sirf foreman ke apne kaam ke liye, poori workshop ke liye, ya sirf ek section ke liye. Jitni chhoti pahunch, utna achha. Jab koi chaabi logbook mein aati hai, to ek parda us par gir jaata hai. Par parda sirf wahi seedhe akshar pehchanta hai. Ulta likho, ya har akshar ke beech jagah do, to chaabi parde ke paar dikh jaati hai. Aur workshop ka maalik cabinet ki har chaabi khol kar padh sakta hai. Sabse achhi chaabi wo hai jo hai hi nahi: landlord ke office ke liye workbench ek duty badge pehenti hai. Aur foreman ke daftar ke darwaze par ek checklist: login zaroori, bina pehchaan koi na padhe, har insaan ko utna hi jitna kaam, aur foreman ki apni desk par koi kaam na chale. Ab asli naam.

## Ab Asli Naam: Credentials, Scope, Masking aur Hardening

Key cabinet hai Jenkins credentials, aur drawer ki kism hai credential type. Drawer ki pahunch hai scope: System, Global ya folder. Parda hai masking. Maalik ki poori pahunch ka matlab: Jenkins admin Script Console se har secret padh sakta hai. Duty badge hai agent instance par IAM role. Aur foreman ki desk par kaam na chalana hai built-in node ke executors zero karna.

## Credentials ka Sahi Upyog

Ek developer ne debug karne ke liye echo DOCKER_PASSWORD likh diya, aur password build log mein, sabko dikhta hua. Jenkins aapke code, cloud ki keys aur production ke raaste chhoota hai, isliye credentials ka sahi upyog sabse zaroori hai. Jenkins credentials alag alag type ke hote hain: username aur password, secret text, SSH private key, secret file, certificate. Har ek ka ek ID hota hai, aur ek scope. System scope ka credential sirf Jenkins ke apne kaam ke liye, Global sab pipelines ke liye, aur folder scope sirf ek folder ki pipelines ke liye. Jitna chhota scope, utna achha. Pipeline mein withCredentials se secret ek variable ban jaata hai, aur Jenkins use log mein kar deta hai. Ek hi shart: single quotes. sh 'curl ... TOKEN', jisse shell variable padhe, Jenkins nahi, jaisa Session 17 mein dekha.

## Masking Pakki Suraksha Nahi

Masking ek parda hai, taala nahi. Jenkins log mein secret ka seedha text dhundh kar kar deta hai. Naye Jenkins base64 wali copy bhi chhupa dete hain, par agar koi script secret ko ulta, har akshar ke beech jagah daal kar, ya hex mein chhaap de, to wo poora dikh jaata hai, kyunki Jenkins us text ko secret nahi pehchanta. Aur ek badi baat: Jenkins ka admin Script Console se saare credentials clear text mein padh sakta hai. Matlab, admin hona har secret ka maalik hona hai. Isliye admin kam logon ko, aur jo pipeline secret use karti hai uska Jenkinsfile bhi review se hi badle, jaisa Session 18 ki trusted library mein. Pehli suraksha secrets ko print na karna hai, doosri unhe kam se kam jagah rakhna.

## Lambi Access Key Nahi, IAM Role

Sabse achhi key wo hai jo hai hi nahi. Maan lo pipeline ko S3 mein artifact rakhna hai, ya SNS par alert bhejna hai. Pehla tareeka: Session 9 ki access key banao aur Jenkins credentials mein rakho. Wo long-lived key hai: jab tak koi use rotate na kare, wo chalti rehti hai, aur leak ho sakti hai. Doosra tareeka: Jenkins agent, yaani EC2 instance, ko ek IAM role do, instance profile ke zariye, jisme sirf zaroori ijaazat ho, jaise ek bucket ke ek prefix mein likhna. Phir koi key Jenkins mein hai hi nahi, aur AWS CLI temporary credentials khud utha leta hai. Jo secrets baahar ki service ke liye hote hain, jaise Slack ya GitHub, unhe Jenkins credentials mein rakho aur rotate karne ka plan banao.

## Jenkins Hardening ka Checklist

Jenkins hardening ka checklist. Ek, login zaroori, anonymous read band. Security Realm mein ya Jenkins ka apna database, ya LDAP ya single sign-on, jo company mein ho. Do, Authorization: matrix ya role-based, taaki har insaan ko sirf utna mile jitna kaam ke liye chahiye. Teen, builds controller par nahi: built-in node ke executors zero rakho, aur saare builds agents par. Jab chhote setup mein builds controller par chalte hain, to wahi machine jahan saare credentials rakhe hain, har kisi ka code chalati hai. Chaar, HTTPS, jaise Session 18 mein. Paanch, CSRF protection on, aur agent se controller ka access control on. Chhe, Jenkins aur plugins ko update rakho. Saat, Jenkins ka URL seedha internet par khula mat chhodo.

## Lab: Secret ke Saath Safe Pipeline

Lab. Ek Secret text credential banao, ID demo-token. Pipeline mein:

Log mein length dikhegi, aur echo "TOKEN" ki jagah . Ab ek aur step likho jo echo "TOKEN" | rev chalaye, aur dekho ki masking yahan kaise tootti hai. Base64 try karoge to wo bhi chhupa milega. Phir Manage Jenkins, Nodes mein built-in node ke executors ko zero karo, aur dekho ki build ab "Waiting for next available executor" mein atak jaati hai. Episode 4 mein hum agent jodenge, tab chalegi. Aakhir mein kisi bhi ek credential ka scope check karo: global hai ya folder?

## Recap aur Bridge

Recap: credentials, masking ki seema, aur Jenkins ki suraksha. Ab ek sawaal jo kabhi na kabhi poochna padta hai: agar Jenkins ka server kal gir jaaye? Kahaani mein agla kadam: foreman ke kamre ka backup, aur ek doosre hall mein use wapas khol kar dekhna.

---

# EPISODE 3: JENKINS_HOME ka Backup

## Daftar Gaya, Saare Job Cards Gaye (sirf kahaani)

Foreman ka daftar jis hall mein tha, wo galti se release ho gaya. Saath mein saare job cards, log, attachments aur chaabiyan. Ek hi raahat hai: Session 17 ke baad conveyor ki sheets vault mein hain, wo bach gayi. Par baaki sab foreman ke kamre mein tha. Us kamre mein job cards aur unke runs ka itihaas, attachments, staff ki list, workbenches ki list, aur key cabinet. Aur ek chhota sealed dabba, jisme cabinet ki master combination hai. Combination ke bina cabinet ki ek bhi chaabi nahi khulti. Kamre mein workbench ka kachra aur faltu parts bhi hain, jo phir se ban jaate hain; unka backup nahi chahiye. Copy rakhne ke teen tareeke. Har raat poora kamra pack karke warehouse mein ek box, aur chaudah din se purane box phenko. Ya kamra apne alag storeroom mein rahe, aur har raat us storeroom ki photograph, foreman naya kaam rok kar. Ya bade badlaav ke baad poore set-up hall ki photocopy. Aur ek niyam: jo backup kabhi khol kar nahi dekha, wo ummeed hai, backup nahi. Isliye ek doosre hall mein box kholo aur dekho ki wahi job cards wapas aaye. Upgrade bhi pehle aise hi ek practice daftar par. Ab asli naam.

## Ab Asli Naam: JENKINS_HOME, Backup aur Restore

Foreman ka kamra hai JENKINS_HOME. Job cards hain jobs/, key cabinet hai credentials.xml, aur master combination hai secrets/ folder. Kachra aur faltu parts hain workspace/ aur caches/. Warehouse ka box hai S3 par rakha tar backup, alag storeroom aur photograph hain alag EBS volume aur snapshot, aur poore hall ki photocopy hai AMI. Doosre hall mein kholna hai restore test.

## JENKINS_HOME mein Kya Hai

Jenkins ka server kharab hua ya galti se terminate ho gaya, aur backup nahi tha, to mahino ka kaam gaya. Pipelines Jenkinsfile mein GitHub par bach jaati hain, par Jenkins ki apni config, users, credentials aur build history ek hi folder mein hain. JENKINS_HOME, aam taur par /var/lib/jenkins, mein sab kuch hai: global config.xml, jobs/ jisme har job ka config aur build ka history, plugins/, users/, nodes/, aur credentials ka credentials.xml. secrets/ folder sabse sensitive hai, kyunki uske bina credentials.xml ke secrets decrypt hi nahi ho sakte. Isliye backup mein secrets/ zaroor rakho, par backup khud encrypted ho aur bahut kam logon ki pahunch mein ho. workspace/ aur caches/ backup mein nahi chahiye, kyunki wo phir se ban jaate hain aur bahut bade hote hain. Aur ek aur jaankari: Jenkins ki config ko code mein rakhne ka tareeka Configuration as Code hai, jisme ek jenkins.yaml mein security realm, nodes aur plugins likhe jaate hain. Secrets us file mein nahi, environment ya secret store se aate hain.

## Teen Tareeke aur Ek Niyam

Tareeke teen hain. Ek, roz raat JENKINS_HOME ka tar archive, workspace aur cache hata kar, ek S3 bucket mein, jis par Session 12 ka lifecycle rule ho, jaise chaudah din baad purane hatao. Do, JENKINS_HOME ko ek alag EBS volume par rakho, /var/lib/jenkins par mount karo, Session 5B ke fstab mein Session 10 ke nofail ke saath, aur us volume ka roz ek snapshot lo. Snapshot se pehle Jenkins ko "Prepare for shutdown" ya quiet down kar do, taaki beech mein koi build file na likh raha ho. Teen, bade badlaav ke baad poore instance ka AMI. Aur ek niyam: jis backup ko aapne kabhi restore nahi kiya, wo ek ummeed hai, backup nahi.

## Upgrade ki Aadat

Upgrade ki ek chhoti aadat. Pehle backup. Phir us backup se ek test copy banao, doosre instance par. Upgrade pehle us par karo, aur kuch zaroori pipelines chalao. Sab theek ho tabhi asli Jenkins par. Jenkins ke do release lines hain: LTS, jo sthir hai aur jise production ke liye chuna jaata hai, aur weekly, jo har hafte naya hai. Atithi LTS par rahega. Plugins ke versions ko ek plugins.txt mein likh sakte ho, aur jenkins-plugin-cli se install, taaki test aur asli Jenkins ek hi plugins par chalen. Aur wahi Session 10 ka sabak: jo cheez haath se banti hai, use doosre instance par dobara banane ka ek likha hua tareeka rakho.

## Lab: Backup Script aur Restore Test

Lab. Ye Session 6 ki backup script ka naya roop hai:

Instance ko S3 mein likhne ke liye IAM role do, access key nahi. Isko cron se roz chalao, flock ke saath, jaise Session 6 mein. Ab restore test: ek doosre instance par wahi Jenkins version install karo. sudo systemctl stop jenkins, backup ko /var/lib mein extract karo, sudo chown -R jenkins:jenkins /var/lib/jenkins, aur sudo systemctl start jenkins. Check karo ki jobs, users aur credentials wapas aa gaye. Test ke baad extra instance hata do, aur purane backups ko lifecycle rule se chaudah din ke baad hatao.

## Recap aur Bridge

Recap: JENKINS_HOME, uska backup, restore drill, aur upgrade ki aadat. Ab ek aur sawaal: ek akela controller saare builds kab tak chalayega? Kahaani mein agla kadam: workbenches, aur unhe back passages mein rakhna.

---

# EPISODE 4: Agents

## Ek Workbench, Bees Order (sirf kahaani)

Ab Atithi ke paas dus services hain, aur har revision par conveyor chalti hai. Ek hi workbench par sab orders ek ke peeche ek, aur ek bhaari order baaki sabko rok deta hai. Isliye foreman sirf tay karta hai ki kaun sa order kis workbench par jaayega. Har workbench par ek board hai, jo batata hai wo kya kar sakti hai. Workbench teen tareeke se judti hai. Foreman chaabi lekar uske back door se andar jaata hai. Ya workbench khud deewar ke peeche se foreman ko phone karti hai. Ya har order ke liye ek nayi workbench aati hai, aur kaam ke baad hata di jaati hai, purana kuch bachta hi nahi. Har workbench utne hi orders ek saath leti hai, jitne uske haath hain. Workbenches back passages ke halls mein hain, jinka koi road address nahi. Unka door guard sirf foreman ke hall ko andar aane deta hai. Saamaan mangwana ho to courier dispatch desk se jaata hai. Har workbench duty badge pehenti hai, chaabi nahi rakhti. Ek workbench se doosri tak chhoti potli jaati hai, par badi finished unit shelf ya warehouse mein. Aur agar koi workbench beech mein band ho jaaye, to conveyor ek samay tak rukti hai, phir dobara koshish. Ab asli naam.

## Ab Asli Naam: Agents, Labels, Executors aur Private Subnet

Workbenches hain Jenkins agents, aur unpar kaam baantna hai distributed builds. Board hai label, aur haath hain executors. Back door se jaana hai SSH agent, deewar ke peeche se phone karna hai inbound agent, aur har order ki nayi workbench hai ephemeral agent. Back passages ke halls hain private subnet ke instances, door guard hai agent-sg, aur dispatch desk hai NAT gateway. Chhoti potli hai stash.

## Distributed Builds kyun

Ek agent par saari builds ek ke peeche ek, aur ek bhaari build baaki sabko rok deti hai. Isi liye Session 17 mein humne controller aur agent ka fark dekha tha. Distributed build mein controller sirf tay karta hai ki kaun sa build kis agent par jaayega, aur asli build agents par hota hai. Aur Episode 2 mein humne controller ke executors zero kiye the, to ye ab seedhi zaroorat hai.

## Agent Jodne ke Tareeke

Agent ek machine hai, jisme Java ho, aur jo controller se jud sake. Teen tareeke. SSH: controller agent par SSH se login karta hai. Isme agent par SSH key aur uska security group chahiye. Inbound: agent khud controller se judta hai, agent.jar aur ek secret ke saath, jo tab kaam aata hai jab agent firewall ke peeche ho aur controller use seedha na dekh sake. Aur ephemeral agents: har build ke liye ek naya agent apne aap banta hai, EC2 ya container se, aur build ke baad hat jaata hai. Aakhri tareeka sabse saaf hai, kyunki purani build ka kuch bacha hi nahi. Kubernetes par yehi kaam aage Session 23 aur 25 mein dikhega.

## Labels aur Executors

Labels se tay hota hai ki build kahan jaaye. Agent par labels linux, maven, docker lagao, aur Jenkinsfile mein agent { label 'docker' }. Ya agar Docker Pipeline plugin ho to agent { docker { image 'maven:3-eclipse-temurin-17' } }, jisme har build ke liye ek saaf container milta hai, jisme Maven aur Java pehle se hain, aur agent par kuch install nahi karna. Executors ka matlab hai ki ek agent par kitne builds ek saath chalen. Aam niyam: lagbhag CPU cores ke barabar. Isse zyada rakhoge to builds dheemi hongi aur memory khatam hogi, jo Session 5 ki top ki kahani hai.

## Private Subnet mein Agent

Session 14 ka naksha yahan kaam aata hai. Agents ko private subnet mein rakho, bina public IP ke. Unke security group, agent-sg, mein port 22 sirf jenkins-sg se, kisi IP list se nahi. Dependencies download karne ke liye private subnet ki route table NAT gateway ki taraf ho. Aur har agent par ek IAM role, jisme sirf wahi ijaazat jo build ko chahiye. Isse agent ke paas koi long-lived key bhi nahi, aur internet se koi seedha andar aa bhi nahi sakta. Aur design ke niyam: agent disposable ho, ek AMI ya launch template se bana, tools sab jagah ek jaise, aur us par secrets store nahi. "Mere agent par to chal raha tha" wali bimari isi se jaati hai.

## Jab Agent Aata aur Jaata Hai

Jab ek pipeline ke alag stages alag agents par chalte hain, to ek agent ki files doosre par nahi hotin. Isliye stash aur unstash: ek stage ke chhote natije rakho aur doosre stage mein utha lo. Bade natije, jaise artifact, archiveArtifacts ya S3 mein rakho, stash mein nahi. Aur ek agent build ke beech mein offline ho sakta hai. Isliye pipeline mein timeout aur zaroorat par retry rakho, aur Jenkins ke node monitors ko disk kam hone par agent ko apne aap offline karne do. Kuch cheezein pehle se nahi dikhti, isliye agent ke disk aur memory par bhi ek CloudWatch alarm laga do, jaise Session 15 mein.

## Lab: SSH Agent Jodo

Lab. Private subnet mein ek doosra Ubuntu instance banao, agent-sg ke saath. sudo apt install -y openjdk-17-jre git maven, aur ek folder /home/ubuntu/jenkins. Jenkins mein Manage Nodes, New Node: naam, remote root directory, label linux-agent, launch method SSH, credentials mein private key, aur host key verification strategy. Node online ho jaaye to Jenkinsfile mein agent { label 'linux-agent' } aur ek stage sh 'hostname; whoami; mvn -v'. Log mein agent ka hostname dikhega, controller ka nahi. Ab built-in node ke executors zero hain, aur saari builds yahin chalti hain. Agent ko jaan boojh kar offline karo, aur dekho ki build queue mein kaise atakti hai. Aakhir mein extra instance stop ya terminate karo.

## Recap aur Bridge

Recap: Jenkins ka poora toolkit: pipeline, plugins, credentials, backup aur agents. Ab ek aur tareeka: CI jo GitHub ke andar hi bana ho, bina alag Jenkins server ke. Agle session mein GitHub Actions aur DevSecOps, jahan security checks pipeline ka hissa ban jaate hain. Kahaani mein agla kadam: vault ke andar hi bani conveyor, aur conveyor mein inspection.
