# 🎙️ 02a: TELEPROMPTER / READ-ALOUD SCRIPT: SESSION-12_aws-s3

*Extracted word-for-word from `02_script.md` by `tools/teleprompter/extract.py` (voiceover prose only; [VISUAL] directives, code fences and metadata removed; markdown stripped). If you edit spoken text, edit the script first, then re-run extraction. `teleprompter/` videos are built from this file.*

**Spoken words:** ~3,579 · **Episodes:** 4

---

# EPISODE 1: S3: Bucket, Object aur Key

## Anant Warehouse (sirf kahaani)

Atithi ki booking site chal padi hai, aur ab har hotel room ki dus dus photos, har booking ki invoice, aur har raat ka backup aa raha hai. Hall ka storeroom bhar raha hai, aur wo ek hi hall se juda hai. Landlord ke paas ek aur jawab hai: shehar ke bahar ek anant warehouse. Uska naam poori duniya mein sirf ek ka ho sakta hai. Andar har cheez ek box mein rehti hai, aur har box par ek label, jaise rooms/101/front.jpg. Ye slash asli almariyan nahi, label ka hi hissa hain. Box ke andar ek line nahi badli jaati: poora box nikaalo, ya usi label ka naya box rakh do. Bahut bada box tukdon mein aata hai. Landlord har box ki copy shehar ke kai campus mein rakhta hai, isliye box kho jaane ka darr bahut kam hai. Par teen alag sawaal hain: box khoya to nahi, darwaza abhi khula hai ya nahi, aur galti se phenka box wapas milega ya nahi. Pehle ka vaada landlord karta hai, teesra Atithi ko khud banana padta hai. Aur kiraya teen hisson mein: shelf par jagah, har daalna aur nikaalna, aur box ka warehouse se sadak par jaana. Ab asli naam.

## Ab Asli Naam: S3, Bucket, Object aur Key

Anant warehouse Amazon S3 hai, Simple Storage Service, yaani object storage. S3 mein teen shabd yaad rakho. Bucket: jiska naam poori duniya mein sirf ek ka ho sakta hai, kyunki naam address ka hissa banta hai. Object: aapki file aur uske saath kuch metadata, jaise uska content type aur kab bana. Aur key: object ka poora naam, jaise rooms/101/front.jpg. Dhyaan do: ye slash asli folder nahi hain. Pura rooms/101/front.jpg ek hi naam hai, aur rooms/101/ sirf us naam ka shuruaati hissa, jise prefix kehte hain. Console aapko folders dikhata hai, kyunki wo prefix ke hisaab se dikhata hai, par S3 mein directories nahi hoti, sirf keys wale objects hote hain.

## File System Nahi, Object Store

S3 aur Linux ke disk mein ek bada fark hai. Disk par aap file kholte ho, beech ki ek line badalte ho, aur save karte ho. S3 mein aisa nahi hota. Aap poora object upload karte ho, ya poora object download karte ho. Badalna ho, to usi key se naya object upload karo, jo purane ko replace kar deta hai. Ek object paanch terabyte tak bada ho sakta hai, par ek hi PUT mein upload ki seema paanch gigabyte hai. Isliye bade objects tukdon mein bheje jaate hain, jise multipart upload kehte hain, aur AWS CLI ye khud kar leta hai. Isi wajah se S3 par database ya wo files nahi rakhte jo har second badalti hain. Wahan EBS sahi hai. S3 un cheezon ke liye hai jo ek baar likhi jaati hain aur baar baar padhi jaati hain.

## Durability, Availability aur Backup: Teen Alag Cheezein

S3 ke baare mein ek line sunoge: "gyarah nau ki durability." Matlab AWS aapke object ki copies ek Region ke kai AZs mein rakhta hai, aur object ke kho jaane ka khatra bahut hi kam hai. Teen alag baatein: Durability: object khoya nahi. Availability: S3 abhi jawab de raha hai ya nahi. Backup: agar aapne galti se object delete kiya, to kya wapas milega. S3 Standard pehli baat ka vaada karta hai. Teesri baat aapko khud banani padti hai, versioning se, jo hum agle episode mein dekhenge. Ek aur rule: aapka data usi region mein rehta hai jo aapne chuna, jab tak aap khud use kahin aur na bhejo. Aur ab S3 mein naya object likhte hi turant padha ja sakta hai.

