# ✍️ 02: SCRIPT — SESSION-12: Amazon S3
### *DevOps with AI: Build, Ship, Fix — Original Hinglish Script (Faceless Production Edition)*
*Rules (technical-first, 2026-12-11): open each episode on a real problem; problem → command or screen → read the result → next step; hands-on lab in every episode; binge bridge. No story or decoder scenes, no analogy beside commands. Results come from the runs recorded in `03_lab_guide.md` (real S3 and CloudFront in ap-south-1 for private-by-default, sync, versioning, lifecycle, the HTTPS-only rule, expiring links and CloudFront with OAC; an emulator for some command listings). Console screens, an EC2 role reading a bucket, KMS, replication, custom domain, certificate and S3 website hosting were not tested.*

## 🎯 Production Metadata
- **Script ID:** `DEVOPS-S12`
- **Focus:** Object storage (bucket, object, key, prefix), durability vs availability vs backup, storage classes, lifecycle rules, versioning and delete markers, Block Public Access, bucket policies, encryption, presigned URLs, instance roles, static website hosting, CloudFront with Origin Access Control, cache invalidation
- **Builds on:** Session 09 (IAM policies, roles, instance profile), Session 10 (EBS and snapshots), Session 11 (the site behind a load balancer)
- **Lab project:** the booking site moves its room photos and brochure page into an S3 bucket, with CloudFront in front.
- **Cost rule:** S3 charges for storage, requests and data out; CloudFront for data out and requests. Check the live pricing page. Every lab ends with deleting what was created, including old object versions.
- **Episodes:**
  - Episode 1: S3: Bucket, Object aur Key
  - Episode 2: Storage Classes, Lifecycle aur Versioning
  - Episode 3: Access Control: Private Rakho
  - Episode 4: Static Website aur CloudFront

---

# 📺 EPISODE 1: S3: Bucket, Object aur Key

### [00:00 – 00:20] Scene 1: Photos Ek Server par Atki Hain
**[VISUAL: Two instances behind a load balancer; a photo loads on one refresh and is missing on the next; `df -h` almost full.]**

**(Voiceover):**
Ek refresh par photo dikhti hai, doosre par gayab. Wajah: upload ek instance ki disk par gaya, aur load balancer ne agli request doosre par bhej di. Upar se disk bhar rahi hai. Files ko server se bahar rakhna padega.

### [00:20 – 00:55] Scene 2: Bucket, Object aur Key
**[VISUAL: A bucket name; a key `rooms/101/front.jpg` with the prefix highlighted.]**

**(Voiceover):**
Amazon S3, Simple Storage Service, object storage hai. Teen shabd. Bucket: jiska naam bahut saare AWS accounts mein se sirf ek ka ho sakta hai. Object: file ka data aur uska metadata. Key: object ka poora naam, jaise `rooms/101/front.jpg`. Ye slash asli folder nahi hain. Poora naam ek key hai, aur `rooms/101/` uska shuruaati hissa, yaani prefix. Console prefix ko folder ki tarah dikhata hai.

### [00:55 – 01:35] Scene 3: Disk Nahi, Object Store
**[VISUAL: Disk: edit one line and save. S3: upload a whole new object with the same key.]**

**(Voiceover):**
Disk par aap file ki ek line badal sakte ho. S3 mein poora object naya upload hota hai aur purane ki jagah leta hai. Ek PUT mein paanch GB tak; usse bada multipart upload se tukdon mein, jo AWS CLI khud karta hai. Ek object pachaas TB tak ho sakta hai. Isliye database ki files yahan nahi rakhte; wahan EBS. S3 un cheezon ke liye hai jo ek baar likhi aur baar baar padhi jaati hain.

### [01:35 – 02:10] Scene 4: Durability, Availability aur Backup
**[VISUAL: An object copied across three AZs; three labels: durability, availability, backup.]**

**(Voiceover):**
Teen alag sawaal. Durability: object khoyega to nahi? S3 Standard kam se kam teen AZs mein copies rakhta hai aur gyarah nau ki durability ke liye design hua hai. Availability: abhi jawab de raha hai? Backup: galti se delete kiya to wapas aayega? Pehle do S3 sambhalta hai. Teesra aapko chalu karna padta hai, versioning se. Delete ki hui file ko durability wapas nahi laati.

### [02:10 – 02:35] Scene 5: Teen Tarah ka Kharcha
**[VISUAL: Storage, requests, data out.]**

