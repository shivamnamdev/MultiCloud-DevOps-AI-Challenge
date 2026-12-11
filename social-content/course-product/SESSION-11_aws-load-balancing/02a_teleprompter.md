# 🎙️ 02a: TELEPROMPTER / READ-ALOUD SCRIPT: SESSION-11_aws-load-balancing

*Extracted word-for-word from `02_script.md` by `tools/teleprompter/extract.py` (voiceover prose only; [VISUAL] directives, code fences and metadata removed; markdown stripped). If you edit spoken text, edit the script first, then re-run extraction. `teleprompter/` videos are built from this file.*

**Spoken words:** ~1,760 · **Episodes:** 4

---

# EPISODE 1: Load Balancer kyun

## Do Server, Do Address

Do server hain, do public address. User ko kaun sa dein? Pehla de diya aur wo gir gaya, to doosra theek hone ke bawajood user ke liye site band hai. Chahiye ek hi address, jo peeche chalte servers mein request bhej sake.

## Load Balancer ke Teen Kaam

AWS mein ye service Elastic Load Balancing hai. Teen kaam. Ek, requests ko instances mein baantna. Do, health check: har instance ko baar baar chhoti request bhejna, aur jo fail ho use traffic se hatana. Teen, users ko ek hi DNS naam dena, jabki peeche instances badalte, badhte aur ghat-te rehte hain. Load balancer kai Availability Zones mein chalta hai, isliye ek zone ki dikkat se poori site band nahi hoti. Auto Scaling ginti sambhalta hai, load balancer traffic ka raasta.

## Baantne ke Tareeke aur Stickiness

ALB default mein round robin karta hai, baari baari. Doosra tareeka: jis instance par sabse kam requests chal rahi hain. Aur agar user ka session ek instance ki memory mein rakha hai, to sticky session, ek cookie se, use usi instance par bhejta rehta hai. Dikkat ye hai ki wo instance gaya to session bhi gaya. Behtar: session database ya cache mein rakho, taaki koi bhi instance kisi bhi user ko sambhal le.

## Logs mein Sabka IP Ek Jaisa?

Load balancer lagate hi access log mein har request ek private IP se aati dikhegi: wo load balancer ka hai, user ka nahi. User ka asli IP ALB X-Forwarded-For header mein bhejta hai. Nginx ke log format mein use jodna padta hai. Dhyaan: ye header client khud bhi bhej sakta hai. ALB apna wala sabse aakhir mein jodta hai, isliye bharosa us aakhri value par karo, pehli par nahi.

## Lab: Do Instances, Do Pages

Is session ka ticket, ATITHI-011. Mrs. Mehta kehti hain: "Guests ko ek hi address pata ho, aur ek server kharab ho jaye to guests ko pata na chale." Done when: do instances requests baantein, instances sirf load balancer se sunein, aur kharab instance apne aap badle.

Lab. Do Ubuntu instances, do alag AZs mein, ye user data, aur security group mein 80. Dono ke public address do tabs mein kholo. Do alag hostname dikhne chahiye. Yahi do server agle episodes mein load balancer ke peeche jaayenge. Aaj hi aage nahi badh rahe, to abhi terminate kar do aur baad mein dobara banao.

## Recap aur Bridge

Recap: load balancer baantta hai, jaanchta hai, aur ek naam deta hai. AWS mein iske do mukhya prakaar hain. Kaun sa kab? Agle episode mein.

---

# EPISODE 2: ALB vs NLB

## Galat Load Balancer Chun Liya

Requirement thi: /api ek service ko, /photos doosri ko. Kisi ne Network Load Balancer bana diya, aur usme path likhne ki jagah hi nahi. Prakaar pehle samajhna padta hai.

## Application Load Balancer

