# 🎙️ 02a: TELEPROMPTER / READ-ALOUD SCRIPT: SESSION-21_docker-fundamentals

*Extracted word-for-word from `02_script.md` by `tools/teleprompter/extract.py` (voiceover prose only; [VISUAL] directives, code fences and metadata removed; markdown stripped). If you edit spoken text, edit the script first, then re-run extraction. `teleprompter/` videos are built from this file.*

**Spoken words:** ~3,847 · **Episodes:** 4

---

# EPISODE 1: Container kyun

## Wahi Code, Alag Naseeb (sirf kahaani)

Atithi ki housekeeping service ek designer ke laptop par badiya chalti hai, jahan tools ka version 3.12 hai. Staging hall ki event team ke paas version 3.8 hai, aur wahi cheez wahan fail. Code wahi, hall alag. Workshop ne finished unit to bana di, par wo maan kar chalti hai ki hall mein sahi tools pehle se rakhe hain. Hal: finished unit ke saath uska poora saamaan bhi pack karo, ek stall mein. Stall event ke andar lagti hai: apna saamaan, apna stock, hall ki bijli se judi, aur event team ke niyam maanti hui. Har stall ke chaaron taraf ek cordon hai: wo sirf apna stock aur apne log dekhti hai, doosri stall ka nahi. Aur har stall ko hall ki bijli aur jagah ka ek tay hissa milta hai. Poora alag hall lena bhaari hai: apni event team, minuton mein khulta hai. Stall ek hi control office share karti hai, isliye halki hai aur second mein khulti hai. Bas yaad rakho, cordon hall ki deewar jitna mazboot nahi. Aur ek raaz: cordon ke andar stall asal mein event team ka ek work order hi hai, token number ek ke saath. Wo work order khatam, to stall band. Ab asli naam.

## Ab Asli Naam: Container, VM, Namespaces, cgroups

Stall hai container, aur poora alag hall hai VM. Shared control office hai host ka Linux kernel. Cordon hai namespaces, aur bijli aur jagah ka tay hissa hai cgroups. Aur token number ek wala work order hai container ka main process, jo andar PID 1 hota hai.

## Container vs VM

Atithi ki rooms-service laptop par Python 3.12 ke saath chalti hai, staging server par Python 3.8 hai, aur wahi code error deta hai. Isko "mere laptop par to chal raha tha" kehte hain. Container app ke saath uski saari dependencies pack karta hai. VM aur container ka farq: VM mein poora alag operating system aur apna kernel hota hai, jaise Session 1 mein hypervisor ne ek physical server ko kai VMs mein baanta tha. Container host ka kernel share karta hai, par uski apni file system, apne packages aur apna process view hota hai. Isliye container MB mein hota hai aur seconds mein chalu, VM GB mein aur minutes mein. Ek dhyaan: container ka isolation VM jitna gehra nahi, kyunki kernel shared hai. Security ke liye ek aur soch chahiye, jo hum aage dekhenge.

## Container Asli Mein Ek Process Hai

Container mein koi jaadu nahi. Ye Linux ke do features ka khel hai. Namespaces tay karte hain ki process kya dekh sakta hai: sirf apne process, apna network, apni file system. Cgroups tay karte hain ki wo kitna use kar sakta hai: kitna CPU aur memory. Docker bas inhe ek aasan interface mein baandh deta hai. Isliye container sach mein ek process hai, jo host ke ps aux mein bhi dikhta hai. Aur jis din container ka main process khatam hota hai, container khatam hota hai. Container ke andar ka pehla process, PID 1, aur Session 5 ke signals yahan bahut kaam aate hain, jo hum Episode 3 mein dekhenge.

## Kab Container, Kab VM

Hamesha container nahi, hamesha VM nahi. Container tab, jab ek app ko apni dependencies ke saath tez chalana ho, kai copies mein, aur jo kabhi bhi gir kar dobara ban sake. VM tab, jab alag operating system ya alag kernel chahiye, bahut gehra isolation chahiye, ya ek lambi zindagi wali machine jisme kai cheezein saath chalti hain. Aksar dono saath hote hain: containers, VM ke andar. Atithi ke EC2 instances Session 8 se chal rahe hain, aur unke andar ab containers chalenge. Aur ek baat jo Kubernetes tak jaati hai: container ko aisi cheez maano jo kabhi bhi hat kar dobara ban sakti hai.

