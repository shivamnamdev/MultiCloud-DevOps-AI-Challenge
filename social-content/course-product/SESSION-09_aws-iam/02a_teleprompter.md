# 🎙️ 02a: TELEPROMPTER / READ-ALOUD SCRIPT: SESSION-09_aws-iam

*Extracted word-for-word from `02_script.md` by `tools/teleprompter/extract.py` (voiceover prose only; [VISUAL] directives, code fences and metadata removed; markdown stripped). If you edit spoken text, edit the script first, then re-run extraction. `teleprompter/` videos are built from this file.*

**Spoken words:** ~2,891 · **Episodes:** 4

---

# EPISODE 1: IAM

## Intern ke Haath mein Sab Kuch (sirf kahaani)

Pichhle session mein Atithi ne landlord ke saath account surakshit kiya: owner ki chaabi tijori mein, aur doosra taala. Par ab Atithi mein kai log aayenge: developers, ek tester, ek intern. Ek intern ko galti se aisa badge mil gaya jo sab kuch kholta tha, aur ek mohar se records office hi chhoot gaya. Isliye pehle ek baat saaf karo. Do tarah ke log hain. Ek, hall ke andar event team ke log, jinke ID cards aur taale Session 4 mein dekhe. Do, landlord ke office mein Atithi ka apna staff, jo tay karta hai ki kaun sa hall book ho aur kaun sa chhoda jaaye. Naam ek jaise ho sakte hain, par ye alag log hain, alag registers mein. Aur guests in dono mein se kisi ka card nahi paate. Office mein do sawaal hote hain: aap kaun ho, aur aap kya kar sakte ho. Sahi intezaam mein staff departments mein baante jaate hain, aur har department par ek permission letter lagti hai. Kuch kaam ke liye ek duty badge hota hai, jise koi kuch der ke liye pehen sakta hai; uski ek patti batati hai kaun pehen sakta hai, doosri batati hai pehen kar kya kar sakta hai. Aur badi companies apne logon ko har subah ek pass deti hain, jo shaam tak khatm ho jaata hai. Ab asli naam.

## Ab Asli Naam: IAM, Authentication aur Authorization

Landlord ke office mein staff IAM users hain. IAM yaani Identity and Access Management: AWS ka wo hissa jo tay karta hai ki kaun kya kar sakta hai. Asli zindagi mein yahi hota hai: ek intern ko AdministratorAccess mil gaya, aur ek click mein production ka database delete. Event team ke log Linux users the: wo ek server ke andar files aur processes ke maalik hain. IAM users AWS account mein kaam karte hain: instance launch ya terminate karna, bucket banana. Session 4 ki asha aur aaj ki asha alag pehchaan hain, alag jagah. Website ke end users in dono mein se kuch nahi hain. "Aap kaun ho" authentication hai, aur "aap kya kar sakte ho" authorization. Department IAM group hai, permission letter IAM policy, aur duty badge IAM role. Subah ka pass IAM Identity Center hai. Ab chaaron detail mein.

## User, Group, Policy aur Role

IAM mein chaar cheezein hain. User: ek insaan ya ek application ki pehchaan. Group: users ka ek set, jaise Developers. Policy: ek JSON document jo likhta hai ki kya allowed hai aur kya nahi. Aur role: ek pehchaan jise koi bhi, insaan ho ya service, kuch der ke liye assume kar sakta hai. Role ke baare mein agle episodes mein. Sahi design ye hai ki policy group par lagao, har user par alag nahi. Naya developer aaya to use group mein daalo, aur kaam ho gaya. Policies do tarah ki hoti hain: AWS ki banayi hui, jaise AmazonEC2ReadOnlyAccess, aur aapki apni likhi hui. Aur IAM global hai, yaani Region ke hisaab se nahi, poore account ke liye ek hi jagah.

## Insaan ke Liye Aaj ka Tareeka

