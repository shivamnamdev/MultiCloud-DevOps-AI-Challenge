# 🎙️ 02a: TELEPROMPTER / READ-ALOUD SCRIPT: SESSION-14_aws-vpc-networking

*Extracted word-for-word from `02_script.md` by `tools/teleprompter/extract.py` (voiceover prose only; [VISUAL] directives, code fences and metadata removed; markdown stripped). If you edit spoken text, edit the script first, then re-run extraction. `teleprompter/` videos are built from this file.*

**Spoken words:** ~3,236 · **Episodes:** 4

---

# EPISODE 1: IP aur CIDR

## Passages ke Address (sirf kahaani)

Ab tak Atithi ke halls landlord ke bane-banaye intezaam mein the. Aaj Atithi apne halls ko jodne wale private passages ka naksha khud banata hai. Ye passages koi building ya jagah nahi hain. Ye ek jaal hai jo Atithi ke halls ko jodta hai, chahe wo kisi bhi campus mein hon. Pehle address. Atithi ko apne passages ke liye addresses ki ek range milti hai. Har address ke do hisse: pehla batata hai kaun sa set of passages, doosra kaun sa hall. Planner range ko sets mein baant-ta hai: do set jo sadak wale gate tak jaate hain, aur do jo sirf andar jaate hain, har campus mein ek ek. Landlord har set mein paanch addresses apne kaam ke liye rakh leta hai. Aur ek niyam: jin networks ko kabhi jodna hai, jaise ek doosra network ya Atithi ki purani building, unke numbers kabhi aapas mein na takrayein. Takra gaye, to baad mein badalna bahut dukh deta hai. Ab asli naam.

## Ab Asli Naam: IP Address, CIDR aur Bits

Private passages VPC hain, Virtual Private Cloud, aur address range uska CIDR block. IP address mein bhi do hisse hote hain: ek network ka, ek host, yaani machine ka. IPv4 address chaar numbers ka hota hai, jaise 10.0.1.25, aur har number ek octet, yaani aath bit. Kul battees bit. CIDR mein 10.0.1.0/24 ka matlab: pehle chaubees bit network ke liye tay, baaki aath bit machines ke liye. Aath bit ka matlab do ki ghaat aath, yaani 256 addresses. /16 mein 65,536, /28 mein sirf 16, aur /32 mein sirf ek. Yaad rakhne ka tareeka: slash ke baad jitna bada number, network utna chhota. Aur AWS har subnet mein paanch addresses apne liye rakh leta hai: pehle chaar aur aakhri ek. Isliye /28 mein sirf gyarah use ho paate hain.

## Haath se Hisaab: Block Size

Haath se hisaab karna seekh lo, kyunki baad mein tool ke bharose chalna mushkil padta hai. Block size ka formula: do ki ghaat battees minus slash. 10.0.2.0/25 ka matlab ek sau atthaaees addresses: 10.0.2.0 se 10.0.2.127 tak. Agla /25 wahin shuru hota hai jahan pehla khatam hua, yaani 10.0.2.128. Isi tarah /26 mein chaunsath, /27 mein battees. Ek aur niyam: subnet ka shuru ka address hamesha apne block size ka guna hona chahiye. 10.0.2.64/25 galat hai, kyunki chaunsath, ek sau atthaaees ka guna nahi hai. Ye ek hi cheez hai jo exam mein aur asli VPC design mein dono jagah kaam aati hai.

## Private Ranges aur VPC ki Yojana