**(Voiceover):**
Bill ke teen mukhya hisse: kitna data rakha, kitni PUT aur GET requests, aur kitna data bahar internet par gaya. Data andar laana aam taur par free hai. Popular video ho to data out sabse bada hissa ban sakta hai. Rates badalte hain, pricing page dekho.

### [02:35 – 05:05] Scene 6: Lab: Pehla Bucket
**[VISUAL: Terminal.]**
```text
$ B=atithi-s12-<apna-random>
$ aws s3 mb s3://$B
$ echo "room 101" > front.txt
$ aws s3 cp front.txt s3://$B/rooms/101/front.txt
$ aws s3 ls s3://$B/
                           PRE rooms/
$ aws s3 sync ./photos s3://$B/rooms/ --delete --dryrun
(dryrun) delete: s3://.../rooms/101/front.txt
$ curl -s -o /dev/null -w '%{http_code}\n' https://$B.s3.ap-south-1.amazonaws.com/rooms/101/front.txt
403
```

**(Voiceover):**
Is session ka ticket, ATITHI-012. Mrs. Mehta kehti hain: "Photos safe rakho, galti se delete ho to wapas milein, aur brochure sabko dikhe par photos wali storage khuli na ho." Done when: bina signature ke 403, delete hui file wapas aaye, link expire ho, aur brochure sirf CloudFront se khule.

Lab. Bucket banao, ek file daalo aur list karo. `PRE` yaani prefix. Ab kuch photos wala folder banao aur `sync` ko `--delete` aur `--dryrun` ke saath chalao. Dekho: wo `front.txt` ko delete karne wala hai, kyunki local folder mein wo nahi. Hamare real run mein bina dry run wo file sach mein gayi. Pehle hamesha dry run. Aakhir mein bina signature object maango: `403`. Naya bucket private hota hai.

### [05:05 – 05:25] Scene 7: Recap aur Bridge
**[VISUAL: A card: "key, not folder · whole object replaced · durability ≠ backup · dryrun before --delete". Then a monthly bill growing.]**

**(Voiceover):**
Recap: bucket, object, key, aur private by default. Ab teen saal purane logs, jinhe koi nahi kholta, har mahine poora paisa le rahe hain. Aur delete ka undo abhi on nahi hai. Agle episode mein dono.

---

# 📺 EPISODE 2: Storage Classes, Lifecycle aur Versioning

### [00:00 – 00:15] Scene 1: Purana Data, Naya Bill
**[VISUAL: Three years of logs, all in Standard; the bill line rising.]**

**(Voiceover):**
Teen saal ke logs aur invoices, sab S3 Standard mein. Saal mein ek baar audit mein khulte hain, par daam roz wale data ka lagta hai.

### [00:15 – 00:50] Scene 2: Storage Classes
**[VISUAL: A ladder: Standard, Standard-IA, One Zone-IA, Glacier Instant, Glacier Flexible, Deep Archive; storage price down, retrieval effort up.]**

**(Voiceover):**
Standard roz ke data ke liye. Standard-IA kam padhe jaane wale data ke liye: rakhna sasta, padhne par fee. One Zone-IA aur sasta, par ek hi AZ mein, to wahi data rakho jo dobara ban sake. Glacier archive ke liye: Instant Retrieval turant deta hai, Flexible Retrieval minute se ghante leta hai, Deep Archive sabse sasta aur sabse dheema. Key wahi rehti hai, sirf class badalti hai.

### [00:50 – 01:20] Scene 3: Intelligent-Tiering aur Chhupe Kharche
**[VISUAL: Objects moving between tiers; tags: minimum days, retrieval fee, small objects.]**

**(Voiceover):**
Access ka andaaza na ho to Intelligent-Tiering: S3 khud object ko tiers mein le jaata hai, bina retrieval fee, thodi monitoring fee ke saath. Thandi classes mein teen baatein: minimum storage days, to jaldi delete karne par bhi paisa; retrieval fee; aur chhoti files, jinka hisaab ulta pad sakta hai. Lakhon chhote objects archive karne se pehle calculator chalao.

### [01:20 – 01:50] Scene 4: Lifecycle Rules
**[VISUAL: `invoices/`: day 30 → Standard-IA, day 90 → Glacier, day 365 expire; `tmp/` expires in 7 days; abort incomplete multipart uploads.]**