Application Load Balancer, ALB, layer 7 par kaam karta hai, yaani HTTP samajhta hai. Path, host naam, header ya query dekh kar routing karta hai. /api/* ek set ko, /photos/* doosre ko, admin.atithi.example teesre ko. Ek ALB ke peeche kai services chal sakti hain, isliye microservices aur containers ke liye aam chunav yahi hai. HTTPS, HTTP/2, WebSocket aur gRPC bhi sambhalta hai.

## Network Load Balancer

Network Load Balancer, NLB, request ke andar HTTP nahi padhta. Wo layer 4 par TCP, UDP aur TLS connections bahut tez aur kam deri se aage bhejta hai. Har AZ mein ek static IP milta hai, jo tab kaam aata hai jab client ko firewall mein fixed address likhna ho. Instance targets ke saath client ka IP aam taur par waisa hi pahunchta hai. Gateway Load Balancer security appliances ke liye hai, aur Classic Load Balancer purana hai. Seedha niyam: HTTP ke liye ALB; non-HTTP, bahut tez traffic ya fixed address ke liye NLB.

## Listener aur Rules

Listener batata hai kis port aur protocol par suno, jaise 80 ya 443. Uske andar rules, aur har rule ki ek priority number. Chhota number pehle dekha jaata hai, aur pehla match chal jaata hai. Koi match na ho to default rule. Isliye khaas rules upar rakho aur chaude rules neeche, warna chaudi condition sab kuch pakad legi.

## Kharcha: Ek ALB ya Paanch?

ALB ka bill do hisson mein aata hai: jitne ghante wo bana raha, aur jitni capacity use hui, jise LCU kehte hain. Paanch chhoti services ke paanch ALB yaani paanch ghante wale charge. Ek ALB ke paanch rules sasta padta hai, par ek galat rule sab par asar kar sakta hai. Alag teams ke liye alag ALB bhi sahi ho sakta hai. Aur khaali ALB bhi bill banata hai.

## Lab: Faisla Karo

Lab, kagaz par. Chhe cases, har ek ke saath ek line mein wajah likho. Path ke hisaab se routing. UDP wala game server. Client ko fixed address chahiye. Aam website, HTTP routing ke saath. Bahut zyada TCP traffic, HTTP padhne ki zaroorat nahi. WebSocket chat app. Video roko aur pehle khud likho. Jawab: ALB, NLB, NLB, ALB, NLB, ALB. Ek ulta sawaal: ALB bhi chahiye aur fixed address bhi? Aage NLB laga sakte ho, ya Global Accelerator. Interview mein jawab se zyada wajah poochhi jaati hai.

## Recap aur Bridge

Recap: ALB aur NLB, listener aur rules. Ab andar ke hisse: target kab healthy maana jaata hai, HTTPS, aur apna domain.

---

# EPISODE 3: Target Groups, Health Checks, TLS aur Route 53

## Instance Running, Target Unhealthy

EC2 console kehta hai instance running hai. Target group kehta hai unhealthy. Dono sach hain. Running ka matlab machine chalu hai, healthy ka matlab application sahi jawab de rahi hai.

## Target Group aur Health Check

Target group wo set hai jise load balancer traffic bhejta hai: instances, IP addresses ya Lambda function. Health check mein path, interval aur ginti hoti hai. Hamare run mein defaults: path slash, har tees second jaanch, paanch baar pass to healthy, do baar fail to unhealthy, aur paanch second ka timeout. Achha health endpoint zaroori hisse bhi dekhta hai, par halka rehta hai. Aur dhyaan: database check jodoge to database girne par saare targets ek saath fail honge. Aisi haalat mein ALB sab targets ko traffic bhejta rehta hai, band nahi karta.

## HTTPS aur ACM

HTTPS ke liye certificate chahiye. AWS Certificate Manager, ACM, se certificate lo aur ALB ke 443 listener par lagao. Encryption ALB par khulta hai, ise TLS termination kehte hain. Peeche instances tak HTTP bhej sakte ho, ya zaroorat ho to dobara HTTPS. Port 80 ka listener 443 par redirect karo. Certificate ek domain ke naam par milta hai, aur ACM sabit karwata hai ki domain aapka hai, aam taur par ek DNS record se. Isliye ye hissa apne domain ke saath hi chalega.

## Apna Domain: Route 53

Users ko ALB ka lamba naam nahi, www wala naam chahiye. AWS ki DNS service Route 53 hai. Us mein domain ka hosted zone banao, yaani us domain ke records ki jagah. Zone chaar name servers deta hai; unhe domain registrar par daalo. Phir www ke liye A record, alias on, target ALB. Alias isliye ki ALB ke IP badalte rehte hain aur Route 53 unhe khud follow karta hai. Zone ke sabse upar wale naam, atithi.example, par CNAME nahi ban sakta; alias ban sakta hai. Route 53 mein weighted, latency aur failover routing bhi hai. Ye hissa humne khud test nahi kiya.

## Unhealthy ki Wajah Padho

Target ke saamne wajah likhi hoti hai. Timeout ho to jaanch pahunchi hi nahi: security group ya port dekho. Galat status code ho to path ya application. FailedHealthChecks ho to instance ke andar jao: service chal rahi hai, sahi port par sun rahi hai? curl localhost se pehle andar se jaancho, phir bahar ki taraf badho.

## Lab: ALB Banao

Lab. Target group web-tg, HTTP 80, path slash, aur dono instances register karo. Phir Application Load Balancer: internet-facing, do AZs ke subnets, apna alag security group jisme 80 sabke liye. Listener 80 se web-tg par forward. Hamare run mein load balancer lagbhag do minute mein active hua, aur targets uske do minute baad healthy. Das requests bhejo aur hostname gino: paanch aur paanch. Ye round robin aapne khud dekha. Dhyaan: load balancer har ghante paisa leta hai. Episode 4 aaj nahi karna to load balancer, target group aur instances abhi delete karo.

## Recap aur Bridge

Recap: target group, health check, HTTPS aur Route 53. Ab server jaan boojh kar todenge, aur dekhenge user ko kya dikhta hai.

---

# EPISODE 4: ALB + ASG aur Debugging

## Kuch Requests 502

Site chal bhi rahi hai aur nahi bhi. Kuch requests 200, kuch 502. Ek instance ka nginx band hai, aur load balancer ko abhi pata nahi chala. Aaj ye khud dekhenge, aur kharab server ko apne aap badalwayenge.

## Security Group Chain

Instances ko seedha internet se milne ki zaroorat nahi. ALB ke security group mein 80 aur 443 sabke liye. Instances ke group mein port 80 ka source IP range nahi, ALB ka security group likho. Hamare run mein instance ke public address par seedhi request timeout ho gayi, aur ALB ke raaste site chalti rahi. Session 14 mein instances ko private subnet mein le jaayenge.

## ASG ko Target Group se Jodo

ASG ko target group se attach karo, to naye instances khud register hote hain. Phir health check type mein ELB chalu karo. Sirf EC2 check se group machine ki kharabi pakadta hai; nginx band ho aur machine chalu ho to use theek maanta hai. ELB check ke saath load balancer ka unhealthy bhi gina jaata hai. Grace period do, taaki boot hota instance turant na hataya jaye. Aur hataate waqt deregistration delay chal rahi requests ko poora hone deta hai; default paanch minute.

## 502, 503, 504

Teen numbers, teen raaste. 502: ALB ko target se sahi jawab nahi mila; connection toota ya refuse hua. Service chal rahi hai ya nahi, dekho. 503: bhejne ke liye koi registered target hi nahi. Target group khaali to nahi? 504: target ne samay par jawab nahi diya. App dheema hai, raasta ruka hai, ya timeout chhota hai. Pehle target health, phir security group, phir app logs. ALB access logs S3 mein chalu kiye hon to har request ka hisaab wahan milega.

## Naya Version Thoda Thoda: Weighted Target Groups

Ek rule do target groups mein traffic baant sakta hai. Naye version ko pehle das percent do, errors aur response time dekho, phir badhao. Kuch bigde to weight wapas, naya server banane ki zaroorat nahi. Ise canary release kehte hain. Ye humne khud test nahi kiya.

## Lab: Server Todo aur Dekho

Lab. Session 10 wale tareeke se launch template aur ASG: minimum do, maximum chaar, do subnets, web-tg se attached, health check type ELB, grace period. Image nahi bachi to Ubuntu aur Episode 1 wali user data se template banao. Haath wale do instances hatao aur terminate karo. Ab ek ASG instance par nginx band karo aur doosre terminal se har second request bhejo. Hamare run mein lagbhag chalees second tak kuch 502 aaye, phir target unhealthy hua aur sab 200. Lagbhag nabbe second par group ne use badalna shuru kiya: purana draining, naya initial, phir healthy. Handover note mein likho ki user ko thodi der error dikh sakta hai. Safai ka kram: ASG, load balancer, target group, launch template, phir image aur snapshot.

## Recap aur Bridge

Recap: security group chain, self-healing aur error numbers. Ab ek nayi dikkat: photos ek server ki disk par hain to doosre server ko nahi dikhti. Unki sahi jagah hai object storage. Agla session S3 ka.
