# ✍️ 02: SCRIPT — SESSION-11: AWS Load Balancing
### *DevOps with AI: Build, Ship, Fix — Original Hinglish Script (Faceless Production Edition)*
*Rules (technical-first, 2026-12-11): open each episode on a real problem; problem → command or screen → read the result → next step; hands-on lab in every episode; binge bridge. No story or decoder scenes, no analogy beside commands. Results come from the runs recorded in `03_lab_guide.md` (real AWS in ap-south-1 for round robin, target health, the security group chain, instance failure and replacement). TLS and certificates, Route 53, listener rules, NLB, stickiness, weighted target groups and the console were not tested.*

## 🎯 Production Metadata
- **Script ID:** `DEVOPS-S11`
- **Focus:** Why load balancers, ALB vs NLB, listeners and rules, target groups and health checks, TLS termination and ACM, Route 53 hosted zone and alias record, client IP (`X-Forwarded-For`), ALB with Auto Scaling, security group chain, troubleshooting 502, 503 and 504
- **Builds on:** Session 08 (user data, security groups), Session 10 (AMI, launch template, Auto Scaling Group)
- **Lab project:** the booking page served by two EC2 instances behind one load balancer, then by an Auto Scaling Group behind the same load balancer.
- **Cost rule:** an Application Load Balancer is billed by the hour while it exists. Every lab session ends with deleting the load balancer, target group, ASG and instances.
- **Episodes:**
  - Episode 1: Load Balancer kyun
  - Episode 2: ALB vs NLB
  - Episode 3: Target Groups, Health Checks, TLS aur Route 53
  - Episode 4: ALB + ASG aur Debugging

---

# 📺 EPISODE 1: Load Balancer kyun

### [00:00 – 00:20] Scene 1: Do Server, Do Address
**[VISUAL: Two browser tabs with two public IPs; one stops loading.]**

**(Voiceover):**
Do server hain, do public address. User ko kaun sa dein? Pehla de diya aur wo gir gaya, to doosra theek hone ke bawajood user ke liye site band hai. Chahiye ek hi address, jo peeche chalte servers mein request bhej sake.

### [00:20 – 01:00] Scene 2: Load Balancer ke Teen Kaam
**[VISUAL: Users → load balancer DNS name → two instances in two Availability Zones; a health check probe to each.]**

**(Voiceover):**
AWS mein ye service Elastic Load Balancing hai. Teen kaam. Ek, requests ko instances mein baantna. Do, health check: har instance ko baar baar chhoti request bhejna, aur jo fail ho use traffic se hatana. Teen, users ko ek hi DNS naam dena, jabki peeche instances badalte, badhte aur ghat-te rehte hain. Load balancer kai Availability Zones mein chalta hai, isliye ek zone ki dikkat se poori site band nahi hoti. Auto Scaling ginti sambhalta hai, load balancer traffic ka raasta.

### [01:00 – 01:40] Scene 3: Baantne ke Tareeke aur Stickiness
**[VISUAL: Round robin A → B → A; least outstanding requests; a cookie pinning one user to B.]**

**(Voiceover):**
ALB default mein round robin karta hai, baari baari. Doosra tareeka: jis instance par sabse kam requests chal rahi hain. Aur agar user ka session ek instance ki memory mein rakha hai, to sticky session, ek cookie se, use usi instance par bhejta rehta hai. Dikkat ye hai ki wo instance gaya to session bhi gaya. Behtar: session database ya cache mein rakho, taaki koi bhi instance kisi bhi user ko sambhal le.

### [01:40 – 02:15] Scene 4: Logs mein Sabka IP Ek Jaisa?
**[VISUAL: nginx access log full of one private IP; the same request with an `X-Forwarded-For` header.]**

**(Voiceover):**
Load balancer lagate hi access log mein har request ek private IP se aati dikhegi: wo load balancer ka hai, user ka nahi. User ka asli IP ALB `X-Forwarded-For` header mein bhejta hai. Nginx ke log format mein use jodna padta hai. Dhyaan: ye header client khud bhi bhej sakta hai. ALB apna wala sabse aakhir mein jodta hai, isliye bharosa us aakhri value par karo, pehli par nahi.

