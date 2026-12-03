# ✍️ 02: SCRIPT — SESSION-15: AWS Monitoring and Serverless
### *DevOps with AI: Build, Ship, Fix — Original Hinglish Script (Faceless Production Edition)*
*Rules: 3s visual hook + promise + course story (Atithi Hotels) + hands-on lab in every episode + binge bridge. Topic map: `SYLLABUS_BLUEPRINT.md` (original wording). Story words: `ANALOGY_STORY.md` (version 2). Story scenes use story words only; real names come in a separate "Ab asli naam" scene; teaching and lab scenes use real names only.*

## 🎯 Production Metadata
- **Script ID:** `DEVOPS-S15`
- **Story version:** v2 (2026-12-03). AWS module roll-out.
- **Focus:** CloudWatch metrics, namespaces, dimensions, alarms (evaluation periods, missing data, actions), CloudWatch Logs and Logs Insights, retention, metric filters, SNS topics and subscriptions, billing alerts (budgets), Lambda (handler, role, memory, timeout, cold start, retries), event sources (S3, EventBridge), loops and idempotency, scheduled automation
- **Builds on:** Session 07 (boto3, `DryRun`), Session 08 (tags, budget), Session 09 (execution role, resource policy), Session 10 (CPU credits, Auto Scaling), Session 12 (S3), Session 13 (connection limits), Session 14 (Lambda in a VPC needs a path out)
- **Story position:** Zoom level 2, the landlord's campus. Landlord ke meters aur CCTV, ek alarm jo manager ko phone kare, ek public-address system, aur ek freelancer jo ghanti bajne par aata hai, ek kaam karta hai aur chala jaata hai.
- **Story words introduced:** landlord ke meters (CloudWatch metrics), hall ke andar ka meter box (CloudWatch agent), alarm jo phone kare (CloudWatch alarm), CCTV room aur uski recordings (CloudWatch Logs), recordings mein khoj (Logs Insights), ek shabd ka counter (metric filter), public-address notice board (SNS topic), freelancer (Lambda), ghanti (event), "kaun ghanti baja sakta hai" (resource policy), failed-jobs tray (dead-letter queue), ghanti desk aur uska timetable (EventBridge rules and schedules). Duty badge (role), warehouse aur box (S3), dispatch desk (NAT) pehle se.
- **Lab project:** Atithi's booking instance gets a CPU alarm that emails the manager, a billing alert, a Lambda that stops dev instances at night, and a Lambda that reacts when a new room photo lands in S3.
- **Cost rule (AWS):** alarms, custom metrics, log storage and Lambda invocations each have their own small charge, and free-tier terms change. Check the live pricing pages first. Every lab ends by deleting the alarms, the topic, the functions and the schedule.
- **Episodes:**
  - Episode 1: CloudWatch Metrics aur Alarms
  - Episode 2: CloudWatch Logs aur SNS
  - Episode 3: Lambda ka Pehla Function
  - Episode 4: Events aur Automation

---

# 📺 EPISODE 1: CloudWatch Metrics aur Alarms

