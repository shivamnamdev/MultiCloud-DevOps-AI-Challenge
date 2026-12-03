# ✍️ 02: SCRIPT — SESSION-19: Jenkins Advanced and Distributed
### *DevOps with AI: Build, Ship, Fix — Original Hinglish Script (Faceless Production Edition)*
*Rules: 3s visual hook + promise + course story (Atithi Hotels) + hands-on lab in every episode + binge bridge. Topic map: `SYLLABUS_BLUEPRINT.md` (original wording). Story words: `ANALOGY_STORY.md` (version 2). Story scenes use story words only; real names come in a separate "Ab asli naam" scene; teaching and lab scenes use real names only.*

## 🎯 Production Metadata
- **Script ID:** `DEVOPS-S19`
- **Story version:** v2 (2026-12-03). Git and Jenkins module roll-out.
- **Focus:** Multibranch pipelines (branch discovery, pull request builds, fork trust, required status checks, tag builds), credentials (types, scope, masking, long-lived keys vs instance roles), Jenkins security hardening (realm, authorization, zero executors on the controller, admin = all secrets), `JENKINS_HOME`, backup and restore (tar and EBS snapshot), upgrade habits, Configuration as Code, agents (SSH and inbound, labels, ephemeral agents, agents in a private subnet), executors
- **Builds on:** Session 04 (ownership), Session 06 (backup script, cron), Session 09 (roles, access keys), Session 10 (EBS, snapshot, AMI, launch template), Session 12 (S3 lifecycle), Session 14 (private subnet, security group chain, NAT), Session 16B (branch protection, pull request review, tags), Session 17 and 18 (Jenkinsfile, webhook, plugins)
- **Story position:** Zoom level 3, head office. Har draft ki apni conveyor, foreman ki taala-band key cabinet, foreman ke kamre ka backup, aur workbenches jo bhaari kaam uthati hain. Ye wo sab hai jo ek chhoti workshop ko ek bharosemand workshop banata hai.
- **Story words introduced:** har draft ki apni conveyor (multibranch pipeline), review par conveyor ki batti (status check), key cabinet (Jenkins credentials), cabinet ka khaana (credential scope), parda (masking), cabinet ki master combination (`secrets/` folder), foreman ka kamra (`JENKINS_HOME`), workbench (agent), workbench par ek saath kitne kaam (executors), workbench ka board (label), chhoti potli (`stash`). Vault, draft, master par taala, release ki mohar Session 16 se; duty badge (IAM role), storeroom aur photograph (EBS, snapshot), set-up hall ki photocopy (AMI), warehouse (S3), back passages (private subnet), door guard (security group), dispatch desk (NAT gateway) AWS module se.
- **Lab project:** Atithi's `booking-service`: each branch and pull request gets its own pipeline, secrets stay in Jenkins credentials, `JENKINS_HOME` is backed up and restored on a second instance, and an agent in a private subnet runs the builds.
- **Cost rule (AWS):** every extra instance (agent, restore test) is billed while it runs. Every lab ends with stopping or terminating the extra instances, and with deleting test snapshots and old backups.
- **Episodes:**
  - Episode 1: Har Branch ki Apni Pipeline: Multibranch Pipeline
  - Episode 2: Credentials aur Jenkins ki Suraksha
  - Episode 3: `JENKINS_HOME` ka Backup, Restore aur Upgrade
  - Episode 4: Agents: Distributed Builds

---

# 📺 EPISODE 1: Har Branch ki Apni Pipeline