Ek sachchai: aaj kal companies insaanon ko IAM user aur lambi chalne wali access key nahi deti. Wo single sign-on se, jise IAM Identity Center kehte hain, subah kuch ghanton ki temporary credentials deti hain. Wajah: lambi key leak ho sakti hai, par temporary credentials kuch ghante mein khud khatm ho jaati hain. Is course mein hum seekhne ke liye seedha IAM user banayenge, kyunki policy, group aur role ka khel wahi dikhata hai. Par jab asli kaam par jao, to pehle poochho ki aapki company Identity Center use karti hai ya nahi. Dhyaan rahe, Identity Center ke baare mein hum yahan sirf naam tak ruk rahe hain.

## Wahi Kaam Command se

Console mein click karna samajhne ke liye theek hai, par users ek baar nahi, baar baar banane hote hain. Isliye wahi kaam command se bhi karo. aws iam create-group --group-name Developers group banata hai. aws iam attach-group-policy mein group ka naam aur policy ka ARN do, jaise arn:aws:iam::aws:policy/AmazonEC2ReadOnlyAccess, to policy group par lag jaati hai. aws iam create-user --user-name asha-aws naya user banata hai, aur aws iam add-user-to-group use group mein daalta hai. aws iam list-groups-for-user --user-name asha-aws se tasalli kar lo. Ye chaar kadam hain jo aage Terraform ek hi document mein likh dega, aur wahi dikhayega ki kya badlega. Aur yaad rakho, ye commands tabhi chalengi jab aapke apne user ko IAM ka haq ho, root ki keys se kabhi nahi.

## Lab: Group aur User Banao

Lab. IAM console mein ek group banao, Developers, aur usme AmazonEC2ReadOnlyAccess lagao. Phir ek user banao, jaise asha-aws, taaki Linux ki asha se alag dikhe, aur use group mein daalo. User ko console password do aur MFA lagao. Ab ek private window mein account alias wale URL se asha ke naam se sign in karo. EC2 ke page par jao. Aap instances dekh sakte ho, par launch ya terminate karne par "not authorized" aayega. Yahi authorization ka asli maza hai. Account ID aur alias dono kisi se bina soche share mat karo, aur root se wapas isi tarah kaam karna band kar do.

Is session ka ticket, ATITHI-009. Mrs. Mehta kehti hain: "Sirf meri team andar aaye, har banda sirf wahi dekhe jo uska kaam hai, aur koi chaabi leak ho jaye to uska asar turant band ho." Done when: policy group par lagi ho, bucket ki policy exact ho, Deny hamesha jeete, role ka trust policy galat user ko mana kare, server bina kisi stored key ke S3 padhe, aur ek key ko Inactive karne par kuch second baad InvalidClientTokenId aaye. Ant mein handover note likhna aur saaf likhna ki emulator permissions enforce nahi karta.

## Recap aur Bridge

Recap: authentication aur authorization alag hain, Linux users aur IAM users alag hain, aur policy group par lagti hai. Ab policy andar se kaisi dikhti hai, aur kam se kam haq wali policy kaise likhte hain.

---

# EPISODE 2: Policy ka JSON

## Ek Line ka Farq

Do policies ek jaisi dikhti hain. Ek mein Resource ki jagah sirf ek sitara, "*", yaani sab kuch. Doosri mein ek khaas bucket ka naam. Pehli account ke saare buckets khol deti hai, doosri sirf ek. Ek line ka ye farq ek badi security incident aur ek surakshit system ke beech ka farq ho sakta hai. Aaj hum policy padhna seekhte hain.

## Policy ke Chaar Hisse

