# ✍️ 02: SCRIPT — SESSION-14: AWS VPC Networking
### *DevOps with AI: Build, Ship, Fix — Original Hinglish Script (Faceless Production Edition)*
*Rules: 3s visual hook + promise + course story (Atithi Hotels) + hands-on lab in every episode + binge bridge. Topic map: `SYLLABUS_BLUEPRINT.md` (original wording). Story words: `ANALOGY_STORY.md` (version 2). Story scenes use story words only; real names come in a separate "Ab asli naam" scene; teaching and lab scenes use real names only.*

## 🎯 Production Metadata
- **Script ID:** `DEVOPS-S14`
- **Story version:** v2 (2026-12-03). AWS module roll-out.
- **Focus:** IP addresses and CIDR arithmetic, planning a VPC, subnets and Availability Zones, route tables (longest match, main vs custom), internet gateway, public vs private subnet, NAT gateway (and the Session 05B callback), gateway endpoints, security groups vs NACLs, bastion host and Session Manager, VPC peering, troubleshooting "it times out"
- **Builds on:** Session 03 (IP, ports, DNS), Session 05B (masquerade NAT and port forwarding on a Linux gateway), Session 08 (security groups), Session 09 (roles for Session Manager), Session 11 (security group chain), Session 12 (S3), Session 13 (the private subnet for the database)
- **Story position:** Zoom level 2, the landlord's campus, from the architect's side. Aaj Atithi apne halls ko jodne wale private passages ka naksha khud banata hai: address range, sadak wale aur andar wale passages, main gate, direction boards, dispatch desk, do tarah ke guard, gatehouse aur skywalk.
- **Story words introduced:** Atithi ke private passages (VPC, a software network, not a place), passages ka address range (CIDR), passages ka ek set jo ek hi campus mein hai (subnet), sadak ke gate tak jaane wala set / sirf andar wala set (public / private subnet), passages ka main gate, poore network ka ek (internet gateway), direction boards (route tables), dispatch desk (NAT gateway), warehouse tak private corridor (gateway endpoint), passages ke set ke entrance ka guard (NACL), gatehouse (bastion host), landlord ki escort service (Session Manager), skywalk (VPC peering), raaste ka map-checker aur accept/reject register (Reachability Analyzer, Flow Logs). Door guard (security group), campus (AZ), duty badge (role) pehle se.
- **Lab project:** the Atithi VPC: public subnets (load balancer, bastion host), private subnets (booking instances, database), a NAT gateway, and peering to a second VPC.
- **Cost rule (AWS):** a NAT gateway is billed by the hour and per GB, and an Elastic IP or a public IPv4 address can be billed too. Check the live pricing page before the lab. Every lab ends with deleting the NAT gateway, releasing the Elastic IP, terminating instances, deleting the peering and the VPCs.
- **Episodes:**
  - Episode 1: IP aur CIDR
  - Episode 2: VPC, Subnets, Route Tables aur Internet Gateway
  - Episode 3: NAT Gateway, Endpoints, Security Groups aur NACLs
  - Episode 4: Bastion, Session Manager, Peering aur Debugging

---

# 📺 EPISODE 1: IP aur CIDR