**(Voiceover):**
Lifecycle rule S3 ko likha hua niyam hai: prefix ya tag chuno, aur likho ki kitne din baad kis class mein, aur kab delete. Adhoore multipart uploads hatane ka rule bhi lagao; wo list mein nahi dikhte par paisa lete hain. Hamare real bucket ne bataya ki default mein 128 KB se chhote objects sasti class mein move nahi hote.

### [01:50 – 02:20] Scene 5: Versioning: Undo
**[VISUAL: Versions v1, v2; a delete marker on top; removing it brings v2 back.]**

**(Voiceover):**
Versioning on ho to overwrite naya version banata hai aur purana rehta hai. Normal delete object ko mitata nahi, upar ek delete marker lagata hai, isliye wo list se gayab dikhta hai. Marker hatao, object wapas. Par version ID dekar delete kiya to wo version gaya. Har purana version paisa leta hai, to lifecycle mein purane versions ki expiry bhi likho.

### [02:20 – 04:50] Scene 6: Lab: Delete Karo aur Wapas Lao
**[VISUAL: Terminal.]**
```text
$ aws s3api put-bucket-versioning --bucket $B --versioning-configuration Status=Enabled
$ echo v1 > note.txt; aws s3 cp note.txt s3://$B/
$ echo v2 > note.txt; aws s3 cp note.txt s3://$B/
$ aws s3 rm s3://$B/note.txt
$ M=$(aws s3api list-object-versions --bucket $B --prefix note.txt \
    --query 'DeleteMarkers[0].VersionId' --output text)
$ aws s3api delete-object --bucket $B --key note.txt --version-id $M
$ aws s3 cp s3://$B/note.txt -
v2
$ aws s3api put-bucket-lifecycle-configuration --bucket $B \
    --lifecycle-configuration file://lifecycle.json
```

**(Voiceover):**
Lab. Versioning on karo, `note.txt` do baar upload karo, aur delete karo. `ls` kuch nahi dikhayega. Par `list-object-versions` mein do versions aur ek delete marker hain. Marker ki ID se use delete karo, aur file wapas, `v2`. Phir lab files wala lifecycle rule lagao: `rooms/` tees din baad Standard-IA, purane versions saath din baad khatam. Rule save hua, ye aap padh sakte ho; transition dekhne ke liye asli din guzarne padenge.

### [04:50 – 05:00] Scene 7: Recap aur Bridge
**[VISUAL: A card: "class by access · lifecycle by prefix · delete marker = undo · expire old versions". Then a news-style data leak headline.]**

**(Voiceover):**
Recap: storage classes, lifecycle aur versioning. Ab S3 ki sabse mehngi galti: bucket sabke liye khul jaana. Agle episode mein.

---

# 📺 EPISODE 3: Access Control

### [00:00 – 00:20] Scene 1: Ek Tick aur Data Public
**[VISUAL: A bucket policy with `"Principal": "*"`; a stranger downloads a file.]**

**(Voiceover):**
Kisi ne ek photo dikhane ke liye bucket policy mein `Principal` sitara likh diya. Ab poori duniya padh sakti hai. Koi hack nahi hua, bas setting. Aaj dekhte hain ise rokna aur private file surakshit dikhana.

### [00:20 – 01:05] Scene 2: Block Public Access aur Faisla
**[VISUAL: Four Block Public Access settings, all on; a decision flow: explicit Deny → Block Public Access → Allow.]**

**(Voiceover):**
Block Public Access sabse upar ka rok hai, account aur bucket dono par. On ho to public wali policy ya ACL asar nahi kar pati. Naye bucket par chaaron on hote hain; band mat karo. Permission do jagah se aati hai: IAM policy, user ya role par, aur bucket policy, bucket par. Explicit Deny hamesha jeetta hai. Apne account mein dono mein se ek ka Allow kaafi hai; doosre account ke liye dono taraf chahiye. ACLs purana tareeka hai aur naye buckets mein band hote hain; band rehne do.

### [01:05 – 01:35] Scene 3: Bucket Policy Padho
**[VISUAL: The HTTPS-only policy.]**
```json
{"Version":"2012-10-17","Statement":[{
  "Effect":"Deny","Principal":"*","Action":"s3:*",
  "Resource":["arn:aws:s3:::BUCKET","arn:aws:s3:::BUCKET/*"],
  "Condition":{"Bool":{"aws:SecureTransport":"false"}}}]}
```