Policy ek JSON document hai, jisme Statement ki ek list hoti hai. Har statement mein chaar cheezein. Effect: Allow ya Deny. Action: kaun si API calls, jaise s3:GetObject. Resource: kis cheez par, ARN naam se, jaise arn:aws:s3:::my-test-bucket/*. Aur Condition, jo zaroori nahi hai, jaise sirf kisi IP se ya sirf MFA ke saath. Policy ko ek vakya mein padho: "Is Effect ke saath, ye Actions, in Resources par, is Condition mein." Is tarah padhoge to koi bhi policy samajh aa jaati hai. Ek aur chhoti baat: upar ek Version line hoti hai, 2012-10-17, jo hamesha wahi rakhi jaati hai.

## Faisla Kaise Hota Hai: Deny Sabse Upar

AWS ka faisla ek tay kram mein hota hai. Pehle sab kuch by default deny hai. Agar koi policy explicit Allow deti hai, to access milta hai. Par agar kahin bhi explicit Deny likha hai, to wo sabse upar aata hai, chahe kitni bhi Allow ho. Isliye Deny bahut shaktishali hai, aur use soch samajh kar use karo. User ki apni policies aur group ki policies, sab milakar user ki kul permission banati hain. Do aur parat baad mein milengi. Permissions boundary: ek seema jo bataati hai ki kisi user ko zyada se zyada kya mil sakta hai, chahe use kuch bhi diya jaye. Aur ek company ke bahut saare accounts par ek upar wali rok, jise service control policy kehte hain. Abhi sirf naam yaad rakho.

## Policy ke Do Qism: Kisko aur Kispar

Ab tak policy user ya group par lagi: wo identity-based policy hai. Kuch cheezon par policy khud us resource par bhi lag sakti hai, jaise ek bucket par. Use resource-based policy kehte hain, aur usme ek aur line hoti hai: Principal, yaani kisko. S3 bucket policy iska udaharan hai, jisse hum S3 ke session mein milenge. Aur agar aapko kuch sirf tab allow karna ho jab MFA lagi ho, to Condition mein aws:MultiFactorAuthPresent ko true maango. Jaise sirf wo user instance band kar sake jisne MFA ke saath login kiya ho. Condition hi wo jagah hai jahan policy sakht ya dheeli banti hai.

## Access Denied Aaye to: Kaun Rok Raha Hai?

Sabse aam IAM ka sawaal: "mujhe Access Denied kyun mil raha hai?" Panch shak karo. Pehla, user ya group ki policy mein wo action likha hi nahi. Doosra, kahin ek explicit Deny likha hai, jo sabse upar aata hai. Teesra, permissions boundary ya company ki upar wali rok, jise service control policy kehte hain, wo seema laga rahi hai. Chautha, resource ki apni policy, jaise bucket policy, kisi aur ko hi allow kar rahi hai. Paanchwa, Condition: jaise MFA wali shart poori nahi hui. Kuch services error ke saath ek lamba encoded message deti hain, use aws sts decode-authorization-message se padha ja sakta hai, aur wo batata hai ki kaun si policy ne rok. Aur CloudTrail mein wahi call errorCode: AccessDenied ke saath likhi milti hai. Pehle yaad karo kaun sa action aur kaun sa resource, phir un panch jagah mein se ek ek ko dekho.

## Lab: Least-Privilege Bucket Policy

Lab. Ek test bucket ke liye ek policy likho:

Bucket ka asli naam apna daalo, aur isse Developers group ya asha-aws se jodo. Phir IAM Policy Simulator kholo, user ya group chuno, aur s3:GetObject test karo, wo allowed hona chahiye. Ab s3:DeleteObject test karo, wo deny hona chahiye, kyunki policy mein likha hi nahi. Dhyaan do: bucket aur uske andar ki cheezon ke ARN alag hote hain, isliye dono likhe gaye hain. Ek ko chhodoge to ya list nahi chalegi ya objects nahi khulenge.

## Recap aur Bridge

Recap: policy ka structure, faisla karne ka kram, aur kam se kam haq. Ab ek sawaal jo har application ke saamne aata hai: EC2 par chal rahe app ko AWS ki kisi service tak pahunchna ho, to credentials kahan rakhe? Jawab: role. Kahaani mein agla kadam: hall ka duty badge, aur ek chaabi jo galti se public notice board par chhoot gayi.

---

# EPISODE 3: Roles

## Chaabi jo Notice Board par Chhoot Gayi (sirf kahaani)

Atithi ke ek staff member ne landlord ke office ki chaabi ka code likh kar galti se public notice board par laga diya. Kuch hi minute mein anjaan logon ne code utha liya, aur Atithi ke account par door door ke shehron mein saikdon halls book hone lage. Is problem ka sahi hal chaabi ko chhupana nahi, chaabi ko hata dena hai. Hall ko ek duty badge pehna do. Landlord ka badge desk hall ko ek chhote samay ka pass deta hai, jo kuch ghante mein khatm ho jaata hai aur apne aap naya ban jaata hai. Na kahin likha hua code, na kisi daraaz mein chaabi. Badge ki do pattiyan hain: kaun ise pehen sakta hai, aur pehen kar kya kar sakta hai. Aur pass kahan milta hai? Hall ke andar wale info board par, jo Session 8 mein dekha tha. Ab asli naam.

## Ab Asli Naam: Role, STS aur Temporary Credentials

Asli zindagi mein ye aise hota hai: ek developer ne access key seedhi code mein likh di aur git push kar diya. Kuch hi minute mein bots ne wo keys public repository mein dhoondh li. Session 16B mein dekhenge ki ek baar Git history mein gaya secret wapas nahi aata. Duty badge IAM role hai, aur badge desk AWS STS, Security Token Service. EC2 instance par role lagao, to uske andar chalti application ko AWS khud temporary credentials deta hai. Wo kuch ghante mein khatm ho jaati hain aur apne aap badalti rehti hain. Na code mein key, na kisi file mein. Role ke do hisse hain. Trust policy: kaun ise assume kar sakta hai, jaise EC2 service. Permissions policy: assume karke kya kar sakta hai. EC2 ke saath role ek wrapper mein aata hai, jise instance profile kehte hain. Console ye khud bana deta hai, par CLI aur Terraform mein aap use alag dekhoge. Aur credentials instance ko Session 8 ke metadata address se milti hain.

## Roles Kahan Kaam Aate Hain

Teen aam jagah. Ek, EC2 ya container par chalti application ko doosri service tak pahunchana, jaise bucket tak. Do, ek Lambda function ko kisi service ka access dena. Teen, ek AWS account se doosre account mein surakshit tareeke se jaana: ek taraf trust, doosri taraf permission. Aur ek chautha, jo Jenkins aur GitHub ke sessions mein aayega: jab CI/CD pipeline AWS tak pahunchta hai, to bhi lambe samay ki key ki jagah role aur temporary credentials ka use aaj ka behtar tareeka hai.

## Role Haath se Assume Karke Dekho

Role assume karne ka kaam ek command bhi karti hai: aws sts assume-role aur role ka ARN. Jawab mein teen cheezein aati hain: access key, secret key aur ek session token, aur ek expiry ka samay. Teeno ek saath chalte hain, aur expiry ke baad bekaar. Ek kaam ki baat: jab key kisi ke haath lag bhi jaaye, to wo ghante bhar mein khatm ho jaati hai, jabki IAM user ki lambi key tab tak chalti hai jab tak aap use band na karo. Yahi role ki sabse badi taakat hai. Isko aap pehle IAM user se try karo, jab user ko us role par assume karne ki ijaazat ho.

## Lab: EC2 Role se Bucket Padho

Lab. IAM mein ek role banao. Trusted entity: EC2. Policy: AmazonS3ReadOnlyAccess. Naam ec2-s3-read. Ab Session 8 jaisa ek instance launch karo, aur Actions, Security, Modify IAM role se ye role lagao. Instance mein SSH karo. Agar AWS CLI nahi hai to install karo. aws sts get-caller-identity chalao, aur jawab mein assumed-role/ec2-s3-read dikhega, yaani aapne role assume kiya hai. Phir aws s3 ls, buckets ki list aa jaati hai. Dhyaan do: ek bhi baar aws configure nahi chalaya, aur access mil raha hai. Ye hai keyless access. Lab ke baad instance ko terminate karo, aur role ko tabhi hatao jab use kuch nahi use kar raha ho.

## Recap aur Bridge

Recap: role, temporary credentials, trust aur permissions policy ke do hisse. Ab access keys ki safai: jo keys abhi bhi rakhni padti hain, unke saath kya karein, aur agar keys leak ho jayein to pehle kya karein.

---

# EPISODE 4: Access Keys ki Safai

## Ek Raat ki Galti

Subah uthe, billing alert dekha, aur account mein anjaane instances door door ke Regions mein chal rahe hain. Access key leak ho gayi thi. Is waqt ghabrane ki jagah ek plan chahiye, aur wo plan pehle se likha hona chahiye. Aaj hum access keys ki safai ki aadatein seekhte hain, aur ek leak response checklist banate hain.

## Safai ki Checklist

Checklist. Har insaan par MFA, aur root ka roz ka istemaal nahi. Har user ko kam se kam permission. Jahan ho sake, keys ki jagah roles. Jo access keys ab bhi chahiye, unhe regular rotate karo aur jo use nahi hoti, hata do. Console mein har key ke saamne "Last used" dikhta hai, usse purani keys pakdi jaati hain. IAM Access Analyzer jaisa tool bata deta hai ki kaun si cheezein bahar ke logon ke liye khuli hain. Aur budget alert, jo Session 8 mein lagaya tha, aksar sabse pehle batata hai. Security ek baar ka kaam nahi, ek aadat hai.

## Leak Response: Pehle Rok, Phir Dhoondh

Agar keys leak ho jaayein, to ek hi kram yaad rakho. Ek: turant us key ko deactivate karo. Delete baad mein, pehle band karo, taaki saboot na jaaye. Do: CloudTrail logs mein dekho ki us key ne kya kya kiya, kaun si Region mein. CloudTrail AWS ka wo log hai jisme account ki har API call likhi jaati hai. Teen: jo anjaane instances, users aur keys bane, unhe hatao. Chaar: naya role ya, na ho sake to, nayi key banao. Paanch: code se aur git history se purani key ke saare nishaan hatao, aur sab se zaroori, maan lo ki wo key hamesha ke liye public ho chuki hai, isliye use delete hi kar do. Chhe: likho ki kya hua aur kaise bachenge. Ye kram isliye hai ki sabse pehle nuksaan rokna zaroori hai. Kabhi kabhi AWS khud bhi ek quarantine policy laga deta hai jab use pata chalta hai ki key public jagah par aa gayi, par us par bharosa mat karo.

## Purani Chaabiyan Dhoondhna

Purani aur bhoole hue keys dhoondhne ke liye ek report hai. aws iam generate-credential-report ek report banata hai, aur aws iam get-credential-report use laata hai. Ye report ek base64 text mein aati hai, isliye --query Content --output text ke baad base64 -d lagao, aur ek CSV table milti hai. Usme har user ke saamne dikhta hai ki password aur keys kab aakhri baar use hui. Kisi user ki key ek mahine se zyada use nahi hui? Wo candidate hai deactivate karne ki. Ek user ki keys aws iam list-access-keys --user-name asha-aws se dikhti hain, aur aws iam get-access-key-last-used batata hai ki ek key ka aakhri use kab hua. Ye pichhle session ki Python wali report jaisa kaam hai: ek chhota loop likh kar roz ye report padhna sambhav hai.

## Lab: Key Banao, Test Karo, Band Karo

Lab. Ek test IAM user ke liye access key banao, aur CLI mein ek alag profile leaktest mein daalo. aws sts get-caller-identity --profile leaktest chalao, sab theek. Ab console mein us key ko Inactive karo, aur wahi command dobara chalao. Error aayega: InvalidClientTokenId. Aapne abhi leak response ka pehla kadam practice kiya. Phir key, user aur profile teeno delete kar do. ~/.aws/credentials mein se leaktest ke lines bhi hata do. Aur ek sawal apne aap se: Atithi ki is lab ke saath, kya koi key kisi file, kisi history ya kisi screenshot mein reh gayi? Test ke baad safai ki aadat hamesha rakhni hai.

## Recap aur Bridge

Recap: access keys ki safai aur leak response. Ab account surakshit hai aur kaun kya kar sakta hai ye tay hai. Agle session mein hum wapas EC2 par aate hain: EBS volumes, snapshots, Elastic IP, apni AMI, aur Auto Scaling. Kahaani mein agla kadam: hall ke saath storeroom, uski photograph, set-up hall ki photocopy, aur festival season mein extra halls.