### [02:15 – 04:45] Scene 5: Lab: Do Instances, Do Pages
**[VISUAL: Two instances in two AZs with user data; two tabs show two hostnames.]**
```bash
#!/bin/bash
apt-get update -y
apt-get install -y nginx
echo "<h1>Atithi Hotels: Book Now</h1><p>Served by $(hostname)</p>" > /var/www/html/index.html
```

**(Voiceover):**
Is session ka ticket, ATITHI-011. Mrs. Mehta kehti hain: "Guests ko ek hi address pata ho, aur ek server kharab ho jaye to guests ko pata na chale." Done when: do instances requests baantein, instances sirf load balancer se sunein, aur kharab instance apne aap badle.

Lab. Do Ubuntu instances, do alag AZs mein, ye user data, aur security group mein 80. Dono ke public address do tabs mein kholo. Do alag hostname dikhne chahiye. Yahi do server agle episodes mein load balancer ke peeche jaayenge. Aaj hi aage nahi badh rahe, to abhi terminate kar do aur baad mein dobara banao.

### [04:45 – 05:00] Scene 6: Recap aur Bridge
**[VISUAL: A card: "distribute · health check · one name · X-Forwarded-For". Then "ALB or NLB?"]**

**(Voiceover):**
Recap: load balancer baantta hai, jaanchta hai, aur ek naam deta hai. AWS mein iske do mukhya prakaar hain. Kaun sa kab? Agle episode mein.

---

# 📺 EPISODE 2: ALB vs NLB

### [00:00 – 00:15] Scene 1: Galat Load Balancer Chun Liya
**[VISUAL: A requirement list: "/api to one service, /photos to another". An NLB in the console with nowhere to write a path.]**

**(Voiceover):**
Requirement thi: `/api` ek service ko, `/photos` doosri ko. Kisi ne Network Load Balancer bana diya, aur usme path likhne ki jagah hi nahi. Prakaar pehle samajhna padta hai.

### [00:15 – 00:45] Scene 2: Application Load Balancer
**[VISUAL: ALB routing: `/api/*`, `/photos/*`, host `admin.atithi.example` to three target groups.]**

**(Voiceover):**
Application Load Balancer, ALB, layer 7 par kaam karta hai, yaani HTTP samajhta hai. Path, host naam, header ya query dekh kar routing karta hai. `/api/*` ek set ko, `/photos/*` doosre ko, `admin.atithi.example` teesre ko. Ek ALB ke peeche kai services chal sakti hain, isliye microservices aur containers ke liye aam chunav yahi hai. HTTPS, HTTP/2, WebSocket aur gRPC bhi sambhalta hai.

### [00:45 – 01:35] Scene 3: Network Load Balancer
**[VISUAL: NLB labelled layer 4: TCP, UDP, TLS; one static IP per AZ. Two grey cards: Gateway and Classic.]**

**(Voiceover):**
Network Load Balancer, NLB, request ke andar HTTP nahi padhta. Wo layer 4 par TCP, UDP aur TLS connections bahut tez aur kam deri se aage bhejta hai. Har AZ mein ek static IP milta hai, jo tab kaam aata hai jab client ko firewall mein fixed address likhna ho. Instance targets ke saath client ka IP aam taur par waisa hi pahunchta hai. Gateway Load Balancer security appliances ke liye hai, aur Classic Load Balancer purana hai. Seedha niyam: HTTP ke liye ALB; non-HTTP, bahut tez traffic ya fixed address ke liye NLB.

### [01:35 – 02:05] Scene 4: Listener aur Rules
**[VISUAL: Listener 443 with rules: 1 path `/api/*` → api-tg; 2 host admin → admin-tg; default → web-tg.]**

**(Voiceover):**
Listener batata hai kis port aur protocol par suno, jaise 80 ya 443. Uske andar rules, aur har rule ki ek priority number. Chhota number pehle dekha jaata hai, aur pehla match chal jaata hai. Koi match na ho to default rule. Isliye khaas rules upar rakho aur chaude rules neeche, warna chaudi condition sab kuch pakad legi.

### [02:05 – 02:40] Scene 5: Kharcha: Ek ALB ya Paanch?
**[VISUAL: Five ALBs, five hourly charges; one ALB with five rules.]**

**(Voiceover):**
ALB ka bill do hisson mein aata hai: jitne ghante wo bana raha, aur jitni capacity use hui, jise LCU kehte hain. Paanch chhoti services ke paanch ALB yaani paanch ghante wale charge. Ek ALB ke paanch rules sasta padta hai, par ek galat rule sab par asar kar sakta hai. Alag teams ke liye alag ALB bhi sahi ho sakta hai. Aur khaali ALB bhi bill banata hai.