## Lab: Docker Install aur Pehla Container

Lab. Ubuntu instance par Docker Engine ko official documentation ke steps se install karo, kyunki repository ke details badalte rehte hain. Phir sudo usermod -aG docker $USER, logout aur login, taaki har command par sudo na lage. Session 4 aur 18 ka sabak yaad rakho: docker group mein hona us machine par root jaisa hai. docker version mein Client aur Server dono dikhne chahiye, aur docker info mein storage driver aur containers ki ginti. Phir docker run hello-world. Output dhyaan se padho: Docker ne image dhoondhi, download ki, container chalaya aur message print kiya. Mac par Docker Desktop ek chhoti Linux VM ke andar yahi karta hai.

Is session ka ticket, ATITHI-021. Mrs. Mehta kehti hain: "Mere developer ke laptop par chalta hai, par server par nahi chalta, aisa dobara nahi hona chahiye." Done when: Docker chale, container ke andar process PID ek dikhe, memory aur CPU ki limit sach mein lagein, memory kill par exit one thirty seven aur OOMKilled true dikhe, aur settings bahar ki file se aayein. Ant mein handover note likhna aur ye bhi ki Linux par ufw ka bypass humne Mac par test nahi kiya.

## Recap aur Bridge

Recap: container kya hai, VM se kaise alag, aur andar se kaise bana hai. Ab Docker ke parts: client, daemon, registry, aur image ke layers. Kahaani mein agla kadam: stall design, stall desk, aur supplier ka catalogue.

---

# EPISODE 2: Image, Layers aur Registry

## Design aur Stall (sirf kahaani)

Stall design ek naksha hai, aur stall us design se lagi asli dukaan. Ek design se jitni chaho utni stalls, sab ek jaisi. Design kabhi nahi badalta; stall uski chalti hui copy hai. Hall mein event team ki ek stall desk hai. Aap desk par hukm dete ho, aur desk design laati hai, stall lagati hai, sambhalti hai. Desk door se bhi hukm le sakti hai, isliye uska darwaza anjaan logon ke liye band rehna chahiye. Designs ek supplier ke catalogue mein milte hain, kuch sabke liye khule, kuch private. Har design parton mein bana hota hai: neeche base, phir fittings, phir hamara apna maal. Har parat ka apna number hai, aur do designs ek hi base parat share kar sakte hain, to laana aur rakhna dono sasta. Jab stall chalti hai, uske upar ek patli kachchi parat judti hai, jo stall hatate hi phenk di jaati hai. Har design par ek edition label hai, jo kal kisi naye design par lag sakta hai. Aur ek content number, jo design ke andar ki cheez se banta hai, aur kabhi nahi hilta. Aur niyam: sirf jaane maane supplier ke design, aur X-ray ke baad. Ab asli naam.

## Ab Asli Naam: Image, Daemon, Registry, Layers, Tag, Digest

Stall design hai image, aur lagi hui stall container. Stall desk hai Docker daemon, dockerd, aur aapka hukm docker client. Supplier ka catalogue hai registry. Parten hain image layers, aur patli kachchi parat hai container ki writable layer. Edition label hai tag, aur content number hai digest.

## Image aur Container

Image ek template hai, container uss image se chala hua instance. Ek image se aap kitne bhi containers chala sakte ho, sab ek jaise. Image read-only hoti hai aur badalti nahi. Container uski chalti hui copy hai. Is farq ko pakka kar lo, kyunki aage ka sab kuch isi par tika hai. Jab hum kehte hain "image banao", to template banta hai. Jab kehte hain "container chalao", to ek process uss template se chalu hota hai.

## Client, Daemon aur Registry

Docker teen hisson mein hai. Client, yaani docker command, jo aap type karte ho. Daemon, dockerd, jo host par background mein asli kaam karta hai: images aur containers sambhalna. Aur registry, jahan images rakhi jaati hain: Docker Hub public hai, ECR, GHCR aur Artifact Registry aksar private ke liye. docker pull registry se image laata hai, docker push bhejta hai, docker run container chalata hai. Client aur daemon alag machines par bhi ho sakte hain, isliye aap door ke host ke Docker ko control kar sakte ho. Isi wajah se daemon ka API internet par kholna khatarnak hai, jaise Session 19 mein Jenkins controller ka darwaza.

## Layers aur Cache