### [00:00 – 01:50] Scene 1: Guest ne Bataya (sirf kahaani)
**[VISUAL: A festival night. Atithi's booking page slows, then stops. A guest posts "Atithi's booking page is down"; head office learns about it from the post. Then the landlord's meters on every hall, the marshal and the records office, each reading every few minutes. One gap: the landlord's meters cannot see inside a hall's cupboards (how full its memory and shelves are) unless Atithi puts its own meter box inside, which sends its readings to the landlord. Four dials on a board: how long guests wait, how many come, how many are turned away, what is filling up. An alarm clipped to one meter: "two of the last three readings above the line → ring". Its light has three colours: fine, ringing, not enough readings yet. A sign: every alarm has someone who answers it.]**

**(Voiceover):**
Festival season ki ek raat. Booking site dheemi hui, phir band ho gayi. Atithi ko pata kaise chala? Ek guest ki post se. Ye sharm ki baat hai, kyunki landlord har hall, marshal aur records office par pehle se meters lagata hai, jo har kuch minute mein reading leta hai. Par ek kami hai: landlord ke meters hall ki almariyon ke andar nahi dekh sakte, ki memory aur shelves kitni bhari hain. Uske liye Atithi ko hall ke andar apna meter box lagana padta hai, jo readings landlord ko bhejta hai. Meters bahut hain, par sab par nazar rakhna shor hai. Chaar dial kaafi hain: guest kitni der intezaar karta hai, kitne guest aa rahe hain, kitne wapas lautaaye ja rahe hain, aur kya bhar raha hai. Phir ek alarm, jo ek meter par chipka hai: "pichhli teen readings mein se do line ke upar, to ghanti." Uski batti ke teen rang: sab theek, ghanti baj rahi hai, aur abhi readings kam hain. Aur ek niyam: har alarm ke peeche koi ho jo jawab de, warna wo sirf shor hai. Ab asli naam.

### [01:50 – 03:05] Scene 2: Ab Asli Naam: CloudWatch Metrics, Namespace aur Dimension
**[VISUAL: A decoder card: the landlord's meters → Amazon CloudWatch metrics; a reading every few minutes → a period (5 minutes basic, 1 minute detailed); which hall's meter → a dimension (`InstanceId`); which kind of meter → a namespace (`AWS/EC2`); Atithi's meter box inside → the CloudWatch agent (memory, disk); the four dials → latency, traffic, errors, saturation; the alarm → a CloudWatch alarm; its three colours → OK, ALARM, INSUFFICIENT_DATA. Then a graph of `CPUUtilization` for one instance with labels: namespace `AWS/EC2`, metric `CPUUtilization`, dimension `InstanceId=i-0abc`, period 5 minutes, statistic Average.]**

**(Voiceover):**
Landlord ke meters CloudWatch metrics hain. Monitoring ka pura maksad yahi hai ki pehle aapko pata chale, user ko nahi. Metric ek reading hai jo samay ke saath badalti hai, jaise instance ka CPU. Teen shabd yaad rakho. Namespace: ye metric kis service ka hai, jaise `AWS/EC2`. Metric ka naam: `CPUUtilization`. Dimension: ye reading kis resource ki hai, jaise `InstanceId`. Aur statistic: us period ka average, maximum ya total. EC2 ke basic metrics paanch minute par aate hain, detailed monitoring ek minute par, jo alag paisa leti hai. Ek zaroori jaal: instance ki memory aur disk ka bharna AWS ko bahar se dikhta hi nahi, kyunki wo OS ke andar ki baat hai. Unke liye CloudWatch agent instance par lagana padta hai. Chaar dial aur alarm ab detail mein.

### [03:05 – 04:05] Scene 3: Kya Dekhna Chahiye
**[VISUAL: A list of four golden signals beside the booking site: latency, traffic, errors, saturation. Each linked to a real metric: ALB `TargetResponseTime`, `RequestCount`, `HTTPCode_Target_5XX_Count`, EC2 CPU and RDS connections.]**

**(Voiceover):**
Metrics bahut hain, par har metric par alarm nahi lagana. Chaar cheezein dekho. Latency: user ko jawab kitni der mein mila. Traffic: kitni requests aa rahi hain. Errors: kitne request fail hue. Saturation: koi cheez bhar to nahi rahi, jaise CPU, disk ya Session 13 ke database ke connections. Atithi ke liye ye ALB ka `TargetResponseTime`, `RequestCount` aur 5xx ginti, instances ka CPU, aur database ke connections hain. Session 10 ka ek aur point yaad rakho: T-series instance mein CPU credits bhi ek metric hain, aur wo khatam ho jaayein to CPU achanak dheema ho jaata hai.

### [04:05 – 05:25] Scene 4: CloudWatch Alarm
**[VISUAL: An alarm form: metric CPU > 70 for 2 of 3 data points, period 5 minutes. Three states: OK, ALARM, INSUFFICIENT_DATA. A small box "missing data: treat as ...". Actions: notify a topic, an Auto Scaling policy, an EC2 action.]**

**(Voiceover):**
Alarm ek metric par nazar rakhta hai aur ek shart likhta hai: "agar CPU 70 se upar ho, paanch minute ke teen mein se do readings mein, to ALARM." Alarm ki teen states hain: OK, ALARM, aur INSUFFICIENT_DATA, jab abhi kaafi readings nahi mili. Ek chhota setting zaroori hai: missing data ko kaise maanein. Agar instance band hai aur reading nahi aa rahi, to alarm ko ALARM dikhana chahiye ya OK, ye aap tay karte ho. Action mein aap topic par notification bhej sakte ho, Auto Scaling ki policy chala sakte ho, ya EC2 instance ko reboot, recover ya stop karwa sakte ho. Rule: har alarm ke peeche ek insaan ya ek kaam hona chahiye. Jis alarm par koi kuch nahi karta, wo shor hai, aur shor se log asli alarm bhi sunna band kar dete hain.

### [05:25 – 09:15] Scene 5: Lab: Pehla CPU Alarm
**[VISUAL: Create alarm on `CPUUtilization` > 60 for 1 of 1 data points, period 1 minute. SSH into the instance: `sudo apt install -y stress`, `stress --cpu 2 --timeout 300`. The alarm turns ALARM in a few minutes.]**

**(Voiceover):**
Lab. Ek lab instance par CloudWatch mein alarm banao: `CPUUtilization` 60 se upar, ek minute ke period par, ek reading ke liye. Detailed monitoring on karo taaki jaldi dikhe, kyunki wo paisa leti hai. Instance mein SSH karo, `sudo apt install -y stress`, phir `stress --cpu 2 --timeout 300`. Kuch minute mein alarm ALARM state mein chala jaayega. Stress band hone par wapas OK. Abhi action nahi laga, wo agle episode mein. Aakhir mein Session 10 ke Auto Scaling ki baat yaad karo: wahi alarm hai jo ASG ko "ek aur instance chalao" kehta hai. Test ke baad detailed monitoring band kar do.

Is session ka ticket, ATITHI-015. Mrs. Mehta kehti hain: "Koi problem ho to pehle mujhe pata chale, guests ko nahi, aur chhote roz ke kaam apne aap ho jayein." Done when: custom metric ka alarm ALARM aur phir OK ho, CPU alarm load par jale, SNS se queue tak message aaye, Lambda chale aur uska cold start dikhe, aur stop-dev sirf chalte hue dev instances band kare. Ant mein handover note likhna aur saaf likhna ki email delivery test nahi hui.

### [09:15 – 09:35] Scene 6: Recap aur Bridge
**[VISUAL: A card: "metric = namespace + name + dimension · agent for memory and disk · four things to watch · alarm states · every alarm has an owner". Then a teaser frame from the story: the landlord's CCTV room, and a public-address notice board.]**

**(Voiceover):**
Recap: metric, dimension, alarm aur uski teen states. Ab logs: graph batata hai kya, log batata hai kyun. Aur alarm ka message manager tak kaise pahunche. Kahaani mein agla kadam: landlord ka CCTV room, aur public-address system.

---

# 📺 EPISODE 2: CloudWatch Logs aur SNS

### [00:00 – 01:55] Scene 1: CCTV aur Public-Address (sirf kahaani)
**[VISUAL: A graph spike "errors up". A magnifier moves to a recording: "records office ne jawab nahi diya". Caption: "the meter says what, the recording says why". A hall closes and its logbook goes with it. So each hall sends a copy of its logbook to the landlord's CCTV room, filed by service and by hall. A shelf of recordings marked "kept forever" and a rent meter ticking; a better shelf marked "30 days". A clerk searches all recordings at once for one word, and a tally counter clicks every time the word "payment failed" appears; an alarm is clipped to the counter. Then a public-address notice board "ops-alerts": alarms and other services pin messages on it; staff subscribe by email, phone or another desk, and must confirm before they get anything. Last, a money meter with a bell at 80 percent of the month's budget.]**

**(Voiceover):**
Meter batata hai ki gadbad hui: errors badh gaye. Recording batati hai kyun: records office ne jawab nahi diya. Dono ke bina tasveer adhoori hai. Session 5 mein humne hall ki logbook padhi thi. Par agar hall hi chhod diya gaya, to uski logbook bhi saath gayi. Isliye har hall apni logbook ki copy landlord ke CCTV room mein bhejta hai, jahan wo service ke hisaab se aur hall ke hisaab se rakhi jaati hai. Recordings kabhi khud nahi hatti, aur unka kiraya chalta rehta hai, isliye bataana padta hai ki kitne din rakhni hain. Ek clerk saari recordings mein ek saath koi shabd dhoondh sakta hai, aur ek counter har baar click karta hai jab "payment failed" jaisa shabd aaye; us counter par bhi alarm lag sakta hai. Ab alarm ka message kis tak pahunche? Landlord ka public-address system: ek notice board, jis par alarm aur doosri services message lagati hain. Staff email, phone ya kisi aur desk se us board ko sunta hai, aur sunne se pehle ek baar haan karna padta hai. Aur ek meter paise ka bhi: mahine ke budget ka assi percent hote hi ghanti. Ab asli naam.

### [01:55 – 02:45] Scene 2: Ab Asli Naam: CloudWatch Logs, Insights aur SNS
**[VISUAL: A decoder card: the recording → a log line; the CCTV room → CloudWatch Logs; filed by service / by hall → a log group / a log stream; kept forever → the default retention "Never expire"; searching all recordings → CloudWatch Logs Insights; the word counter → a metric filter; the notice board → an SNS topic; pinning a message → publish; staff who listen → subscriptions (email, SMS, HTTPS, Lambda, SQS); saying yes first → confirming a subscription; the money meter → AWS Budgets (and the `EstimatedCharges` metric).]**

**(Voiceover):**
Graph batata hai ki errors badh gaye. Log batata hai ki kyun: "database connection timeout". Session 5 mein humne logs ko ek server ke andar padha tha. Par agar instance hi gayab ho jaaye, ya Auto Scaling ne use hata diya, to uski log files bhi saath gayi. Isliye logs ko instance se bahar ek central jagah bhejna zaroori hai: CloudWatch Logs. CCTV room CloudWatch Logs hai, recordings mein khoj Logs Insights, shabd ka counter metric filter, aur public-address board SNS topic. Sab ab ek ek karke.

### [02:45 – 03:45] Scene 2: CloudWatch Logs: Group, Stream, Retention
**[VISUAL: A log group `/atithi/booking/app` with a log stream per instance. A retention dropdown "Never expire" highlighted red, and "30 days" selected. An instance running the CloudWatch agent with an IAM role allowing `logs:PutLogEvents`.]**

**(Voiceover):**
Log group ek application ya service ka hota hai, jaise `/atithi/booking/app`. Log stream ek source ka, jaise ek instance. Instance se logs bhejne ke liye CloudWatch agent lagta hai, aur instance ko Session 9 ka IAM role chahiye jisme logs likhne ki ijaazat ho. Ek jaal: log group ki retention by default kabhi expire nahi hoti, aur storage ka paisa chalta rehta hai. Isliye har log group par retention likho, jaise tees din. Lambda ke logs `/aws/lambda/FUNCTION-NAME` naam ke group mein apne aap aate hain. Aur ek cheez dhyaan mein rakho: log jitne zyada bhejoge, utna bill, isliye debug logs hamesha nahi.

### [03:45 – 04:50] Scene 3: Logs Insights aur Metric Filter
**[VISUAL: A Logs Insights query: `fields @timestamp, @message | filter @message like /ERROR/ | stats count() by bin(5m)`. A line chart of errors per five minutes. Beside it, a metric filter turning the word `ERROR` into a metric `ErrorCount`, and an alarm on it.]**

**(Voiceover):**
Logs Insights ek query tool hai. Ek line: `fields @timestamp, @message | filter @message like /ERROR/ | stats count() by bin(5m)`, aur aapko har paanch minute mein errors ki ginti ka graph milta hai. Ye bash ke `grep ERROR | wc -l` ka cloud wala roop hai, jo hazaaron instances ke logs par ek saath chalta hai. Aur ek aur tareeka hai: metric filter. Aap kehte ho "jab log mein ERROR shabd aaye, to ek metric ka count ek badhao", aur ab us metric par alarm bana sakte ho. Isse wo cheezein bhi alarm ban jaati hain jo AWS ke apne metrics mein nahi hotin, jaise "payment failed" line.

### [04:50 – 05:55] Scene 4: SNS: Topic aur Subscription
**[VISUAL: An SNS topic `ops-alerts`. Publishers on the left (CloudWatch alarm, S3, Lambda). Subscribers on the right (email, SMS, HTTPS endpoint, Lambda, SQS). A "Confirm subscription" email with a link.]**

**(Voiceover):**
SNS, Simple Notification Service, ek publish-subscribe service hai. Topic ek naam wala channel hai, jaise `ops-alerts`. Publishers us par message publish karte hain: alarm, S3, ya koi Lambda. Subscribers us topic ko subscribe karte hain: email, SMS, ek HTTPS endpoint, Lambda ya SQS queue. Ek hi message kai subscribers ko ek saath jaata hai, jise fan-out kehte hain. Email subscription ko confirm karna padta hai, ek link click karke, jaise koi aapka email dusron ke naam par na daal de. Production mein alerts chat tool ya on-call system tak jaate hain. Aur topic par kaun message daal sakta hai, ye bhi ek policy hai, Session 12 ki bucket policy jaisi.

### [05:55 – 06:55] Scene 5: Kharch ka Alarm: Budget aur Billing
**[VISUAL: Two cards. Card 1: AWS Budgets, monthly budget with alerts at 80% actual and 100% forecast. Card 2: a CloudWatch billing metric `EstimatedCharges` in the us-east-1 region only. Both connect to an SNS topic.]**

**(Voiceover):**
Ek alarm aisa bhi chahiye jo kharch par nazar rakhe. Session 8 mein humne budget banaya tha, aur wahi sabse aasaan tareeka hai: AWS Budgets, jisme aap mahine ka kharch tay karte ho aur alert tab aata hai jab asli kharch assi percent par pahunche, aur jab forecast poore budget se upar jaaye. Dusra tareeka CloudWatch ka billing metric hai, `EstimatedCharges`, par ye sirf us-east-1 region mein dikhta hai aur account mein billing alerts ka option on karna padta hai. Dono alert ek SNS topic par bhej sakte ho. Ek pakki aadat: lab ke din bhi, shuru karne se pehle, ye alert on ho.

### [06:55 – 10:00] Scene 6: Lab: Alarm se Email
**[VISUAL: Console: SNS → Create topic `ops-alerts` → Create subscription: email → confirm in inbox. Edit the CPU alarm to notify the topic. Run `stress` again; an email arrives with the alarm name and reason.]**

**(Voiceover):**
Lab. SNS mein topic `ops-alerts` banao. Ek subscription banao, protocol email, apna address do, aur inbox mein aaya hua link click karke confirm karo. Pichhle alarm ko edit karo, uske action mein ye topic jodo, aur `stress --cpu 2 --timeout 300` dobara chalao. Kuch minute mein ALARM ka email aayega, aur stress ke baad OK ka. Phir ek chhota Logs Insights query likho: agar aapne instance ke logs bheje hain to `ERROR` ginti, nahi to `/var/log/syslog` ek agent se bhej kar dekho. Aakhir mein AWS Budgets mein ek chhota monthly budget aur usi topic par alert lagao. Isse sab alert ek hi jagah aate hain.

### [10:00 – 10:20] Scene 7: Recap aur Bridge
**[VISUAL: A card: "log group retention · Logs Insights · metric filter · SNS topic, subscribers, confirm · budget alert before the lab". Then a teaser frame from the story: a hall open all day for a three-second job, and a freelancer at a door with a bell.]**

**(Voiceover):**
Recap: CloudWatch Logs, Insights, SNS aur kharch ka alarm. Ab ek naya sawaal: ek chhote kaam ke liye poora server chalaayein? Nahi. Lambda. Kahaani mein agla kadam: ek freelancer jo sirf ghanti bajne par aata hai.

---

# 📺 EPISODE 3: Lambda

### [00:00 – 02:00] Scene 1: Ek Kaam, Poora Hall (sirf kahaani)
**[VISUAL: A hall kept open 24 hours to shrink one room photo each hour; its meter shows 99% idle. Then a freelancer who comes only when a bell rings, does the job, and leaves; the bill counts only the seconds he worked. He is given a desk of a chosen size (a bigger desk also means a faster worker) and at most fifteen minutes per job. He wears a duty badge that says what he may touch; the bell has its own list of who may ring it. His first visit of the day is slower while a fresh desk is set up. When a bell rings and he walks away, the landlord tries twice more, then puts the job in a failed-jobs tray. A sign: "the same job may come twice; doing it twice must be harmless". Only so many freelancers can work at once, and a hundred freelancers each opening their own counter at the records office is a problem.]**

**(Voiceover):**
Atithi har room photo ka ek chhota thumbnail banana chahta hai. Kaam teen second ka hai. Uske liye ek poora hall chaubees ghante khula rakhein, jabki wo ninyaanve percent khaali baitha rahe? Landlord ka doosra jawab hai ek freelancer: wo tab hi aata hai jab ghanti bajti hai, ek kaam karta hai, aur chala jaata hai. Paisa sirf utne second ka jitna usne kaam kiya. Use ek desk milti hai jiska size aap chunte ho, aur badi desk ka matlab tez kaam bhi. Ek kaam ke liye zyada se zyada pandrah minute. Uske paas ek duty badge hai jo batata hai wo kya chhoo sakta hai, aur ghanti ki apni list hai ki kaun use baja sakta hai: do alag cheezein. Din ki pehli visit thodi dheemi hoti hai, kyunki nayi desk lagti hai. Agar ghanti baji aur freelancer kaam adhoora chhod gaya, to landlord do baar aur koshish karta hai, phir kaam failed-jobs tray mein rakh deta hai. Isliye kaam aisa ho ki do baar ho jaaye to bhi nuksaan na ho. Aur ek saath gine-chune freelancer hi aa sakte hain. Sau freelancer ek saath records office ke sau counter khol dein, to wahan bhi mushkil. Ab asli naam.

### [02:00 – 03:25] Scene 2: Ab Asli Naam: Lambda aur Serverless
**[VISUAL: A decoder card: the freelancer → an AWS Lambda function; the bell → an event; paying only for the seconds worked → pay per request and per duration; the desk size → memory (which also sets CPU); fifteen minutes → the maximum timeout; the duty badge → the execution role; who may ring the bell → the function's resource-based policy; the slow first visit → a cold start (a new execution environment); the landlord trying again → async retries; the failed-jobs tray → a dead-letter queue or failure destination; harmless if done twice → idempotent; only so many at once → concurrency limits; a hundred counters → too many database connections (RDS Proxy). Then an event entering a function box: handler, runtime (Python), memory, timeout, execution role; a "cold start" delay on the first call and a warm call that is instant.]**

**(Voiceover):**
Freelancer AWS Lambda hai, aur is soch ko serverless kehte hain: server hai, par use aap nahi sambhalte. Aap sirf us waqt ka paisa dete ho jab function chal raha tha. Lambda function ek handler hai, jo event milne par chalta hai. Aap runtime chunte ho, jaise Python. Memory tay karte ho, aur usi se CPU bhi tay hoti hai, kyunki zyada memory ka matlab zyada CPU. Timeout tay karte ho, jo zyada se zyada pandrah minute hota hai. Function ko ek execution role chahiye, Session 9 jaisa IAM role, jisme likha ho wo kya kar sakta hai. Pehli baar chalte waqt thodi der lagti hai, jise cold start kehte hain: AWS ek naya execution environment banata hai aur aapka initialisation code chalata hai. Lambda lambe chalne wale ya bahut bhaari kaam ke liye nahi hai, par chhote event-driven kaam ke liye bahut accha hai.

### [03:25 – 04:30] Scene 3: Handler, Event aur Environment
**[VISUAL: A Python file in the console editor with `def lambda_handler(event, context):`. A test event JSON. An Environment variables panel with `GREETING`. A CloudWatch Logs link showing `START`, `END`, `REPORT` lines with duration and memory used.]**

**(Voiceover):**
Python mein handler aisa dikhta hai: `def lambda_handler(event, context):`. `event` mein event ka data hota hai, aur `context` mein function ki jaankari. Jo aap return karte ho wo caller ko jaata hai. Settings ko code mein nahi, environment variables mein rakho, jaise Session 6 mein humne limit ko parameter banaya tha. `print` ya `logging` ka output CloudWatch Logs mein khud pahunchta hai. Har invocation ke aakhir mein ek REPORT line aati hai jisme duration aur memory dikhti hai, jo memory tay karne mein kaam aati hai. Dependencies badi hon to layers ya container image ka upyog hota hai, aur code ki size ki bhi seema hai.

### [04:30 – 05:45] Scene 4: Role aur Permission: Do Alag Cheezein
**[VISUAL: Two arrows around a function. Arrow A, "execution role": function → S3, DynamoDB, logs. Arrow B, "resource policy": S3 or SNS → function. A red cross where the second one is missing, with the message "AccessDenied: cannot invoke".]**

**(Voiceover):**
Lambda mein do alag ijaazatein hoti hain, aur log aksar mila dete hain. Pehli: function ko kya karne ki ijaazat hai. Wo execution role se aati hai: jaise `s3:GetObject` aur logs likhna. Doosri: function ko kaun invoke kar sakta hai. Wo function ki apni resource-based policy se aati hai: S3 ko function invoke karne ka haq hai ya nahi. Ye wahi identity policy aur resource policy ka farq hai jo Session 9 mein tha. Console mein trigger jodte waqt doosri ijaazat apne aap lag jaati hai, par CLI ya Terraform mein haath se likhni padti hai. Aur ek aur baat: agar function ko VPC ke andar chalana ho, jaise private subnet ka database padhne, to use internet ke liye Session 14 ka NAT gateway chahiye.

### [05:45 – 07:05] Scene 5: Kitni Baar Chalega aur Kitni Der
**[VISUAL: A pie of invoke types: synchronous (caller waits) and asynchronous (caller leaves). An async event failing, a retry arrow twice, then a dead-letter box. A concurrency bar with a "reserved" limit.]**

**(Voiceover):**
Lambda do tarah se bulaya jaata hai. Synchronous: caller intezaar karta hai aur jawab leta hai. Asynchronous: caller event bhej kar aage badh jaata hai, jaise S3 ya SNS. Async mein agar function fail ho, to Lambda do baar khud dobara koshish karta hai, aur phir bhi fail ho to event ko ek dead-letter queue ya destination mein rakh sakta hai, taaki wo khoye na. Isliye function ko aisa likhna chahiye ki ek hi event do baar aaye to bhi nuksaan na ho, yaani idempotent. Ek aur seema: ek saath kitne function instances chal sakte hain. Ise account ki concurrency kehte hain, aur ek function ko poori limit khane se rokne ke liye reserved concurrency lagti hai. Session 13 ka database connection wala sawaal yahin wapas aata hai: sau functions ek saath sau connections kholenge.

### [07:05 – 10:00] Scene 6: Lab: Pehla Lambda Function
**[VISUAL: Console: Create function `hello-atithi`, Python runtime, new role with basic logging. Paste the code, set `GREETING`, Test with `{"name": "Asha"}`, see the result and the REPORT line.]**

**(Voiceover):**
Lab. Lambda console mein ek function banao, naam `hello-atithi`, runtime Python. Code:
```python
import os, json
def lambda_handler(event, context):
    name = event.get("name", "guest")
    greeting = os.environ.get("GREETING", "Namaste")
    print(f"invoked for {name}")
    return {"statusCode": 200, "body": json.dumps({"message": f"{greeting}, {name}!"})}
```
Environment variable `GREETING` set karo, aur test event `{"name": "Asha"}` se chalao. Result dekho, phir CloudWatch Logs mein jaakar `START`, `END` aur `REPORT` lines. Memory ko 128 se 512 karke dobara chalao, aur duration aur cost ka farq dekho. Function ki execution role mein sirf basic logging ki ijaazat hai, usse zyada abhi kuch nahi chahiye.

### [10:00 – 10:25] Scene 7: Recap aur Bridge
**[VISUAL: A card: "event → handler · role (what it may do) vs resource policy (who may call) · memory sets CPU · timeout ≤ 15 min · async retries, idempotent". Then a teaser frame from the story: a photo box dropped into the warehouse, and a bell ringing for the freelancer.]**

**(Voiceover):**
Recap: Lambda, handler, execution role aur resource policy. Ab asli maza: function ko events se jodna, jaise S3 mein photo aate hi kaam shuru ho jaana. Kahaani mein agla kadam: warehouse ki ghanti, aur landlord ka ghanti desk.

---

# 📺 EPISODE 4: Events aur Automation

### [00:00 – 01:45] Scene 1: Photo Aayi, Thumbnail Bana (sirf kahaani)
**[VISUAL: Atithi's staff drop a room photo into the warehouse. A bell rings; the freelancer makes a small copy on another shelf. No hall is shown. Then the many bells: the warehouse's bell, a public-address announcement, a request at the front door, a token in a queue, and a central bell desk with two kinds of rules: a timetable ("every night at...", written in world time, not Indian time) and "when this happens anywhere in Atithi's account". Two traps: the freelancer puts his copy on the same shelf the bell listens to, so the bell rings again and again with a rising bill; and box labels arrive written in a coded form, with spaces as "+", so the freelancer cannot find the box unless he decodes the label first.]**

**(Voiceover):**
Atithi ka staff warehouse mein ek room ki photo daalta hai, aur kuch hi second mein uska thumbnail ban jaata hai, aur kisi ne kuch nahi chalaya. Ek ghatna ghanti bajati hai, aur ghanti freelancer ko bulaati hai. Koi baar baar nahi poochta, "kuch aaya?" Raat ko koi photo nahi aayi, to ek paisa nahi laga. Ghantiyan kai tarah ki hain: warehouse ki ghanti, public-address ka elaan, front door par ek request, queue mein ek token, aur landlord ka ek bada ghanti desk. Us desk par do tarah ke niyam: ek timetable, jaise "roz raat", jo duniya ke samay mein likha jaata hai, Indian time mein nahi; aur "jab Atithi ke account mein kahin ye ho". Do jaal bhi hain. Pehla: freelancer apni copy usi shelf par rakh de jahan ki ghanti sunta hai, to ghanti phir bajegi, phir copy, phir ghanti, aur bill badhta rahega. Doosra: box ke label ek coded roop mein aate hain, jahan space ki jagah plus hota hai. Label decode kiye bina freelancer ko box milega hi nahi. Ab asli naam.

### [01:45 – 02:55] Scene 2: Ab Asli Naam: Event Sources aur EventBridge
**[VISUAL: A decoder card: a photo lands → an S3 event notification; the bells → event sources (S3, SNS, API Gateway, SQS, EventBridge); the central bell desk → Amazon EventBridge; the timetable → an EventBridge schedule (cron or rate, in UTC); "when this happens" → an event pattern rule; the shelf trap → a recursive invocation loop; the coded label → a URL-encoded key (`unquote_plus`). Then a hub with arrows into a function from all five sources.]**

**(Voiceover):**
Ye event-driven architecture hai: ek event doosre kaam ko trigger karta hai, polling ke bina. Lambda ko kai event sources bula sakte hain. S3 ka event, jaise "naya object aaya". SNS ka message. API Gateway ke zariye ek HTTP request. SQS queue ka message. Aur Amazon EventBridge, jo events ko rules se route karta hai. EventBridge ek schedule par chala sakta hai, jaise cron ki tarah "roz raat", ya kisi event pattern par, jaise "koi EC2 instance stop hua". Yaad hai Session 6 ka cron? EventBridge schedule uska cloud wala roop hai, jisme server ki zaroorat nahi. Ek dhyaan: EventBridge ka cron UTC mein chalta hai, India ke samay mein nahi, isliye ghante ka hisaab sahi karo.

### [02:55 – 03:55] Scene 3: Do Khatarnak Jaal
**[VISUAL: Left: an upload to S3 triggers a function that writes its output into the same prefix, which triggers it again, drawn as a spiral with a rising bill. Right: an S3 event key `rooms%2F101%2Ffront+photo.jpg` and the decoded `rooms/101/front photo.jpg`.]**

**(Voiceover):**
Do jaal yaad rakho. Pehla: S3 upload par Lambda chalta hai, aur wo apna output usi bucket aur usi prefix mein likhta hai. Naya object aaya, to event phir aata hai, phir naya object, aur ye loop chalta rehta hai, aur bill badhta rehta hai. Hal: output alag bucket ya alag prefix mein likho, aur trigger par prefix aur suffix ka filter lagao, jaise sirf `uploads/` aur `.jpg`. Doosra jaal: S3 event mein key URL-encoded aati hai. Space plus ban jaata hai, aur slash `%2F`. Isliye Python mein `urllib.parse.unquote_plus` se decode karo, nahi to function ko object milega hi nahi.

### [03:55 – 05:00] Scene 4: Failure Ke Liye Taiyar
**[VISUAL: An async failure path: function error → two retries → dead-letter queue → an alarm on queue length → a message to `ops-alerts`. A second panel: a function log filtered for `Task timed out`.]**

**(Voiceover):**
Function fail ho sakta hai: timeout, galat input, ya koi aur service dheemi. Isliye teen cheezein pehle se lagao. Ek, dead-letter queue ya failure destination, taaki asafal events khoyein nahi. Do, us queue ya function ke errors par alarm, jo Episode 2 ke `ops-alerts` topic par jaaye. Teen, timeout ko soch kar rakho, na bahut chhota, na maximum. Aur ek puraani aadat ka yahan bhi faayda: function ko chhota rakho, ek hi kaam karo, aur uske logs mein "event kya tha, kya kiya, kitna time laga" teen cheezein hamesha likho. Kal subah jab koi poochega ki ek photo ka thumbnail kyun nahi bana, to jawab logs mein hona chahiye.

### [05:00 – 08:25] Scene 5: Lab: Raat ko Dev Instances Band
**[VISUAL: A Lambda `stop-dev` with a role that allows only `ec2:DescribeInstances` and `ec2:StopInstances`. Code using `boto3`, filter `tag:Env=dev`, `instance-state-name=running`. An EventBridge schedule `cron(0 20 * * ? *)` with a note "UTC, 01:30 in India".]**

**(Voiceover):**
Lab 1. Session 7 ka boto3 wapas. Ek Lambda `stop-dev` banao:
```python
import boto3
ec2 = boto3.client("ec2")
def lambda_handler(event, context):
    r = ec2.describe_instances(Filters=[
        {"Name": "tag:Env", "Values": ["dev"]},
        {"Name": "instance-state-name", "Values": ["running"]}])
    ids = [i["InstanceId"] for x in r["Reservations"] for i in x["Instances"]]
    if ids:
        ec2.stop_instances(InstanceIds=ids)
    print(f"stopped: {ids}")
    return {"stopped": ids}
```
Role mein sirf `ec2:DescribeInstances` aur `ec2:StopInstances`. Pehle haath se test karo, phir EventBridge mein ek schedule banao, jaise `cron(0 20 * * ? *)`. Ye time hamesha UTC mein hota hai: bees baje UTC India mein raat ke ek bajke tees minute hote hain. Pehle yahan `cron(30 15 * * ? *)` likha tha, jo India mein raat ke nau baje banta hai; humne ghadi se jodkar dekha. Dhyaan: sirf Env equals dev wale instances band honge, production ke nahi. Ye tag ka hi kaam hai jo Session 8 mein shuru kiya tha.

### [08:25 – 11:25] Scene 6: Lab: S3 Event se Lambda
**[VISUAL: S3 → Properties → Event notifications → prefix `uploads/`, suffix `.jpg`, destination the function `photo-logger`. The function code prints the decoded key. Upload `uploads/room 101.jpg`; CloudWatch Logs shows `room 101.jpg`.]**

**(Voiceover):**
Lab 2. Ek naya function `photo-logger`:
```python
import urllib.parse
def lambda_handler(event, context):
    for rec in event["Records"]:
        bucket = rec["s3"]["bucket"]["name"]
        key = urllib.parse.unquote_plus(rec["s3"]["object"]["key"])
        print(f"new photo: s3://{bucket}/{key}")
```
Session 12 ke bucket par event notification lagao: prefix `uploads/`, suffix `.jpg`, destination yahi function. `uploads/room 101.jpg` naam ki file upload karo, jisme space hai, aur CloudWatch Logs mein dekho ki naam sahi decode hua hai. Ab dekho ki function ko resource policy ne kaise ijaazat di. Aakhir mein safai: dono schedule aur triggers, functions, alarm, topic aur budget alert. Lab ke baad `stop-dev` ka schedule zaroor hata do, nahi to wo chalta rahega.

### [11:25 – 12:15] Scene 7: Recap aur Bridge
**[VISUAL: A card: "sources: S3, SNS, API, SQS, EventBridge · UTC cron · no output into the trigger prefix · decode the key · DLQ + alarm · clean up schedules". Then a teaser frame from the story: Atithi's head office, designers at their desks and a vault where every revision of every blueprint is kept.]**

**(Voiceover):**
Recap: AWS ka poora safar: EC2, storage, networking, database, monitoring aur Lambda. Par ek sawaal baaki hai: ye jo humne banaya, uska code aur config kahan hai? Kal agar koi galti se kuch badal de, to purani haalat wapas kaun layega? Agla module Git ka hai, jahan har badlaav ka poora record rakha jaata hai. Kahaani mein agla kadam: landlord ke campus se Atithi ke head office tak, jahan designers blueprints likhte hain aur ek vault har revision sambhalta hai.

---

# 📎 Student handout: Session 15 cheat sheet
*Not spoken. Shown on screen at the end, or given as a download.*

| Cheez | Yaad rakho |
|---|---|
| Metric | Namespace + naam + dimension; EC2 basic 5 min, detailed 1 min |
| Memory aur disk | OS ke andar ke metrics: CloudWatch agent chahiye |
| Dekhne wali chaar cheezein | Latency, traffic, errors, saturation |
| Alarm | Shart + period + kitni readings; states OK, ALARM, INSUFFICIENT_DATA; missing data setting |
| Alarm action | SNS, Auto Scaling, EC2 reboot / recover / stop |
| Logs | Group, stream; retention hamesha set karo; Lambda logs `/aws/lambda/NAME` |
| Logs Insights | `filter` + `stats count() by bin(5m)`; metric filter se log ka alarm |
| SNS | Topic, subscribers (email, SMS, HTTPS, Lambda, SQS); email confirm; fan-out |
| Kharch | AWS Budgets pehle; `EstimatedCharges` sirf us-east-1 |
| Lambda | Handler, runtime, memory (CPU bhi), timeout ≤ 15 min, cold start |
| Do ijaazatein | Execution role (kya kar sakta hai) vs resource policy (kaun bula sakta hai) |
| Async | Retry, dead-letter queue, idempotent function; concurrency limit |
| Event sources | S3, SNS, API Gateway, SQS, EventBridge (cron UTC) |
| Do jaal | Output usi prefix mein nahi; S3 key `unquote_plus` se decode |
| Safai | Schedules, triggers, functions, alarms, topic, budget |

**Kahaani se asli naam (notebook ke liye):**

| Kahaani | Asli naam |
|---|---|
| Landlord ke meters | CloudWatch metrics |
| Hall ke andar Atithi ka meter box | CloudWatch agent |
| Chaar dial | Latency, traffic, errors, saturation |
| Meter par chipka alarm, uske teen rang | CloudWatch alarm: OK, ALARM, INSUFFICIENT_DATA |
| CCTV room, service aur hall ke hisaab se | CloudWatch Logs: log group, log stream |
| Recordings mein khoj, shabd ka counter | Logs Insights, metric filter |
| Public-address notice board, sunne wale | SNS topic, subscriptions |
| Paise ka meter | AWS Budgets |
| Freelancer, ghanti | Lambda function, event |
| Desk ka size, pandrah minute | Memory (aur CPU), timeout |
| Freelancer ka badge / ghanti ki list | Execution role / resource-based policy |
| Din ki pehli dheemi visit | Cold start |
| Failed-jobs tray | Dead-letter queue |
| Ghanti desk, timetable, "jab ye ho" | EventBridge, schedule (UTC), event pattern rule |
| Coded label | URL-encoded S3 key |