**(Voiceover):**
Session 9 wali policy, ek naye hisse ke saath: Principal, yaani kis par laagu. Ye wali kehti hai: koi bhi ho, HTTPS ke bina aaye to har S3 action mana. Do ARN dekho: bucket khud, aur `/*` yaani uske objects. Sitara Deny mein dar ki baat nahi; khatra `Allow` ke saath sitara hai.

### [01:35 – 02:10] Scene 4: Encryption aur Logs
**[VISUAL: SSE-S3, SSE-KMS, client-side; access logs and CloudTrail data events.]**

**(Voiceover):**
Naye objects default mein SSE-S3 se encrypt hote hain; hamare real bucket par `AES256` dikha. Key par apna control aur uske istemaal ka record chahiye to SSE-KMS. Ya upload se pehle khud encrypt karo. Ye rakhe hue data ke liye hai; raaste ke liye HTTPS. Kisne kya maanga, ye jaanna ho to server access logs ya CloudTrail data events chalu karne padte hain.

### [02:10 – 02:50] Scene 5: Private File Dikhana
**[VISUAL: A presigned URL with expiry; an EC2 instance with a role.]**

**(Voiceover):**
Dikhane ke liye bucket public mat karo. Kisi insaan ko ek file deni ho to presigned URL: signature aur expiry wala link. Link banane wale ki permission se chalta hai, aur jiske haath lage wo khol sakta hai, to chhota samay rakho. Application ko chahiye to instance profile wala role, sirf zaroori prefix par `s3:GetObject` aur `s3:PutObject`. Server par koi access key nahi. Role wala hissa humne is bucket par test nahi kiya.

### [02:50 – 05:20] Scene 6: Lab: Link Expire Karo
**[VISUAL: Terminal.]**
```text
$ aws s3 presign s3://$B/rooms/101/front.txt --expires-in 300
https://...X-Amz-Expires=300&X-Amz-Signature=...
$ aws s3api put-bucket-policy --bucket $B --policy file://https-only.json
# signed link over https  → 200
# wahi link http par      → AccessDenied
# 3 second ka link, 6 second baad:
AccessDenied ... Request has expired
```

**(Voiceover):**
Lab. Paanch minute ka presigned link banao aur browser mein kholo. Phir HTTPS-only policy lagao, apne bucket ke naam ke saath. Ab usi signed link ko `https` se `http` karke kholo: hamare run mein https par `200`, http par `AccessDenied`. Phir teen second ka link banao aur chhe second baad kholo: `Request has expired`. Signed link ko password samjho: screen recording ya chat mein poora mat dikhao.

### [05:20 – 05:30] Scene 7: Recap aur Bridge
**[VISUAL: A card: "Block Public Access on · Deny wins · two ARNs · presigned or role". Then a brochure page.]**

**(Voiceover):**
Recap: rok, policy, encryption aur surakshit sharing. Ab brochure to sabko dikhana hai. Bucket private rakh kar website kaise? Agle episode mein.

---

# 📺 EPISODE 4: Static Website aur CloudFront

### [00:00 – 00:10] Scene 1: Sabko Dikhana Hai, Bucket Nahi Kholna
**[VISUAL: A brochure page; a bucket with Block Public Access on.]**

**(Voiceover):**
Brochure ek page hai: photos aur "Book now" button. Iske liye server chalana bekaar hai. Par bucket public karna bhi nahi hai.

### [00:10 – 00:35] Scene 2: S3 Website Hosting aur uski Seema
**[VISUAL: Static website hosting settings: index and error document; "HTTP only", "needs public objects".]**

**(Voiceover):**
S3 mein static website hosting hai: index document `index.html`, error document, aur ek website endpoint. Do seemaayein: endpoint sirf HTTP deta hai, aur objects public padhne layak chahiye. Isliye behtar tareeka: bucket private, aage CloudFront. Website hosting wala raasta humne public karke test nahi kiya.

### [00:35 – 01:10] Scene 3: CloudFront aur OAC
**[VISUAL: User → edge location → private bucket; the bucket policy naming `cloudfront.amazonaws.com` and one distribution.]**

**(Voiceover):**
CloudFront AWS ka CDN hai: user ke paas wali edge location se content deta hai, aur copy na ho to origin, yaani bucket, se laata hai. Private bucket padhne ke liye Origin Access Control, OAC. CloudFront request sign karta hai, aur bucket policy sirf CloudFront service ko, aur `AWS:SourceArn` se sirf aapki distribution ko, padhne deti hai. OAC ke saath origin "S3 bucket" chuno, website endpoint nahi.