Private networks ke liye teen range alag rakhi gayi hain: 10.0.0.0/8, 172.16.0.0/12 aur 192.168.0.0/16. Inhe internet par koi nahi dekhta. Atithi ke VPC ke liye 10.0.0.0/16, yaani chaunsath hazaar se zyada addresses. Usme chaar subnets: do public, do private, har type ka ek ek AZ mein. Isliye 10.0.1.0/24 aur 10.0.2.0/24 public, aur 10.0.11.0/24 aur 10.0.12.0/24 private. Number sochkar rakho, taaki dekhte hi pata chale ki wo kis type ka subnet hai. Ek rule: jinhe aap kabhi jodoge, jaise doosra VPC, ya aapka purana on-premises network, unke ranges overlap nahi hone chahiye. Overlap ho gaya to baad mein badalna bahut dukhdayi hai, kyunki VPC ka main range badla nahi jaata. Haan, baad mein ek aur range jod sakte ho.

## Lab: Subnet Calculator Haath se

Lab. Paanch CIDR haath se likho: 10.0.0.0/16, 10.0.1.0/24, 10.0.2.0/25, 10.0.3.0/28, 192.168.1.0/30. Har ek ke addresses ki ginti aur pehla aur aakhri address. Phir Python se check:

Is session ka ticket, ATITHI-014. Mrs. Mehta kehti hain: "Guests ka data aisi jagah rahe jahan bahar se koi seedha na pahunch sake, par hamari team andar kaam kar sake." Done when: galat address range mana ho, private instance NAT ke zariye bahar jaye aur uska bahar ka address wahi Elastic IP ho, bahar se seedha dena time out ho, database ka darwaza sirf app ke liye khule, aur delete sahi order mein ho. Ant mein handover note likhna: NAT aur Elastic IP ghante ke hisaab se paisa lete hain.

Ye batata hai ki 10.0.1.128/25 poora 10.0.1.0/24 ke andar hai, isliye overlap hai. Aakhri line se /16 ko /24 mein todne ka tareeka dikhta hai. Isi tarah ek chhoti script likh sakte ho jo Atithi ke saare subnets ki list bana de.

## Recap aur Bridge

Recap: IP, CIDR, block ka hisaab aur VPC ki yojana. Ab naksha banane ka waqt: VPC. Kahaani mein agla kadam: Atithi ke passages, direction boards aur main gate.

---

# EPISODE 2: VPC, Subnets, Route Tables aur Internet Gateway

## Apne Passages (sirf kahaani)

Ab tak Atithi ke halls landlord ke bane-banaye passages mein the, jahan har set seedha sadak tak jaata hai. Seekhne ke liye theek, par ek asli hotel chain ke liye nahi. Atithi apne passages khud banata hai, apne address range ke saath. Har campus mein do set: ek jo sadak wale gate tak jaata hai, aur ek jo sirf andar jaata hai. Ek set hamesha ek hi campus mein hota hai, isliye har kaam ke liye do campus mein set banate hain. Har set ke entrance par ek direction board lagta hai: andar ke addresses ke liye seedha, aur baaki sab ke liye main gate ki taraf. Do lines mile, to zyada exact wali jeet-ti hai. Main gate poore network ka ek hi hai, har campus ke passages usse jude. Par gate tak pahunchna kaafi nahi: hall ka apna sadak wala address bhi hona chahiye, warna wo gate tak aakar ruk jaata hai. Set ko "sadak wala" uske naam se nahi, uske direction board se banaya jaata hai. Isliye sadak wale passages par sirf marshal aur gatehouse. Booking halls aur records office andar wale passages par. Ab asli naam.

## Ab Asli Naam: VPC, Subnet aur Availability Zone

Landlord ke bane-banaye passages default VPC hain, 172.31.0.0/16, jisme har AZ mein ek public subnet pehle se bana hota hai. Atithi ke apne passages ek custom VPC hai, yaani Virtual Private Cloud: ek Region mein, ek CIDR ke saath. VPC ke andar aap tay karte ho ki kaun kisse baat karega, aur bahar se kaun andar aayega. Passages ka set subnet hai: VPC ka ek chhota hissa. Ek subnet sirf ek AZ mein hota hai, kabhi do mein nahi. Isliye high availability ke liye har tier ke subnets do AZs mein banate hain, jaise Session 11 mein ALB do AZs ke instances ko jodta tha. Aur subnet ko public ya private uska naam nahi, uski route table banati hai. Naam mein public likhne se kuch nahi hota. Direction board route table hai, aur main gate internet gateway. Dono ab detail mein.