## Teen Tarah ka Kharcha

S3 ka bill teen hisson mein aata hai. Ek, storage: kitne GB kitne din rakhe. Do, requests: har PUT aur har GET, jiska rate bahut kam hai par lakhon baar mein ginti ban jaata hai. Teen, data out: data S3 se bahar internet par jaaye to uska paisa. Data andar daalna aam taur par free hai. Isi wajah se bada bill aksar teesre hisse se aata hai, jab koi bada video lakhon bar download hota hai. Isiliye brochure aur photos ke liye aage CloudFront aayega. Rates aur free tier badalte rehte hain, to live pricing page dekhna.

## Lab: Pehla Bucket

Lab. Console mein ek bucket banao. Naam unique rakho, jaise atithi-photos- ke baad apna naam aur ek number. Region wahi jo aapke lab instances ka hai. Block Public Access on rehne do. Terminal mein echo "room 101" > front.txt, phir aws s3 cp front.txt s3://YOUR-BUCKET/rooms/101/front.txt, aur aws s3 ls s3://YOUR-BUCKET/ --recursive se check karo. Ab ek folder ki kuch photos banao aur aws s3 sync ./photos s3://YOUR-BUCKET/rooms/ chalao. Sync sirf wo cheezein bhejta hai jo naye ya badli hui hain. Ek object ka metadata, bina use download kiye, aws s3api head-object --bucket YOUR-BUCKET --key rooms/101/front.txt se dekho: aws s3 roz ka aasaan aujaar hai, aur s3api S3 ki har call seedhi chalata hai. Aakhir mein console se ek object ka URL browser mein kholo. AccessDenied aayega, aur wahi sahi hai: S3 ka default jawab "nahi" hai, aur hum use jaan boojh kar badalenge.

Is session ka ticket, ATITHI-012. Mrs. Mehta kehti hain: "Hotel ki photos safe rakho, galti se delete ho jaye to wapas mil jayein, aur brochure sab ko dikhe par photos wali storage sabke liye khuli nahi honi chahiye." Done when: bina signature ke object par 403 aaye, delete marker hata kar file wapas aaye, presigned link expire ho, HTTPS ke bina signed link na chale, aur CloudFront se page dikhe par seedha S3 address band ho. Ant mein handover note likhna: bucket hatane se pehle har version khaali karna.

## Recap aur Bridge

Recap: bucket, object aur key. Object poora upload hota hai, poora replace hota hai. Aur durability ka matlab backup nahi hota. Ab ek sawaal: teen saal purane objects, jinhe kisi ne nahi khola, kya wo bhi utna hi paisa lete rahenge? Agle episode mein storage classes. Kahaani mein agla kadam: warehouse ke peeche ke saste godown, aur har box ki purani copies.

---

# EPISODE 2: Storage Classes, Lifecycle aur Versioning

## Peeche ke Saste Godown (sirf kahaani)

Atithi ke warehouse mein teen saal ki invoices aur logs pade hain. Unki zaroorat saal mein ek baar padti hai, jab audit aata hai. Phir bhi wo saamne ki rows mein hain, aur roz wale boxes ka kiraya de rahe hain. Warehouse ke peeche saste godown hain. Label wahi rehta hai, sirf box ki jagah badalti hai. Jitna peeche, utna sasta, par nikaalne mein utna zyada samay ya fee, aur kuch godown kam se kam kuch din ka kiraya lete hi hain. Ek godown is liye sasta hai ki wo sirf ek campus mein hai. Agar pata hi nahi ki kaun sa box kitna khulega, to ek helper hai jo khud dekhta hai aur boxes ko aage peeche karta rehta hai, ek chhoti fee par. Par Atithi ka kaam haath se nahi chalta: deewar par ek nuskha likha hai jise warehouse ka supervisor roz chalata hai. Aur ek undo ka intezaam bhi hai: har box ki purani copies neeche rakhi jaati hain. Box phenkne par wo sach mein nahi jaata, uske upar sirf "hataya gaya" ka tag lagta hai. Tag hatao, box wapas. Ab asli naam.

## Ab Asli Naam: Storage Classes