### [02:40 – 05:10] Scene 6: Lab: Faisla Karo
**[VISUAL: Six cards to sort into ALB or NLB.]**

**(Voiceover):**
Lab, kagaz par. Chhe cases, har ek ke saath ek line mein wajah likho. Path ke hisaab se routing. UDP wala game server. Client ko fixed address chahiye. Aam website, HTTP routing ke saath. Bahut zyada TCP traffic, HTTP padhne ki zaroorat nahi. WebSocket chat app. Video roko aur pehle khud likho. Jawab: ALB, NLB, NLB, ALB, NLB, ALB. Ek ulta sawaal: ALB bhi chahiye aur fixed address bhi? Aage NLB laga sakte ho, ya Global Accelerator. Interview mein jawab se zyada wajah poochhi jaati hai.

### [05:10 – 05:20] Scene 7: Recap aur Bridge
**[VISUAL: A card: "ALB: layer 7 · NLB: layer 4 · priority order · default rule". Then a target marked unhealthy.]**

**(Voiceover):**
Recap: ALB aur NLB, listener aur rules. Ab andar ke hisse: target kab healthy maana jaata hai, HTTPS, aur apna domain.

---

# 📺 EPISODE 3: Target Groups, Health Checks, TLS aur Route 53

### [00:00 – 00:15] Scene 1: Instance Running, Target Unhealthy
**[VISUAL: EC2 shows "running"; the Targets tab shows "unhealthy".]**

**(Voiceover):**
EC2 console kehta hai instance running hai. Target group kehta hai unhealthy. Dono sach hain. Running ka matlab machine chalu hai, healthy ka matlab application sahi jawab de rahi hai.

### [00:15 – 01:05] Scene 2: Target Group aur Health Check
**[VISUAL: Target group settings and the command.]**
```text
$ aws elbv2 describe-target-groups --names web-tg \
    --query 'TargetGroups[0].[HealthCheckProtocol,HealthCheckPath,HealthyThresholdCount,UnhealthyThresholdCount,HealthCheckIntervalSeconds]' \
    --output text
HTTP  /  5  2  30
```

**(Voiceover):**
Target group wo set hai jise load balancer traffic bhejta hai: instances, IP addresses ya Lambda function. Health check mein path, interval aur ginti hoti hai. Hamare run mein defaults: path slash, har tees second jaanch, paanch baar pass to healthy, do baar fail to unhealthy, aur paanch second ka timeout. Achha health endpoint zaroori hisse bhi dekhta hai, par halka rehta hai. Aur dhyaan: database check jodoge to database girne par saare targets ek saath fail honge. Aisi haalat mein ALB sab targets ko traffic bhejta rehta hai, band nahi karta.

### [01:05 – 01:50] Scene 3: HTTPS aur ACM
**[VISUAL: Browser → HTTPS → ALB with an ACM certificate → HTTP → instances; port 80 redirect to 443.]**

**(Voiceover):**
HTTPS ke liye certificate chahiye. AWS Certificate Manager, ACM, se certificate lo aur ALB ke 443 listener par lagao. Encryption ALB par khulta hai, ise TLS termination kehte hain. Peeche instances tak HTTP bhej sakte ho, ya zaroorat ho to dobara HTTPS. Port 80 ka listener 443 par redirect karo. Certificate ek domain ke naam par milta hai, aur ACM sabit karwata hai ki domain aapka hai, aam taur par ek DNS record se. Isliye ye hissa apne domain ke saath hi chalega.

### [01:50 – 02:45] Scene 4: Apna Domain: Route 53
**[VISUAL: Hosted zone with four name servers; an alias A record `www` → the ALB; "CNAME at the apex" crossed out.]**
```text
$ dig +short www.atithi.example
$ nslookup www.atithi.example
```