## Route Table

Route table subnet se judi hoti hai. Har row bolti hai: is destination CIDR ke liye traffic is target par bhejo. Har VPC mein ek local row hoti hai, jo VPC ke andar sab subnets ko ek doosre tak pahunchne deti hai. 0.0.0.0/0 ka matlab "baaki sab kuch", yaani default raasta. Agar kai rows ek address se milti hon, to sabse specific wali jeetti hai, matlab sabse bada slash. Isliye 10.0.2.7 local row se jaayega, aur 8.8.8.8 default row se. Ek chhota jaal: console mein Main route table hoti hai jo har naye subnet ko by default mil jaati hai. Use badalne ke bajaye apni alag route table banao.

## Internet Gateway

Internet gateway, IGW, VPC se attach hota hai. Ek VPC ka ek hi IGW hota hai, aur wo Region-level hai, yaani har AZ ke subnets usi ko use karte hain. Akela IGW kuch nahi karta. Public subnet wo hai jiski route table mein 0.0.0.0/0 ka raasta IGW ki taraf jaata hai. Par ek aur cheez zaroori hai: instance ke paas public IP hona chahiye. IGW instance ke private address ko uske public address se ek-ek karke badalta hai, jo ek simple one-to-one NAT hai. Bina public IP ke instance internet tak nahi pahunch paata. Aur public IPv4 address ka ab alag kharcha hai, jo live pricing page par hai. Isliye public subnets mein sirf wahi cheezein rakho jinhe sach mein public hona hai: load balancer aur bastion host. Booking instances aur database private subnets mein.

## Lab: VPC Zero se

Lab. VPC banao, 10.0.0.0/16, naam atithi-vpc. Chaar subnets: do public, 10.0.1.0/24 aur 10.0.2.0/24, do alag AZs mein, aur do private, 10.0.11.0/24 aur 10.0.12.0/24, wahi do AZs. Internet gateway banao aur VPC se attach karo. Phir ek nayi route table public-rt banao, usme 0.0.0.0/0 ko IGW par point karo, aur use dono public subnets se jodo. Public subnets par auto-assign public IPv4 on karo. Ab public subnet mein ek chhota instance launch karo aur SSH karo: kaam karega. Private subnet mein ek instance daalo, aur dekho ki wo internet tak nahi pahunch sakta. Ye abhi bilkul sahi hai, kyunki hum ne uske liye koi raasta banaya hi nahi.

## Recap aur Bridge

Recap: VPC, subnet, route table aur IGW. Ab sawaal: private subnet ke instances ko kabhi kabhi bahar bhi jaana hai, updates ke liye. Bina andar ka raasta khole kaise? Kahaani mein agla kadam: landlord ka dispatch desk, aur do tarah ke guard.

---

# EPISODE 3: NAT Gateway, Endpoints, Security Groups aur NACLs

## Bahar Jaana Hai, Andar Aane Dena Nahi (sirf kahaani)

Andar wale passages par baithe booking hall ko kabhi kabhi bahar jaana padta hai: updates laane, ya kisi payment company se baat karne. Par koi anjaan andar nahi aana chahiye. Session 5B ka dispatch desk yaad hai? Andar ki saari chitthiyan desk ke ek public address se jaati thi, aur desk yaad rakhta tha ki kis chitthi ka jawab kisko dena hai. Landlord ke paas aisa hi ek taiyar desk hai, jo sadak wale passages par baithta hai. Jawab wapas aata hai, par bahar se koi naya mulaqati andar shuru nahi kar sakta. Desk ek campus mein hota hai, isliye suraksha ke liye har campus mein ek desk. Uska kiraya ghante ka bhi hai aur har parcel ka bhi. Par warehouse tak jaane ke liye ek muft private corridor bhi hai, jo desk se hokar nahi jaata. Aur guard do tarah ke hain. Hall ka door guard yaad rakhta hai ki kaun bahar gaya, isliye jawab andar aane deta hai, aur uski list mein sirf "allowed" hota hai. Passages ke set ke entrance ka guard kuch yaad nahi rakhta, dono taraf jaanchta hai, aur uski numbered list mein "allowed" bhi hai aur "refused" bhi, sabse chhote number se padhi jaati hai. Ab asli naam.