Saamne ki rows S3 Standard hain, roz ke objects ke liye. Peeche ke godown storage classes hain. Standard-IA matlab infrequent access: rakhna sasta, par har baar padhne par retrieval fee. One Zone-IA wahi hai par data sirf ek AZ mein, aur bhi sasta, isliye us AZ ke girne par data ka khatra rehta hai. Glacier family archive ke liye hai. Instant Retrieval mein object millisecond mein mil jaata hai, Flexible Retrieval mein minute se ghante lagte hain, aur Deep Archive sabse sasta aur sabse dheema hai. Ye sab ek hi bucket ke andar hota hai: object ki key wahi rehti hai, sirf uski storage class badalti hai. Seedha rule: jitni kam zaroorat, utni thandi aur sasti class, par har class ki retrieval ki shart yaad rakho. Helper Intelligent-Tiering hai, nuskha lifecycle rule, aur purani copies versioning. Teeno ab detail mein.

## Intelligent-Tiering aur Chhupe Kharche

Agar aapko pata hi nahi ki kaun sa object kitna padha jaayega, to Intelligent-Tiering hai. S3 khud dekhta rehta hai ki object kab access hua, aur use alag access tiers mein le jaata hai, bina retrieval fee ke, bas ek chhoti monitoring fee ke saath. Thande classes mein teen chhupe kharche yaad rakho. Ek, minimum storage days: agar object ko jaldi delete kiya, to bhi un dinon ka paisa lagta hai. Do, retrieval fee: object padhne par alag kharcha. Teen, bahut chhote objects: unke liye minimum size ka hisaab hota hai, isliye lakhon chhoti files ko thande class mein bhejna kabhi kabhi mehnga padta hai. Exact numbers pricing page par dekho.

## Lifecycle Rules

Lifecycle rule ek likha hua niyam hai, jise S3 roz apne aap lagata hai. Aap ek prefix ya tag chunte ho, aur likhte ho: tees din baad Standard-IA mein, nabbe din baad Glacier mein, ek saal baad delete. Alag alag prefix ke alag nuskhe ho sakte hain: invoices/ ke liye lamba, tmp/ ke liye sirf saat din. Ek chhoti magar zaroori rule aur hai: adhoore multipart uploads ko kuch din baad hata do, kyunki wo dikhte nahi par paisa lete hain. Aur ek dhyaan: lifecycle sirf thandi class ki taraf le jaata hai, wapas nahi laata. Glacier se wapas laana ho, to object ko restore karke ek nayi copy banao.

## Versioning: Undo

Versioning S3 ka undo hai. Bucket par on karo, to har overwrite ek naya version banata hai, aur purana version bhi rakha jaata hai. Ab agar koi object delete kare, to wo sach mein nahi hatta. Uske upar sirf ek delete marker lag jaata hai, jiski wajah se object normal list mein gayab dikhta hai. Marker hata do to object wapas. Par yaad rakho: agar koi version ID ke saath delete kare, to wo version hamesha ke liye jaata hai. Isiliye versioning ke saath MFA delete jaisi extra suraksha ya IAM ki sakht ijaazat rakhte hain. Aur ek kharcha: har purana version paisa leta hai, isliye lifecycle mein purane versions ki meyaad bhi likho.

## Lab: Versioning aur Lifecycle

Lab. Bucket par versioning on karo. note.txt mein v1 likho aur upload karo, phir v2 likho aur dobara upload karo. aws s3api list-object-versions --bucket YOUR-BUCKET --prefix note.txt do versions dikhayega, alag version ID ke saath. Ab aws s3 rm s3://YOUR-BUCKET/note.txt chalao. Normal list mein file gayab, par list-object-versions mein ek delete marker. Marker ki version ID ko aws s3api delete-object --bucket YOUR-BUCKET --key note.txt --version-id MARKER-ID se hatao, aur file wapas aa jaayegi. Aakhir mein Management tab mein ek lifecycle rule likho: tees din baad Standard-IA, aur purane versions saath din baad expire. Safai ke waqt dhyaan: versioning on ho to bucket khaali karne mein saare versions bhi hatane padte hain.

## Recap aur Bridge

Recap: storage classes, lifecycle aur versioning. Ab S3 ki sabse badi galti: bucket galti se sab ke liye khul jaana. Agle episode mein. Kahaani mein agla kadam: khula darwaza, ek bada safety switch, aur boxes par tale.