### [01:10 – 01:30] Scene 4: HTTPS aur Apna Domain
**[VISUAL: `dxxxx.cloudfront.net` with a padlock; an ACM certificate in us-east-1; an alias record.]**

**(Voiceover):**
`dxxxx.cloudfront.net` par HTTPS bina kuch kharide milta hai. Apna domain chahiye to ACM certificate us-east-1 Region mein banao, distribution mein alternate domain name likho, aur DNS record us par point karo. Domain wala hissa humne test nahi kiya.

### [01:30 – 01:55] Scene 5: Purani Copy aur Achanak 403
**[VISUAL: Old page still showing; `create-invalidation`; a missing page returning 403.]**
```text
$ aws cloudfront create-invalidation --distribution-id <ID> --paths "/*"
```

**(Voiceover):**
Naya page upload kiya par purana dikh raha hai: edge ki cache. Ya TTL khatam hone do, ya invalidation chalao. Behtar aadat: file ke naam mein version, jaise `app.3f2a.js`. Aur jo page hai hi nahi, uske liye 404 nahi, `403` aayega, kyunki OAC ko list ki ijaazat nahi di.

### [01:55 – 04:25] Scene 6: Lab: Brochure Deploy aur Safai
**[VISUAL: Upload to `site/`; create the distribution with OAC; paste the bucket policy; test URLs; disable and delete.]**
```text
$ aws s3 sync ./site s3://$B/site/ --dryrun
$ aws s3 sync ./site s3://$B/site/
# CloudFront URL            → 200
# CloudFront, missing page  → 403
# http:// CloudFront URL    → 301 (https par)
# seedha S3 object address  → 403
$ aws cloudfront delete-distribution --id <ID> --if-match <ETAG>
An error occurred (DistributionNotDisabled) ...
```

**(Voiceover):**
Lab. Ek `index.html` `site/` prefix mein upload karo. Distribution banao: origin aapka bucket, origin path `/site`, naya OAC, default root object `index.html`, HTTP se HTTPS redirect. Console jo bucket policy de, use bucket par lagao. Hamare run mein lagbhag teen minute mein `Deployed` hua. Chaar jaanch karo: page `200`, gayab page `403`, `http` se redirect, aur seedha S3 address band.

Safai: distribution pehle disable karo, kuch minute ruko, phir delete; OAC alag se delete hota hai. Bucket mein versioning on hai, to `rb --force` kaafi nahi: purane versions aur delete markers bhi hatane padte hain, lab files mein script hai. Bucket ka naam do baar padho, ye wapas nahi aata.

### [04:25 – 04:45] Scene 7: Recap aur Bridge
**[VISUAL: A card: "private bucket + CloudFront + OAC · invalidate or version names · disable, then delete · empty all versions". Then two users booking the same room.]**

**(Voiceover):**
Recap: files ka ghar S3, aur private bucket se tez, surakshit website. Par booking, kaunsa room kis guest ka, objects mein nahi chalegi; do log ek hi room book na karein, iske liye database chahiye. Agla session: RDS.

---

# 📎 Student handout: Session 12 cheat sheet
*Not spoken. Shown on screen at the end, or given as a download.*

| Cheez | Yaad rakho |
|---|---|
| Bucket, object, key | Unique naam; data + metadata; slash folder nahi, prefix |
| Limits | Ek PUT 5 GB tak; object 50 TB tak (multipart) |
| Teen sawaal | Durability ≠ availability ≠ backup |
| Bill | Storage + requests + data out |
| Classes | Standard, Standard-IA, One Zone-IA, Intelligent-Tiering, Glacier IR / FR / Deep Archive |
| Chhupe kharche | Minimum days, retrieval fee, chhoti files |
| Lifecycle | Transition aur expire; adhoore multipart hatao; <128 KB default mein move nahi |
| Versioning | Delete = delete marker; version ID delete = hamesha ke liye |
| `sync --delete` | Pehle `--dryrun` |
| Access | Block Public Access on; Deny jeetta hai; `bucket` aur `bucket/*` alag ARN |
| Encryption | SSE-S3 default; SSE-KMS control ke liye; HTTPS policy se |
| Sharing | Presigned URL ya IAM role, public nahi |
| Website | S3 endpoint HTTP only; private bucket + CloudFront + OAC |
| CloudFront | ACM us-east-1; invalidation; missing page 403 |
| Safai | Distribution disable → delete → OAC; bucket ke saare versions → delete |
