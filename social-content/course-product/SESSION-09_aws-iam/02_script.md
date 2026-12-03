# ✍️ 02: SCRIPT — SESSION-09: AWS IAM
### *DevOps with AI: Build, Ship, Fix — Original Hinglish Script (Faceless Production Edition)*
*Rules: 3s visual hook + promise + course story (Atithi Hotels) + hands-on lab in every episode + binge bridge. Topic map: `SYLLABUS_BLUEPRINT.md` (original wording). Story words: `ANALOGY_STORY.md` (version 2). Story scenes use story words only; real names come in a separate "Ab asli naam" scene; teaching and lab scenes use real names only.*

## 🎯 Production Metadata
- **Script ID:** `DEVOPS-S09`
- **Story version:** v2 (2026-12-03). AWS module roll-out.
- **Focus:** Authentication vs authorization, IAM users, groups and policies, policy JSON and evaluation order, conditions, roles and temporary credentials, instance profiles, access-key hygiene, credential report, leak response
- **Story position:** Zoom level 2, the landlord's campus. Landlord ke office mein Atithi ka apna staff: kaun hall book kar sakta hai, kaun chhod sakta hai.
- **Story words introduced:** Atithi ka staff landlord ke office mein (IAM users), department (group), permission letter (policy), duty badge aur uski do pattiyan (role: trust policy, permissions policy), badge desk (STS), subah ka pass jo shaam tak khatm (IAM Identity Center), office ka har call wala register (CloudTrail). Owner aur doosra taala (root, MFA) Session 8 se; event team ke log (Linux users) Session 4 se.
- **Lab project:** Atithi's booking site keeps its brochure photos in a storage bucket (built in Session 12). Here the labs use a throwaway test bucket and a throwaway test user, both deleted at the end.
- **Cost rule:** IAM itself is free. The lab that uses an EC2 instance ends by terminating it.
- **Episodes:**
  - Episode 1: IAM: User, Group, Policy aur Role
  - Episode 2: Policy ka JSON: Allow, Deny aur Least Privilege
  - Episode 3: Roles aur Keys ke Bina Access
  - Episode 4: Access Keys, Rotation aur Leak Response

---

# 📺 EPISODE 1: IAM

