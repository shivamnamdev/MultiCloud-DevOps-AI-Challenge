# 🎙️ 02a: TELEPROMPTER / READ-ALOUD SCRIPT: SESSION-15_aws-monitoring-and-serverless

*Extracted word-for-word from `02_script.md` by `tools/teleprompter/extract.py` (voiceover prose only; [VISUAL] directives, code fences and metadata removed; markdown stripped). If you edit spoken text, edit the script first, then re-run extraction. `teleprompter/` videos are built from this file.*

**Spoken words:** ~3,195 · **Episodes:** 4

---

# EPISODE 1: CloudWatch Metrics aur Alarms

## Guest ne Bataya (sirf kahaani)

Festival season ki ek raat. Booking site dheemi hui, phir band ho gayi. Atithi ko pata kaise chala? Ek guest ki post se. Ye sharm ki baat hai, kyunki landlord har hall, marshal aur records office par pehle se meters lagata hai, jo har kuch minute mein reading leta hai. Par ek kami hai: landlord ke meters hall ki almariyon ke andar nahi dekh sakte, ki memory aur shelves kitni bhari hain. Uske liye Atithi ko hall ke andar apna meter box lagana padta hai, jo readings landlord ko bhejta hai. Meters bahut hain, par sab par nazar rakhna shor hai. Chaar dial kaafi hain: guest kitni der intezaar karta hai, kitne guest aa rahe hain, kitne wapas lautaaye ja rahe hain, aur kya bhar raha hai. Phir ek alarm, jo ek meter par chipka hai: "pichhli teen readings mein se do line ke upar, to ghanti." Uski batti ke teen rang: sab theek, ghanti baj rahi hai, aur abhi readings kam hain. Aur ek niyam: har alarm ke peeche koi ho jo jawab de, warna wo sirf shor hai. Ab asli naam.

## Ab Asli Naam: CloudWatch Metrics, Namespace aur Dimension

Landlord ke meters CloudWatch metrics hain. Monitoring ka pura maksad yahi hai ki pehle aapko pata chale, user ko nahi. Metric ek reading hai jo samay ke saath badalti hai, jaise instance ka CPU. Teen shabd yaad rakho. Namespace: ye metric kis service ka hai, jaise AWS/EC2. Metric ka naam: CPUUtilization. Dimension: ye reading kis resource ki hai, jaise InstanceId. Aur statistic: us period ka average, maximum ya total. EC2 ke basic metrics paanch minute par aate hain, detailed monitoring ek minute par, jo alag paisa leti hai. Ek zaroori jaal: instance ki memory aur disk ka bharna AWS ko bahar se dikhta hi nahi, kyunki wo OS ke andar ki baat hai. Unke liye CloudWatch agent instance par lagana padta hai. Chaar dial aur alarm ab detail mein.

## Kya Dekhna Chahiye

Metrics bahut hain, par har metric par alarm nahi lagana. Chaar cheezein dekho. Latency: user ko jawab kitni der mein mila. Traffic: kitni requests aa rahi hain. Errors: kitne request fail hue. Saturation: koi cheez bhar to nahi rahi, jaise CPU, disk ya Session 13 ke database ke connections. Atithi ke liye ye ALB ka TargetResponseTime, RequestCount aur 5xx ginti, instances ka CPU, aur database ke connections hain. Session 10 ka ek aur point yaad rakho: T-series instance mein CPU credits bhi ek metric hain, aur wo khatam ho jaayein to CPU achanak dheema ho jaata hai.

## CloudWatch Alarm

Alarm ek metric par nazar rakhta hai aur ek shart likhta hai: "agar CPU 70 se upar ho, paanch minute ke teen mein se do readings mein, to ALARM." Alarm ki teen states hain: OK, ALARM, aur INSUFFICIENT_DATA, jab abhi kaafi readings nahi mili. Ek chhota setting zaroori hai: missing data ko kaise maanein. Agar instance band hai aur reading nahi aa rahi, to alarm ko ALARM dikhana chahiye ya OK, ye aap tay karte ho. Action mein aap topic par notification bhej sakte ho, Auto Scaling ki policy chala sakte ho, ya EC2 instance ko reboot, recover ya stop karwa sakte ho. Rule: har alarm ke peeche ek insaan ya ek kaam hona chahiye. Jis alarm par koi kuch nahi karta, wo shor hai, aur shor se log asli alarm bhi sunna band kar dete hain.

## Lab: Pehla CPU Alarm

