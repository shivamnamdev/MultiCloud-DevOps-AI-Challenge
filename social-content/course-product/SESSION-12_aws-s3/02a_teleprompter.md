# 🎙️ 02a: TELEPROMPTER / READ-ALOUD SCRIPT: SESSION-12_aws-s3

*Extracted word-for-word from `02_script.md` by `tools/teleprompter/extract.py` (voiceover prose only; [VISUAL] directives, code fences and metadata removed; markdown stripped). If you edit spoken text, edit the script first, then re-run extraction. `teleprompter/` videos are built from this file.*

**Spoken words:** ~1,583 · **Episodes:** 4

---

# EPISODE 1: S3: Bucket, Object aur Key

## Photos Ek Server par Atki Hain

Ek refresh par photo dikhti hai, doosre par gayab. Wajah: upload ek instance ki disk par gaya, aur load balancer ne agli request doosre par bhej di. Upar se disk bhar rahi hai. Files ko server se bahar rakhna padega.

## Bucket, Object aur Key

Amazon S3, Simple Storage Service, object storage hai. Teen shabd. Bucket: jiska naam bahut saare AWS accounts mein se sirf ek ka ho sakta hai. Object: file ka data aur uska metadata. Key: object ka poora naam, jaise rooms/101/front.jpg. Ye slash asli folder nahi hain. Poora naam ek key hai, aur rooms/101/ uska shuruaati hissa, yaani prefix. Console prefix ko folder ki tarah dikhata hai.

## Disk Nahi, Object Store

Disk par aap file ki ek line badal sakte ho. S3 mein poora object naya upload hota hai aur purane ki jagah leta hai. Ek PUT mein paanch GB tak; usse bada multipart upload se tukdon mein, jo AWS CLI khud karta hai. Ek object pachaas TB tak ho sakta hai. Isliye database ki files yahan nahi rakhte; wahan EBS. S3 un cheezon ke liye hai jo ek baar likhi aur baar baar padhi jaati hain.

## Durability, Availability aur Backup

Teen alag sawaal. Durability: object khoyega to nahi? S3 Standard kam se kam teen AZs mein copies rakhta hai aur gyarah nau ki durability ke liye design hua hai. Availability: abhi jawab de raha hai? Backup: galti se delete kiya to wapas aayega? Pehle do S3 sambhalta hai. Teesra aapko chalu karna padta hai, versioning se. Delete ki hui file ko durability wapas nahi laati.

## Teen Tarah ka Kharcha

Bill ke teen mukhya hisse: kitna data rakha, kitni PUT aur GET requests, aur kitna data bahar internet par gaya. Data andar laana aam taur par free hai. Popular video ho to data out sabse bada hissa ban sakta hai. Rates badalte hain, pricing page dekho.

## Lab: Pehla Bucket

Is session ka ticket, ATITHI-012. Mrs. Mehta kehti hain: "Photos safe rakho, galti se delete ho to wapas milein, aur brochure sabko dikhe par photos wali storage khuli na ho." Done when: bina signature ke 403, delete hui file wapas aaye, link expire ho, aur brochure sirf CloudFront se khule.

Lab. Bucket banao, ek file daalo aur list karo. PRE yaani prefix. Ab kuch photos wala folder banao aur sync ko --delete aur --dryrun ke saath chalao. Dekho: wo front.txt ko delete karne wala hai, kyunki local folder mein wo nahi. Hamare real run mein bina dry run wo file sach mein gayi. Pehle hamesha dry run. Aakhir mein bina signature object maango: 403. Naya bucket private hota hai.

## Recap aur Bridge

Recap: bucket, object, key, aur private by default. Ab teen saal purane logs, jinhe koi nahi kholta, har mahine poora paisa le rahe hain. Aur delete ka undo abhi on nahi hai. Agle episode mein dono.

---

# EPISODE 2: Storage Classes, Lifecycle aur Versioning

## Purana Data, Naya Bill

Teen saal ke logs aur invoices, sab S3 Standard mein. Saal mein ek baar audit mein khulte hain, par daam roz wale data ka lagta hai.