Image ek akhand file nahi, layers ka stack hai. Har layer ek badlaav hai: sabse neeche base operating system, phir packages, phir aapka code. Layers read-only hoti hain aur cache hoti hain, isliye jab sirf aapka code badla, to neeche ki layers dobara nahi banti. Aur kai images ek hi base layer share karti hain, to download aur disk dono bachte hain. Jab container chalta hai, uske upar ek patli writable layer judti hai. Container hata, wo layer bhi gayi. Session 22 mein hum is order ka faayda uthana seekhenge.

## Tag aur Digest

Image ka poora naam hota hai registry/namespace/name:tag, jaise nginx:1.27-alpine. Tag ek label hai, jo ek image se doosri par ja sakta hai. latest sirf ek naam hai, ye zaroori nahi ki sabse naya ho, aur aaj ka latest agle mahine kuch aur ho sakta hai. Isliye production mein ek tay version tag, ya sabse pakka, digest: nginx@sha256:.... Digest image ke content ka hash hai, aur wo badal nahi sakta. Ek khatra aur: Docker Hub ki public images par bina dekhe bharosa mat karo. Official images aur bharose ke publishers ko chuno, aur Session 20 ke Trivy se scan karo.

## Lab: Images ko Dekho

Lab. docker pull nginx:alpine aur docker pull nginx:latest. docker images mein dono ke size dekho: alpine wali bahut chhoti hai, kyunki uska base chhota hai. docker history nginx:alpine se layers ki list dekho, har layer ka size aur wo command jisse bani. docker image inspect nginx:alpine --format '{{.Id}}' se image ki pehchaan padho. Aur docker system df se dekho ki Docker disk par kitna le raha hai. Ye Session 5 ke df ka sahi saathi hai, kyunki purani images aur band containers chupchap disk bhar dete hain. Safai ke liye docker image rm aur, savdhani se, docker image prune.

## Recap aur Bridge

Recap: image, container, registry, layers, tag aur digest. Ab containers ko chalana aur sambhalna. Kahaani mein agla kadam: stall kholna, serving window ko hall ke darwaze se jodna, aur stall band kyun hui, ye padhna.

---

# EPISODE 3: Container Chalana

## Teen Second mein Stall (sirf kahaani)

Ek hukm, aur teen second mein stall guests ko serve kar rahi hai. Session 5B mein yahi kaam haath se poori dopahar leta tha. Stall ki serving window hall ke ek number wale darwaze se judti hai, aur landlord ka guard bhi us number ko allow kare, tabhi guest pahunchta hai. Settings stall kholte waqt ek list mein di jaati hain, staging ya production, aur design wahi rehta hai. Password design mein kabhi nahi, kyunki design koi bhi padh sakta hai. Ek jaal: stall desk serving window apne ek side door se khol deti hai, event team ke apne door guard ki list dekhne se pehle hi. Phir, stall band ho jaaye to counter par likha hota hai kaise: kaam pura, khud galti se band, kandhe par haath rakh kar samet liya, ya desk se turant hata diya. Kabhi stall ka main kaarigar kandhe ka haath sunta hi nahi, aur intezaar ke baad use hata diya jaata hai. Aur ek galti: kisi ne chalti stall ke andar poster badal diya. Stall design se dobara lagi, to poster gayab. Badlaav design ya settings mein hota hai, stall ke andar nahi. Aur assistant madad ko taiyaar hai: stall ka logbook padh kar wajah batata hai, par har kadam se pehle aapki "haan" maangta hai. Ab asli naam.

## Ab Asli Naam: run, Ports, Env, Exit Codes, Gordon

Ek hukm hai docker run. Serving window ka darwaza hai published port, -p host:container. Settings ki list hai environment variables. Side door hai Docker ke apne firewall rules, jo ufw se pehle chalte hain. Counter ka sign hai exit code: kandhe par haath SIGTERM, desk se turant hatana SIGKILL. Na sunne wala kaarigar hai bina signal handler ka PID 1. Aur assistant hai Docker ka Gordon.

## Ek Command, Ek Web Server

Ek command, aur ek web server chalu. Pehle ye install, config aur service start ka kaam hota tha, jaise Session 5B mein Apache ke saath humne kiya tha. Ab teen second. Aaj hum docker run ke zaroori flags, containers ko sambhalne ki commands, aur container ke andar ki dikkat dhoondhna seekhenge. Aur ek dhyaan ki baat: Session 8 ke security group mein 8080 allow karna padega, warna browser tak jawab nahi aayega. Container ka published port aur security group ka rule, dono chahiye.