### [00:00 – 01:40] Scene 1: Har Draft ke liye Naya Job Card? (sirf kahaani)
**[VISUAL: A team lead writing a new job card by hand for every draft and forgetting to remove forty old ones. The picture changes: the foreman walks the vault's shelves, finds every draft and every review request that carries conveyor instructions, and sets up one conveyor for each; when a draft leaves, its conveyor goes too. On the chief architect's review page, a light from the conveyor: red, then green. The lock on the master now also says "green light required". An outside contractor's request changes the conveyor sheet to read the key cabinet out loud; a trust rule at the door: "baahar ke logon ki sheet nahi, master ki sheet chalegi". A release stamp "v1.2.0" lights up an extra Release station.]**

**(Voiceover):**
Session 16B mein Atithi ke designers har kaam ke liye alag draft banate hain. Agar har draft ke liye foreman ko haath se naya job card banana pade, aur kaam khatam hone par use hatana bhi yaad rakhna pade, to ek mahine mein chaalis purane cards ka kachra. Isliye foreman khud vault ki shelves dekhta hai. Jis draft ya review request mein conveyor ke nirdesh hain, uske liye ek alag conveyor. Draft gaya, to uski conveyor bhi gayi. Chief architect ke review page par ab conveyor ki batti jalti hai, laal ya hari. Aur master ke taale par ek nayi shart: hari batti ke bina milana mana. Ek khatra bhi hai. Baahar ka ek contractor apni review request mein conveyor ki sheet hi badal de, aur likh de "key cabinet ki chaabiyan zor se padho". Isliye darwaze par ek niyam: baahar walon ki sheet nahi, bharose wali sheet chalegi. Aur jab owner kisi panne par release ki mohar lagata hai, to ek alag Release station jalta hai. Ab asli naam.

### [01:40 – 02:25] Scene 2: Ab Asli Naam: Multibranch, Status Check, Fork Trust
**[VISUAL: A decoder card: the foreman walking the shelves → a Multibranch Pipeline that scans the repo; one conveyor per draft or review request → one job per branch and per pull request (`BRANCH_NAME`, `CHANGE_ID`); a draft leaving → orphaned item strategy; the light on the review page → a status check on the pull request; "green light required" → branch protection with required status checks; the contractor's request → a pull request from a fork; the trust rule → fork trust (Contributors or Nobody), Jenkinsfile from the trusted branch; the release stamp → a tag build with `when { tag 'v*' }`.]**

**(Voiceover):**
Shelves dekhne wala foreman hai Multibranch Pipeline, jo repo ko scan karta hai aur har branch aur har pull request ke liye ek job banata hai. Review page ki batti hai status check, aur hari batti ki shart hai branch protection mein required status check. Contractor ki request hai fork se aayi pull request, aur darwaze ka niyam hai fork trust setting. Release ki mohar se chalne wala station hai tag build.

### [02:25 – 03:40] Scene 3: Multibranch Kaise Kaam Karta Hai
**[VISUAL: A Multibranch project config: Branch Sources → GitHub, credentials, repository. Behaviours: discover branches, discover pull requests from origin, discover pull requests from forks (trust setting). Build Configuration: "by Jenkinsfile". Scan triggers: periodic and webhook. Result: a folder with `main`, `feature/login`, `PR-12`, `release-1.0`.]**

**(Voiceover):**
Multibranch project mein aap GitHub repo aur credentials batate ho, aur kaun si cheezein dhoondhni hain: branches, origin ke pull requests, aur forks ke pull requests. Jenkins har branch mein `Jenkinsfile` dhoondhta hai, aur jahan mile wahan ek pipeline job banata hai. Isme Jenkins ko branch ka naam pata hota hai, `BRANCH_NAME`, aur pull request ka number, `CHANGE_ID`. Isiliye ab `when { branch 'main' }` aur `when { changeRequest() }` chalte hain, jo Session 18 mein aam job mein kaam nahi karte the. Scan ko webhook se trigger karo, aur ek periodic scan bhi rakho, jo kisi chhoote hue webhook ko pakad le. Aur "Orphaned item strategy" se purani branches ke jobs ek tay samay baad apne aap saaf ho jaate hain.

### [03:40 – 04:35] Scene 4: Pull Request par Check aur Required Status Check
**[VISUAL: A pull request page on GitHub: the check `continuous-integration/jenkins/pr-merge` shown in red, then green. Branch protection settings with "Require status checks to pass before merging" and the Jenkins check selected. The merge button greyed out until the check is green.]**

**(Voiceover):**
Jenkins ka natija GitHub ke pull request par ek check ki tarah dikhta hai. Ab Session 16B ki branch protection ko is check se jodo. "Require status checks to pass before merging" on karo, aur Jenkins ka check chuno. Check ke naam console mein dikhte hain, jaise `continuous-integration/jenkins/pr-merge`. Phir jab tak pipeline hari na ho, merge ka button grey rahega. Yahi CI ka asli faayda hai: kharab commit `main` tak pahunchta hi nahi, aur reviewer ko pata hota hai ki tests pass ho chuke hain. Isse reviewer ka samay kaam ki cheezon mein jaata hai.

### [04:35 – 05:35] Scene 5: Fork ka Khatra
**[VISUAL: A pull request from a fork that also edits the `Jenkinsfile` to print the secrets. A red arrow shows the pipeline reading the changed Jenkinsfile and the credentials. Below, a trust setting: "Nobody / Contributors / Collaborators / Everyone".]**

**(Voiceover):**
Ek khaas khatra yaad rakho. Pull request ke saath uski Jenkinsfile bhi aati hai, aur Jenkins use chala sakta hai. Agar fork se aaye kisi contributor ne apni pull request mein Jenkinsfile badal di, aur usme credentials print karne wali line daal di, to Jenkins use chala sakta hai. Isliye forks ke liye trust setting ka dhyaan: sirf "Contributors" ya "Nobody" rakho, "Everyone" nahi. Aur pull request ki pipeline ko credentials mat do, jab tak wo bharosemand na ho. Ek aur surakshit tareeka: Jenkinsfile hamesha target branch se lo, yaani trusted commit se, pull request se nahi.

### [05:35 – 06:35] Scene 6: Branch ke Hisaab se Behaviour
**[VISUAL: A Jenkinsfile with four stages. `Build` and `Test` for every branch and PR. `Package` only for `main` and tags. `Deploy to staging` only for `main`. A tag `v1.2.0` on GitHub starts a stage `Release`. A table showing which branch runs which stage.]**

**(Voiceover):**
Multibranch ka ek aur faayda: ek hi Jenkinsfile alag alag branches par alag alag kaam kar sakti hai. Har branch aur pull request par sirf Build aur Test. `main` par Package aur staging ka Deploy. Aur Session 16B ka tag, jaise `v1.2.0`, `when { tag 'v*' }` se ek Release stage chala sakta hai. Isse jo kaam khatarnak hai, wo sirf bharose ki jagah par hota hai. Har branch ka apna job aur apna log hai, isliye ek branch ka kharab build doosri ki halat nahi bigaadta. Yahi tags aage Docker images ke tags banenge, jo hum Session 22 mein dekhenge.

### [06:35 – 10:25] Scene 7: Lab: Multibranch Setup
**[VISUAL: Jenkins New Item → Multibranch Pipeline → GitHub source. Scan Repository Now. `main` and `feature/demo` appear. A pull request opens; a PR job appears and the check shows on the GitHub page. A broken test turns the check red; the fix turns it green. Branch protection added.]**

**(Voiceover):**
Lab. Ek naya Multibranch Pipeline banao, source GitHub ka repo, credentials ke saath. "Scan Repository Now" dabao, aur dekho ki jitni branches hain, utne jobs ban gaye. Ab ek branch `feature/demo` banao, chhota change karo aur pull request kholo. Jenkins ka check pull request par dikhega. Ek test jaan boojh kar tod do, aur check laal hote dekho. Phir use theek karo aur check hara hote dekho. Ab branch protection mein ye check required karo, aur dekho ki laal check par merge nahi hota. Aakhir mein `feature/demo` ko merge karke hatao, aur dekho ki agli scan par Jenkins ke folder se uska job ghaib ho jaata hai.

Is session ka ticket, ATITHI-019. Mrs. Mehta kehti hain: "Agar Jenkins wala server gir jaye to sab kuch khatam na ho, aur chaabiyan kisi ko dikhni nahi chahiye." Done when: har branch ka apna job ho, secret mask ho par tum jaano ki mask sirf sahi text par lagta hai, backup ban kar restore ho jaye, aur controller par koi build na chale. Ant mein handover note likhna: secrets folder ke bina restore adhoora hai.

### [10:25 – 10:45] Scene 8: Recap aur Bridge
**[VISUAL: A card: "branch + PR discovery · check on the pull request · required check on main · fork trust: Contributors · tag builds · orphan cleanup".]**

**(Voiceover):**
Recap: multibranch, pull request ke checks, aur fork ka khatra. Ab credentials: Jenkins mein secrets aur Jenkins ki suraksha. Kahaani mein agla kadam: foreman ki key cabinet, uska parda, aur daftar ka taala.

---

# 📺 EPISODE 2: Credentials aur Jenkins ki Suraksha

### [00:00 – 01:55] Scene 1: Chaabi Logbook mein Likh Di (sirf kahaani)
**[VISUAL: A worker reads a password out loud and it gets written in the run's logbook page for everyone. Then the key cabinet: drawers by kind (name and password, a single secret note, a back-door key, a sealed file, a certificate), each with a label, and three kinds of drawer reach: the foreman's own use, the whole workshop, or one section. A curtain drops over the exact words of a key whenever they appear on a logbook page, but the same key written backwards or with spaces slips past the curtain. The workshop owner holds a master view that shows every key in the cabinet. A better way for the landlord's office: the workbench wears a duty badge, so there is no key to steal. A checklist on the foreman's office door: login needed, no anonymous reading, each person only what they need, no runs at the foreman's own desk, sealed envelopes, updates.]**

**(Voiceover):**
Ek kaarigar ne jaanch ke liye ek password zor se padh diya, aur wo run ke logbook panne mein sab ke liye likh gaya. Isliye foreman ke paas ek key cabinet hai. Har chaabi apni kism ke drawer mein, apne label ke saath: naam aur password, ek akela secret, back door ki chaabi, ek sealed file, ek certificate. Aur har drawer ki pahunch alag: sirf foreman ke apne kaam ke liye, poori workshop ke liye, ya sirf ek section ke liye. Jitni chhoti pahunch, utna achha. Jab koi chaabi logbook mein aati hai, to ek parda us par gir jaata hai. Par parda sirf wahi seedhe akshar pehchanta hai. Ulta likho, ya har akshar ke beech jagah do, to chaabi parde ke paar dikh jaati hai. Aur workshop ka maalik cabinet ki har chaabi khol kar padh sakta hai. Sabse achhi chaabi wo hai jo hai hi nahi: landlord ke office ke liye workbench ek duty badge pehenti hai. Aur foreman ke daftar ke darwaze par ek checklist: login zaroori, bina pehchaan koi na padhe, har insaan ko utna hi jitna kaam, aur foreman ki apni desk par koi kaam na chale. Ab asli naam.

### [01:55 – 02:35] Scene 2: Ab Asli Naam: Credentials, Scope, Masking aur Hardening
**[VISUAL: A decoder card: the key cabinet → Jenkins credentials; drawer kinds → credential types (username with password, secret text, SSH private key, secret file, certificate); drawer reach → scope (System, Global, folder); the curtain → log masking; the owner's master view → an admin can read every secret (Script Console); the duty badge → an IAM role on the agent instance (instance profile), no access key; the door checklist → Jenkins security hardening; no work at the foreman's desk → 0 executors on the built-in node.]**

**(Voiceover):**
Key cabinet hai Jenkins credentials, aur drawer ki kism hai credential type. Drawer ki pahunch hai scope: System, Global ya folder. Parda hai masking. Maalik ki poori pahunch ka matlab: Jenkins admin Script Console se har secret padh sakta hai. Duty badge hai agent instance par IAM role. Aur foreman ki desk par kaam na chalana hai built-in node ke executors zero karna.

### [02:35 – 04:00] Scene 3: Credentials ka Sahi Upyog
**[VISUAL: Manage Jenkins → Credentials with types: Username with password, Secret text, SSH Username with private key, Secret file, Certificate. A scope label "Global" vs "System" vs a folder. A pipeline fragment with `withCredentials([string(credentialsId: 'api-token', variable: 'TOKEN')]) { sh 'curl -sH "Authorization: Bearer $TOKEN" https://api.example.com' }`.]**

**(Voiceover):**
Ek developer ne debug karne ke liye `echo $DOCKER_PASSWORD` likh diya, aur password build log mein, sabko dikhta hua. Jenkins aapke code, cloud ki keys aur production ke raaste chhoota hai, isliye credentials ka sahi upyog sabse zaroori hai. Jenkins credentials alag alag type ke hote hain: username aur password, secret text, SSH private key, secret file, certificate. Har ek ka ek ID hota hai, aur ek scope. System scope ka credential sirf Jenkins ke apne kaam ke liye, Global sab pipelines ke liye, aur folder scope sirf ek folder ki pipelines ke liye. Jitna chhota scope, utna achha. Pipeline mein `withCredentials` se secret ek variable ban jaata hai, aur Jenkins use log mein `****` kar deta hai. Ek hi shart: single quotes. `sh 'curl ... $TOKEN'`, jisse shell variable padhe, Jenkins nahi, jaisa Session 17 mein dekha.

### [04:00 – 05:15] Scene 4: Masking Pakki Suraksha Nahi
**[VISUAL: A log where the secret is masked as `****`, but a reversed, spaced-out or hex copy of the same secret printed by a script appears in full. Beside it, a Script Console window listing every credential decrypted in clear text for an admin.]**

**(Voiceover):**
Masking ek parda hai, taala nahi. Jenkins log mein secret ka seedha text dhundh kar `****` kar deta hai. Naye Jenkins base64 wali copy bhi chhupa dete hain, par agar koi script secret ko ulta, har akshar ke beech jagah daal kar, ya hex mein chhaap de, to wo poora dikh jaata hai, kyunki Jenkins us text ko secret nahi pehchanta. Aur ek badi baat: Jenkins ka admin Script Console se saare credentials clear text mein padh sakta hai. Matlab, admin hona har secret ka maalik hona hai. Isliye admin kam logon ko, aur jo pipeline secret use karti hai uska Jenkinsfile bhi review se hi badle, jaisa Session 18 ki trusted library mein. Pehli suraksha secrets ko print na karna hai, doosri unhe kam se kam jagah rakhna.

### [05:15 – 06:30] Scene 5: Lambi Access Key Nahi, IAM Role
**[VISUAL: Two ways for a build to reach AWS. Way 1: an access key stored in Jenkins credentials, with a "rotate every 90 days" tag and a leak arrow. Way 2: the agent EC2 instance with an IAM role (instance profile) that has only the permissions it needs, no key anywhere.]**

**(Voiceover):**
Sabse achhi key wo hai jo hai hi nahi. Maan lo pipeline ko S3 mein artifact rakhna hai, ya SNS par alert bhejna hai. Pehla tareeka: Session 9 ki access key banao aur Jenkins credentials mein rakho. Wo long-lived key hai: jab tak koi use rotate na kare, wo chalti rehti hai, aur leak ho sakti hai. Doosra tareeka: Jenkins agent, yaani EC2 instance, ko ek IAM role do, instance profile ke zariye, jisme sirf zaroori ijaazat ho, jaise ek bucket ke ek prefix mein likhna. Phir koi key Jenkins mein hai hi nahi, aur AWS CLI temporary credentials khud utha leta hai. Jo secrets baahar ki service ke liye hote hain, jaise Slack ya GitHub, unhe Jenkins credentials mein rakho aur rotate karne ka plan banao.

### [06:30 – 07:40] Scene 6: Jenkins Hardening ka Checklist
**[VISUAL: A checklist screen of Manage Jenkins → Security: Security Realm (own database, LDAP or single sign-on), Authorization (matrix or role-based), "Allow anonymous read access" unticked, CSRF protection on, agent-to-controller access on. HTTPS via a reverse proxy or ALB. Built-In Node: number of executors 0.]**

**(Voiceover):**
Jenkins hardening ka checklist. Ek, login zaroori, anonymous read band. Security Realm mein ya Jenkins ka apna database, ya LDAP ya single sign-on, jo company mein ho. Do, Authorization: matrix ya role-based, taaki har insaan ko sirf utna mile jitna kaam ke liye chahiye. Teen, builds controller par nahi: built-in node ke executors zero rakho, aur saare builds agents par. Jab chhote setup mein builds controller par chalte hain, to wahi machine jahan saare credentials rakhe hain, har kisi ka code chalati hai. Chaar, HTTPS, jaise Session 18 mein. Paanch, CSRF protection on, aur agent se controller ka access control on. Chhe, Jenkins aur plugins ko update rakho. Saat, Jenkins ka URL seedha internet par khula mat chhodo.

### [07:40 – 10:50] Scene 7: Lab: Secret ke Saath Safe Pipeline
**[VISUAL: A Secret text credential with ID `demo-token`. A pipeline that prints only the length of the token, and then a line that prints the token and shows `****`. Manage Nodes → Built-In Node → executors set to 0, and a build stuck in the queue with "Waiting for next available executor".]**

**(Voiceover):**
Lab. Ek Secret text credential banao, ID `demo-token`. Pipeline mein:
```groovy
stage('Use secret') {
  steps {
    withCredentials([string(credentialsId: 'demo-token', variable: 'TOKEN')]) {
      sh 'echo "Token length: ${#TOKEN}"'
      sh 'echo "$TOKEN"'
    }
  }
}
```
Log mein length dikhegi, aur `echo "$TOKEN"` ki jagah `****`. Ab ek aur step likho jo `echo "$TOKEN" | rev` chalaye, aur dekho ki masking yahan kaise tootti hai. Base64 try karoge to wo bhi chhupa milega. Phir Manage Jenkins, Nodes mein built-in node ke executors ko zero karo, aur dekho ki build ab "Waiting for next available executor" mein atak jaati hai. Episode 4 mein hum agent jodenge, tab chalegi. Aakhir mein kisi bhi ek credential ka scope check karo: global hai ya folder?

### [10:50 – 11:15] Scene 8: Recap aur Bridge
**[VISUAL: A card: "credentials by type and scope · single quotes · masking is a curtain · admin = all secrets · IAM role, not a long-lived key · 0 executors on the controller · HTTPS".]**

**(Voiceover):**
Recap: credentials, masking ki seema, aur Jenkins ki suraksha. Ab ek sawaal jo kabhi na kabhi poochna padta hai: agar Jenkins ka server kal gir jaaye? Kahaani mein agla kadam: foreman ke kamre ka backup, aur ek doosre hall mein use wapas khol kar dekhna.

---

# 📺 EPISODE 3: `JENKINS_HOME` ka Backup

### [00:00 – 02:00] Scene 1: Daftar Gaya, Saare Job Cards Gaye (sirf kahaani)
**[VISUAL: The booked hall with the foreman's office is released by mistake. The team looks at a fresh, empty office. A label: "saalon ke job cards, log aur chaabiyan: gaye". Only the conveyor sheets survive, because they sit in the vault. Then the foreman's room: the job cards and their run history, the attachments, the staff list, the list of workbenches, the key cabinet, and a small sealed box with the cabinet's master combination; a pile of workbench sweepings and spare parts marked "backup mein nahi". Three ways to keep a copy: every night the room is packed into one box that goes to the warehouse, with a rule that throws away boxes older than fourteen days; or the room lives in its own storeroom that gets a photograph every night, after the foreman pauses new work; or a photocopy of the whole set-up hall after a big change. A sign: "jo backup kabhi khola nahi, wo ummeed hai". A second hall where the box is unpacked and the same job cards appear. A practice office tried first before any upgrade.]**

**(Voiceover):**
Foreman ka daftar jis hall mein tha, wo galti se release ho gaya. Saath mein saare job cards, log, attachments aur chaabiyan. Ek hi raahat hai: Session 17 ke baad conveyor ki sheets vault mein hain, wo bach gayi. Par baaki sab foreman ke kamre mein tha. Us kamre mein job cards aur unke runs ka itihaas, attachments, staff ki list, workbenches ki list, aur key cabinet. Aur ek chhota sealed dabba, jisme cabinet ki master combination hai. Combination ke bina cabinet ki ek bhi chaabi nahi khulti. Kamre mein workbench ka kachra aur faltu parts bhi hain, jo phir se ban jaate hain; unka backup nahi chahiye. Copy rakhne ke teen tareeke. Har raat poora kamra pack karke warehouse mein ek box, aur chaudah din se purane box phenko. Ya kamra apne alag storeroom mein rahe, aur har raat us storeroom ki photograph, foreman naya kaam rok kar. Ya bade badlaav ke baad poore set-up hall ki photocopy. Aur ek niyam: jo backup kabhi khol kar nahi dekha, wo ummeed hai, backup nahi. Isliye ek doosre hall mein box kholo aur dekho ki wahi job cards wapas aaye. Upgrade bhi pehle aise hi ek practice daftar par. Ab asli naam.

### [02:00 – 02:35] Scene 2: Ab Asli Naam: `JENKINS_HOME`, Backup aur Restore
**[VISUAL: A decoder card: the foreman's room → `JENKINS_HOME` (`/var/lib/jenkins`); job cards and history → `jobs/`; the key cabinet → `credentials.xml`; the master combination → the `secrets/` folder; sweepings and spare parts → `workspace/` and `caches/` (skip them); the packed box in the warehouse → a `tar` archive uploaded as an S3 object with a lifecycle rule; its own storeroom and its photograph → a separate EBS volume and an EBS snapshot; pausing new work → "Prepare for shutdown" (quiet down); a photocopy of the set-up hall → an AMI; unpacking in a second hall → a restore test on another instance; the practice office → a test Jenkins for upgrades.]**

**(Voiceover):**
Foreman ka kamra hai `JENKINS_HOME`. Job cards hain `jobs/`, key cabinet hai `credentials.xml`, aur master combination hai `secrets/` folder. Kachra aur faltu parts hain `workspace/` aur `caches/`. Warehouse ka box hai S3 par rakha `tar` backup, alag storeroom aur photograph hain alag EBS volume aur snapshot, aur poore hall ki photocopy hai AMI. Doosre hall mein kholna hai restore test.

### [02:35 – 04:15] Scene 3: `JENKINS_HOME` mein Kya Hai
**[VISUAL: A directory tree of `/var/lib/jenkins` with these entries highlighted: `config.xml`, `jobs/`, `credentials.xml`, `secrets/`, `plugins/`, `users/`, `nodes/`, `workspace/` and `caches/` (crossed out as "do not back up"). A warning next to `secrets/`: "needed to decrypt credentials".]**

**(Voiceover):**
Jenkins ka server kharab hua ya galti se terminate ho gaya, aur backup nahi tha, to mahino ka kaam gaya. Pipelines Jenkinsfile mein GitHub par bach jaati hain, par Jenkins ki apni config, users, credentials aur build history ek hi folder mein hain. `JENKINS_HOME`, aam taur par `/var/lib/jenkins`, mein sab kuch hai: global `config.xml`, `jobs/` jisme har job ka config aur build ka history, `plugins/`, `users/`, `nodes/`, aur credentials ka `credentials.xml`. `secrets/` folder sabse sensitive hai, kyunki uske bina `credentials.xml` ke secrets decrypt hi nahi ho sakte. Isliye backup mein `secrets/` zaroor rakho, par backup khud encrypted ho aur bahut kam logon ki pahunch mein ho. `workspace/` aur `caches/` backup mein nahi chahiye, kyunki wo phir se ban jaate hain aur bahut bade hote hain. Aur ek aur jaankari: Jenkins ki config ko code mein rakhne ka tareeka Configuration as Code hai, jisme ek `jenkins.yaml` mein security realm, nodes aur plugins likhe jaate hain. Secrets us file mein nahi, environment ya secret store se aate hain.

### [04:15 – 05:25] Scene 4: Teen Tareeke aur Ek Niyam
**[VISUAL: Three options. 1: a nightly `tar` of `JENKINS_HOME` copied to an S3 bucket with a lifecycle rule. 2: `JENKINS_HOME` on a separate EBS volume mounted at `/var/lib/jenkins`, snapshotted nightly. 3: an AMI of the whole instance after a big change. A rule below: "a backup you have never restored is a hope".]**

**(Voiceover):**
Tareeke teen hain. Ek, roz raat `JENKINS_HOME` ka tar archive, workspace aur cache hata kar, ek S3 bucket mein, jis par Session 12 ka lifecycle rule ho, jaise chaudah din baad purane hatao. Do, `JENKINS_HOME` ko ek alag EBS volume par rakho, `/var/lib/jenkins` par mount karo, Session 5B ke fstab mein Session 10 ke `nofail` ke saath, aur us volume ka roz ek snapshot lo. Snapshot se pehle Jenkins ko "Prepare for shutdown" ya quiet down kar do, taaki beech mein koi build file na likh raha ho. Teen, bade badlaav ke baad poore instance ka AMI. Aur ek niyam: jis backup ko aapne kabhi restore nahi kiya, wo ek ummeed hai, backup nahi.

### [05:25 – 06:30] Scene 5: Upgrade ki Aadat
**[VISUAL: A timeline: backup → test copy built from the backup → upgrade the test copy → run the key pipelines → upgrade the real one. Two lanes, "LTS" and "weekly". A plugins list file `plugins.txt` with pinned versions.]**

**(Voiceover):**
Upgrade ki ek chhoti aadat. Pehle backup. Phir us backup se ek test copy banao, doosre instance par. Upgrade pehle us par karo, aur kuch zaroori pipelines chalao. Sab theek ho tabhi asli Jenkins par. Jenkins ke do release lines hain: LTS, jo sthir hai aur jise production ke liye chuna jaata hai, aur weekly, jo har hafte naya hai. Atithi LTS par rahega. Plugins ke versions ko ek `plugins.txt` mein likh sakte ho, aur `jenkins-plugin-cli` se install, taaki test aur asli Jenkins ek hi plugins par chalen. Aur wahi Session 10 ka sabak: jo cheez haath se banti hai, use doosre instance par dobara banane ka ek likha hua tareeka rakho.

### [06:30 – 09:50] Scene 6: Lab: Backup Script aur Restore Test
**[VISUAL: A script `jenkins-backup.sh` with `set -euo pipefail`, a timestamped file name, `tar --exclude`, an S3 upload with server-side encryption, and a lock. A second instance: install Jenkins, stop it, extract, `chown -R jenkins:jenkins`, start it, and see the same jobs and users.]**

**(Voiceover):**
Lab. Ye Session 6 ki backup script ka naya roop hai:
```bash
#!/usr/bin/env bash
set -euo pipefail
ts=$(date +%Y%m%d-%H%M)
file="/tmp/jenkins-$ts.tgz"
sudo tar --exclude='workspace' --exclude='caches' -czf "$file" -C /var/lib jenkins
aws s3 cp "$file" "s3://YOUR-BACKUP-BUCKET/jenkins/" --sse AES256
rm -f "$file"
echo "backup done: $ts"
```
Instance ko S3 mein likhne ke liye IAM role do, access key nahi. Isko cron se roz chalao, `flock` ke saath, jaise Session 6 mein. Ab restore test: ek doosre instance par wahi Jenkins version install karo. `sudo systemctl stop jenkins`, backup ko `/var/lib` mein extract karo, `sudo chown -R jenkins:jenkins /var/lib/jenkins`, aur `sudo systemctl start jenkins`. Check karo ki jobs, users aur credentials wapas aa gaye. Test ke baad extra instance hata do, aur purane backups ko lifecycle rule se chaudah din ke baad hatao.

### [09:50 – 10:10] Scene 7: Recap aur Bridge
**[VISUAL: A card: "JENKINS_HOME: jobs, config, credentials, secrets, plugins · skip workspace and caches · tar to S3 or EBS snapshot · restore drill · LTS · pin plugins · config as code".]**

**(Voiceover):**
Recap: `JENKINS_HOME`, uska backup, restore drill, aur upgrade ki aadat. Ab ek aur sawaal: ek akela controller saare builds kab tak chalayega? Kahaani mein agla kadam: workbenches, aur unhe back passages mein rakhna.

---

# 📺 EPISODE 4: Agents

### [00:00 – 02:05] Scene 1: Ek Workbench, Bees Order (sirf kahaani)
**[VISUAL: A workshop with one workbench and twenty orders waiting; one heavy order blocks the rest. Next frame: the foreman at a desk assigning orders to several workbenches, each with a board: "maven", "stall designs", "windows". Three ways a workbench joins: the foreman walks over to it by its back door with a key; the workbench itself phones the foreman from behind a wall; or a fresh workbench appears for one order and is cleared away after. Each workbench takes only as many orders at once as it has hands. The workbenches stand in halls on the back passages, with no road address; their door guard lets in only the foreman's hall; for supplies they send couriers through the dispatch desk; each wears a duty badge and holds no keys. A small potli (pouch) is passed from one workbench to the next; big finished units go to the shelf or the warehouse. A workbench goes dark mid-order; the conveyor waits, then tries again.]**

**(Voiceover):**
Ab Atithi ke paas dus services hain, aur har revision par conveyor chalti hai. Ek hi workbench par sab orders ek ke peeche ek, aur ek bhaari order baaki sabko rok deta hai. Isliye foreman sirf tay karta hai ki kaun sa order kis workbench par jaayega. Har workbench par ek board hai, jo batata hai wo kya kar sakti hai. Workbench teen tareeke se judti hai. Foreman chaabi lekar uske back door se andar jaata hai. Ya workbench khud deewar ke peeche se foreman ko phone karti hai. Ya har order ke liye ek nayi workbench aati hai, aur kaam ke baad hata di jaati hai, purana kuch bachta hi nahi. Har workbench utne hi orders ek saath leti hai, jitne uske haath hain. Workbenches back passages ke halls mein hain, jinka koi road address nahi. Unka door guard sirf foreman ke hall ko andar aane deta hai. Saamaan mangwana ho to courier dispatch desk se jaata hai. Har workbench duty badge pehenti hai, chaabi nahi rakhti. Ek workbench se doosri tak chhoti potli jaati hai, par badi finished unit shelf ya warehouse mein. Aur agar koi workbench beech mein band ho jaaye, to conveyor ek samay tak rukti hai, phir dobara koshish. Ab asli naam.

### [02:05 – 04:45] Scene 2: Ab Asli Naam: Agents, Labels, Executors aur Private Subnet
**[VISUAL: A decoder card: workbenches → Jenkins agents (nodes), and distributed builds; the board on a workbench → a label; hands → executors; the foreman walking in by the back door → an SSH agent; the workbench phoning from behind a wall → an inbound agent (`agent.jar` with a secret); a fresh workbench per order → an ephemeral agent (EC2 or a container); halls on the back passages → instances in a private subnet, no public IP; the door guard → the `agent-sg` security group allowing 22 only from `jenkins-sg`; couriers through the dispatch desk → a NAT gateway; the small potli → `stash` / `unstash`; going dark → an offline node; waiting and trying again → `timeout` and `retry`.]**

**(Voiceover):**
Workbenches hain Jenkins agents, aur unpar kaam baantna hai distributed builds. Board hai label, aur haath hain executors. Back door se jaana hai SSH agent, deewar ke peeche se phone karna hai inbound agent, aur har order ki nayi workbench hai ephemeral agent. Back passages ke halls hain private subnet ke instances, door guard hai `agent-sg`, aur dispatch desk hai NAT gateway. Chhoti potli hai `stash`.

### [04:45 – 05:30] Scene 3: Distributed Builds kyun
**[VISUAL: One agent with twenty builds waiting. One heavy build blocks all the others. The next frame: the controller assigning builds to several agents, each with its own label.]**

**(Voiceover):**
Ek agent par saari builds ek ke peeche ek, aur ek bhaari build baaki sabko rok deti hai. Isi liye Session 17 mein humne controller aur agent ka fark dekha tha. Distributed build mein controller sirf tay karta hai ki kaun sa build kis agent par jaayega, aur asli build agents par hota hai. Aur Episode 2 mein humne controller ke executors zero kiye the, to ye ab seedhi zaroorat hai.

### [05:30 – 06:40] Scene 4: Agent Jodne ke Tareeke
**[VISUAL: The controller with three connection types. 1: "SSH" arrow from controller to agent. 2: "Inbound" arrow from agent to controller, through a firewall. 3: "Ephemeral": a new agent appears from a template for each build and disappears after.]**

**(Voiceover):**
Agent ek machine hai, jisme Java ho, aur jo controller se jud sake. Teen tareeke. SSH: controller agent par SSH se login karta hai. Isme agent par SSH key aur uska security group chahiye. Inbound: agent khud controller se judta hai, `agent.jar` aur ek secret ke saath, jo tab kaam aata hai jab agent firewall ke peeche ho aur controller use seedha na dekh sake. Aur ephemeral agents: har build ke liye ek naya agent apne aap banta hai, EC2 ya container se, aur build ke baad hat jaata hai. Aakhri tareeka sabse saaf hai, kyunki purani build ka kuch bacha hi nahi. Kubernetes par yehi kaam aage Session 23 aur 25 mein dikhega.

### [06:40 – 09:40] Scene 5: Labels aur Executors
**[VISUAL: Three agents with labels: `linux maven`, `linux docker`, `windows`. A Jenkinsfile using `agent { label 'docker' }` and another using `agent { docker { image 'maven:3-eclipse-temurin-17' } }`. A small gauge for executors: "about one per CPU core".]**

**(Voiceover):**
Labels se tay hota hai ki build kahan jaaye. Agent par labels `linux`, `maven`, `docker` lagao, aur Jenkinsfile mein `agent { label 'docker' }`. Ya agar Docker Pipeline plugin ho to `agent { docker { image 'maven:3-eclipse-temurin-17' } }`, jisme har build ke liye ek saaf container milta hai, jisme Maven aur Java pehle se hain, aur agent par kuch install nahi karna. Executors ka matlab hai ki ek agent par kitne builds ek saath chalen. Aam niyam: lagbhag CPU cores ke barabar. Isse zyada rakhoge to builds dheemi hongi aur memory khatam hogi, jo Session 5 ki `top` ki kahani hai.

### [09:40 – 10:50] Scene 6: Private Subnet mein Agent
**[VISUAL: A VPC diagram. The Jenkins controller in a public subnet, agents in a private subnet. Security group chain: `jenkins-sg` → port 22 → `agent-sg`. A NAT gateway lets the agent reach the internet for dependencies. The agent instance has an IAM role. No public IP on the agent.]**

**(Voiceover):**
Session 14 ka naksha yahan kaam aata hai. Agents ko private subnet mein rakho, bina public IP ke. Unke security group, `agent-sg`, mein port 22 sirf `jenkins-sg` se, kisi IP list se nahi. Dependencies download karne ke liye private subnet ki route table NAT gateway ki taraf ho. Aur har agent par ek IAM role, jisme sirf wahi ijaazat jo build ko chahiye. Isse agent ke paas koi long-lived key bhi nahi, aur internet se koi seedha andar aa bhi nahi sakta. Aur design ke niyam: agent disposable ho, ek AMI ya launch template se bana, tools sab jagah ek jaise, aur us par secrets store nahi. "Mere agent par to chal raha tha" wali bimari isi se jaati hai.

### [10:50 – 11:55] Scene 7: Jab Agent Aata aur Jaata Hai
**[VISUAL: A build starts on agent A, uploads a "stash" of the compiled classes, and a later stage on agent B retrieves it with `unstash`. An agent goes offline mid-build, shown in red, with a retry policy.]**

**(Voiceover):**
Jab ek pipeline ke alag stages alag agents par chalte hain, to ek agent ki files doosre par nahi hotin. Isliye `stash` aur `unstash`: ek stage ke chhote natije rakho aur doosre stage mein utha lo. Bade natije, jaise artifact, `archiveArtifacts` ya S3 mein rakho, stash mein nahi. Aur ek agent build ke beech mein offline ho sakta hai. Isliye pipeline mein `timeout` aur zaroorat par `retry` rakho, aur Jenkins ke node monitors ko disk kam hone par agent ko apne aap offline karne do. Kuch cheezein pehle se nahi dikhti, isliye agent ke disk aur memory par bhi ek CloudWatch alarm laga do, jaise Session 15 mein.

### [11:55 – 15:05] Scene 8: Lab: SSH Agent Jodo
**[VISUAL: A second instance in the private subnet. `sudo apt install -y openjdk-17-jre git`, a folder `/home/ubuntu/jenkins`. Jenkins: Manage Nodes → New Node with label `linux-agent`, launch method SSH, credentials, host key verification. The node turns online. A pipeline with `agent { label 'linux-agent' }` prints the hostname of the agent.]**

**(Voiceover):**
Lab. Private subnet mein ek doosra Ubuntu instance banao, `agent-sg` ke saath. `sudo apt install -y openjdk-17-jre git maven`, aur ek folder `/home/ubuntu/jenkins`. Jenkins mein Manage Nodes, New Node: naam, remote root directory, label `linux-agent`, launch method SSH, credentials mein private key, aur host key verification strategy. Node online ho jaaye to Jenkinsfile mein `agent { label 'linux-agent' }` aur ek stage `sh 'hostname; whoami; mvn -v'`. Log mein agent ka hostname dikhega, controller ka nahi. Ab built-in node ke executors zero hain, aur saari builds yahin chalti hain. Agent ko jaan boojh kar offline karo, aur dekho ki build queue mein kaise atakti hai. Aakhir mein extra instance stop ya terminate karo.

### [15:05 – 15:40] Scene 9: Recap aur Bridge
**[VISUAL: A card: "controller plans, agents build · SSH / inbound / ephemeral · labels · executors ≈ cores · private subnet + IAM role · disposable · stash for small, archive for big".]**

**(Voiceover):**
Recap: Jenkins ka poora toolkit: pipeline, plugins, credentials, backup aur agents. Ab ek aur tareeka: CI jo GitHub ke andar hi bana ho, bina alag Jenkins server ke. Agle session mein GitHub Actions aur DevSecOps, jahan security checks pipeline ka hissa ban jaate hain. Kahaani mein agla kadam: vault ke andar hi bani conveyor, aur conveyor mein inspection.

---

# 📎 Student handout: Session 19 cheat sheet
*Not spoken. Shown on screen at the end, or given as a download.*

| Cheez | Yaad rakho |
|---|---|
| Multibranch | Branch aur PR ka apna job; `BRANCH_NAME`, `CHANGE_ID`; orphan cleanup |
| `when` | `branch`, `changeRequest()`, `tag` multibranch mein chalte hain |
| Required check | Branch protection mein Jenkins ka check; laal check par merge nahi |
| Fork ka khatra | Trust: Contributors ya Nobody; Jenkinsfile trusted branch se |
| Credentials | Type aur scope; chhota scope; `withCredentials`; single quotes |
| Masking | Parda hai, taala nahi; ulta ya hex chhapne se tootta hai |
| Admin | Script Console se saare secrets padh sakta hai |
| AWS access | IAM role (instance profile), long-lived access key nahi |
| Hardening | Login, anonymous band, role ya matrix, 0 executors, HTTPS, CSRF, updates |
| `JENKINS_HOME` | `config.xml`, `jobs/`, `credentials.xml`, `secrets/`, `plugins/`; skip `workspace/`, `caches/` |
| Backup | tar + S3 (lifecycle), ya alag EBS + snapshot (quiet down), ya AMI |
| Restore | Stop, extract, `chown -R jenkins:jenkins`, start; mahine mein ek drill |
| Upgrade | Backup, test copy, LTS, pinned `plugins.txt` |
| Config as Code | `jenkins.yaml`; secrets bahar se |
| Agent | SSH, inbound, ephemeral; Java chahiye; disposable AMI |
| Labels, executors | `agent { label }`; executors ≈ cores |
| Private subnet | `agent-sg` port 22 sirf `jenkins-sg` se; NAT; IAM role |
| `stash` | Chhote natije; bade natije archive ya S3 |
| Safai | Extra instances, test snapshots, purane backups |

**Kahaani se asli naam (notebook ke liye):**

| Kahaani | Asli naam |
|---|---|
| Har draft ki apni conveyor | Multibranch Pipeline (a job per branch and PR) |
| Review page par conveyor ki batti | Status check on the pull request |
| Hari batti ke bina milana mana | Required status check (branch protection) |
| Baahar walon ki sheet nahi | Fork trust; Jenkinsfile from the trusted branch |
| Release ki mohar se Release station | Tag build, `when { tag 'v*' }` |
| Key cabinet, drawer ki kism, drawer ki pahunch | Jenkins credentials, type, scope |
| Parda | Masking |
| Maalik ki poori pahunch | Admin can read every secret (Script Console) |
| Workbench ka duty badge | IAM role on the agent instance |
| Foreman ki desk par kaam nahi | 0 executors on the built-in node |
| Foreman ka kamra, cabinet ki master combination | `JENKINS_HOME`, `secrets/` |
| Warehouse mein packed box; storeroom ki photograph; hall ki photocopy | `tar` to S3; EBS snapshot; AMI |
| Doosre hall mein box kholna | Restore test |
| Workbench, uska board, uske haath | Agent, label, executors |
| Back door se jaana; deewar ke peeche se phone; har order ki nayi workbench | SSH agent; inbound agent; ephemeral agent |
| Back passages ke halls, door guard, dispatch desk | Private subnet, security group, NAT gateway |
| Chhoti potli | `stash` / `unstash` |