## Storage Classes

Standard roz ke data ke liye. Standard-IA kam padhe jaane wale data ke liye: rakhna sasta, padhne par fee. One Zone-IA aur sasta, par ek hi AZ mein, to wahi data rakho jo dobara ban sake. Glacier archive ke liye: Instant Retrieval turant deta hai, Flexible Retrieval minute se ghante leta hai, Deep Archive sabse sasta aur sabse dheema. Key wahi rehti hai, sirf class badalti hai.

## Intelligent-Tiering aur Chhupe Kharche

Access ka andaaza na ho to Intelligent-Tiering: S3 khud object ko tiers mein le jaata hai, bina retrieval fee, thodi monitoring fee ke saath. Thandi classes mein teen baatein: minimum storage days, to jaldi delete karne par bhi paisa; retrieval fee; aur chhoti files, jinka hisaab ulta pad sakta hai. Lakhon chhote objects archive karne se pehle calculator chalao.

## Lifecycle Rules

Lifecycle rule S3 ko likha hua niyam hai: prefix ya tag chuno, aur likho ki kitne din baad kis class mein, aur kab delete. Adhoore multipart uploads hatane ka rule bhi lagao; wo list mein nahi dikhte par paisa lete hain. Hamare real bucket ne bataya ki default mein 128 KB se chhote objects sasti class mein move nahi hote.

## Versioning: Undo

Versioning on ho to overwrite naya version banata hai aur purana rehta hai. Normal delete object ko mitata nahi, upar ek delete marker lagata hai, isliye wo list se gayab dikhta hai. Marker hatao, object wapas. Par version ID dekar delete kiya to wo version gaya. Har purana version paisa leta hai, to lifecycle mein purane versions ki expiry bhi likho.

## Lab: Delete Karo aur Wapas Lao

Lab. Versioning on karo, note.txt do baar upload karo, aur delete karo. ls kuch nahi dikhayega. Par list-object-versions mein do versions aur ek delete marker hain. Marker ki ID se use delete karo, aur file wapas, v2. Phir lab files wala lifecycle rule lagao: rooms/ tees din baad Standard-IA, purane versions saath din baad khatam. Rule save hua, ye aap padh sakte ho; transition dekhne ke liye asli din guzarne padenge.

## Recap aur Bridge

Recap: storage classes, lifecycle aur versioning. Ab S3 ki sabse mehngi galti: bucket sabke liye khul jaana. Agle episode mein.

---

# EPISODE 3: Access Control

## Ek Tick aur Data Public

Kisi ne ek photo dikhane ke liye bucket policy mein Principal sitara likh diya. Ab poori duniya padh sakti hai. Koi hack nahi hua, bas setting. Aaj dekhte hain ise rokna aur private file surakshit dikhana.

## Block Public Access aur Faisla

Block Public Access sabse upar ka rok hai, account aur bucket dono par. On ho to public wali policy ya ACL asar nahi kar pati. Naye bucket par chaaron on hote hain; band mat karo. Permission do jagah se aati hai: IAM policy, user ya role par, aur bucket policy, bucket par. Explicit Deny hamesha jeetta hai. Apne account mein dono mein se ek ka Allow kaafi hai; doosre account ke liye dono taraf chahiye. ACLs purana tareeka hai aur naye buckets mein band hote hain; band rehne do.

## Bucket Policy Padho