Lab. Ek lab instance par CloudWatch mein alarm banao: CPUUtilization 60 se upar, ek minute ke period par, ek reading ke liye. Detailed monitoring on karo taaki jaldi dikhe, kyunki wo paisa leti hai. Instance mein SSH karo, sudo apt install -y stress, phir stress --cpu 2 --timeout 300. Kuch minute mein alarm ALARM state mein chala jaayega. Stress band hone par wapas OK. Abhi action nahi laga, wo agle episode mein. Aakhir mein Session 10 ke Auto Scaling ki baat yaad karo: wahi alarm hai jo ASG ko "ek aur instance chalao" kehta hai. Test ke baad detailed monitoring band kar do.

Is session ka ticket, ATITHI-015. Mrs. Mehta kehti hain: "Koi problem ho to pehle mujhe pata chale, guests ko nahi, aur chhote roz ke kaam apne aap ho jayein." Done when: custom metric ka alarm ALARM aur phir OK ho, CPU alarm load par jale, SNS se queue tak message aaye, Lambda chale aur uska cold start dikhe, aur stop-dev sirf chalte hue dev instances band kare. Ant mein handover note likhna aur saaf likhna ki email delivery test nahi hui.

## Recap aur Bridge

Recap: metric, dimension, alarm aur uski teen states. Ab logs: graph batata hai kya, log batata hai kyun. Aur alarm ka message manager tak kaise pahunche. Kahaani mein agla kadam: landlord ka CCTV room, aur public-address system.

---

# EPISODE 2: CloudWatch Logs aur SNS

## CCTV aur Public-Address (sirf kahaani)

Meter batata hai ki gadbad hui: errors badh gaye. Recording batati hai kyun: records office ne jawab nahi diya. Dono ke bina tasveer adhoori hai. Session 5 mein humne hall ki logbook padhi thi. Par agar hall hi chhod diya gaya, to uski logbook bhi saath gayi. Isliye har hall apni logbook ki copy landlord ke CCTV room mein bhejta hai, jahan wo service ke hisaab se aur hall ke hisaab se rakhi jaati hai. Recordings kabhi khud nahi hatti, aur unka kiraya chalta rehta hai, isliye bataana padta hai ki kitne din rakhni hain. Ek clerk saari recordings mein ek saath koi shabd dhoondh sakta hai, aur ek counter har baar click karta hai jab "payment failed" jaisa shabd aaye; us counter par bhi alarm lag sakta hai. Ab alarm ka message kis tak pahunche? Landlord ka public-address system: ek notice board, jis par alarm aur doosri services message lagati hain. Staff email, phone ya kisi aur desk se us board ko sunta hai, aur sunne se pehle ek baar haan karna padta hai. Aur ek meter paise ka bhi: mahine ke budget ka assi percent hote hi ghanti. Ab asli naam.

## Ab Asli Naam: CloudWatch Logs, Insights aur SNS

Graph batata hai ki errors badh gaye. Log batata hai ki kyun: "database connection timeout". Session 5 mein humne logs ko ek server ke andar padha tha. Par agar instance hi gayab ho jaaye, ya Auto Scaling ne use hata diya, to uski log files bhi saath gayi. Isliye logs ko instance se bahar ek central jagah bhejna zaroori hai: CloudWatch Logs. CCTV room CloudWatch Logs hai, recordings mein khoj Logs Insights, shabd ka counter metric filter, aur public-address board SNS topic. Sab ab ek ek karke.

## CloudWatch Logs: Group, Stream, Retention

Log group ek application ya service ka hota hai, jaise /atithi/booking/app. Log stream ek source ka, jaise ek instance. Instance se logs bhejne ke liye CloudWatch agent lagta hai, aur instance ko Session 9 ka IAM role chahiye jisme logs likhne ki ijaazat ho. Ek jaal: log group ki retention by default kabhi expire nahi hoti, aur storage ka paisa chalta rehta hai. Isliye har log group par retention likho, jaise tees din. Lambda ke logs /aws/lambda/FUNCTION-NAME naam ke group mein apne aap aate hain. Aur ek cheez dhyaan mein rakho: log jitne zyada bhejoge, utna bill, isliye debug logs hamesha nahi.

## Logs Insights aur Metric Filter

Logs Insights ek query tool hai. Ek line: fields @timestamp, @message | filter @message like /ERROR/ | stats count() by bin(5m), aur aapko har paanch minute mein errors ki ginti ka graph milta hai. Ye bash ke grep ERROR | wc -l ka cloud wala roop hai, jo hazaaron instances ke logs par ek saath chalta hai. Aur ek aur tareeka hai: metric filter. Aap kehte ho "jab log mein ERROR shabd aaye, to ek metric ka count ek badhao", aur ab us metric par alarm bana sakte ho. Isse wo cheezein bhi alarm ban jaati hain jo AWS ke apne metrics mein nahi hotin, jaise "payment failed" line.