## Ab Asli Naam: NAT Gateway

Dispatch desk NAT gateway hai. NAT gateway public subnet mein rehta hai, aur uske paas ek Elastic IP hota hai, wahi static address jo Session 10 mein dekha tha. Private subnet ki route table mein 0.0.0.0/0 ko NAT gateway par point karte hain. Private instance ka packet NAT gateway se guzarta hai, NAT apna public address lagata hai, aur IGW se bahar jaata hai. Jawab wapas usi raaste aata hai. Bahar se koi naya connection khud shuru nahi kar sakta, kyunki NAT ko pata hi nahi ki use kise bhejna hai. Ye Session 5B ke port forwarding se ulta hai: wahan humne jaan boojh kar andar ka ek raasta khola tha. Yahan koi andar ka raasta nahi khulta. Warehouse ka corridor gateway endpoint hai, hall ka door guard security group, aur set ke entrance ka guard NACL.

## NAT ka Kharcha aur Gateway Endpoint

NAT gateway ghante ke hisaab se chalta hai, aur uske upar jitna data guzarta hai uska bhi kharcha hota hai. Isliye lab ke baad hata dena. Ek NAT gateway ek hi AZ mein hota hai. Do AZs mein high availability chahiye to har AZ mein ek NAT gateway lagta hai, aur har private subnet apne AZ ke NAT ki taraf jaata hai. Ek sasta raasta bhi hai: S3 aur DynamoDB ke liye gateway endpoint. Session 12 ka S3 private subnet se seedha route table ki ek entry se mil jaata hai, NAT ke bina, aur gateway endpoint ka koi alag charge nahi. Atithi ke booking instances room photos S3 se padhte hain, to ye endpoint bahut paisa bachayega.

## Security Group vs NACL

Security group instance ke network interface par lagta hai. Wo connection ko yaad rakhta hai, isliye jawab apne aap andar aane deta hai. Ise stateful kehte hain. Uski list mein sirf allow rules hote hain, aur jo likha nahi wo band hai. NACL, yaani network ACL, poore subnet par lagta hai. Wo kuch yaad nahi rakhta, stateless hai. Isliye andar aur bahar ke rule alag alag likhne padte hain, khaaskar jawab wale ports, jo 1024 se 65535 ke beech hote hain. Isme allow bhi hote hain aur deny bhi, aur rules number ke kram mein check hote hain, sabse chhota number pehle. Default NACL sab kuch allow karta hai, aur nayi banayi hui NACL sab kuch deny karti hai.

## Kab Kaun Sa

Roz ka zyadatar kaam security groups se chalta hai. Booking instances ko database tak aane dena: database ke security group mein booking-sg ko source likho, jaise Session 13 mein. Kisi ek abusive IP range ko poore subnet ke liye rokna ho: NACL mein ek deny rule, jiska number allow rule se chhota ho, jaise 90 aur allow 100, kyunki chhota number pehle check hota hai. NACL mein ek aam galti: andar ka rule likha, par jawab wale ports ke liye bahar ka rule bhool gaye. Tab connection aadha bana aur latak jaata hai. Isliye jab tak zaroorat na ho, NACL default par chhod do, aur security group chain se kaam chalao.

## Lab: Private Instance ko Bahar ka Raasta