---

# EPISODE 3: Access Control

## Khula Darwaza (sirf kahaani)

Kai bade data leaks mein koi chor tha hi nahi. Kisi ne galti se warehouse ka darwaza sab ke liye khol diya, ek galat tick se, aur duniya ne andar jhaanka. Session 8 ki baat yaad hai: warehouse ka dhancha landlord ka hai, par darwaze par kaun kis shart par aayega, ye faisla Atithi ka hai. Isliye sabse upar ek bada safety switch hai: on ho, to koi bhi galti se darwaza sab ke liye nahi khol sakta. Uske neeche do tarah ki letters. Ek, jo Atithi ka staff ya koi duty badge apne saath le kar chalta hai. Do, jo warehouse ke darwaze par khud chipki hai, aur usme naam likha hota hai ki kaun aa sakta hai. Purane kaagzi pass bhi the, par ab wo band rehte hain. Kahin bhi saaf "nahi" likha ho, to wahi jeet-ta hai. Har box par tala bhi lagta hai: landlord ki chaabi se, ya Atithi ki apni chaabi se jiska har istemaal likha jaata hai, ya bhejne se pehle Atithi khud tala laga de. Aur kisi ko ek box dikhana ho, to darwaza mat kholo. Ek aisa link do jo paanch minute chale, ya hall ko duty badge pehna do. Ab asli naam.

## Ab Asli Naam: Block Public Access, Policies aur ACLs

Khula darwaza ek public bucket hai. Safety switch S3 Block Public Access hai, jo account par bhi lagta hai aur bucket par bhi. Isse koi galti se bhi kisi object ko public nahi bana sakta, chahe uski policy kuch bhi kahe. Uske neeche IAM policy: jo kisi user ya role ke saath judi hai. Aur bucket policy: jo bucket par khud lagi hai. ACL purane permission ka tareeka hai. Naye buckets mein wo by default band hote hain, aur unhe band hi rehne dena behtar hai. Session 9 yaad hai? Pehli do wahi identity-based aur resource-based policies hain. Tale encryption hain, CCTV access logs, paanch minute ka link presigned URL, aur badge wala hall IAM role wala EC2 instance. Sab ab ek ek karke.

## Faisla Kaun Karta Hai

Jab koi object maangta hai, to faisla ek kram mein hota hai, aur Session 9 ka wahi order yahan bhi hai. Pehle: kahin koi saaf Deny hai? Agar hai, to baat khatam. Phir Block Public Access: kya ye request public banane jaisi hai? Phir dekha jaata hai ki Allow kahin se mila ya nahi. Apne hi account ke andar, identity policy ya bucket policy, dono mein se ek ka Allow kaafi hai. Doosre account ka koi aaye, to dono taraf se ijaazat chahiye. Isliye "Allow hai par phir bhi AccessDenied" aaye, to dekho: bucket policy ka Deny, Block Public Access, aur kya object doosre account ya KMS key se juda hai.

## Bucket Policy Padhna aur Likhna