## SNS: Topic aur Subscription

SNS, Simple Notification Service, ek publish-subscribe service hai. Topic ek naam wala channel hai, jaise ops-alerts. Publishers us par message publish karte hain: alarm, S3, ya koi Lambda. Subscribers us topic ko subscribe karte hain: email, SMS, ek HTTPS endpoint, Lambda ya SQS queue. Ek hi message kai subscribers ko ek saath jaata hai, jise fan-out kehte hain. Email subscription ko confirm karna padta hai, ek link click karke, jaise koi aapka email dusron ke naam par na daal de. Production mein alerts chat tool ya on-call system tak jaate hain. Aur topic par kaun message daal sakta hai, ye bhi ek policy hai, Session 12 ki bucket policy jaisi.

## Kharch ka Alarm: Budget aur Billing

Ek alarm aisa bhi chahiye jo kharch par nazar rakhe. Session 8 mein humne budget banaya tha, aur wahi sabse aasaan tareeka hai: AWS Budgets, jisme aap mahine ka kharch tay karte ho aur alert tab aata hai jab asli kharch assi percent par pahunche, aur jab forecast poore budget se upar jaaye. Dusra tareeka CloudWatch ka billing metric hai, EstimatedCharges, par ye sirf us-east-1 region mein dikhta hai aur account mein billing alerts ka option on karna padta hai. Dono alert ek SNS topic par bhej sakte ho. Ek pakki aadat: lab ke din bhi, shuru karne se pehle, ye alert on ho.

## Lab: Alarm se Email

Lab. SNS mein topic ops-alerts banao. Ek subscription banao, protocol email, apna address do, aur inbox mein aaya hua link click karke confirm karo. Pichhle alarm ko edit karo, uske action mein ye topic jodo, aur stress --cpu 2 --timeout 300 dobara chalao. Kuch minute mein ALARM ka email aayega, aur stress ke baad OK ka. Phir ek chhota Logs Insights query likho: agar aapne instance ke logs bheje hain to ERROR ginti, nahi to /var/log/syslog ek agent se bhej kar dekho. Aakhir mein AWS Budgets mein ek chhota monthly budget aur usi topic par alert lagao. Isse sab alert ek hi jagah aate hain.

## Recap aur Bridge

Recap: CloudWatch Logs, Insights, SNS aur kharch ka alarm. Ab ek naya sawaal: ek chhote kaam ke liye poora server chalaayein? Nahi. Lambda. Kahaani mein agla kadam: ek freelancer jo sirf ghanti bajne par aata hai.

---

# EPISODE 3: Lambda

## Ek Kaam, Poora Hall (sirf kahaani)

Atithi har room photo ka ek chhota thumbnail banana chahta hai. Kaam teen second ka hai. Uske liye ek poora hall chaubees ghante khula rakhein, jabki wo ninyaanve percent khaali baitha rahe? Landlord ka doosra jawab hai ek freelancer: wo tab hi aata hai jab ghanti bajti hai, ek kaam karta hai, aur chala jaata hai. Paisa sirf utne second ka jitna usne kaam kiya. Use ek desk milti hai jiska size aap chunte ho, aur badi desk ka matlab tez kaam bhi. Ek kaam ke liye zyada se zyada pandrah minute. Uske paas ek duty badge hai jo batata hai wo kya chhoo sakta hai, aur ghanti ki apni list hai ki kaun use baja sakta hai: do alag cheezein. Din ki pehli visit thodi dheemi hoti hai, kyunki nayi desk lagti hai. Agar ghanti baji aur freelancer kaam adhoora chhod gaya, to landlord do baar aur koshish karta hai, phir kaam failed-jobs tray mein rakh deta hai. Isliye kaam aisa ho ki do baar ho jaaye to bhi nuksaan na ho. Aur ek saath gine-chune freelancer hi aa sakte hain. Sau freelancer ek saath records office ke sau counter khol dein, to wahan bhi mushkil. Ab asli naam.

## Ab Asli Naam: Lambda aur Serverless