Lab. Public subnet mein NAT gateway banao, ek nayi Elastic IP ke saath. Phir ek alag private-rt banao, usme 0.0.0.0/0 ko us NAT par point karo, aur use dono private subnets se jodo. Ab private instance ke andar, jisse hum agle episode mein bastion host ke raaste pahunchenge, curl -sI https://example.com chalao: jawab aayega. Ab ulta test: internet se us private instance ke IP par SSH ya ping karne ki koshish karo. Wo kabhi pahunchega nahi, kyunki wahan koi public address hai hi nahi. Ek check aur: private-rt se NAT wali row hata do aur dekho ki curl latak jaata hai. Ye wahi "timeout" hai jo humne Session 13 mein dekha tha. Lab ke baad NAT gateway hatao aur Elastic IP release karo.

## Recap aur Bridge

Recap: NAT gateway, gateway endpoint, security group aur NACL. Ab sab ko jodkar poora network banate hain, aur dekhte hain ki private instances tak admin pahunche kaise. Kahaani mein agla kadam: gatehouse, landlord ki escort service, aur skywalk.

---

# EPISODE 4: Bastion, Session Manager, Peering aur Debugging

## Gatehouse, Escort aur Skywalk (sirf kahaani)

Andar wale passages par baithe hall ka koi sadak wala address nahi. To staff andar jaaye kaise? Ek tareeka gatehouse hai: sadak wale passages par ek chhota, bahut surakshit kamra. Gatehouse ka guard sirf staff ke apne address ko andar aane deta hai, aur peeche wale hall ka guard sirf unhe jo gatehouse se aaye. Chaabi poore raaste staff ki jeb mein rehti hai; gatehouse par uski copy chhodna sabse badi galti hai. Doosra tareeka aur bhi behtar hai: landlord ki escort service. Isme koi darwaza kholna hi nahi padta. Hall duty badge pehne, aur andar escort ka ek helper ho, to landlord khud ek surakshit raasta khol deta hai, aur har visit apne register mein likhta hai. Phir Atithi ek doosra network banata hai, alag numbers ke saath, aur dono ke beech ek skywalk lagata hai. Dono taraf ke direction boards aur dono taraf ke guards maane, tabhi skywalk kaam karta hai. Aur teesra network doosre se juda ho, to pehle se uske raaste teesre tak nahi pahunch sakte. Aakhir mein: jab kuch "bas latak jaata hai", to staff raaste ki har kadi ek ek karke dekhta hai, ek map-checker aur har accept aur refuse ke register ke saath. Ab asli naam.

## Ab Asli Naam: Bastion Host aur ProxyJump

Gatehouse bastion host hai: public subnet mein ek chhota, bahut surakshit instance, jiske through admin private instances tak pahunchta hai. Bastion ke security group mein port 22 sirf aapke apne IP se. Private instance ke security group mein port 22 sirf bastion-sg se, kisi IP list se nahi. Ab ek hi command mein andar: ssh -i atithi.pem -J ubuntu@BASTION_PUBLIC_IP ubuntu@PRIVATE_IP. -J ka matlab hai ProxyJump: aapka laptop bastion ke through ek surakshit tunnel kholta hai aur aapki private key kabhi bastion par nahi jaati. Ye wahi SSH key wali baat hai jo Session 4 mein seekhi thi. Ek jaal: -i atithi.pem sirf aakhri host ke liye lagta hai, bastion wale pehle hop ko bhi key chahiye. Humne sirf -i aur -J chalaya to bastion par Permission denied mila. Do tareeke kaam kiye: ~/.ssh/config mein dono hosts par IdentityFile aur ProxyJump, ya pehle ssh-add atithi.pem. Isliye key ki copy scp se bastion par daalna galat hai, aur ssh -A agent forwarding bhi bachana behtar hai. Bastion ko chhota rakho, usme kuch aur mat chalao, aur uske logs dhyaan se dekho. Escort service Session Manager hai, skywalk VPC peering, aur map-checker Reachability Analyzer. Teeno aage.

## Bastion ke Bina: Session Manager