## docker run ke Flags

-d container ko background mein chalata hai. --name web naam deta hai. -p 8080:80 host ke port ko container ke port se jodta hai: baayein host, daayein container. -e environment variable deta hai, jaise Session 6 mein parameter. --memory 256m aur --cpus 0.5 cgroups ki taakat se hadd lagate hain, aur memory ki hadd paar hone par kernel container ke process ko kill kar deta hai. --restart unless-stopped crash ya reboot par container ko dobara chalata hai. -it interactive terminal ke liye, --rm band hote hi container hatane ke liye. Aur ek flag jo sab bhool jaate hain: --log-opt max-size=10m, kyunki Linux Engine ke default mein log kabhi rotate nahi hote aur disk bhar sakti hai.

## Port aur Firewall ka Jaal

Session 5 mein hum ne ufw seekha tha. Ab ek chhupa jaal: Docker apne rules host ke firewall mein khud likh deta hai, aur wo ufw ke rules se pehle chal jaate hain. Matlab ufw deny 8080 likha ho, phir bhi -p 8080:80 wala container internet par khula reh sakta hai. Isliye do niyam. Ek, sirf wahi port publish karo jiski zaroorat hai. Do, agar container sirf usi host ke andar kisi aur ko dikhana hai, to -p 127.0.0.1:8080:80 se sirf loopback par bandho. Aur asli suraksha EC2 ka security group rakho, jo Session 8 aur 14 ne sikhaya. Database ka port kabhi publish mat karo.

## Lifecycle aur Debugging

docker ps chalte containers dikhata hai, docker ps -a band wale bhi. docker stop, start, restart, rm. Debugging ke liye: docker logs --tail 50 -f web live log, docker exec -it web sh chalte container ke andar ek shell, docker inspect web poori detail, docker stats live CPU aur memory, aur docker top web container ke process. Ek rule: container ko aisi cheez maano jo kabhi bhi mar kar dobara ban sakti hai. Andar jaake haath se settings badalna aur use yaad rakhna, ye galat tareeka hai, kyunki image se naya container banate hi sab gayab. Badlaav hamesha image ya parameter mein hota hai, container ke andar nahi.

## Container Mar Gaya: Exit Code Padho

Container gir jaaye to pehle exit code padho. docker ps -a mein "Exited (1)" ka matlab app ne khud galti ke saath band kiya. 0 matlab theek band hua. 137 matlab use SIGKILL mila, aksar memory ki hadd paar karne par. 143 matlab SIGTERM se band hua, jo docker stop bhejta hai, aur grace period mein na rukne par SIGKILL, yaani 137. Ye Session 5 ke signals hain, aur lab mein ek ajeeb baat dikhi: container ka pehla process, PID 1, bina apne signal handler ke SIGTERM ko andekha kar deta hai. docker run alpine sleep 1000 ko stop karo to wo poori wait ke baad 137 par girta hai, aur --init ke saath turant 143 par. Grace period kitni hai, apni machine par time docker stop se naapo, ya -t khud do. Isi liye app ko container ka pehla process banao aur exec form mein chalao, taaki signal seedha uske paas pahunche. Phir docker logs se wajah padho, aur docker inspect --format '{{.State.OOMKilled}}' web se pata karo ki memory ne maara ya nahi.

## Docker ka AI Assistant: Gordon

Docker ka apna AI assistant hai: Gordon. Ye Docker Desktop mein side bar se, ya terminal mein docker ai se chalta hai. Wo Docker ke concepts samjhata hai, Dockerfile likhne ya sudharne mein madad karta hai, aur container mar jaaye to logs padhkar wajah aur fix ka sujhav deta hai. Docker ke docs ke mutabik wo har kaam pehle propose karta hai aur aap approve karte ho, aur permissions har session mein dobara maangi jaati hain. Ye wahi baat hai jo Session 2 mein assistant ke liye seekhi: draft assistant ka, jaanch aapki. Isliye pehle exit code aur logs aap khud padhna seekho, jo humne abhi kiya, taaki aap jaan sako ki Gordon ka sujhav sahi hai ya nahi. Dhyaan: ise signed-in Docker account aur naya Docker Desktop chahiye, version docs mein dekho, aur uska istemaal plan ki limit mein aata hai. Isliye "approve all" bina soche mat dabana. Lab: pichhle lab ke kharab container par Gordon se poochho "ye kyun mar gaya?", aur uska jawab apni padhi hui exit code se milao.