Freelancer AWS Lambda hai, aur is soch ko serverless kehte hain: server hai, par use aap nahi sambhalte. Aap sirf us waqt ka paisa dete ho jab function chal raha tha. Lambda function ek handler hai, jo event milne par chalta hai. Aap runtime chunte ho, jaise Python. Memory tay karte ho, aur usi se CPU bhi tay hoti hai, kyunki zyada memory ka matlab zyada CPU. Timeout tay karte ho, jo zyada se zyada pandrah minute hota hai. Function ko ek execution role chahiye, Session 9 jaisa IAM role, jisme likha ho wo kya kar sakta hai. Pehli baar chalte waqt thodi der lagti hai, jise cold start kehte hain: AWS ek naya execution environment banata hai aur aapka initialisation code chalata hai. Lambda lambe chalne wale ya bahut bhaari kaam ke liye nahi hai, par chhote event-driven kaam ke liye bahut accha hai.

## Handler, Event aur Environment

Python mein handler aisa dikhta hai: def lambda_handler(event, context):. event mein event ka data hota hai, aur context mein function ki jaankari. Jo aap return karte ho wo caller ko jaata hai. Settings ko code mein nahi, environment variables mein rakho, jaise Session 6 mein humne limit ko parameter banaya tha. print ya logging ka output CloudWatch Logs mein khud pahunchta hai. Har invocation ke aakhir mein ek REPORT line aati hai jisme duration aur memory dikhti hai, jo memory tay karne mein kaam aati hai. Dependencies badi hon to layers ya container image ka upyog hota hai, aur code ki size ki bhi seema hai.

## Role aur Permission: Do Alag Cheezein

Lambda mein do alag ijaazatein hoti hain, aur log aksar mila dete hain. Pehli: function ko kya karne ki ijaazat hai. Wo execution role se aati hai: jaise s3:GetObject aur logs likhna. Doosri: function ko kaun invoke kar sakta hai. Wo function ki apni resource-based policy se aati hai: S3 ko function invoke karne ka haq hai ya nahi. Ye wahi identity policy aur resource policy ka farq hai jo Session 9 mein tha. Console mein trigger jodte waqt doosri ijaazat apne aap lag jaati hai, par CLI ya Terraform mein haath se likhni padti hai. Aur ek aur baat: agar function ko VPC ke andar chalana ho, jaise private subnet ka database padhne, to use internet ke liye Session 14 ka NAT gateway chahiye.

## Kitni Baar Chalega aur Kitni Der

Lambda do tarah se bulaya jaata hai. Synchronous: caller intezaar karta hai aur jawab leta hai. Asynchronous: caller event bhej kar aage badh jaata hai, jaise S3 ya SNS. Async mein agar function fail ho, to Lambda do baar khud dobara koshish karta hai, aur phir bhi fail ho to event ko ek dead-letter queue ya destination mein rakh sakta hai, taaki wo khoye na. Isliye function ko aisa likhna chahiye ki ek hi event do baar aaye to bhi nuksaan na ho, yaani idempotent. Ek aur seema: ek saath kitne function instances chal sakte hain. Ise account ki concurrency kehte hain, aur ek function ko poori limit khane se rokne ke liye reserved concurrency lagti hai. Session 13 ka database connection wala sawaal yahin wapas aata hai: sau functions ek saath sau connections kholenge.

## Lab: Pehla Lambda Function

Lab. Lambda console mein ek function banao, naam hello-atithi, runtime Python. Code:

Environment variable GREETING set karo, aur test event {"name": "Asha"} se chalao. Result dekho, phir CloudWatch Logs mein jaakar START, END aur REPORT lines. Memory ko 128 se 512 karke dobara chalao, aur duration aur cost ka farq dekho. Function ki execution role mein sirf basic logging ki ijaazat hai, usse zyada abhi kuch nahi chahiye.

## Recap aur Bridge

Recap: Lambda, handler, execution role aur resource policy. Ab asli maza: function ko events se jodna, jaise S3 mein photo aate hi kaam shuru ho jaana. Kahaani mein agla kadam: warehouse ki ghanti, aur landlord ka ghanti desk.

---

# EPISODE 4: Events aur Automation

## Photo Aayi, Thumbnail Bana (sirf kahaani)

Atithi ka staff warehouse mein ek room ki photo daalta hai, aur kuch hi second mein uska thumbnail ban jaata hai, aur kisi ne kuch nahi chalaya. Ek ghatna ghanti bajati hai, aur ghanti freelancer ko bulaati hai. Koi baar baar nahi poochta, "kuch aaya?" Raat ko koi photo nahi aayi, to ek paisa nahi laga. Ghantiyan kai tarah ki hain: warehouse ki ghanti, public-address ka elaan, front door par ek request, queue mein ek token, aur landlord ka ek bada ghanti desk. Us desk par do tarah ke niyam: ek timetable, jaise "roz raat", jo duniya ke samay mein likha jaata hai, Indian time mein nahi; aur "jab Atithi ke account mein kahin ye ho". Do jaal bhi hain. Pehla: freelancer apni copy usi shelf par rakh de jahan ki ghanti sunta hai, to ghanti phir bajegi, phir copy, phir ghanti, aur bill badhta rahega. Doosra: box ke label ek coded roop mein aate hain, jahan space ki jagah plus hota hai. Label decode kiye bina freelancer ko box milega hi nahi. Ab asli naam.