**(Voiceover):**
Users ko ALB ka lamba naam nahi, `www` wala naam chahiye. AWS ki DNS service Route 53 hai. Us mein domain ka hosted zone banao, yaani us domain ke records ki jagah. Zone chaar name servers deta hai; unhe domain registrar par daalo. Phir `www` ke liye A record, alias on, target ALB. Alias isliye ki ALB ke IP badalte rehte hain aur Route 53 unhe khud follow karta hai. Zone ke sabse upar wale naam, `atithi.example`, par CNAME nahi ban sakta; alias ban sakta hai. Route 53 mein weighted, latency aur failover routing bhi hai. Ye hissa humne khud test nahi kiya.

### [02:45 – 03:15] Scene 5: Unhealthy ki Wajah Padho
**[VISUAL: Targets tab with the reason column.]**
```text
$ aws elbv2 describe-target-health --target-group-arn <TG> \
    --query 'TargetHealthDescriptions[].[Target.Id,TargetHealth.State,TargetHealth.Reason]' --output text
i-...  unhealthy  Target.FailedHealthChecks
```

**(Voiceover):**
Target ke saamne wajah likhi hoti hai. Timeout ho to jaanch pahunchi hi nahi: security group ya port dekho. Galat status code ho to path ya application. `FailedHealthChecks` ho to instance ke andar jao: service chal rahi hai, sahi port par sun rahi hai? `curl localhost` se pehle andar se jaancho, phir bahar ki taraf badho.

### [03:15 – 05:45] Scene 6: Lab: ALB Banao
**[VISUAL: Create `web-tg`, register the two instances, create an internet-facing ALB with its own security group, listener 80. Terminal: ten requests.]**
```text
$ for i in $(seq 10); do curl -s http://<ALB_DNS> | grep -o 'ip-[0-9-]*'; done | sort | uniq -c
   5 ip-...
   5 ip-...
```

**(Voiceover):**
Lab. Target group `web-tg`, HTTP 80, path slash, aur dono instances register karo. Phir Application Load Balancer: internet-facing, do AZs ke subnets, apna alag security group jisme 80 sabke liye. Listener 80 se `web-tg` par forward. Hamare run mein load balancer lagbhag do minute mein active hua, aur targets uske do minute baad healthy. Das requests bhejo aur hostname gino: paanch aur paanch. Ye round robin aapne khud dekha. Dhyaan: load balancer har ghante paisa leta hai. Episode 4 aaj nahi karna to load balancer, target group aur instances abhi delete karo.

### [05:45 – 05:55] Scene 7: Recap aur Bridge
**[VISUAL: A card: "target group · health check · reason column · ACM · alias record". Then a 502 page.]**

**(Voiceover):**
Recap: target group, health check, HTTPS aur Route 53. Ab server jaan boojh kar todenge, aur dekhenge user ko kya dikhta hai.

---

# 📺 EPISODE 4: ALB + ASG aur Debugging

### [00:00 – 00:20] Scene 1: Kuch Requests 502
**[VISUAL: A stream of status codes: 200, 502, 200, 502.]**

**(Voiceover):**
Site chal bhi rahi hai aur nahi bhi. Kuch requests 200, kuch 502. Ek instance ka nginx band hai, aur load balancer ko abhi pata nahi chala. Aaj ye khud dekhenge, aur kharab server ko apne aap badalwayenge.