Ek aur tareeka hai, jo aajkal aur behtar maana jaata hai: Systems Manager ka Session Manager. Isme bastion hi nahi, port 22 bhi nahi kholna padta. Admin AWS se shell session maangta hai, aur SSM agent private instance ke andar se AWS ki taraf outbound connection banata hai. Iske liye teen cheezein chahiye. Ek, instance par SSM agent, jo kai AMIs mein pehle se hota hai. Do, instance par Session 9 ka ek IAM role, jisme AmazonSSMManagedInstanceCore policy ho. Teen, instance ko SSM service tak pahunchne ka raasta: NAT gateway ya VPC interface endpoints se. Isse har session ka log aur kaun andar gaya, ye sab AWS mein record hota hai. Hum bastion isliye sikha rahe hain ki bahut jagah aaj bhi wahi chalta hai.

## VPC Peering

Maan lo Atithi ek doosra VPC banata hai, 10.1.0.0/16, analytics ke liye. Dono VPCs ko seedha private raaste se jodna ho to VPC peering. Isme internet ka koi hissa nahi, aur dono ke CIDR overlap nahi hone chahiye, nahi to routing tay hi nahi ho sakti. Peering banane ke baad teen kaam: request accept karo, dono taraf ki route tables mein doosre VPC ke CIDR ki row jodo, aur dono taraf ke security groups mein doosri taraf ko allow karo. Ek hi kaam chhoot jaaye, to peering active dikhta hai par traffic nahi chalta. Aur peering transitive nahi: A se B aur B se C jude hon, to A se C apne aap nahi. Bahut saare VPCs ho to Transit Gateway ek hub ki tarah kaam karta hai.

## "Time Out Ho Raha Hai": Khoj ka Kram

Jab kuch connect nahi hota, to Session 5 ka tarika yahan bhi chalta hai: ek ek kadi se raasta dekho. Pehle, kya destination par service sun rahi hai aur sahi port par? Phir destination ka security group. Phir source ka security group, jo aam taur par sab bahar jaane deta hai. Phir NACL, dono taraf. Phir dono taraf ki route tables. Phir public IP aur IGW, ya private subnet ke liye NAT. Aur peering ke liye dono taraf ki routes. AWS do madadgaar bhi deta hai: Reachability Analyzer, jo bina packet bheje batata hai ki raasta kahan atakta hai, aur Flow Logs, jo har accept aur reject ka record rakhte hain. Isse "kahin kuch band hai" ka andaza nahi, jawab milta hai.

## Lab: Poora Network

Lab. Public subnet mein ek chhota instance launch karo, naam bastion, bastion-sg ke saath. Private subnet mein ek instance, app-sg ke saath. ssh -i atithi.pem -J ubuntu@BASTION_IP ubuntu@PRIVATE_IP se andar jaao, aur check karo ki wahan se curl -sI https://example.com NAT ke raaste chalta hai. Ab doosra VPC 10.1.0.0/16 banao, usme ek instance daalo. Peering request banao aur accept karo. Dono route tables mein doosre ka CIDR jodo, dono security groups mein ICMP allow karo, aur ek instance se doosre ka private IP ping karo. Phir ek row hata kar dekho ki ping rukti hai ya nahi. Safai ka kram: peering, NAT gateway aur Elastic IP, instances, subnets, IGW, aur aakhir mein VPCs.

## Recap aur Bridge

Recap: ek poora network: subnets, route tables, IGW, NAT gateway, security groups aur NACLs, bastion, Session Manager aur peering. Ab sab kuch chal raha hai, par ek sawaal baaki hai: agar koi instance raat ko dheema hone lage, ya NAT gateway ka bill achanak badh jaaye, to pata kaise chalega? Agle session mein CloudWatch aur Lambda. Kahaani mein agla kadam: landlord ke meters aur CCTV, ek alarm jo manager ko phone karta hai, aur ek freelancer jo ghanti bajne par aata hai.
