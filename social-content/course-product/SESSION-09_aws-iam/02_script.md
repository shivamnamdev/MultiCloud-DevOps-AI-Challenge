# ✍️ 02: SCRIPT — SESSION-09: AWS IAM
### *DevOps with AI: Build, Ship, Fix — Original Hinglish Script (Faceless Production Edition)*
*Rules (technical-first, 2026-12-11): open each episode on a real problem; problem → command or screen → read the result → next step; hands-on lab in every episode; binge bridge. No story or decoder scenes, no analogy beside commands. Results come from the runs recorded in `03_lab_guide.md` (real AWS in ap-south-1 for the policy simulator, role trust, keyless EC2, key drill and credential report). Console sign-in, MFA on a user, Identity Center, CloudTrail, Access Analyzer and `decode-authorization-message` were not tested.*

## 🎯 Production Metadata
- **Script ID:** `DEVOPS-S09`
- **Focus:** Authentication vs authorization, IAM users, groups and policies, policy JSON and evaluation order, conditions, roles and temporary credentials, instance profiles, access-key hygiene, credential report, leak response
- **Lab project:** a group with a small permission policy, a least-privilege policy for a test bucket, a role a server uses with no stored key, and an access key that can be switched off. All names start with `atithi-`.
- **Cost rule:** IAM itself is free. The lab that uses an EC2 instance ends by terminating it.
- **Episodes:**
  - Episode 1: IAM: User, Group, Policy aur Role
  - Episode 2: Policy ka JSON: Allow, Deny aur Least Privilege
  - Episode 3: Roles aur Keys ke Bina Access
  - Episode 4: Access Keys, Rotation aur Leak Response

---

# 📺 EPISODE 1: IAM