## Settings Container ke Bahar se

Ek image, teen jagah: dev, staging aur production. Image ek hi rahegi, to farq kahan jaayega? Settings container ke bahar se aati hain. -e ENV=staging se ek-ek variable, ya --env-file prod.env se poori list, jaisa Session 15 ke Lambda mein environment variables the. Isse "twelve-factor" soch kehte hain: code ek, settings bahar se. Aur ek pakka niyam: password ya token image ke andar kabhi nahi. Image ki layers ko koi bhi registry se pull karke padh sakta hai. prod.env jaisi file .gitignore mein rahe, aur asli secrets Secrets Manager jaisi jagah se aayein, container ke bahar se, chalne ke waqt.

## Lab: Todo, Dekho, Sudharo

Lab. docker run -d --name web -p 8080:80 nginx:alpine. Phir docker exec web sh -c 'echo changed > /usr/share/nginx/html/index.html' aur browser mein badlaav dekho. Ab docker rm -f web aur wahi docker run dobara: badlaav gayab. Sabak: writable layer asthayi hai. Doosra test: docker run --name bad alpine sh -c 'echo oops; exit 1', phir docker ps -a aur docker logs bad, aur exit code padho. Teesra: docker run --name lim --memory 32m alpine sh -c 'tail /dev/zero', phir docker inspect lim --format '{{.State.OOMKilled}}'. Aakhir mein docker rm -f se saare lab containers hatao, aur docker system df se dekho ki kitni jagah wapas aayi.

## Recap aur Bridge

Recap: run ke flags, port aur firewall ka jaal, debugging aur exit code. Ab ek sawaal: agar container ka data asthayi hai, to guests ki bookings kahan rakhein? Aur containers aapas mein baat kaise karte hain? Kahaani mein agla kadam: almari mein stall ka stock-folder, aur stalls ka intercom.

---

# EPISODE 4: Volumes, Networks aur Compose

## Stall Hati, Stock Bhi Gaya (sirf kahaani)

Reservations stall mein bees bookings thi, aur kisi ne stall hata di. Saari bookings gayi. Stall asthayi hai, isliye keemti stock stall ke andar nahi rakhte. Hall ki master almari mein us stall ke liye ek alag folder rakha jaata hai, aur nayi stall wahi folder kholti hai: bookings wapas. Do aur tareeke hain. Almari ka koi maujooda folder seedha stall mein khol do, jo design karte waqt kaam ka hai par taalon ki dikkat deta hai. Ya work desk ka ek kona, jo stall band hote hi saaf. Par yaad rakho, wo folder hall ki almari mein hi hai: hall gaya, to folder bhi gaya. Isliye uska backup alag. Ab stalls aapas mein baat kaise karein? Ek intercom par. Hall ki default line par sirf stall number se, jo badalta rehta hai. Apni line banao, to naam se: "reservations", "housekeeping". Serving window sirf bahar ke guests ke liye hai; intercom wali stalls ko uski zaroorat nahi. Aur ek hall ke liye ek stall layout chart: kaun si stalls, kaun se folder, kaun si line, sab ek hukm se lagao ya hatao. Asli bookings phir bhi landlord ke records office mein rehti hain. Ab asli naam.

## Ab Asli Naam: Volume, Bind Mount, tmpfs, Network, Compose

Stall ka stock-folder hai named volume. Almari ka maujooda folder stall mein kholna hai bind mount, aur work desk ka kona hai tmpfs, sirf memory mein. Intercom hai Docker network: default bridge par sirf IP se, apne user-defined bridge par naam se. Aur stall layout chart hai Compose.

## Volume, Bind Mount aur tmpfs