### [00:00 – 02:15] Scene 1: Intern ke Haath mein Sab Kuch (sirf kahaani)
**[VISUAL: The landlord's office. An intern wears a badge that opens everything. On the counter, a big red form: "Release the records office". One stamp, and it is gone. Then a split picture: on the left, inside a hall, the event team with its own ID cards and locks; on the right, at the landlord's office, Atithi's staff with permission letters, who can book or release halls. A guest walks past both with no card. Then the right way: departments, a permission letter clipped to each department, a duty badge with two strips ("who may wear me", "what I may do"), and a morning pass from the front desk that expires by evening.]**

**(Voiceover):**
Pichhle session mein Atithi ne landlord ke saath account surakshit kiya: owner ki chaabi tijori mein, aur doosra taala. Par ab Atithi mein kai log aayenge: developers, ek tester, ek intern. Ek intern ko galti se aisa badge mil gaya jo sab kuch kholta tha, aur ek mohar se records office hi chhoot gaya. Isliye pehle ek baat saaf karo. Do tarah ke log hain. Ek, hall ke andar event team ke log, jinke ID cards aur taale Session 4 mein dekhe. Do, landlord ke office mein Atithi ka apna staff, jo tay karta hai ki kaun sa hall book ho aur kaun sa chhoda jaaye. Naam ek jaise ho sakte hain, par ye alag log hain, alag registers mein. Aur guests in dono mein se kisi ka card nahi paate. Office mein do sawaal hote hain: aap kaun ho, aur aap kya kar sakte ho. Sahi intezaam mein staff departments mein baante jaate hain, aur har department par ek permission letter lagti hai. Kuch kaam ke liye ek duty badge hota hai, jise koi kuch der ke liye pehen sakta hai; uski ek patti batati hai kaun pehen sakta hai, doosri batati hai pehen kar kya kar sakta hai. Aur badi companies apne logon ko har subah ek pass deti hain, jo shaam tak khatm ho jaata hai. Ab asli naam.

### [02:15 – 03:40] Scene 2: Ab Asli Naam: IAM, Authentication aur Authorization
**[VISUAL: A decoder card: Atithi's staff at the landlord's office → IAM users; department → IAM group; permission letter → IAM policy; duty badge → IAM role (two strips: trust policy, permissions policy); "aap kaun ho?" → authentication; "aap kya kar sakte ho?" → authorization; the morning pass → IAM Identity Center (single sign-on, short-lived credentials); event team's people → Linux users (Session 4). Then the real incident: an intern with `AdministratorAccess` deleting a production database.]**

**(Voiceover):**
Landlord ke office mein staff IAM users hain. IAM yaani Identity and Access Management: AWS ka wo hissa jo tay karta hai ki kaun kya kar sakta hai. Asli zindagi mein yahi hota hai: ek intern ko `AdministratorAccess` mil gaya, aur ek click mein production ka database delete. Event team ke log Linux users the: wo ek server ke andar files aur processes ke maalik hain. IAM users AWS account mein kaam karte hain: instance launch ya terminate karna, bucket banana. Session 4 ki `asha` aur aaj ki `asha` alag pehchaan hain, alag jagah. Website ke end users in dono mein se kuch nahi hain. "Aap kaun ho" authentication hai, aur "aap kya kar sakte ho" authorization. Department IAM group hai, permission letter IAM policy, aur duty badge IAM role. Subah ka pass IAM Identity Center hai. Ab chaaron detail mein.

### [03:40 – 04:50] Scene 3: User, Group, Policy aur Role
**[VISUAL: A diagram. A user joins a group "Developers". A policy document is attached to the group. Off to one side, a role with two parts: "trust policy: who may assume me" and "permissions policy: what I may do". A small tag: "IAM is global, not per Region".]**

**(Voiceover):**
IAM mein chaar cheezein hain. User: ek insaan ya ek application ki pehchaan. Group: users ka ek set, jaise Developers. Policy: ek JSON document jo likhta hai ki kya allowed hai aur kya nahi. Aur role: ek pehchaan jise koi bhi, insaan ho ya service, kuch der ke liye assume kar sakta hai. Role ke baare mein agle episodes mein. Sahi design ye hai ki policy group par lagao, har user par alag nahi. Naya developer aaya to use group mein daalo, aur kaam ho gaya. Policies do tarah ki hoti hain: AWS ki banayi hui, jaise `AmazonEC2ReadOnlyAccess`, aur aapki apni likhi hui. Aur IAM global hai, yaani Region ke hisaab se nahi, poore account ke liye ek hi jagah.

### [04:50 – 05:55] Scene 4: Insaan ke Liye Aaj ka Tareeka
**[VISUAL: Two ways in. Old: an IAM user with a long-lived access key, labelled "works, but keys can leak". New: a single sign-on page that gives short-lived credentials each morning, labelled "IAM Identity Center". A line between: "for this course, IAM users are enough to learn".]**

**(Voiceover):**
Ek sachchai: aaj kal companies insaanon ko IAM user aur lambi chalne wali access key nahi deti. Wo single sign-on se, jise IAM Identity Center kehte hain, subah kuch ghanton ki temporary credentials deti hain. Wajah: lambi key leak ho sakti hai, par temporary credentials kuch ghante mein khud khatm ho jaati hain. Is course mein hum seekhne ke liye seedha IAM user banayenge, kyunki policy, group aur role ka khel wahi dikhata hai. Par jab asli kaam par jao, to pehle poochho ki aapki company Identity Center use karti hai ya nahi. Dhyaan rahe, Identity Center ke baare mein hum yahan sirf naam tak ruk rahe hain.

### [05:55 – 07:10] Scene 5: Wahi Kaam Command se
**[VISUAL: Terminal: `aws iam create-group --group-name Developers`, `aws iam attach-group-policy --group-name Developers --policy-arn arn:aws:iam::aws:policy/AmazonEC2ReadOnlyAccess`, `aws iam create-user --user-name asha-aws`, `aws iam add-user-to-group --user-name asha-aws --group-name Developers`, `aws iam list-groups-for-user --user-name asha-aws`. A side card: "the same four steps in Terraform later".]**

**(Voiceover):**
Console mein click karna samajhne ke liye theek hai, par users ek baar nahi, baar baar banane hote hain. Isliye wahi kaam command se bhi karo. `aws iam create-group --group-name Developers` group banata hai. `aws iam attach-group-policy` mein group ka naam aur policy ka ARN do, jaise `arn:aws:iam::aws:policy/AmazonEC2ReadOnlyAccess`, to policy group par lag jaati hai. `aws iam create-user --user-name asha-aws` naya user banata hai, aur `aws iam add-user-to-group` use group mein daalta hai. `aws iam list-groups-for-user --user-name asha-aws` se tasalli kar lo. Ye chaar kadam hain jo aage Terraform ek hi document mein likh dega, aur wahi dikhayega ki kya badlega. Aur yaad rakho, ye commands tabhi chalengi jab aapke apne user ko IAM ka haq ho, root ki keys se kabhi nahi.

### [07:10 – 11:10] Scene 6: Lab: Group aur User Banao
**[VISUAL: Console: create group "Developers", attach `AmazonEC2ReadOnlyAccess`; create user "asha-aws", add to the group, set a console password and MFA; open the account-alias sign-in URL in a private window; EC2 page shows instances but "Launch" fails with "You are not authorized to perform this operation".]**

**(Voiceover):**
Lab. IAM console mein ek group banao, `Developers`, aur usme `AmazonEC2ReadOnlyAccess` lagao. Phir ek user banao, jaise `asha-aws`, taaki Linux ki `asha` se alag dikhe, aur use group mein daalo. User ko console password do aur MFA lagao. Ab ek private window mein account alias wale URL se asha ke naam se sign in karo. EC2 ke page par jao. Aap instances dekh sakte ho, par launch ya terminate karne par "not authorized" aayega. Yahi authorization ka asli maza hai. Account ID aur alias dono kisi se bina soche share mat karo, aur root se wapas isi tarah kaam karna band kar do.

Is session ka ticket, ATITHI-009. Mrs. Mehta kehti hain: "Sirf meri team andar aaye, har banda sirf wahi dekhe jo uska kaam hai, aur koi chaabi leak ho jaye to uska asar turant band ho." Done when: policy group par lagi ho, bucket ki policy exact ho, Deny hamesha jeete, role ka trust policy galat user ko mana kare, server bina kisi stored key ke S3 padhe, aur ek key ko Inactive karne par kuch second baad InvalidClientTokenId aaye. Ant mein handover note likhna aur saaf likhna ki emulator permissions enforce nahi karta.

### [11:10 – 11:30] Scene 7: Recap aur Bridge
**[VISUAL: A card: "User · Group · Policy · Role · MFA".]**

**(Voiceover):**
Recap: authentication aur authorization alag hain, Linux users aur IAM users alag hain, aur policy group par lagti hai. Ab policy andar se kaisi dikhti hai, aur kam se kam haq wali policy kaise likhte hain.

---

# 📺 EPISODE 2: Policy ka JSON

### [00:00 – 00:35] Scene 1: Ek Line ka Farq
**[VISUAL: Two policies side by side. One says Resource `*` and glows red; the other names a single S3 bucket. Over the first one, a leak graphic: every bucket in the account spilling open.]**

**(Voiceover):**
Do policies ek jaisi dikhti hain. Ek mein Resource ki jagah sirf ek sitara, `"*"`, yaani sab kuch. Doosri mein ek khaas bucket ka naam. Pehli account ke saare buckets khol deti hai, doosri sirf ek. Ek line ka ye farq ek badi security incident aur ek surakshit system ke beech ka farq ho sakta hai. Aaj hum policy padhna seekhte hain.

### [00:35 – 01:35] Scene 2: Policy ke Chaar Hisse
**[VISUAL: A JSON policy with four keys colour-coded: Effect, Action, Resource, Condition. A plain sentence under each: "Is Effect ke saath, ye Actions, in Resources par, is Condition mein". A sample ARN highlighted: `arn:aws:s3:::my-test-bucket/*`.]**

**(Voiceover):**
Policy ek JSON document hai, jisme Statement ki ek list hoti hai. Har statement mein chaar cheezein. Effect: Allow ya Deny. Action: kaun si API calls, jaise `s3:GetObject`. Resource: kis cheez par, ARN naam se, jaise `arn:aws:s3:::my-test-bucket/*`. Aur Condition, jo zaroori nahi hai, jaise sirf kisi IP se ya sirf MFA ke saath. Policy ko ek vakya mein padho: "Is Effect ke saath, ye Actions, in Resources par, is Condition mein." Is tarah padhoge to koi bhi policy samajh aa jaati hai. Ek aur chhoti baat: upar ek `Version` line hoti hai, `2012-10-17`, jo hamesha wahi rakhi jaati hai.

### [01:35 – 02:50] Scene 3: Faisla Kaise Hota Hai: Deny Sabse Upar
**[VISUAL: A flowchart: Request → any explicit Deny? yes: DENIED. no → any Allow? yes: ALLOWED. no → DENIED (default). Beside it, three stacked layers: user policy, group policy, a boundary around them.]**

**(Voiceover):**
AWS ka faisla ek tay kram mein hota hai. Pehle sab kuch by default deny hai. Agar koi policy explicit Allow deti hai, to access milta hai. Par agar kahin bhi explicit Deny likha hai, to wo sabse upar aata hai, chahe kitni bhi Allow ho. Isliye Deny bahut shaktishali hai, aur use soch samajh kar use karo. User ki apni policies aur group ki policies, sab milakar user ki kul permission banati hain. Do aur parat baad mein milengi. Permissions boundary: ek seema jo bataati hai ki kisi user ko zyada se zyada kya mil sakta hai, chahe use kuch bhi diya jaye. Aur ek company ke bahut saare accounts par ek upar wali rok, jise service control policy kehte hain. Abhi sirf naam yaad rakho.

### [02:50 – 03:50] Scene 4: Policy ke Do Qism: Kisko aur Kispar
**[VISUAL: Two arrows. Arrow 1: a policy attached to a user or role: "I may read that bucket" (identity-based). Arrow 2: a policy attached to the bucket itself: "this role may read me" (resource-based, with a `Principal` line). A bucket policy shown with `"Principal": {"AWS": "arn:aws:iam::...:role/..."}`. A condition: `"Bool": {"aws:MultiFactorAuthPresent": "true"}`.]**

**(Voiceover):**
Ab tak policy user ya group par lagi: wo identity-based policy hai. Kuch cheezon par policy khud us resource par bhi lag sakti hai, jaise ek bucket par. Use resource-based policy kehte hain, aur usme ek aur line hoti hai: Principal, yaani kisko. S3 bucket policy iska udaharan hai, jisse hum S3 ke session mein milenge. Aur agar aapko kuch sirf tab allow karna ho jab MFA lagi ho, to Condition mein `aws:MultiFactorAuthPresent` ko true maango. Jaise sirf wo user instance band kar sake jisne MFA ke saath login kiya ho. Condition hi wo jagah hai jahan policy sakht ya dheeli banti hai.

### [03:50 – 05:20] Scene 5: Access Denied Aaye to: Kaun Rok Raha Hai?
**[VISUAL: A red `AccessDenied` message. A detective board with five suspects: the user's own policies, the group's policies, an explicit Deny, a permissions boundary or company-wide guardrail, the resource's own policy. Terminal: `aws sts decode-authorization-message --encoded-message <text>`. A CloudTrail event card showing `errorCode: AccessDenied`.]**

**(Voiceover):**
Sabse aam IAM ka sawaal: "mujhe Access Denied kyun mil raha hai?" Panch shak karo. Pehla, user ya group ki policy mein wo action likha hi nahi. Doosra, kahin ek explicit Deny likha hai, jo sabse upar aata hai. Teesra, permissions boundary ya company ki upar wali rok, jise service control policy kehte hain, wo seema laga rahi hai. Chautha, resource ki apni policy, jaise bucket policy, kisi aur ko hi allow kar rahi hai. Paanchwa, Condition: jaise MFA wali shart poori nahi hui. Kuch services error ke saath ek lamba encoded message deti hain, use `aws sts decode-authorization-message` se padha ja sakta hai, aur wo batata hai ki kaun si policy ne rok. Aur CloudTrail mein wahi call `errorCode: AccessDenied` ke saath likhi milti hai. Pehle yaad karo kaun sa action aur kaun sa resource, phir un panch jagah mein se ek ek ko dekho.

### [05:20 – 08:20] Scene 6: Lab: Least-Privilege Bucket Policy
**[VISUAL: The policy editor with a JSON for one test bucket; the Policy Simulator runs `s3:GetObject` (allowed) and `s3:DeleteObject` (denied). A note highlights that the bucket ARN and the objects ARN are two separate lines.]**

**(Voiceover):**
Lab. Ek test bucket ke liye ek policy likho:
```json
{
  "Version": "2012-10-17",
  "Statement": [{
    "Effect": "Allow",
    "Action": ["s3:ListBucket", "s3:GetObject"],
    "Resource": [
      "arn:aws:s3:::my-test-bucket",
      "arn:aws:s3:::my-test-bucket/*"
    ]
  }]
}
```
Bucket ka asli naam apna daalo, aur isse `Developers` group ya `asha-aws` se jodo. Phir IAM Policy Simulator kholo, user ya group chuno, aur `s3:GetObject` test karo, wo allowed hona chahiye. Ab `s3:DeleteObject` test karo, wo deny hona chahiye, kyunki policy mein likha hi nahi. Dhyaan do: bucket aur uske andar ki cheezon ke ARN alag hote hain, isliye dono likhe gaye hain. Ek ko chhodoge to ya list nahi chalegi ya objects nahi khulenge.

### [08:20 – 08:55] Scene 7: Recap aur Bridge
**[VISUAL: A card: "Effect · Action · Resource · Condition · explicit Deny wins · least privilege". Then a teaser frame from the story: a hall wearing a duty badge that renews itself every few hours, and a key note left on a public notice board.]**

**(Voiceover):**
Recap: policy ka structure, faisla karne ka kram, aur kam se kam haq. Ab ek sawaal jo har application ke saamne aata hai: EC2 par chal rahe app ko AWS ki kisi service tak pahunchna ho, to credentials kahan rakhe? Jawab: role. Kahaani mein agla kadam: hall ka duty badge, aur ek chaabi jo galti se public notice board par chhoot gayi.

---

# 📺 EPISODE 3: Roles

### [00:00 – 01:25] Scene 1: Chaabi jo Notice Board par Chhoot Gayi (sirf kahaani)
**[VISUAL: An Atithi staff member writes the landlord's office key code on the public notice board by mistake. Within minutes strangers copy it and book hundreds of halls on Atithi's account in far-away cities. Then the better way: a hall wears a duty badge. The landlord's badge desk hands the hall a short-lived pass with a clock on it; the pass renews itself every few hours. The badge has two strips: "who may wear me" and "what I may do". The pass sits on the hall's info board from Session 8.]**

**(Voiceover):**
Atithi ke ek staff member ne landlord ke office ki chaabi ka code likh kar galti se public notice board par laga diya. Kuch hi minute mein anjaan logon ne code utha liya, aur Atithi ke account par door door ke shehron mein saikdon halls book hone lage. Is problem ka sahi hal chaabi ko chhupana nahi, chaabi ko hata dena hai. Hall ko ek duty badge pehna do. Landlord ka badge desk hall ko ek chhote samay ka pass deta hai, jo kuch ghante mein khatm ho jaata hai aur apne aap naya ban jaata hai. Na kahin likha hua code, na kisi daraaz mein chaabi. Badge ki do pattiyan hain: kaun ise pehen sakta hai, aur pehen kar kya kar sakta hai. Aur pass kahan milta hai? Hall ke andar wale info board par, jo Session 8 mein dekha tha. Ab asli naam.

### [01:25 – 03:05] Scene 2: Ab Asli Naam: Role, STS aur Temporary Credentials
**[VISUAL: A decoder card: the office key code → a long-lived access key; the public notice board → a public GitHub repository; duty badge → IAM role; badge desk → AWS STS (Security Token Service); short-lived pass → temporary credentials; "who may wear me" → trust policy; "what I may do" → permissions policy; the hall wearing the badge → an instance profile on EC2; the info board → the instance metadata service. Then a code file with access keys pasted inline, `git push`, a scanner flagging it within seconds.]**

**(Voiceover):**
Asli zindagi mein ye aise hota hai: ek developer ne access key seedhi code mein likh di aur `git push` kar diya. Kuch hi minute mein bots ne wo keys public repository mein dhoondh li. Session 16B mein dekhenge ki ek baar Git history mein gaya secret wapas nahi aata. Duty badge IAM role hai, aur badge desk AWS STS, Security Token Service. EC2 instance par role lagao, to uske andar chalti application ko AWS khud temporary credentials deta hai. Wo kuch ghante mein khatm ho jaati hain aur apne aap badalti rehti hain. Na code mein key, na kisi file mein. Role ke do hisse hain. Trust policy: kaun ise assume kar sakta hai, jaise EC2 service. Permissions policy: assume karke kya kar sakta hai. EC2 ke saath role ek wrapper mein aata hai, jise instance profile kehte hain. Console ye khud bana deta hai, par CLI aur Terraform mein aap use alag dekhoge. Aur credentials instance ko Session 8 ke metadata address se milti hain.

### [03:05 – 03:55] Scene 3: Roles Kahan Kaam Aate Hain
**[VISUAL: Three scenes. EC2 instance → S3 bucket. A Lambda function → a database. Atithi's account → a partner's account, with a trust policy on one side and a permissions policy on the other. A CI/CD pipeline using a role instead of a stored key.]**

**(Voiceover):**
Teen aam jagah. Ek, EC2 ya container par chalti application ko doosri service tak pahunchana, jaise bucket tak. Do, ek Lambda function ko kisi service ka access dena. Teen, ek AWS account se doosre account mein surakshit tareeke se jaana: ek taraf trust, doosri taraf permission. Aur ek chautha, jo Jenkins aur GitHub ke sessions mein aayega: jab CI/CD pipeline AWS tak pahunchta hai, to bhi lambe samay ki key ki jagah role aur temporary credentials ka use aaj ka behtar tareeka hai.

### [03:55 – 05:00] Scene 4: Role Haath se Assume Karke Dekho
**[VISUAL: Terminal: `aws sts assume-role --role-arn arn:aws:iam::<id>:role/read-only-demo --role-session-name demo`. The JSON reply highlights `AccessKeyId`, `SecretAccessKey`, `SessionToken` and `Expiration`. A clock icon shows the expiry hour.]**

**(Voiceover):**
Role assume karne ka kaam ek command bhi karti hai: `aws sts assume-role` aur role ka ARN. Jawab mein teen cheezein aati hain: access key, secret key aur ek session token, aur ek expiry ka samay. Teeno ek saath chalte hain, aur expiry ke baad bekaar. Ek kaam ki baat: jab key kisi ke haath lag bhi jaaye, to wo ghante bhar mein khatm ho jaati hai, jabki IAM user ki lambi key tab tak chalti hai jab tak aap use band na karo. Yahi role ki sabse badi taakat hai. Isko aap pehle IAM user se try karo, jab user ko us role par assume karne ki ijaazat ho.

### [05:00 – 08:05] Scene 5: Lab: EC2 Role se Bucket Padho
**[VISUAL: Console: create a role for the EC2 service with `AmazonS3ReadOnlyAccess`, name `ec2-s3-read`. Attach it to a running instance: Actions → Security → Modify IAM role. SSH in: `aws sts get-caller-identity` shows `assumed-role/ec2-s3-read/i-...`; `aws s3 ls` works. No `aws configure` anywhere.]**

**(Voiceover):**
Lab. IAM mein ek role banao. Trusted entity: EC2. Policy: `AmazonS3ReadOnlyAccess`. Naam `ec2-s3-read`. Ab Session 8 jaisa ek instance launch karo, aur Actions, Security, Modify IAM role se ye role lagao. Instance mein SSH karo. Agar AWS CLI nahi hai to install karo. `aws sts get-caller-identity` chalao, aur jawab mein `assumed-role/ec2-s3-read` dikhega, yaani aapne role assume kiya hai. Phir `aws s3 ls`, buckets ki list aa jaati hai. Dhyaan do: ek bhi baar `aws configure` nahi chalaya, aur access mil raha hai. Ye hai keyless access. Lab ke baad instance ko terminate karo, aur role ko tabhi hatao jab use kuch nahi use kar raha ho.

### [08:05 – 08:25] Scene 6: Recap aur Bridge
**[VISUAL: A card: "Role = temporary credentials · trust policy + permissions policy · instance profile · no keys in code".]**

**(Voiceover):**
Recap: role, temporary credentials, trust aur permissions policy ke do hisse. Ab access keys ki safai: jo keys abhi bhi rakhni padti hain, unke saath kya karein, aur agar keys leak ho jayein to pehle kya karein.

---

# 📺 EPISODE 4: Access Keys ki Safai

### [00:00 – 00:35] Scene 1: Ek Raat ki Galti
**[VISUAL: A phone buzzes at 6 am: "Billing alert". A bill graph spikes. The console shows dozens of unknown instances running in far-away Regions. A countdown timer: "minutes, not hours".]**

**(Voiceover):**
Subah uthe, billing alert dekha, aur account mein anjaane instances door door ke Regions mein chal rahe hain. Access key leak ho gayi thi. Is waqt ghabrane ki jagah ek plan chahiye, aur wo plan pehle se likha hona chahiye. Aaj hum access keys ki safai ki aadatein seekhte hain, aur ek leak response checklist banate hain.

### [00:35 – 01:35] Scene 2: Safai ki Checklist
**[VISUAL: A checklist with ticks appearing: MFA on every human · root unused · least privilege · roles instead of keys · unused keys removed · keys rotated · access reviewed regularly · budget alert on. Beside it, the console's "Last used" column on an access key.]**

**(Voiceover):**
Checklist. Har insaan par MFA, aur root ka roz ka istemaal nahi. Har user ko kam se kam permission. Jahan ho sake, keys ki jagah roles. Jo access keys ab bhi chahiye, unhe regular rotate karo aur jo use nahi hoti, hata do. Console mein har key ke saamne "Last used" dikhta hai, usse purani keys pakdi jaati hain. IAM Access Analyzer jaisa tool bata deta hai ki kaun si cheezein bahar ke logon ke liye khuli hain. Aur budget alert, jo Session 8 mein lagaya tha, aksar sabse pehle batata hai. Security ek baar ka kaam nahi, ek aadat hai.

### [01:35 – 03:15] Scene 3: Leak Response: Pehle Rok, Phir Dhoondh
**[VISUAL: A six-step conveyor. 1 Deactivate the key. 2 Read CloudTrail: what did it do, where. 3 Stop and delete unknown instances and keys it created. 4 Create a new key or, better, a role. 5 Delete the old key, and treat the old one as public forever. 6 Write what happened and how it will not happen again.]**

**(Voiceover):**
Agar keys leak ho jaayein, to ek hi kram yaad rakho. Ek: turant us key ko deactivate karo. Delete baad mein, pehle band karo, taaki saboot na jaaye. Do: CloudTrail logs mein dekho ki us key ne kya kya kiya, kaun si Region mein. CloudTrail AWS ka wo log hai jisme account ki har API call likhi jaati hai. Teen: jo anjaane instances, users aur keys bane, unhe hatao. Chaar: naya role ya, na ho sake to, nayi key banao. Paanch: code se aur git history se purani key ke saare nishaan hatao, aur sab se zaroori, maan lo ki wo key hamesha ke liye public ho chuki hai, isliye use delete hi kar do. Chhe: likho ki kya hua aur kaise bachenge. Ye kram isliye hai ki sabse pehle nuksaan rokna zaroori hai. Kabhi kabhi AWS khud bhi ek quarantine policy laga deta hai jab use pata chalta hai ki key public jagah par aa gayi, par us par bharosa mat karo.

### [03:15 – 04:30] Scene 4: Purani Chaabiyan Dhoondhna
**[VISUAL: Terminal: `aws iam generate-credential-report`, `aws iam get-credential-report --query Content --output text | base64 -d` showing columns `user`, `password_last_used`, `access_key_1_active`, `access_key_1_last_used_date`. Then `aws iam list-access-keys --user-name asha-aws` and `aws iam get-access-key-last-used --access-key-id <id>`.]**

**(Voiceover):**
Purani aur bhoole hue keys dhoondhne ke liye ek report hai. `aws iam generate-credential-report` ek report banata hai, aur `aws iam get-credential-report` use laata hai. Ye report ek base64 text mein aati hai, isliye `--query Content --output text` ke baad `base64 -d` lagao, aur ek CSV table milti hai. Usme har user ke saamne dikhta hai ki password aur keys kab aakhri baar use hui. Kisi user ki key ek mahine se zyada use nahi hui? Wo candidate hai deactivate karne ki. Ek user ki keys `aws iam list-access-keys --user-name asha-aws` se dikhti hain, aur `aws iam get-access-key-last-used` batata hai ki ek key ka aakhri use kab hua. Ye pichhle session ki Python wali report jaisa kaam hai: ek chhota loop likh kar roz ye report padhna sambhav hai.

### [04:30 – 07:30] Scene 5: Lab: Key Banao, Test Karo, Band Karo
**[VISUAL: Create an access key for the test user. Terminal: `aws configure --profile leaktest`, `aws sts get-caller-identity --profile leaktest` works. Console: the key set to Inactive. The same command now fails with `InvalidClientTokenId`. Then delete the key, the user and the profile.]**

**(Voiceover):**
Lab. Ek test IAM user ke liye access key banao, aur CLI mein ek alag profile `leaktest` mein daalo. `aws sts get-caller-identity --profile leaktest` chalao, sab theek. Ab console mein us key ko Inactive karo, aur wahi command dobara chalao. Error aayega: `InvalidClientTokenId`. Aapne abhi leak response ka pehla kadam practice kiya. Phir key, user aur profile teeno delete kar do. `~/.aws/credentials` mein se `leaktest` ke lines bhi hata do. Aur ek sawal apne aap se: Atithi ki is lab ke saath, kya koi key kisi file, kisi history ya kisi screenshot mein reh gayi? Test ke baad safai ki aadat hamesha rakhni hai.

### [07:30 – 08:05] Scene 6: Recap aur Bridge
**[VISUAL: A card: "MFA · roles not keys · rotate and remove · CloudTrail · deactivate first · post-mortem". Then a teaser frame from the story: a storeroom attached to a hall, a camera taking a photograph of its shelves, a photocopy of a set-up hall, and extra halls booked for festival season.]**

**(Voiceover):**
Recap: access keys ki safai aur leak response. Ab account surakshit hai aur kaun kya kar sakta hai ye tay hai. Agle session mein hum wapas EC2 par aate hain: EBS volumes, snapshots, Elastic IP, apni AMI, aur Auto Scaling. Kahaani mein agla kadam: hall ke saath storeroom, uski photograph, set-up hall ki photocopy, aur festival season mein extra halls.

---

# 📎 Student handout: Session 09 cheat sheet
*Not spoken. Shown on screen at the end, or given as a download.*

| Cheez | Yaad rakho |
|---|---|
| Authentication / authorization | Aap kaun ho / aap kya kar sakte ho |
| IAM user | AWS account mein ek pehchaan. Linux user se alag |
| Group | Users ka set; policy group par lagao |
| Policy | JSON: `Effect`, `Action`, `Resource`, `Condition`; `Version` `2012-10-17` |
| Faisla | Default deny, explicit allow, explicit deny sabse upar |
| ARN (S3) | Bucket: `arn:aws:s3:::name`; objects: `arn:aws:s3:::name/*` |
| Role | Temporary pehchaan; trust policy (kaun) + permissions policy (kya) |
| Temporary credentials | `aws sts assume-role`; key, secret, token, expiry |
| Kaun hoon main | `aws sts get-caller-identity` |
| Keys | Code, git, screenshot mein kabhi nahi |
| Leak | Deactivate, CloudTrail, saaf, naya, purana delete, post-mortem |
| Purani keys | `aws iam generate-credential-report`, "Last used" |

**Kahaani se asli naam (notebook ke liye):**

| Kahaani | Asli naam |
|---|---|
| Atithi ka staff landlord ke office mein | IAM users |
| Event team ke log (Session 4) | Linux users |
| Aap kaun ho / aap kya kar sakte ho | Authentication / authorization |
| Department, permission letter | IAM group, IAM policy |
| Duty badge, uski do pattiyan | IAM role: trust policy, permissions policy |
| Badge desk, chhote samay ka pass | AWS STS, temporary credentials |
| Hall par badge | Instance profile |
| Subah ka pass jo shaam tak khatm | IAM Identity Center |
| Office ki chaabi ka code, public notice board | Long-lived access key, public repository |
| Office ka har call wala register | CloudTrail |