### [00:00 – 00:25] Scene 1: Intern ke Paas Admin Access
**[VISUAL: A user's permissions tab showing `AdministratorAccess`; a database "Delete" confirmation box; the database list is empty.]**

**(Voiceover):**
Ek intern ko jaldi mein `AdministratorAccess` de diya gaya. Ek galat click, aur production ka database delete. Galti intern ki kam aur permission dene wale ki zyada hai. Aaj ka sawaal: team mein das log hon, to kaun kya kar sake, ye kaise tay karein?

### [00:25 – 01:15] Scene 2: Authentication aur Authorization
**[VISUAL: The AWS sign-in page labelled "authentication"; then an "You are not authorized" error labelled "authorization".]**

**(Voiceover):**
AWS ka jo hissa ye tay karta hai, uska naam IAM hai, Identity and Access Management. Ye har request par do sawaal poochta hai. Aap kaun ho: ye authentication hai. Aur aap kya kar sakte ho: ye authorization. Password sahi hone se sirf pehla sawaal paas hota hai. Ek baat saaf rakho: IAM user aur server ke andar ka Linux user alag hain. Linux user ek machine ke files aur processes sambhalta hai. IAM user AWS account mein instance chalata, band karta aur bucket banata hai. Aur aapki website ke customers in dono mein se kuch nahi hain.

### [01:15 – 02:00] Scene 3: User, Group, Policy aur Role
**[VISUAL: A user joins group "atithi-developers"; a policy is attached to the group; a role to one side with "trust policy" and "permissions policy". A tag: "IAM is global".]**

**(Voiceover):**
IAM mein chaar cheezein hain. User: ek insaan ya application ki pehchaan. Group: users ka set, jaise developers. Policy: ek JSON document jo likhta hai ki kya allowed hai. Aur role: aisi pehchaan jise koi insaan ya service kuch der ke liye assume karta hai. Sahi design: policy group par lagao, har user par alag nahi. Naya developer aaya to group mein daalo, kaam ho gaya. Policy AWS ki bani ho sakti hai, jaise `AmazonEC2ReadOnlyAccess`, ya aapki likhi hui. Aur IAM global hai: Region badalne se users nahi badalte.

### [02:00 – 02:40] Scene 4: Insaanon ke Liye Aaj ka Tareeka
**[VISUAL: Two ways in: IAM user with a long-lived key ("works, can leak"); a single sign-on page with short-lived credentials ("IAM Identity Center").]**

**(Voiceover):**
Companies aaj insaanon ko aksar IAM user aur lambi chalne wali access key nahi deti. Wo single sign-on deti hain, AWS mein IAM Identity Center, jisse kuch ghanton ki temporary credentials milti hain. Lambi key leak ho to tab tak chalti hai jab tak koi band na kare. Is course mein seekhne ke liye IAM user banayenge, kyunki policy, group aur role wahin saaf dikhte hain. Naukri par pehle poochho ki company Identity Center use karti hai ya nahi.

### [02:40 – 03:20] Scene 5: Wahi Kaam Command se
**[VISUAL: Terminal.]**
```text
$ aws iam create-group --group-name atithi-developers
$ aws iam attach-group-policy --group-name atithi-developers \
    --policy-arn arn:aws:iam::aws:policy/AmazonEC2ReadOnlyAccess
$ aws iam create-user --user-name atithi-asha
$ aws iam add-user-to-group --user-name atithi-asha --group-name atithi-developers
$ aws iam list-groups-for-user --user-name atithi-asha --query "Groups[].GroupName" --output text
atithi-developers
```

**(Voiceover):**
Console samajhne ke liye theek hai, par users baar baar banane padte hain, to command seekho. Pehle group. Phir group par policy, uske ARN se. ARN yaani Amazon Resource Name, AWS mein har cheez ka poora naam. Phir user, aur user ko group mein. Aakhri command se tasalli karo ki wo sahi group mein hai. Ye commands chalane wale ko khud IAM ka haq chahiye. Root ki keys se ye kabhi mat chalao.

### [03:20 – 05:50] Scene 6: Lab: Read-only User
**[VISUAL: Console: group and policy, user with console password and MFA; private window with the account-alias sign-in URL; EC2 list visible, "Launch" fails with "not authorized". Terminal: the two simulator commands.]**
```text
$ U=$(aws iam get-user --user-name atithi-asha --query User.Arn --output text)
$ aws iam simulate-principal-policy --policy-source-arn $U \
    --action-names ec2:DescribeInstances --query "EvaluationResults[0].EvalDecision" --output text
allowed
$ aws iam simulate-principal-policy --policy-source-arn $U \
    --action-names ec2:RunInstances --query "EvaluationResults[0].EvalDecision" --output text
implicitDeny
```

**(Voiceover):**
Lab. Group, policy aur user banao. User ko console password do aur MFA lagao. Phir private window mein account alias wale URL se sign in karo, aur EC2 kholo. Instances ki list dikhni chahiye, par launch karne par not authorized. Bina kuch launch kiye jaanchne ka tareeka bhi hai: policy simulator. Usse poochho ki ye user ye action kar sakta hai ya nahi. Dekhne wale action par `allowed`, aur launch wale par `implicitDeny`, yaani kisi policy ne allow nahi kiya, isliye band. Hamare run mein yahi do jawab aaye. Account number screenshot mein chhupa do.

### [05:50 – 06:10] Scene 7: Recap aur Bridge
**[VISUAL: A card: "authentication · authorization · policy on the group · simulator". Then a policy with `"Resource": "*"`.]**

**(Voiceover):**
Recap: kaun ho aur kya kar sakte ho alag sawaal hain, policy group par lagti hai, aur simulator se bina risk ke jaanch hoti hai. Ab policy andar se kaisi dikhti hai? Agle episode mein.

---

# 📺 EPISODE 2: Policy ka JSON

### [00:00 – 00:25] Scene 1: Ek Line ka Farq
**[VISUAL: Two policies side by side: one with `"Resource": "*"` in red, one naming a single bucket.]**

**(Voiceover):**
Do policies lagbhag ek jaisi hain. Ek mein Resource ki jagah sirf `"*"`. Doosri mein ek bucket ka naam. Agar action bucket padhne ka hai, to pehli account ke saare buckets khol deti hai, aur doosri sirf ek. Policy padhna aana chahiye, tabhi ye farq pakad mein aayega.

### [00:25 – 01:10] Scene 2: Policy ke Chaar Hisse
**[VISUAL: The JSON below, with Effect, Action, Resource and Condition colour-coded.]**
```json
{
  "Version": "2012-10-17",
  "Statement": [{
    "Effect": "Allow",
    "Action": ["s3:ListBucket", "s3:GetObject"],
    "Resource": [
      "arn:aws:s3:::atithi-test-bucket",
      "arn:aws:s3:::atithi-test-bucket/*"
    ]
  }]
}
```

**(Voiceover):**
Policy mein `Statement` ki list hoti hai, aur har statement mein chaar hisse. Effect: Allow ya Deny. Action: kaun si API calls. Resource: kis cheez par, ARN se. Aur Condition, jo optional hai: kis shart par. Ise ek vakya ki tarah padho: is Effect ke saath, ye actions, in resources par, is condition mein. Upar `Version` hamesha `2012-10-17`. Aur do ARN dhyaan se dekho. Pehla bucket khud hai, list karne ke liye. `/*` wala bucket ke andar ke objects hain, padhne ke liye.

### [01:10 – 01:55] Scene 3: Faisla Kaise Hota Hai
**[VISUAL: Flowchart: explicit Deny? → DENIED. Else any Allow? → ALLOWED. Else DENIED by default.]**

**(Voiceover):**
AWS ek tay kram mein faisla karta hai. Shuruaat mein sab kuch deny hai. Koi policy explicit Allow de to access milta hai. Par kahin bhi explicit Deny likha ho, to wo jeet jaata hai, chahe kitni bhi Allow ho. User ki apni policies aur group ki policies milkar uski permissions banati hain. Do aur parat hoti hain, abhi sirf naam yaad rakho: permissions boundary, jo kisi user ki upar ki seema hai, aur service control policy, jo poore accounts par company ki rok hai.

### [01:55 – 02:35] Scene 4: Identity, Resource aur Condition
**[VISUAL: A policy attached to a user; a bucket policy with a `Principal` line; a condition on MFA.]**
```json
"Condition": { "Bool": { "aws:MultiFactorAuthPresent": "true" } }
```

**(Voiceover):**
User, group ya role par lagi policy identity-based hai. Kuch resources par policy khud bhi lagti hai, jaise bucket par. Ye resource-based policy hai, aur usme `Principal` likha hota hai, yaani kisko. Condition se rule sakht hota hai. Ye wali line kehti hai: tabhi allow karo jab sign-in MFA ke saath ho. Hamare simulator run mein MFA true par `allowed`, false par `implicitDeny`, aur MFA ki koi jaankari na dene par bhi `implicitDeny`.

### [02:35 – 03:30] Scene 5: Access Denied: Kaun Rok Raha Hai?
**[VISUAL: A red `AccessDenied`; five suspects; a CloudTrail event with `errorCode: AccessDenied`.]**

**(Voiceover):**
IAM ka sabse aam sawaal: Access Denied kyun? Pehle do cheezein likho: kaun sa action, kis resource par. Phir panch jagah dekho. Ek: user ya group ki policy mein wo action hai hi nahi. Do: kahin explicit Deny hai. Teen: permissions boundary ya service control policy rok rahi hai. Chaar: resource ki apni policy. Paanch: koi Condition poori nahi hui, jaise MFA. Kuch services error ke saath lamba encoded message deti hain; `aws sts decode-authorization-message` use padhta hai, agar aapko us command ki permission ho. Aur CloudTrail mein wahi call `errorCode: AccessDenied` ke saath dikhti hai. Ye do tareeke humne khud test nahi kiye.

### [03:30 – 06:00] Scene 6: Lab: Least-Privilege Bucket Policy
**[VISUAL: Terminal: create the policy, attach it to the group, simulate GetObject, DeleteObject; then add a Deny.]**
```text
$ P=$(aws iam create-policy --policy-name atithi-bucket-read \
    --policy-document file://lab_files/bucket-letter.json --query Policy.Arn --output text)
$ aws iam attach-group-policy --group-name atithi-developers --policy-arn $P
$ aws iam simulate-principal-policy --policy-source-arn $U --action-names s3:GetObject \
    --resource-arns arn:aws:s3:::atithi-test-bucket/room.jpg \
    --query "EvaluationResults[0].EvalDecision" --output text
allowed
$ aws iam simulate-principal-policy ... --action-names s3:DeleteObject ...
implicitDeny
```

**(Voiceover):**
Lab. Lab files wali policies mein bucket ka naam apna daalo, usse policy banao aur group par lagao. Ab simulator se do sawaal. `GetObject`: `allowed`. `DeleteObject`: `implicitDeny`, kyunki policy mein likha hi nahi. Ab ek prayog. `objects-only.json`, jisme sirf `/*` wala ARN hai, ek alag test user `atithi-tmp-user` par lagao aur `ListBucket` jaancho: `implicitDeny`. Objects khulenge, par list nahi hogi. Aakhri prayog: ek Deny policy lagao jo `GetObject` ko mana kare. Jawab `explicitDeny` aayega, jabki Allow abhi bhi lagi hai. Prayog ke baad Deny hata do.

### [06:00 – 06:20] Scene 7: Recap aur Bridge
**[VISUAL: A card: "Effect · Action · Resource · Condition · Deny wins · two ARNs". Then an access key pasted inside a code file.]**

**(Voiceover):**
Recap: policy ke chaar hisse, default deny, Deny sabse upar, aur bucket aur objects ke alag ARN. Ab agla sawaal: server par chalti application ko bucket padhna ho, to key kahan rakhein? Kahin nahi.

---

# 📺 EPISODE 3: Roles

### [00:00 – 00:25] Scene 1: Code mein Likhi Key
**[VISUAL: A config file with access keys; `git push`; a scanner flags it; unknown instances appear in another Region.]**

**(Voiceover):**
Developer ne access key seedhi code mein likhi aur public repository par push kar di. Bots aisi keys bahut jaldi dhoondh lete hain, aur account mein anjaane servers chalne lagte hain. Key ko behtar chhupana adhura hal hai. Behtar hal: server ko lambi key do hi mat.

### [00:25 – 01:10] Scene 2: Role aur STS
**[VISUAL: A role with two documents; STS handing temporary credentials to an EC2 instance.]**
```json
{
  "Version": "2012-10-17",
  "Statement": [{
    "Effect": "Allow",
    "Principal": { "Service": "ec2.amazonaws.com" },
    "Action": "sts:AssumeRole"
  }]
}
```

**(Voiceover):**
Role ke do hisse hain. Trust policy: is role ko kaun assume kar sakta hai. Upar wali kehti hai, EC2 service. Permissions policy: assume karne ke baad kya kar sakta hai. Assume karne par AWS STS, Security Token Service, temporary credentials deta hai, jo expiry ke baad bekaar ho jaati hain. EC2 par role ek wrapper ke saath lagta hai, instance profile. Console use khud bana deta hai; CLI aur Terraform mein wo alag dikhega. Aur instance ko ye credentials metadata service se milti hain, jo pichhle session mein dekhi.

### [01:10 – 01:40] Scene 3: Roles Kahan Kaam Aate Hain
**[VISUAL: EC2 → S3; Lambda → database; account A → account B; a CI/CD pipeline.]**

**(Voiceover):**
Chaar aam jagah. EC2 ya container par chalti application ko doosri service tak pahunchana. Lambda function ko access dena. Ek AWS account se doosre mein jaana, jahan ek taraf trust aur doosri taraf permission hoti hai. Aur CI/CD pipeline, jo Jenkins aur GitHub wale sessions mein aayegi, jahan stored key ki jagah role behtar hai.

### [01:40 – 02:25] Scene 4: Role Haath se Assume Karo
**[VISUAL: Terminal.]**
```text
$ aws sts assume-role --role-arn <EC2_ROLE_ARN> --role-session-name demo
An error occurred (AccessDenied) ... not authorized to perform: sts:AssumeRole
$ aws sts assume-role --role-arn <ROLE_THAT_TRUSTS_YOU> --role-session-name demo
  "AccessKeyId": "ASIA...", "SecretAccessKey": "...",
  "SessionToken": "...", "Expiration": "..."
```

**(Voiceover):**
Do role try kiye. Pehla sirf EC2 par trust karta hai: apne user se assume kiya to `AccessDenied`. Permission kitni bhi ho, trust policy mein naam nahi to darwaza band. Doosre ki trust policy mein hamara user likha tha: credentials mil gayi. Teen cheezein saath: key id, secret, aur session token, plus expiry, yahan ek ghanta. Key id `ASIA` se shuru hai, yaani temporary. IAM user ki lambi key `AKIA` se shuru hoti hai. Ye output screen par poora kabhi mat dikhao.

### [02:25 – 04:55] Scene 5: Lab: Bina Key ke Bucket List
**[VISUAL: Create role `atithi-s3-read`; attach to a running instance: Actions → Security → Modify IAM role; terminal on the instance.]**
```text
$ sudo snap install aws-cli --classic
$ test -d ~/.aws || echo "no .aws folder"
no .aws folder
$ aws sts get-caller-identity --query Arn --output text
arn:aws:sts::************:assumed-role/atithi-s3-read/i-...
$ aws s3 ls
$ aws ec2 run-instances --dry-run --image-id <AMI_ID> --instance-type t3.micro
... UnauthorizedOperation ...
```

**(Voiceover):**
Lab. Role banao, trusted entity EC2, policy `AmazonS3ReadOnlyAccess`, naam `atithi-s3-read`. Ek Ubuntu instance launch karo aur Actions, Security, Modify IAM role se role lagao. SSH karo aur AWS CLI install karo. `.aws` folder hai hi nahi, aur `aws configure` humne chalaya nahi. Phir bhi `get-caller-identity` kehta hai `assumed-role`, aur `s3 ls` chalta hai. Ab server launch karne ki dry run karo: `UnauthorizedOperation`. Role ne padhne diya, banane nahi. Hamare run mein ye credentials lagbhag chhe ghante ki thi aur apne aap badalti hain. Lab ke baad instance terminate karo.

### [04:55 – 05:10] Scene 6: Recap aur Bridge
**[VISUAL: A card: "trust policy + permissions policy · temporary credentials · instance profile · no keys on the server". Then a 6 am billing alert.]**

**(Voiceover):**
Recap: role ke do hisse, temporary credentials, aur server par koi key nahi. Phir bhi kuch jagah keys rakhni padti hain. Wo leak ho jayein to? Agle episode mein.

---

# 📺 EPISODE 4: Access Keys ki Safai

### [00:00 – 00:20] Scene 1: Subah ka Billing Alert
**[VISUAL: A billing alert; dozens of unknown instances in far-away Regions.]**

**(Voiceover):**
Subah billing alert aaya. Account mein anjaane instances door ke Regions mein chal rahe hain. Ek access key leak ho chuki hai. Is waqt sochne ka time nahi, pehle se likha hua kram chahiye.

### [00:20 – 01:15] Scene 2: Leak Response: Pehle Roko
**[VISUAL: Six steps: deactivate → CloudTrail → remove what was created → replace with a role or new key → delete old key → write it up.]**

**(Voiceover):**
Ek: key ko turant deactivate karo. Delete baad mein, taaki jaanch ke liye wo dikhti rahe. Do: CloudTrail dekho, jisme account ki API calls record hoti hain: us key ne kya kiya, kis Region mein. Teen: usne jo instances, users aur keys banaye, hatao. Har Region check karo. Chaar: ho sake to role lagao, warna nayi key. Paanch: purani key ko hamesha ke liye public maano aur delete karo; code aur Git history se bhi saaf karo, par sirf saaf karna kaafi nahi. Chhe: likho kya hua aur dobara kaise rukega. AWS kabhi kabhi leak hui key par khud quarantine policy lagata hai, par uske bharose mat baitho.

### [01:15 – 02:00] Scene 3: Purani Keys Dhoondho
**[VISUAL: Terminal and the CSV columns.]**
```text
$ aws iam generate-credential-report
$ aws iam get-credential-report --query Content --output text | base64 -d
user,arn,...,password_enabled,...,mfa_active,access_key_1_active,...,access_key_1_last_used_date,...
$ aws iam list-access-keys --user-name atithi-asha
$ aws iam get-access-key-last-used --access-key-id <KEY_ID>
```

**(Voiceover):**
Leak se pehle safai karo. Credential report har IAM user ko ek CSV mein dikhati hai: password hai ya nahi, MFA hai ya nahi, key active hai ya nahi, aur aakhri baar kab use hui. Pehle generate karo, kuch second ruko, phir laao. Content base64 mein aata hai, isliye `base64 -d`. Jis key ka mahino se use nahi hua, pehle use deactivate karo, kuch toota nahi to delete. Ek key ke liye `get-access-key-last-used` bhi hai; naya use usme thodi der se dikhta hai.

### [02:00 – 02:30] Scene 4: Safai ki Checklist
**[VISUAL: Ticks: MFA on every human · no root keys · least privilege · roles over keys · unused keys removed · regular review · budget alert.]**

**(Voiceover):**
Aadatein yahi hain. Har insaan par MFA, root ka roz istemaal nahi. Utni permission jitni zaroorat. Jahan ho sake keys ki jagah role. Bachi keys rotate karo aur bekaar keys hatao. IAM Access Analyzer batata hai ki kaun si cheezein account ke bahar wale access kar sakte hain. Aur Session 8 wala budget alert chalu rakho.

### [02:30 – 05:00] Scene 5: Lab: Key Banao, Test Karo, Band Karo
**[VISUAL: Terminal: create the key, configure profile `leaktest`, identity works, set Inactive, identity fails.]**
```text
$ aws iam create-user --user-name atithi-leak-test
$ aws iam create-access-key --user-name atithi-leak-test      # output screen par mat dikhao
$ aws configure --profile leaktest
$ aws sts get-caller-identity --profile leaktest
$ aws iam update-access-key --user-name atithi-leak-test --access-key-id <KEY_ID> --status Inactive
$ aws sts get-caller-identity --profile leaktest
An error occurred (InvalidClientTokenId) ... The security token included in the request is invalid.
```

**(Voiceover):**
Is session ka ticket, ATITHI-009. Mrs. Mehta kehti hain: "Sirf meri team andar aaye, har banda sirf wahi dekhe jo uska kaam hai, aur koi chaabi leak ho jaye to uska asar turant band ho." Done when: policy group par ho, bucket policy exact ho, role bina stored key ke chale, aur Inactive key kaam karna band kare.

Lab. Test user banao, uski key banao aur `leaktest` profile mein daalo. Identity call chalegi. Ab key Inactive karo aur wahi call dobara. Hamare real run mein key lagbhag paanch second aur chalti rahi, phir `InvalidClientTokenId`. IAM ke badlav failne mein thoda time lete hain, to ek baar chal jaaye to ruk kar dobara chalao. Phir safai: key, user, `~/.aws` se `leaktest` ki lines, aur is session ke group, policies, role aur instance profile. Handover note mein likho kya test nahi hua.

### [05:00 – 05:15] Scene 6: Recap aur Bridge
**[VISUAL: A card: "deactivate first · CloudTrail · delete the old key · credential report". Then a full disk warning on a server.]**

**(Voiceover):**
Recap: pehle rok, phir jaanch, phir safai. Ab account mein kaun kya kar sakta hai, ye tay hai. Agle session mein wapas EC2: EBS volumes, snapshots, apni AMI aur Auto Scaling.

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
| Jaanch | `aws iam simulate-principal-policy` → `allowed`, `implicitDeny`, `explicitDeny` |
| Role | Trust policy (kaun) + permissions policy (kya) |
| Temporary credentials | `aws sts assume-role`; key (`ASIA`), secret, token, expiry |
| Server par access | Instance profile; koi key file nahi |
| Main kaun hoon | `aws sts get-caller-identity` |
| Keys | Code, Git, screenshot mein kabhi nahi |
| Leak | Deactivate, CloudTrail, saaf, naya, purana delete, post-mortem |
| Purani keys | `aws iam generate-credential-report` |