### [00:00 – 01:35] Scene 1: Passages ke Address (sirf kahaani)
**[VISUAL: Atithi's halls sit in two campuses of the landlord's city. Glowing private passages link them, drawn as lines, not as a building: the passages are not a place, they are a network. Atithi is given a range of addresses for its passages. Each address has two parts: which set of passages, then which hall. A planner marks the range into sets: two that lead to the road-facing gate, two that lead only inside, one of each in each campus. The landlord keeps five addresses in every set for its own use. A red stamp where two ranges overlap: a second network of passages and Atithi's old building both used the same numbers.]**

**(Voiceover):**
Ab tak Atithi ke halls landlord ke bane-banaye intezaam mein the. Aaj Atithi apne halls ko jodne wale private passages ka naksha khud banata hai. Ye passages koi building ya jagah nahi hain. Ye ek jaal hai jo Atithi ke halls ko jodta hai, chahe wo kisi bhi campus mein hon. Pehle address. Atithi ko apne passages ke liye addresses ki ek range milti hai. Har address ke do hisse: pehla batata hai kaun sa set of passages, doosra kaun sa hall. Planner range ko sets mein baant-ta hai: do set jo sadak wale gate tak jaate hain, aur do jo sirf andar jaate hain, har campus mein ek ek. Landlord har set mein paanch addresses apne kaam ke liye rakh leta hai. Aur ek niyam: jin networks ko kabhi jodna hai, jaise ek doosra network ya Atithi ki purani building, unke numbers kabhi aapas mein na takrayein. Takra gaye, to baad mein badalna bahut dukh deta hai. Ab asli naam.

### [01:35 – 02:50] Scene 2: Ab Asli Naam: IP Address, CIDR aur Bits
**[VISUAL: A decoder card: Atithi's private passages → a VPC (Virtual Private Cloud), a software network; the address range → the VPC's CIDR block; which set / which hall → the network part / the host part of an IP address; a set of passages → a subnet; leads to the road-facing gate / only inside → public / private subnet; five addresses kept → AWS reserves 5 per subnet; numbers that must not collide → non-overlapping CIDRs. Then `10.0.1.0/24` with four octets and 32 bits drawn underneath: the first 24 bits shaded "network", the last 8 "hosts". A table: /16 = 65,536, /24 = 256, /28 = 16, /32 = 1.]**

**(Voiceover):**
Private passages VPC hain, Virtual Private Cloud, aur address range uska CIDR block. IP address mein bhi do hisse hote hain: ek network ka, ek host, yaani machine ka. IPv4 address chaar numbers ka hota hai, jaise `10.0.1.25`, aur har number ek octet, yaani aath bit. Kul battees bit. CIDR mein `10.0.1.0/24` ka matlab: pehle chaubees bit network ke liye tay, baaki aath bit machines ke liye. Aath bit ka matlab do ki ghaat aath, yaani 256 addresses. `/16` mein 65,536, `/28` mein sirf 16, aur `/32` mein sirf ek. Yaad rakhne ka tareeka: slash ke baad jitna bada number, network utna chhota. Aur AWS har subnet mein paanch addresses apne liye rakh leta hai: pehle chaar aur aakhri ek. Isliye `/28` mein sirf gyarah use ho paate hain.

### [02:50 – 03:50] Scene 3: Haath se Hisaab: Block Size
**[VISUAL: A subnet `10.0.2.0/25` worked out on a whiteboard: 128 addresses, range `10.0.2.0` to `10.0.2.127`. The next /25 starts at `10.0.2.128`. A line "block size = 2^(32 − slash)" and a ruler that shows blocks of 256, 128, 64, 32.]**

**(Voiceover):**
Haath se hisaab karna seekh lo, kyunki baad mein tool ke bharose chalna mushkil padta hai. Block size ka formula: do ki ghaat battees minus slash. `10.0.2.0/25` ka matlab ek sau atthaaees addresses: `10.0.2.0` se `10.0.2.127` tak. Agla `/25` wahin shuru hota hai jahan pehla khatam hua, yaani `10.0.2.128`. Isi tarah `/26` mein chaunsath, `/27` mein battees. Ek aur niyam: subnet ka shuru ka address hamesha apne block size ka guna hona chahiye. `10.0.2.64/25` galat hai, kyunki chaunsath, ek sau atthaaees ka guna nahi hai. Ye ek hi cheez hai jo exam mein aur asli VPC design mein dono jagah kaam aati hai.

### [03:50 – 05:00] Scene 4: Private Ranges aur VPC ki Yojana
**[VISUAL: Three private ranges: `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`. A plan: Atithi VPC `10.0.0.0/16`. Four subnets carved out: `10.0.1.0/24` public AZ a, `10.0.2.0/24` public AZ b, `10.0.11.0/24` private AZ a, `10.0.12.0/24` private AZ b. A red stamp on an overlapping pair.]**

**(Voiceover):**
Private networks ke liye teen range alag rakhi gayi hain: `10.0.0.0/8`, `172.16.0.0/12` aur `192.168.0.0/16`. Inhe internet par koi nahi dekhta. Atithi ke VPC ke liye `10.0.0.0/16`, yaani chaunsath hazaar se zyada addresses. Usme chaar subnets: do public, do private, har type ka ek ek AZ mein. Isliye `10.0.1.0/24` aur `10.0.2.0/24` public, aur `10.0.11.0/24` aur `10.0.12.0/24` private. Number sochkar rakho, taaki dekhte hi pata chale ki wo kis type ka subnet hai. Ek rule: jinhe aap kabhi jodoge, jaise doosra VPC, ya aapka purana on-premises network, unke ranges overlap nahi hone chahiye. Overlap ho gaya to baad mein badalna bahut dukhdayi hai, kyunki VPC ka main range badla nahi jaata. Haan, baad mein ek aur range jod sakte ho.

### [05:00 – 08:45] Scene 5: Lab: Subnet Calculator Haath se
**[VISUAL: A worksheet with five CIDRs and empty boxes for addresses, first and last. A Python panel: `import ipaddress`, `n = ipaddress.ip_network("10.0.2.0/25")`, `print(n.num_addresses, n[0], n[-1])`, `a.overlaps(b)`, and `list(net.subnets(new_prefix=24))`.]**

**(Voiceover):**
Lab. Paanch CIDR haath se likho: `10.0.0.0/16`, `10.0.1.0/24`, `10.0.2.0/25`, `10.0.3.0/28`, `192.168.1.0/30`. Har ek ke addresses ki ginti aur pehla aur aakhri address. Phir Python se check:

Is session ka ticket, ATITHI-014. Mrs. Mehta kehti hain: "Guests ka data aisi jagah rahe jahan bahar se koi seedha na pahunch sake, par hamari team andar kaam kar sake." Done when: galat address range mana ho, private instance NAT ke zariye bahar jaye aur uska bahar ka address wahi Elastic IP ho, bahar se seedha dena time out ho, database ka darwaza sirf app ke liye khule, aur delete sahi order mein ho. Ant mein handover note likhna: NAT aur Elastic IP ghante ke hisaab se paisa lete hain.
```python
import ipaddress
n = ipaddress.ip_network("10.0.2.0/25")
print(n.num_addresses, n[0], n[-1])
a = ipaddress.ip_network("10.0.1.0/24")
b = ipaddress.ip_network("10.0.1.128/25")
print(a.overlaps(b))
print(list(ipaddress.ip_network("10.0.0.0/16").subnets(new_prefix=24))[:3])
```
Ye batata hai ki `10.0.1.128/25` poora `10.0.1.0/24` ke andar hai, isliye overlap hai. Aakhri line se `/16` ko `/24` mein todne ka tareeka dikhta hai. Isi tarah ek chhoti script likh sakte ho jo Atithi ke saare subnets ki list bana de.

### [08:45 – 09:05] Scene 6: Recap aur Bridge
**[VISUAL: A card: "/24 = 256 · 2^(32−slash) · AWS keeps 5 · start must be a multiple of block size · overlap = future pain". Then a teaser frame from the story: the landlord's ready-made passages beside a blank plan where Atithi draws its own.]**

**(Voiceover):**
Recap: IP, CIDR, block ka hisaab aur VPC ki yojana. Ab naksha banane ka waqt: VPC. Kahaani mein agla kadam: Atithi ke passages, direction boards aur main gate.

---

# 📺 EPISODE 2: VPC, Subnets, Route Tables aur Internet Gateway

### [00:00 – 01:55] Scene 1: Apne Passages (sirf kahaani)
**[VISUAL: The landlord's ready-made passages, where every set leads straight to the road. Beside it, Atithi's own plan: in each campus, one set of passages that leads to the road-facing gate and one that leads only inside. A set of passages lives in one campus only. At the entrance of each set, a direction board: "andar ke addresses: seedha", "baaki sab: main gate ki taraf". When two lines match, the more exact one wins. One main gate for Atithi's whole network of passages, serving every campus. A hall can go out through the gate only if it has a road address of its own. Only the marshal and the gatehouse sit on road-facing passages; booking halls and the records office sit on passages that lead only inside.]**

**(Voiceover):**
Ab tak Atithi ke halls landlord ke bane-banaye passages mein the, jahan har set seedha sadak tak jaata hai. Seekhne ke liye theek, par ek asli hotel chain ke liye nahi. Atithi apne passages khud banata hai, apne address range ke saath. Har campus mein do set: ek jo sadak wale gate tak jaata hai, aur ek jo sirf andar jaata hai. Ek set hamesha ek hi campus mein hota hai, isliye har kaam ke liye do campus mein set banate hain. Har set ke entrance par ek direction board lagta hai: andar ke addresses ke liye seedha, aur baaki sab ke liye main gate ki taraf. Do lines mile, to zyada exact wali jeet-ti hai. Main gate poore network ka ek hi hai, har campus ke passages usse jude. Par gate tak pahunchna kaafi nahi: hall ka apna sadak wala address bhi hona chahiye, warna wo gate tak aakar ruk jaata hai. Set ko "sadak wala" uske naam se nahi, uske direction board se banaya jaata hai. Isliye sadak wale passages par sirf marshal aur gatehouse. Booking halls aur records office andar wale passages par. Ab asli naam.

### [01:55 – 05:20] Scene 2: Ab Asli Naam: VPC, Subnet aur Availability Zone
**[VISUAL: A decoder card: the landlord's ready-made passages → the default VPC `172.31.0.0/16` (a public subnet in every AZ); Atithi's own passages → a custom VPC; a set of passages → a subnet (in exactly one AZ); leads to the gate / only inside → public / private subnet; direction board → a route table; "baaki sab" → `0.0.0.0/0`; the more exact line wins → longest prefix match; the main gate → the internet gateway (one per VPC, regional, serves every AZ); the hall's own road address → a public IPv4 address. Then a VPC rectangle across a Region, two AZs each with a public and a private subnet.]**

**(Voiceover):**
Landlord ke bane-banaye passages default VPC hain, `172.31.0.0/16`, jisme har AZ mein ek public subnet pehle se bana hota hai. Atithi ke apne passages ek custom VPC hai, yaani Virtual Private Cloud: ek Region mein, ek CIDR ke saath. VPC ke andar aap tay karte ho ki kaun kisse baat karega, aur bahar se kaun andar aayega. Passages ka set subnet hai: VPC ka ek chhota hissa. Ek subnet sirf ek AZ mein hota hai, kabhi do mein nahi. Isliye high availability ke liye har tier ke subnets do AZs mein banate hain, jaise Session 11 mein ALB do AZs ke instances ko jodta tha. Aur subnet ko public ya private uska naam nahi, uski route table banati hai. Naam mein `public` likhne se kuch nahi hota. Direction board route table hai, aur main gate internet gateway. Dono ab detail mein.

### [05:20 – 06:25] Scene 3: Route Table
**[VISUAL: A route table with two rows: `10.0.0.0/16 → local` and `0.0.0.0/0 → igw-xxxx`. An arrow shows a packet to `10.0.2.7` taking the local row and a packet to `8.8.8.8` taking the default row. A label "most specific match wins".]**

**(Voiceover):**
Route table subnet se judi hoti hai. Har row bolti hai: is destination CIDR ke liye traffic is target par bhejo. Har VPC mein ek `local` row hoti hai, jo VPC ke andar sab subnets ko ek doosre tak pahunchne deti hai. `0.0.0.0/0` ka matlab "baaki sab kuch", yaani default raasta. Agar kai rows ek address se milti hon, to sabse specific wali jeetti hai, matlab sabse bada slash. Isliye `10.0.2.7` local row se jaayega, aur `8.8.8.8` default row se. Ek chhota jaal: console mein `Main` route table hoti hai jo har naye subnet ko by default mil jaati hai. Use badalne ke bajaye apni alag route table banao.

### [06:25 – 07:45] Scene 4: Internet Gateway
**[VISUAL: One internet gateway attached to the VPC, serving subnets in both AZs. A public subnet's route table has `0.0.0.0/0 → igw`. An instance inside has a public IP shown as a one-to-one mapping: private `10.0.1.25 ↔ public 13.x.x.x`. An instance without a public IP cannot reach the internet even though its subnet routes to the IGW.]**

**(Voiceover):**
Internet gateway, IGW, VPC se attach hota hai. Ek VPC ka ek hi IGW hota hai, aur wo Region-level hai, yaani har AZ ke subnets usi ko use karte hain. Akela IGW kuch nahi karta. Public subnet wo hai jiski route table mein `0.0.0.0/0` ka raasta IGW ki taraf jaata hai. Par ek aur cheez zaroori hai: instance ke paas public IP hona chahiye. IGW instance ke private address ko uske public address se ek-ek karke badalta hai, jo ek simple one-to-one NAT hai. Bina public IP ke instance internet tak nahi pahunch paata. Aur public IPv4 address ka ab alag kharcha hai, jo live pricing page par hai. Isliye public subnets mein sirf wahi cheezein rakho jinhe sach mein public hona hai: load balancer aur bastion host. Booking instances aur database private subnets mein.

### [07:45 – 10:50] Scene 5: Lab: VPC Zero se
**[VISUAL: Console: Create VPC `10.0.0.0/16` → two public subnets `10.0.1.0/24`, `10.0.2.0/24` → two private subnets `10.0.11.0/24`, `10.0.12.0/24` → Create IGW, attach → route table `public-rt` with `0.0.0.0/0 → igw`, associated with both public subnets → enable auto-assign public IPv4 on the public subnets.]**

**(Voiceover):**
Lab. VPC banao, `10.0.0.0/16`, naam `atithi-vpc`. Chaar subnets: do public, `10.0.1.0/24` aur `10.0.2.0/24`, do alag AZs mein, aur do private, `10.0.11.0/24` aur `10.0.12.0/24`, wahi do AZs. Internet gateway banao aur VPC se attach karo. Phir ek nayi route table `public-rt` banao, usme `0.0.0.0/0` ko IGW par point karo, aur use dono public subnets se jodo. Public subnets par auto-assign public IPv4 on karo. Ab public subnet mein ek chhota instance launch karo aur SSH karo: kaam karega. Private subnet mein ek instance daalo, aur dekho ki wo internet tak nahi pahunch sakta. Ye abhi bilkul sahi hai, kyunki hum ne uske liye koi raasta banaya hi nahi.

### [10:50 – 11:15] Scene 6: Recap aur Bridge
**[VISUAL: A card: "VPC → subnets (one AZ each) → route tables → IGW (one per VPC) · public = route to IGW + public IP · custom route table, not main". Then a teaser frame from the story: a back hall that needs updates from outside, and the dispatch desk from Session 5B.]**

**(Voiceover):**
Recap: VPC, subnet, route table aur IGW. Ab sawaal: private subnet ke instances ko kabhi kabhi bahar bhi jaana hai, updates ke liye. Bina andar ka raasta khole kaise? Kahaani mein agla kadam: landlord ka dispatch desk, aur do tarah ke guard.

---

# 📺 EPISODE 3: NAT Gateway, Endpoints, Security Groups aur NACLs

### [00:00 – 02:00] Scene 1: Bahar Jaana Hai, Andar Aane Dena Nahi (sirf kahaani)
**[VISUAL: A booking hall on inside-only passages needs updates from outside. A red line: "no stranger walks in". A dispatch desk on a road-facing set of passages, with one public address: letters go out under that address, replies come back to the right hall, and no stranger can start a visit inward. The desk sits in one campus; for safety, one desk per campus. Its rent: per hour and per parcel. A free private corridor from the inside passages straight to the landlord's warehouse, skipping the desk. Then two kinds of guard: the hall's door guard remembers who went out and lets the reply in, and has only "allowed" lines; the guard at the entrance of a set of passages remembers nothing, checks both ways, and has numbered lines with both "allowed" and "refused", read from the smallest number up.]**

**(Voiceover):**
Andar wale passages par baithe booking hall ko kabhi kabhi bahar jaana padta hai: updates laane, ya kisi payment company se baat karne. Par koi anjaan andar nahi aana chahiye. Session 5B ka dispatch desk yaad hai? Andar ki saari chitthiyan desk ke ek public address se jaati thi, aur desk yaad rakhta tha ki kis chitthi ka jawab kisko dena hai. Landlord ke paas aisa hi ek taiyar desk hai, jo sadak wale passages par baithta hai. Jawab wapas aata hai, par bahar se koi naya mulaqati andar shuru nahi kar sakta. Desk ek campus mein hota hai, isliye suraksha ke liye har campus mein ek desk. Uska kiraya ghante ka bhi hai aur har parcel ka bhi. Par warehouse tak jaane ke liye ek muft private corridor bhi hai, jo desk se hokar nahi jaata. Aur guard do tarah ke hain. Hall ka door guard yaad rakhta hai ki kaun bahar gaya, isliye jawab andar aane deta hai, aur uski list mein sirf "allowed" hota hai. Passages ke set ke entrance ka guard kuch yaad nahi rakhta, dono taraf jaanchta hai, aur uski numbered list mein "allowed" bhi hai aur "refused" bhi, sabse chhote number se padhi jaati hai. Ab asli naam.

### [02:00 – 03:20] Scene 2: Ab Asli Naam: NAT Gateway
**[VISUAL: A decoder card: the dispatch desk → a NAT gateway (in a public subnet, with an Elastic IP); one desk per campus → one NAT gateway per AZ; the rent → hourly + per-GB processing; the free private corridor to the warehouse → a gateway endpoint for S3 (and DynamoDB); the hall's door guard → a security group (stateful, allow rules only); the guard at the entrance of a set of passages → a network ACL (stateless, numbered allow and deny, both directions). Then the private route table `0.0.0.0/0 → nat-xxxx`; arrows: private instance → NAT → IGW → internet, the reply on the same path; a new inbound connection is stopped.]**

**(Voiceover):**
Dispatch desk NAT gateway hai. NAT gateway public subnet mein rehta hai, aur uske paas ek Elastic IP hota hai, wahi static address jo Session 10 mein dekha tha. Private subnet ki route table mein `0.0.0.0/0` ko NAT gateway par point karte hain. Private instance ka packet NAT gateway se guzarta hai, NAT apna public address lagata hai, aur IGW se bahar jaata hai. Jawab wapas usi raaste aata hai. Bahar se koi naya connection khud shuru nahi kar sakta, kyunki NAT ko pata hi nahi ki use kise bhejna hai. Ye Session 5B ke port forwarding se ulta hai: wahan humne jaan boojh kar andar ka ek raasta khola tha. Yahan koi andar ka raasta nahi khulta. Warehouse ka corridor gateway endpoint hai, hall ka door guard security group, aur set ke entrance ka guard NACL.

### [03:20 – 04:30] Scene 3: NAT ka Kharcha aur Gateway Endpoint
**[VISUAL: A bill with a per-hour line and a per-GB line for the NAT gateway. Beside it, a gateway endpoint for S3 drawn as a route from the private subnet straight to S3, bypassing the NAT gateway. A second NAT gateway in the other AZ.]**

**(Voiceover):**
NAT gateway ghante ke hisaab se chalta hai, aur uske upar jitna data guzarta hai uska bhi kharcha hota hai. Isliye lab ke baad hata dena. Ek NAT gateway ek hi AZ mein hota hai. Do AZs mein high availability chahiye to har AZ mein ek NAT gateway lagta hai, aur har private subnet apne AZ ke NAT ki taraf jaata hai. Ek sasta raasta bhi hai: S3 aur DynamoDB ke liye gateway endpoint. Session 12 ka S3 private subnet se seedha route table ki ek entry se mil jaata hai, NAT ke bina, aur gateway endpoint ka koi alag charge nahi. Atithi ke booking instances room photos S3 se padhte hain, to ye endpoint bahut paisa bachayega.

### [04:30 – 05:40] Scene 4: Security Group vs NACL
**[VISUAL: A comparison table with two columns. Security group: attached to an instance's network interface, stateful (return traffic allowed), allow rules only. NACL: attached to a subnet, stateless, checks inbound and outbound separately, numbered allow and deny rules. A packet path: NACL in → SG → instance → SG → NACL out.]**

**(Voiceover):**
Security group instance ke network interface par lagta hai. Wo connection ko yaad rakhta hai, isliye jawab apne aap andar aane deta hai. Ise stateful kehte hain. Uski list mein sirf allow rules hote hain, aur jo likha nahi wo band hai. NACL, yaani network ACL, poore subnet par lagta hai. Wo kuch yaad nahi rakhta, stateless hai. Isliye andar aur bahar ke rule alag alag likhne padte hain, khaaskar jawab wale ports, jo 1024 se 65535 ke beech hote hain. Isme allow bhi hote hain aur deny bhi, aur rules number ke kram mein check hote hain, sabse chhota number pehle. Default NACL sab kuch allow karta hai, aur nayi banayi hui NACL sab kuch deny karti hai.

### [05:40 – 06:45] Scene 5: Kab Kaun Sa
**[VISUAL: Three cases. Case 1: allow booking instances to reach the database → security group referencing `booking-sg`. Case 2: block one abusive IP range for every instance in a subnet → NACL deny rule 90 before an allow 100. Case 3: a broken NACL with only an inbound rule, causing a hang.]**

**(Voiceover):**
Roz ka zyadatar kaam security groups se chalta hai. Booking instances ko database tak aane dena: database ke security group mein `booking-sg` ko source likho, jaise Session 13 mein. Kisi ek abusive IP range ko poore subnet ke liye rokna ho: NACL mein ek deny rule, jiska number allow rule se chhota ho, jaise 90 aur allow 100, kyunki chhota number pehle check hota hai. NACL mein ek aam galti: andar ka rule likha, par jawab wale ports ke liye bahar ka rule bhool gaye. Tab connection aadha bana aur latak jaata hai. Isliye jab tak zaroorat na ho, NACL default par chhod do, aur security group chain se kaam chalao.

### [06:45 – 10:00] Scene 6: Lab: Private Instance ko Bahar ka Raasta
**[VISUAL: Create a NAT gateway in a public subnet with a new Elastic IP. Edit `private-rt`: `0.0.0.0/0 → nat`. A private instance (reached via the bastion host, next episode) runs `curl -sI https://example.com` and gets a 200 or 301. From the internet, a ping and SSH to the private IP fail.]**

**(Voiceover):**
Lab. Public subnet mein NAT gateway banao, ek nayi Elastic IP ke saath. Phir ek alag `private-rt` banao, usme `0.0.0.0/0` ko us NAT par point karo, aur use dono private subnets se jodo. Ab private instance ke andar, jisse hum agle episode mein bastion host ke raaste pahunchenge, `curl -sI https://example.com` chalao: jawab aayega. Ab ulta test: internet se us private instance ke IP par SSH ya ping karne ki koshish karo. Wo kabhi pahunchega nahi, kyunki wahan koi public address hai hi nahi. Ek check aur: `private-rt` se NAT wali row hata do aur dekho ki `curl` latak jaata hai. Ye wahi "timeout" hai jo humne Session 13 mein dekha tha. Lab ke baad NAT gateway hatao aur Elastic IP release karo.

### [10:00 – 10:25] Scene 7: Recap aur Bridge
**[VISUAL: A card: "NAT = out only, one per AZ, hourly + per GB · gateway endpoint for S3 and DynamoDB · SG stateful, allow only · NACL stateless, allow + deny, numbered". Then a teaser frame from the story: a small guarded gatehouse on road-facing passages, and a skywalk to another network.]**

**(Voiceover):**
Recap: NAT gateway, gateway endpoint, security group aur NACL. Ab sab ko jodkar poora network banate hain, aur dekhte hain ki private instances tak admin pahunche kaise. Kahaani mein agla kadam: gatehouse, landlord ki escort service, aur skywalk.

---

# 📺 EPISODE 4: Bastion, Session Manager, Peering aur Debugging

### [00:00 – 02:00] Scene 1: Gatehouse, Escort aur Skywalk (sirf kahaani)
**[VISUAL: A back hall with no road address. Staff reach it through one small, guarded gatehouse on road-facing passages; the gatehouse's guard admits only the staff member's own address, and the back hall's guard admits only people coming from the gatehouse. The key stays in the staff member's pocket the whole way; a crossed-out picture of a key copy left at the gatehouse. Then a second way with no door at all: the landlord's escort service opens a path into the hall, if the hall wears a duty badge and has the escort's helper inside; every visit is written in the landlord's register. Then a skywalk between Atithi's passages and a second network of passages with different numbers; both direction boards and both guards must agree. A third network joined to the second is not reachable from the first through it. Last, when something "just hangs", a staff member walks the path link by link with a map-checker and a register of every accepted and refused visitor.]**

**(Voiceover):**
Andar wale passages par baithe hall ka koi sadak wala address nahi. To staff andar jaaye kaise? Ek tareeka gatehouse hai: sadak wale passages par ek chhota, bahut surakshit kamra. Gatehouse ka guard sirf staff ke apne address ko andar aane deta hai, aur peeche wale hall ka guard sirf unhe jo gatehouse se aaye. Chaabi poore raaste staff ki jeb mein rehti hai; gatehouse par uski copy chhodna sabse badi galti hai. Doosra tareeka aur bhi behtar hai: landlord ki escort service. Isme koi darwaza kholna hi nahi padta. Hall duty badge pehne, aur andar escort ka ek helper ho, to landlord khud ek surakshit raasta khol deta hai, aur har visit apne register mein likhta hai. Phir Atithi ek doosra network banata hai, alag numbers ke saath, aur dono ke beech ek skywalk lagata hai. Dono taraf ke direction boards aur dono taraf ke guards maane, tabhi skywalk kaam karta hai. Aur teesra network doosre se juda ho, to pehle se uske raaste teesre tak nahi pahunch sakte. Aakhir mein: jab kuch "bas latak jaata hai", to staff raaste ki har kadi ek ek karke dekhta hai, ek map-checker aur har accept aur refuse ke register ke saath. Ab asli naam.

### [02:00 – 03:55] Scene 2: Ab Asli Naam: Bastion Host aur ProxyJump
**[VISUAL: A decoder card: gatehouse → a bastion host (in a public subnet); its guard → `bastion-sg` (22 from my IP); the back hall's guard → `app-sg` (22 from `bastion-sg`); the key stays in the pocket → `ssh -J` (ProxyJump), never copy the key; the escort service → AWS Systems Manager Session Manager; its helper inside → the SSM agent; the badge → an IAM role with `AmazonSSMManagedInstanceCore`; skywalk → VPC peering; both boards and guards → routes and security group rules on both sides; not through the middle → peering is not transitive; the map-checker → Reachability Analyzer; the register of accepts and refuses → VPC Flow Logs. Then Laptop → (22 from my IP) → bastion → (22 from `bastion-sg`) → private instance, and `ssh -i atithi.pem -J ubuntu@BASTION_PUBLIC_IP ubuntu@PRIVATE_IP`.]**

**(Voiceover):**
Gatehouse bastion host hai: public subnet mein ek chhota, bahut surakshit instance, jiske through admin private instances tak pahunchta hai. Bastion ke security group mein port 22 sirf aapke apne IP se. Private instance ke security group mein port 22 sirf `bastion-sg` se, kisi IP list se nahi. Ab ek hi command mein andar: `ssh -i atithi.pem -J ubuntu@BASTION_PUBLIC_IP ubuntu@PRIVATE_IP`. `-J` ka matlab hai ProxyJump: aapka laptop bastion ke through ek surakshit tunnel kholta hai aur aapki private key kabhi bastion par nahi jaati. Ye wahi SSH key wali baat hai jo Session 4 mein seekhi thi. Ek jaal: `-i atithi.pem` sirf aakhri host ke liye lagta hai, bastion wale pehle hop ko bhi key chahiye. Humne sirf `-i` aur `-J` chalaya to bastion par `Permission denied` mila. Do tareeke kaam kiye: `~/.ssh/config` mein dono hosts par `IdentityFile` aur `ProxyJump`, ya pehle `ssh-add atithi.pem`. Isliye key ki copy `scp` se bastion par daalna galat hai, aur `ssh -A` agent forwarding bhi bachana behtar hai. Bastion ko chhota rakho, usme kuch aur mat chalao, aur uske logs dhyaan se dekho. Escort service Session Manager hai, skywalk VPC peering, aur map-checker Reachability Analyzer. Teeno aage.

### [03:55 – 05:10] Scene 3: Bastion ke Bina: Session Manager
**[VISUAL: An admin laptop talking to AWS Systems Manager, which opens a shell on the private instance. The instance has an IAM role with `AmazonSSMManagedInstanceCore`. No port 22 anywhere. A line from the instance to the SSM service through the NAT gateway or interface endpoints.]**

**(Voiceover):**
Ek aur tareeka hai, jo aajkal aur behtar maana jaata hai: Systems Manager ka Session Manager. Isme bastion hi nahi, port 22 bhi nahi kholna padta. Admin AWS se shell session maangta hai, aur SSM agent private instance ke andar se AWS ki taraf outbound connection banata hai. Iske liye teen cheezein chahiye. Ek, instance par SSM agent, jo kai AMIs mein pehle se hota hai. Do, instance par Session 9 ka ek IAM role, jisme `AmazonSSMManagedInstanceCore` policy ho. Teen, instance ko SSM service tak pahunchne ka raasta: NAT gateway ya VPC interface endpoints se. Isse har session ka log aur kaun andar gaya, ye sab AWS mein record hota hai. Hum bastion isliye sikha rahe hain ki bahut jagah aaj bhi wahi chalta hai.

### [05:10 – 06:25] Scene 4: VPC Peering
**[VISUAL: Two VPCs, `10.0.0.0/16` and `10.1.0.0/16`, joined by a peering connection. Each side's route table gets a row to the other VPC's CIDR. A warning: "A to B and B to C does not give A to C" and a second warning "overlapping numbers cannot be joined".]**

**(Voiceover):**
Maan lo Atithi ek doosra VPC banata hai, `10.1.0.0/16`, analytics ke liye. Dono VPCs ko seedha private raaste se jodna ho to VPC peering. Isme internet ka koi hissa nahi, aur dono ke CIDR overlap nahi hone chahiye, nahi to routing tay hi nahi ho sakti. Peering banane ke baad teen kaam: request accept karo, dono taraf ki route tables mein doosre VPC ke CIDR ki row jodo, aur dono taraf ke security groups mein doosri taraf ko allow karo. Ek hi kaam chhoot jaaye, to peering active dikhta hai par traffic nahi chalta. Aur peering transitive nahi: A se B aur B se C jude hon, to A se C apne aap nahi. Bahut saare VPCs ho to Transit Gateway ek hub ki tarah kaam karta hai.

### [06:25 – 07:40] Scene 5: "Time Out Ho Raha Hai": Khoj ka Kram
**[VISUAL: A checklist drawn as a path from source to destination: "1 Destination listening? (service, port) 2 Security group at destination 3 Security group outbound at source 4 NACL both directions 5 Route tables on both sides 6 Public IP and IGW, or NAT 7 Peering routes". A tool tag: Reachability Analyzer and Flow Logs.]**

**(Voiceover):**
Jab kuch connect nahi hota, to Session 5 ka tarika yahan bhi chalta hai: ek ek kadi se raasta dekho. Pehle, kya destination par service sun rahi hai aur sahi port par? Phir destination ka security group. Phir source ka security group, jo aam taur par sab bahar jaane deta hai. Phir NACL, dono taraf. Phir dono taraf ki route tables. Phir public IP aur IGW, ya private subnet ke liye NAT. Aur peering ke liye dono taraf ki routes. AWS do madadgaar bhi deta hai: Reachability Analyzer, jo bina packet bheje batata hai ki raasta kahan atakta hai, aur Flow Logs, jo har accept aur reject ka record rakhte hain. Isse "kahin kuch band hai" ka andaza nahi, jawab milta hai.

### [07:40 – 10:50] Scene 6: Lab: Poora Network
**[VISUAL: Launch a bastion host in a public subnet and an app instance in a private subnet with the security groups described. `ssh -J` into the private instance. `curl` through NAT. A second VPC `10.1.0.0/16` with one instance. A peering connection, accept, routes added on both sides, `ping` between private IPs.]**

**(Voiceover):**
Lab. Public subnet mein ek chhota instance launch karo, naam bastion, `bastion-sg` ke saath. Private subnet mein ek instance, `app-sg` ke saath. `ssh -i atithi.pem -J ubuntu@BASTION_IP ubuntu@PRIVATE_IP` se andar jaao, aur check karo ki wahan se `curl -sI https://example.com` NAT ke raaste chalta hai. Ab doosra VPC `10.1.0.0/16` banao, usme ek instance daalo. Peering request banao aur accept karo. Dono route tables mein doosre ka CIDR jodo, dono security groups mein ICMP allow karo, aur ek instance se doosre ka private IP ping karo. Phir ek row hata kar dekho ki ping rukti hai ya nahi. Safai ka kram: peering, NAT gateway aur Elastic IP, instances, subnets, IGW, aur aakhir mein VPCs.

### [10:50 – 11:40] Scene 7: Recap aur Bridge
**[VISUAL: A card: "bastion: 22 from my IP, then 22 from bastion-sg · -J, never copy the key · Session Manager needs role + agent + path · peering: accept, two routes, two SGs, no overlap · debug one link at a time". Then a teaser frame from the story: the landlord's meters and CCTV, an alarm phone ringing, and a freelancer arriving when a bell rings.]**

**(Voiceover):**
Recap: ek poora network: subnets, route tables, IGW, NAT gateway, security groups aur NACLs, bastion, Session Manager aur peering. Ab sab kuch chal raha hai, par ek sawaal baaki hai: agar koi instance raat ko dheema hone lage, ya NAT gateway ka bill achanak badh jaaye, to pata kaise chalega? Agle session mein CloudWatch aur Lambda. Kahaani mein agla kadam: landlord ke meters aur CCTV, ek alarm jo manager ko phone karta hai, aur ek freelancer jo ghanti bajne par aata hai.

---

# 📎 Student handout: Session 14 cheat sheet
*Not spoken. Shown on screen at the end, or given as a download.*

| Cheez | Yaad rakho |
|---|---|
| CIDR | `/n` = pehle n bit network; addresses = 2^(32 − n); AWS 5 rakhta hai |
| Block start | Subnet ka shuru block size ka guna hona chahiye |
| Private ranges | `10/8`, `172.16/12`, `192.168/16` |
| Planning | Overlap nahi; subnet ke number se type dikhe |
| VPC | Region mein; subnet ek AZ mein |
| Public subnet | Route `0.0.0.0/0 → IGW` + public IP |
| Route table | Sabse specific row jeetti hai; main table mat badlo |
| IGW | Ek VPC ka ek, sab AZs ke liye; public IP ko private se ek-ek badalta hai |
| NAT gateway | Bahar jaane ke liye; ek AZ mein; ghante + GB kharcha; Elastic IP |
| Endpoint | S3 aur DynamoDB ke liye gateway endpoint, free |
| SG | Instance ke interface par; stateful; sirf allow |
| NACL | Subnet par; stateless; allow + deny; number kram; return ports 1024 se 65535 |
| Bastion | `22` laptop IP se, phir `22` `bastion-sg` se; `ssh -J` |
| Session Manager | Role + SSM agent + service tak raasta; port 22 nahi |
| Peering | Accept + dono routes + dono SG; no overlap; no transitive |
| Time out ka kram | Service, SG, NACL, route, IGW ya NAT, peering; Reachability Analyzer, Flow Logs |
| Safai | Peering, NAT + Elastic IP, instances, subnets, IGW, VPC |

**Kahaani se asli naam (notebook ke liye):**

| Kahaani | Asli naam |
|---|---|
| Atithi ke private passages (jagah nahi, jaal) | VPC |
| Passages ka address range | CIDR block |
| Passages ka ek set (ek campus mein) | Subnet (ek AZ mein) |
| Sadak ke gate tak / sirf andar | Public / private subnet |
| Direction board | Route table |
| Passages ka main gate (poore network ka ek) | Internet gateway |
| Hall ka sadak wala address | Public IPv4 address |
| Dispatch desk | NAT gateway |
| Warehouse tak muft corridor | Gateway endpoint (S3, DynamoDB) |
| Hall ka door guard / set ke entrance ka guard | Security group / NACL |
| Gatehouse | Bastion host |
| Landlord ki escort service | Session Manager |
| Skywalk | VPC peering |
| Map-checker, accept/refuse register | Reachability Analyzer, Flow Logs |