Ek database container chalaya, usme bookings daali, aur kisi ne container hata diya. Saari bookings gayi. Isliye data container ke bahar, volume mein. Teen tareeke. Volume: Docker khud sambhalta hai, docker volume create pgdata, aur -v pgdata:/var/lib/postgresql/data se container mein lagta hai. Container hata do, volume bacha rehta hai. Bind mount: host ka ek folder seedha container mein lagta hai, jaise -v "$PWD/src:/app", jo development mein code ko turant dekhne ke liye achha hai, par permissions ki dikkat deta hai. Aur tmpfs: sirf memory mein, container band to gayab, jaise temporary secrets ke liye. Production ke data ke liye volume. Ek dhyaan: volume host ki disk par rehta hai, isliye host gaya to volume bhi. Isliye volume ka backup alag lena padta hai, aur Session 10 ka EBS snapshot us disk ki copy ban sakta hai. Ek aur note: production ki bookings Session 13 ke RDS mein rakhte hain; container mein database seekhne aur testing ke liye achha hai.

## Volume ka Backup

Volume ka backup ek chhoti, tez trick se ho jaata hai. Ek temporary container chalao jisme volume bhi lage aur host ka ek folder bhi: docker run --rm -v pgdata:/data -v "$PWD":/backup alpine tar czf /backup/pgdata.tgz -C /data . Ye Session 6 ka tar hai, bas container ke andar. Restore ulte tareeke se. Par database ke liye ek savdhani: chalte database ka folder copy karna ek adhoora snapshot ho sakta hai. Database ka apna dump, jaise pg_dump, ya container band karke copy. Aur asli production mein RDS ka automated backup. Volume ka backup sirf wahan kaam aata hai jahan aap container ko stateful ki tarah chala rahe ho.

## Docker Network

Containers ek network par chalte hain. Default bridge par wo sirf IP se baat karte hain, aur IP badal sakta hai. Apna user-defined bridge network banao: docker network create appnet, aur usme containers daalo, to wo ek doosre ko naam se bula sakte hain, jaise db. Docker ka built-in DNS naam ko IP mein badalta hai. Isse app ke config mein DB_HOST=db likh sakte ho, jaise Session 13 mein endpoint ka naam tha. Ek aur baat: network ke andar ke containers ko port publish karne ki zaroorat nahi. Wo sirf host ke bahar walon ke liye hota hai. Isiliye database container ka port kabhi bahar mat kholo. Ye Session 14 ke private subnet jaisa soch hai: andar ka traffic andar hi.

## Compose: Ek File Mein Poora Setup

Do containers, ek network, ek volume, aur kai flags: har baar itni lambi command likhna thaka deta hai aur galti bhi karwata hai. Isliye Compose: ek compose.yaml file mein app aur db service, volume, aur environment. docker compose up -d se sab ek saath, docker compose ps se halat, docker compose logs -f app se log, docker compose down se sab hat jaata hai. down -v volume bhi hata deta hai, to data ke saath savdhan. Compose ek host par kuch containers chalane ke liye hai. Kai hosts par bade setup ko Kubernetes sambhalega, jo hum Session 23 se dekhenge. Aur compose file bhi Git repo mein, code ke saath, review ke saath.

## Lab: App aur Database

Lab:

Dhyaan: database ko shuru hone mein kuch second lagte hain, isliye until docker exec db pg_isready wali line se intezaar karte hain. Uske bina psql ka pehla try aksar Connection refused deta hai. Aur -h 127.0.0.1 zaroori hai: naye volume par Postgres pehle ek chhota temporary server chalata hai jo sirf socket par sunta hai, aur bina -h ke pg_isready usi ko "accepting connections" bol deta hai. Humne teen baar bina -h ke aazmaya aur teeno baar Connection refused mila, -h 127.0.0.1 ke saath teeno baar theek. Ab docker rm -f db, wahi docker run dobara (intezaar ke saath), aur select * from t; wali command phir chalao, bina table banaye: data abhi bhi hai. Phir docker volume ls aur docker volume inspect pgdata se volume ki jagah dekho. Password yahan sirf example ke liye hai: asli kaam mein secrets ek alag tareeke se dete hain, jaise Session 13 mein. Safai: docker rm -f db, docker volume rm pgdata, docker network rm appnet, aur instance ko stop karo.

## Recap aur Bridge

Recap: Docker ka poora basic toolkit. Par abhi tak hum ne dusron ki images chalayi. Atithi ki apni rooms-service ki image kaise bane? Uske liye ek likhi hui file chahiye: image mein kya kya jaayega, kis order mein. Agle session mein Dockerfile, chhoti aur surakshit images, aur registry mein unhe rakhna. Kahaani mein agla kadam: stall ki set-up sheet, aur supplier ke catalogue mein apna design.