Bucket policy padhna Session 9 ke policy jaisa hai, bas ek naya hissa hai: Principal, yaani ye policy kis par laagu hai. Pehla udaharan: HTTPS ke bina aane wale har request ko Deny, condition aws:SecureTransport false. Doosra: sirf ek role ko rooms/* ke objects padhne do, aur kuch nahi. Ye least privilege hai. Teesra: aisi baat jo sirf aapke organization ke accounts ko ijaazat de. Resource ke ARN mein dhyaan do: arn:aws:s3:::BUCKET khud bucket hai, aur arn:aws:s3:::BUCKET/* uske andar ke objects. Dono ki alag alag jagah zaroorat padti hai, jaise listing ke liye pehla aur object padhne ke liye doosra. Ye chhoti galti bahut baar hoti hai.

## Encryption aur Logging

Aaj naye objects by default SSE-S3 se encrypt hote hain, yaani AWS ki managed keys se, aapko kuch karna nahi padta. Agar aapko key par apna control aur audit chahiye ki kisne key use ki, to SSE-KMS chuno. Teesra tareeka: upload se pehle aap khud encrypt karo, client-side. Ye sab "at rest" hai, yaani S3 mein rakhe rehne ke samay. Raaste mein, yaani in transit, HTTPS hota hai, aur use hum bucket policy se zaroori bana sakte hain. Aur logging: server access logs aur CloudTrail ke data events se pata chalta hai ki kisne kaun sa object maanga.

## Private Object Dikhana: Presigned URL aur Role

Private object kisi ko dikhana ho to do tareeke hain, aur dono mein bucket private hi rehta hai. Pehla: presigned URL, ek lamba link jisme signature aur samay-seema chhupi hoti hai. aws s3 presign s3://BUCKET/rooms/101/front.jpg --expires-in 300, aur paanch minute baad wahi link expire. Dhyaan rakho: link usi ki ijaazat ke saath chalta hai jisne use banaya, aur agar wo ijaazat badli ya khatam hui, to link bhi band. Doosra tareeka: instance par IAM role lagao. Session 9 ka instance profile, jisme sirf s3:GetObject aur s3:PutObject ek prefix par hon. Ab instance ki kisi file ya script mein koi access key nahi hogi, aur boto3 ya CLI khud role ki temporary credentials utha lenge.

## Lab: Private Rakho aur Phir Bhi Dikhao

Lab. Pehle presigned URL: aws s3 presign s3://YOUR-BUCKET/rooms/101/front.txt --expires-in 300, link browser mein kholo, file dikhegi. Paanch minute baad dobara kholo, to "Request has expired". Phir bucket ki Permissions tab mein dekho ki Block Public Access ke chaaron options on hain. Ab HTTPS-only wala Deny statement bucket policy mein jodo, aur curl http:// se object ka URL maango: ab bhi jawab nahi milega. Aakhir mein Session 9 ka ek role banao jisme sirf rooms/* par s3:GetObject ho, use ek EC2 instance par lagao, aur instance ke andar aws s3 ls s3://YOUR-BUCKET/rooms/ chalao, bina aws configure ke.

## Recap aur Bridge

Recap: Block Public Access sabse upar, phir policies, encryption aur logs, aur private object dikhane ke do surakshit tareeke. Ab ek mazedaar upyog: ek poori website, bina kisi server ke. Kahaani mein agla kadam: warehouse ki display window, aur har sheher mein brochure stands.

---

# EPISODE 4: Static Website aur CloudFront

## Display Window aur Brochure Stands (sirf kahaani)

Atithi ka brochure sirf ek page hai: photos, rates ki list, aur ek "Book now" button jo booking site par le jaata hai. Ise chalane ke liye na hall chahiye, na staff. Pehla khayal: warehouse par ek display window, jo sadak ki taraf khule. Par us window mein sealed envelope nahi hota, aur use chalane ke liye warehouse ka darwaza sab ke liye kholna padta hai. Pichhle episode ke baad ye darr lagna chahiye. Behtar intezaam: warehouse band rehta hai, aur bahut saare shehron mein chhote brochure stands khulte hain. Kisi stand par pehla guest aaye, to stand warehouse se ek copy mangwata hai aur apne paas rakh leta hai; agle guests ko wahin se turant mil jaata hai. Warehouse ka darwaza sirf stands ka khaas pass maanta hai, aur koi guest seedha darwaze par aaye to wapas. Stand ka apna naam aur sealed envelope bhi hota hai. Par stand ki copy ki ek meyaad hoti hai: warehouse mein naya brochure aaya, to purani copy tab tak dikhti hai jab tak meyaad khatam na ho ya use phenka na jaaye. Aur stand se aisa brochure maango jo hai hi nahi, to jawab "nahi mila" nahi, "ijaazat nahi" aata hai. Ab asli naam.

## Ab Asli Naam: S3 Static Hosting aur uski Seema

Display window S3 static website hosting hai. Bucket par isse on karo, aur do naam batao: index document, jo index.html hai, aur error document. S3 ek website endpoint deta hai. Is raaste mein do kamzoriyan hain. Ek, ye endpoint sirf HTTP deta hai, HTTPS nahi, to browser "not secure" dikhayega. Do, ise chalane ke liye objects ko public padhne ke liye kholna padta hai, matlab Block Public Access band karna padta hai. Isliye aaj ka sahi tareeka ye hai: bucket private rakho, aur uske saamne CloudFront lagao. Brochure stands CloudFront ki edge locations hain, aur baaki naam aage ek ek karke.

## CloudFront: CDN aur Cache

CloudFront AWS ka CDN, yaani content delivery network, hai. Duniya bhar mein uski edge locations hain. Aapka bucket origin kehlata hai. Pehli baar koi user ek file maangta hai, to edge location origin se copy mangata hai, aur apne paas cache kar leta hai. Agle users ko wahin se mil jaata hai: tez, paas se, aur origin par kam bojh. CloudFront HTTPS bhi deta hai, aur aapka apna domain naam bhi.

## Origin Access Control (OAC)

Ab sawaal: bucket private hai, to CloudFront objects kaise padhe? Isliye Origin Access Control, OAC. CloudFront apni requests sign karta hai, aur bucket policy kehti hai: "sirf CloudFront service, aur sirf ye distribution, mere objects padh sakta hai." Console aapko ye policy ka text khud deta hai, aur aapko use bucket par lagana hota hai. Ab user seedha bucket ka URL maange to AccessDenied, aur CloudFront ka URL maange to page dikhta hai. Aur ek chhota jaal: console ya CLI se "S3 bucket" ko origin banana hai, "static website endpoint" ko nahi, jab OAC use kar rahe ho.

## HTTPS aur Apna Domain

CloudFront ko apna domain aur HTTPS dena ho to teen kaam hote hain. Ek, AWS Certificate Manager mein ek certificate, aur CloudFront ke liye wo certificate hamesha us-east-1 region mein banta hai. Do, distribution mein alternate domain name likho, jaise brochure.atithi.example. Teen, DNS mein us naam ko distribution ke dxxxx.cloudfront.net par point karo. Route 53 mein ise alias record kehte hain, kisi aur DNS mein CNAME. Domain khareedna zaroori nahi hai: bina domain ke bhi dxxxx.cloudfront.net par HTTPS chalta hai, aur lab ke liye wahi kaafi hai. Domain wali baat optional hai.

## Purani Copy aur Achanak 403

CloudFront mein kuch cheezein sabko pareshan karti hain. Pehli: aapne bucket mein naya page rakha, par user ko kal wala dikh raha hai. Wajah cache hai: edge purani copy tab tak deta hai jab tak uski TTL khatam na ho. Do upaay hain. Ek, invalidation: aws cloudfront create-invalidation --distribution-id ID --paths "/*", jo edge locations ko purani copy hatane ko kehta hai. Doosra aur behtar: file ke naam mein version rakho, jaise app.3f2a.js, taaki naya naam naya object ho. Doosri pareshani: koi object maango jo hai hi nahi, aur 404 ki jagah 403 aaye. Private bucket par jab CloudFront ko list karne ki ijaazat nahi hoti, to S3 "nahi mila" aur "ijaazat nahi" mein farq nahi batata.

## Lab: Brochure Deploy

Lab. Ek index.html banao: Atithi ka naam, ek photo, aur ek line. aws s3 sync . s3://YOUR-BUCKET/site/ --delete se upload karo. --delete ka matlab: jo object local folder mein nahi hai, use bucket se bhi hata do, chahe aapne use kisi aur tareeke se hi kyun na daala ho. Humne yahi dekha: ek alag se daala hua object chala gaya. Pehle --dryrun lagao, wo batata hai kya hatega. Ab CloudFront mein distribution banao: origin aapka bucket, /site origin path, OAC chuno, default root object index.html, aur Block Public Access on hi rehne do. Console ek bucket policy ka text dega, use bucket ki Permissions tab mein paste karo. Distribution deploy hone mein kuch minute lagte hain. Phir https://dxxxx.cloudfront.net kholo. Ek line badlo, sync karo, aur dekho ki purani copy kitni der dikhti hai, phir invalidation chalao. Safai: distribution ko pehle disable karo aur phir delete karo, bucket ko khaali karke delete karo.

## Recap aur Bridge

Recap: S3 ka poora safar, aur ek surakshit, tez, bina server ki website. Ab Atithi ke paas photos aur brochure ka ghar hai. Par bookings: kaun sa hotel room kis guest ke naam, kitne din ke liye, ye photos ki tarah objects mein nahi rakha ja sakta. Isko ek database chahiye, jahan do log ek hi room do baar book na kar saken. Agle session mein AWS ka managed database: RDS. Kahaani mein agla kadam: landlord ka chalaya hua records office.