## Ab Asli Naam: Event Sources aur EventBridge

Ye event-driven architecture hai: ek event doosre kaam ko trigger karta hai, polling ke bina. Lambda ko kai event sources bula sakte hain. S3 ka event, jaise "naya object aaya". SNS ka message. API Gateway ke zariye ek HTTP request. SQS queue ka message. Aur Amazon EventBridge, jo events ko rules se route karta hai. EventBridge ek schedule par chala sakta hai, jaise cron ki tarah "roz raat", ya kisi event pattern par, jaise "koi EC2 instance stop hua". Yaad hai Session 6 ka cron? EventBridge schedule uska cloud wala roop hai, jisme server ki zaroorat nahi. Ek dhyaan: EventBridge ka cron UTC mein chalta hai, India ke samay mein nahi, isliye ghante ka hisaab sahi karo.

## Do Khatarnak Jaal

Do jaal yaad rakho. Pehla: S3 upload par Lambda chalta hai, aur wo apna output usi bucket aur usi prefix mein likhta hai. Naya object aaya, to event phir aata hai, phir naya object, aur ye loop chalta rehta hai, aur bill badhta rehta hai. Hal: output alag bucket ya alag prefix mein likho, aur trigger par prefix aur suffix ka filter lagao, jaise sirf uploads/ aur .jpg. Doosra jaal: S3 event mein key URL-encoded aati hai. Space plus ban jaata hai, aur slash %2F. Isliye Python mein urllib.parse.unquote_plus se decode karo, nahi to function ko object milega hi nahi.

## Failure Ke Liye Taiyar

Function fail ho sakta hai: timeout, galat input, ya koi aur service dheemi. Isliye teen cheezein pehle se lagao. Ek, dead-letter queue ya failure destination, taaki asafal events khoyein nahi. Do, us queue ya function ke errors par alarm, jo Episode 2 ke ops-alerts topic par jaaye. Teen, timeout ko soch kar rakho, na bahut chhota, na maximum. Aur ek puraani aadat ka yahan bhi faayda: function ko chhota rakho, ek hi kaam karo, aur uske logs mein "event kya tha, kya kiya, kitna time laga" teen cheezein hamesha likho. Kal subah jab koi poochega ki ek photo ka thumbnail kyun nahi bana, to jawab logs mein hona chahiye.

## Lab: Raat ko Dev Instances Band

Lab 1. Session 7 ka boto3 wapas. Ek Lambda stop-dev banao:

Role mein sirf ec2:DescribeInstances aur ec2:StopInstances. Pehle haath se test karo, phir EventBridge mein ek schedule banao, jaise cron(0 20 * * ? ). Ye time hamesha UTC mein hota hai: bees baje UTC India mein raat ke ek bajke tees minute hote hain. Pehle yahan cron(30 15 * ? *) likha tha, jo India mein raat ke nau baje banta hai; humne ghadi se jodkar dekha. Dhyaan: sirf Env equals dev wale instances band honge, production ke nahi. Ye tag ka hi kaam hai jo Session 8 mein shuru kiya tha.

## Lab: S3 Event se Lambda

Lab 2. Ek naya function photo-logger:

Session 12 ke bucket par event notification lagao: prefix uploads/, suffix .jpg, destination yahi function. uploads/room 101.jpg naam ki file upload karo, jisme space hai, aur CloudWatch Logs mein dekho ki naam sahi decode hua hai. Ab dekho ki function ko resource policy ne kaise ijaazat di. Aakhir mein safai: dono schedule aur triggers, functions, alarm, topic aur budget alert. Lab ke baad stop-dev ka schedule zaroor hata do, nahi to wo chalta rahega.

## Recap aur Bridge

Recap: AWS ka poora safar: EC2, storage, networking, database, monitoring aur Lambda. Par ek sawaal baaki hai: ye jo humne banaya, uska code aur config kahan hai? Kal agar koi galti se kuch badal de, to purani haalat wapas kaun layega? Agla module Git ka hai, jahan har badlaav ka poora record rakha jaata hai. Kahaani mein agla kadam: landlord ke campus se Atithi ke head office tak, jahan designers blueprints likhte hain aur ek vault har revision sambhalta hai.