### [00:20 – 00:55] Scene 2: Security Group Chain
**[VISUAL: ALB security group: 80/443 from anywhere. Instance security group: 80 from the ALB's security group. A direct request times out.]**
```text
$ curl -m 5 http://<INSTANCE_PUBLIC_IP>
curl: (28) ... timed out
```

**(Voiceover):**
Instances ko seedha internet se milne ki zaroorat nahi. ALB ke security group mein 80 aur 443 sabke liye. Instances ke group mein port 80 ka source IP range nahi, ALB ka security group likho. Hamare run mein instance ke public address par seedhi request timeout ho gayi, aur ALB ke raaste site chalti rahi. Session 14 mein instances ko private subnet mein le jaayenge.

### [00:55 – 01:40] Scene 3: ASG ko Target Group se Jodo
**[VISUAL: ASG: attach `web-tg`; health check type ELB; grace period; deregistration delay.]**

**(Voiceover):**
ASG ko target group se attach karo, to naye instances khud register hote hain. Phir health check type mein ELB chalu karo. Sirf EC2 check se group machine ki kharabi pakadta hai; nginx band ho aur machine chalu ho to use theek maanta hai. ELB check ke saath load balancer ka unhealthy bhi gina jaata hai. Grace period do, taaki boot hota instance turant na hataya jaye. Aur hataate waqt deregistration delay chal rahi requests ko poora hone deta hai; default paanch minute.

### [01:40 – 02:20] Scene 4: 502, 503, 504
**[VISUAL: Three error cards with the first place to look.]**

**(Voiceover):**
Teen numbers, teen raaste. 502: ALB ko target se sahi jawab nahi mila; connection toota ya refuse hua. Service chal rahi hai ya nahi, dekho. 503: bhejne ke liye koi registered target hi nahi. Target group khaali to nahi? 504: target ne samay par jawab nahi diya. App dheema hai, raasta ruka hai, ya timeout chhota hai. Pehle target health, phir security group, phir app logs. ALB access logs S3 mein chalu kiye hon to har request ka hisaab wahan milega.

### [02:20 – 02:45] Scene 5: Naya Version Thoda Thoda: Weighted Target Groups
**[VISUAL: One rule, two target groups: v1 90%, v2 10%; then 50/50; then rollback.]**

**(Voiceover):**
Ek rule do target groups mein traffic baant sakta hai. Naye version ko pehle das percent do, errors aur response time dekho, phir badhao. Kuch bigde to weight wapas, naya server banane ki zaroorat nahi. Ise canary release kehte hain. Ye humne khud test nahi kiya.

### [02:45 – 05:15] Scene 6: Lab: Server Todo aur Dekho
**[VISUAL: ASG with ELB health check; stop nginx; status codes; target states; replacement; cleanup.]**
```text
$ sudo systemctl stop nginx                  # ek instance par
$ while true; do curl -s -o /dev/null -w '%{http_code}\n' http://<ALB_DNS>; sleep 1; done
200
502        # lagbhag 40 second tak beech beech mein
200
$ aws elbv2 describe-target-health --target-group-arn <TG> \
    --query 'TargetHealthDescriptions[].[Target.Id,TargetHealth.State]' --output text
```

**(Voiceover):**
Lab. Session 10 wale tareeke se launch template aur ASG: minimum do, maximum chaar, do subnets, `web-tg` se attached, health check type ELB, grace period. Image nahi bachi to Ubuntu aur Episode 1 wali user data se template banao. Haath wale do instances hatao aur terminate karo. Ab ek ASG instance par nginx band karo aur doosre terminal se har second request bhejo. Hamare run mein lagbhag chalees second tak kuch 502 aaye, phir target unhealthy hua aur sab 200. Lagbhag nabbe second par group ne use badalna shuru kiya: purana `draining`, naya `initial`, phir `healthy`. Handover note mein likho ki user ko thodi der error dikh sakta hai. Safai ka kram: ASG, load balancer, target group, launch template, phir image aur snapshot.

### [05:15 – 05:35] Scene 7: Recap aur Bridge
**[VISUAL: A card: "SG chain · health check type ELB · 502 / 503 / 504 · delete ALB". Then photos stored on one server's disk.]**

**(Voiceover):**
Recap: security group chain, self-healing aur error numbers. Ab ek nayi dikkat: photos ek server ki disk par hain to doosre server ko nahi dikhti. Unki sahi jagah hai object storage. Agla session S3 ka.

---

# 📎 Student handout: Session 11 cheat sheet
*Not spoken. Shown on screen at the end, or given as a download.*

| Cheez | Yaad rakho |
|---|---|
| Load balancer ke kaam | Baantna, health check, ek DNS naam |
| ALB | Layer 7, HTTP/HTTPS; path, host, header rules |
| NLB | Layer 4, TCP/UDP/TLS; har AZ mein static IP |
| Listener rules | Priority order; pehla match; default aakhri |
| Target group | Instances, IP ya Lambda; path, interval, thresholds |
| TLS | ACM certificate ALB par; 80 → 443 redirect; domain chahiye |
| Route 53 | Hosted zone; alias A record → ALB; apex par CNAME nahi |
| Client IP | `X-Forwarded-For`; aakhri value ALB ne jodi |
| SG chain | ALB: 80/443 sabko. Instances: 80 sirf ALB ke SG se |
| ASG + ALB | Target group attach, health check type ELB, grace period |
| 502 | Target se sahi jawab nahi mila |
| 503 | Koi registered target nahi |
| 504 | Target ne samay par jawab nahi diya |
| Safai | ASG, ALB, target group, launch template, AMI + snapshot |