Session 9 wali policy, ek naye hisse ke saath: Principal, yaani kis par laagu. Ye wali kehti hai: koi bhi ho, HTTPS ke bina aaye to har S3 action mana. Do ARN dekho: bucket khud, aur /* yaani uske objects. Sitara Deny mein dar ki baat nahi; khatra Allow ke saath sitara hai.

## Encryption aur Logs

Naye objects default mein SSE-S3 se encrypt hote hain; hamare real bucket par AES256 dikha. Key par apna control aur uske istemaal ka record chahiye to SSE-KMS. Ya upload se pehle khud encrypt karo. Ye rakhe hue data ke liye hai; raaste ke liye HTTPS. Kisne kya maanga, ye jaanna ho to server access logs ya CloudTrail data events chalu karne padte hain.

## Private File Dikhana

Dikhane ke liye bucket public mat karo. Kisi insaan ko ek file deni ho to presigned URL: signature aur expiry wala link. Link banane wale ki permission se chalta hai, aur jiske haath lage wo khol sakta hai, to chhota samay rakho. Application ko chahiye to instance profile wala role, sirf zaroori prefix par s3:GetObject aur s3:PutObject. Server par koi access key nahi. Role wala hissa humne is bucket par test nahi kiya.

## Lab: Link Expire Karo

Lab. Paanch minute ka presigned link banao aur browser mein kholo. Phir HTTPS-only policy lagao, apne bucket ke naam ke saath. Ab usi signed link ko https se http karke kholo: hamare run mein https par 200, http par AccessDenied. Phir teen second ka link banao aur chhe second baad kholo: Request has expired. Signed link ko password samjho: screen recording ya chat mein poora mat dikhao.

## Recap aur Bridge

Recap: rok, policy, encryption aur surakshit sharing. Ab brochure to sabko dikhana hai. Bucket private rakh kar website kaise? Agle episode mein.

---

# EPISODE 4: Static Website aur CloudFront

## Sabko Dikhana Hai, Bucket Nahi Kholna

Brochure ek page hai: photos aur "Book now" button. Iske liye server chalana bekaar hai. Par bucket public karna bhi nahi hai.

## S3 Website Hosting aur uski Seema

S3 mein static website hosting hai: index document index.html, error document, aur ek website endpoint. Do seemaayein: endpoint sirf HTTP deta hai, aur objects public padhne layak chahiye. Isliye behtar tareeka: bucket private, aage CloudFront. Website hosting wala raasta humne public karke test nahi kiya.

## CloudFront aur OAC

CloudFront AWS ka CDN hai: user ke paas wali edge location se content deta hai, aur copy na ho to origin, yaani bucket, se laata hai. Private bucket padhne ke liye Origin Access Control, OAC. CloudFront request sign karta hai, aur bucket policy sirf CloudFront service ko, aur AWS:SourceArn se sirf aapki distribution ko, padhne deti hai. OAC ke saath origin "S3 bucket" chuno, website endpoint nahi.

## HTTPS aur Apna Domain

dxxxx.cloudfront.net par HTTPS bina kuch kharide milta hai. Apna domain chahiye to ACM certificate us-east-1 Region mein banao, distribution mein alternate domain name likho, aur DNS record us par point karo. Domain wala hissa humne test nahi kiya.

## Purani Copy aur Achanak 403

Naya page upload kiya par purana dikh raha hai: edge ki cache. Ya TTL khatam hone do, ya invalidation chalao. Behtar aadat: file ke naam mein version, jaise app.3f2a.js. Aur jo page hai hi nahi, uske liye 404 nahi, 403 aayega, kyunki OAC ko list ki ijaazat nahi di.

## Lab: Brochure Deploy aur Safai

Lab. Ek index.html site/ prefix mein upload karo. Distribution banao: origin aapka bucket, origin path /site, naya OAC, default root object index.html, HTTP se HTTPS redirect. Console jo bucket policy de, use bucket par lagao. Hamare run mein lagbhag teen minute mein Deployed hua. Chaar jaanch karo: page 200, gayab page 403, http se redirect, aur seedha S3 address band.

Safai: distribution pehle disable karo, kuch minute ruko, phir delete; OAC alag se delete hota hai. Bucket mein versioning on hai, to rb --force kaafi nahi: purane versions aur delete markers bhi hatane padte hain, lab files mein script hai. Bucket ka naam do baar padho, ye wapas nahi aata.

## Recap aur Bridge

Recap: files ka ghar S3, aur private bucket se tez, surakshit website. Par booking, kaunsa room kis guest ka, objects mein nahi chalegi; do log ek hi room book na karein, iske liye database chahiye. Agla session: RDS.
