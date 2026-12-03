# 🎙️ 02a: TELEPROMPTER / READ-ALOUD SCRIPT: SESSION-22_dockerfile-and-registries

*Extracted word-for-word from `02_script.md` by `tools/teleprompter/extract.py` (voiceover prose only; [VISUAL] directives, code fences and metadata removed; markdown stripped). If you edit spoken text, edit the script first, then re-run extraction. `teleprompter/` videos are built from this file.*

**Spoken words:** ~3,451 · **Episodes:** 4

---

# EPISODE 1: Dockerfile

## Dusron ki Stall Nahi, Apni (sirf kahaani)

Pichhle session mein humne dusron ke stall designs lagaye. Ab Atithi ki apni housekeeping service ko stall mein pack karna hai. Uske liye ek set-up sheet: kis base design se shuru karna hai, andar ka kaam ka kona kaun sa, kaun sa saamaan andar aayega, kaun se fitting ke kadam chalenge, stall kis window number par serve karegi, kaun sa kaarigar chalayega, aur stall khulte hi kya shuru hoga. Ye sheet bhi blueprint ka hissa hai: vault mein, review ke saath. Do galtiyan shuru mein hi dikhti hain. Ek, stall sirf apne cordon ke andar serve kare, to bahar wale guest tak kuch nahi pahunchta; use poore hall ki taraf window kholni hai. Do, designer ka test counter, jis par khud likha hai "sirf jaanch ke liye", guests ke saamne nahi lagta; wahan ek trained counter crew chahiye. Aur stall desk har tees second mein dastak deti hai: "sab theek?" Stall andar se jawab deti hai, records office ko phone kiye bina. Par yaad rakho, dastak andar se hai, wo bahar ki sadak ke baare mein kuch nahi batati. Ab asli naam.

## Ab Asli Naam: Dockerfile, Instructions, Bind, Server, Health

Set-up sheet hai Dockerfile, aur uske kadam hain instructions: FROM, WORKDIR, COPY, RUN, EXPOSE, USER, CMD. Poore hall ki taraf window kholna hai 0.0.0.0 par bind karna. Test counter hai Flask ka development server, aur trained crew hai gunicorn. Stall desk ki dastak hai HEALTHCHECK.

## Zaroori Instructions

Dockerfile ek text file hai jisme likha hota hai ki image kaise banegi. FROM batata hai kis base image se shuru karna hai, jaise python:3.12-slim. WORKDIR andar ka kaam ka folder. COPY host ki files image mein. RUN build ke waqt command chalata hai, jaise pip install. ENV environment variable jo container mein bhi rehta hai, aur ARG sirf build ke waqt. EXPOSE sirf dastavez hai ki app kaun sa port sunti hai, wo port khud nahi kholta. USER batata hai kaun chalayega. HEALTHCHECK ek chhoti jaanch hai jo Docker baar baar chalata hai. CMD container chalu hote hi default command. ENTRYPOINT ek tay command, jisme CMD uske arguments ban sakte hain. Dono ko hamesha exec form mein likho, ["python","app.py"], taaki signal sahi pahunche.

## Pehli Dockerfile

Ek chhoti Flask service ki Dockerfile:

docker build -t rooms:1.0 . image banata hai, aur docker run -d -p 5000:5000 rooms:1.0 container chalata hai. Ek dhyaan ki baat: app ko host="0.0.0.0" par sunna hoga. Agar wo 127.0.0.1 par sunegi, to sirf container ke andar se dikhegi, aur published port kaam nahi karega. Kaun sa process kis address par sunta hai, yahi tay karta hai ki usse kaun baat kar sakta hai.

## CMD vs ENTRYPOINT aur Dev Server

CMD aur ENTRYPOINT ka farq ek misaal se. CMD ["python","app.py"] default hai: docker run rooms:1.0 sh likhoge to ye replace ho jaayega. ENTRYPOINT ["python"] aur CMD ["app.py"] likhoge to docker run rooms:1.0 other.py sirf argument badlega. Ek aur zaroori sudhaar: python app.py Flask ka development server chalata hai, aur Flask khud likhta hai ki production ke liye nahi. Asli service ke liye gunicorn jaisa server: CMD ["gunicorn","-b","0.0.0.0:5000","-w","2","app:app"], aur requirements.txt mein gunicorn. Wahi Session 5B ke Apache wali baat: production web server ek alag, taiyaar cheez hai, jo bheed sambhalta hai.

## Health Check

Container chal raha hai, par kya wo jawab de raha hai? Process zinda ho aur app atki ho, ye ho sakta hai. Isliye HEALTHCHECK: ek chhoti command jo Docker har kuch second par container ke andar chalata hai. App par ek /health route rakho jo sirf 200 de, aur Dockerfile mein HEALTHCHECK --interval=30s --timeout=3s CMD python -c "..." || exit 1. docker ps mein status healthy ya unhealthy dikhta hai. Session 11 ke load balancer ka health check bahar se aata hai; ye andar se. Yahi baat aage Kubernetes mein probes ban jaati hai. Dhyaan: health check halka ho, database tak na jaaye, nahi to database ki dikkat par saare containers unhealthy dikhenge.

## Lab: Apni Service ki Image

Is session ka ticket, ATITHI-022. Mrs. Mehta kehti hain: "Naya feature jaldi aaye, par site tootay nahi." Done when: rooms service ek container image ban jaye jo /health par jawab de, non-root user se chale, chhota ho, aur version ke tag ke saath registry mein jaye. Lab. app.py:

requirements.txt mein flask aur gunicorn. Dockerfile mein CMD gunicorn wala rakho, aur build karo. docker run -d -p 5000:5000 --name rooms rooms:1.0, phir curl localhost:5000/health. Mac par port 5000 aksar AirPlay ke paas hota hai, to -p 5050:5000 aur curl localhost:5050/health chalao. Ab gunicorn ka bind 127.0.0.1:5000 kar do, dobara build karo, aur dekho ki bahar se jawab nahi aata. docker ps mein health status dekho: wo phir bhi healthy dikhega, kyunki jaanch container ke andar se hoti hai, bahar ke raaste ko nahi dekhti. Ye bahut aam galti hai, aur ise samajhna networking ka ek zaroori sabak hai.

## Recap aur Bridge

Recap: Dockerfile ke instructions, CMD aur ENTRYPOINT, aur production server. Ab ek sawaal: har baar build karne par itna samay kyun lagta hai? Kahaani mein agla kadam: sheet par kadmon ka order, aur "mat bhejo" list.

---

# EPISODE 2: Build ki Speed

## Ek Line Badli, Poora Saamaan Dobara (sirf kahaani)

Designer ne sirf ek line badli, aur stall desk ne saara saamaan shuru se phir fit kiya. Teen minute. Din mein bees baar. Ye sheet ke order ki galti hai. Har kadam ek parat banata hai, aur jo parat nahi badli, desk use pichhli baar se utha leti hai. Par ek parat badli, to uske baad ki saari parten dobara. Isliye jo saamaan kam badalta hai, wo sheet mein pehle, aur hamara roz badalne wala maal sabse aakhir mein. Phir, har build ke saath kaagzon ka ek dher stall desk tak jaata hai. Usme purani revision book, test data ke bade dabbe, aur passwords ki file bhi. Ek "mat bhejo" list unhe darwaze par hi rok deti hai. Aur kabhi ek fitting ke kadam ko kisi private supplier ki chaabi chahiye hoti hai. Wo chaabi sirf us ek kadam ko dikhayi jaati hai aur wapas le li jaati hai, kisi parat par likhi nahi jaati. Galat tareeka hai chaabi sheet par likh dena: design ki parton ka itihaas koi bhi padh sakta hai. Ab asli naam.

## Ab Asli Naam: Build Cache, Context, .dockerignore, Secret Mount

Pichhli baar ki parat dobara use karna hai build cache. Kaagzon ka dher hai build context, aur "mat bhejo" list hai .dockerignore. Ek kadam ko dikhayi gayi chaabi hai BuildKit ka secret mount, aur sheet par likhi chaabi hai ARG ya ENV wala secret, jo docker history mein dikh jaata hai.

## Cache ka Niyam

Ek line code badli aur Docker ne phir se saare packages install kar diye, teen minute, din mein bees baar, aur CI ke minutes bhi. Niyam: har instruction ek layer banata hai, aur agar instruction aur uski input files nahi badli, to Docker cache se uthata hai. Par ek layer badli to uske baad ki saari layers dobara banti hain. Isliye jo cheez kam badalti hai, jaise dependencies, use pehle rakho, aur jo roz badalti hai, jaise aapka code, baad mein. Pehle sirf requirements.txt copy karo aur pip install, aur phir COPY . .. Ab code badalne par install wali layer CACHED rahegi. Isi tarah RUN apt-get update && apt-get install -y ... ek hi RUN mein likho, aur baad mein rm -rf /var/lib/apt/lists/*, taaki purani package list cache mein na atke.

## Build Context aur .dockerignore

docker build . ka dot build context hai, yaani wo folder jo Docker daemon ko bheja jaata hai. Agar usme .git, bade datasets ya node_modules ho, to wo sab daemon ko jaata hai aur build dheema hota hai. .dockerignore mein inhe likho: .git, __pycache__, .env, *.md, tests/ agar zaroorat nahi. Aur ek bahut zaroori baat: .env aur key ki files kabhi image mein na jaayein. Layer mein ek baar gaya hua secret baad mein delete karne par bhi image ki history mein reh sakta hai, aur registry se koi bhi pull karke padh sakta hai. Isliye .dockerignore mein .env, aur build ke time par secret chahiye to BuildKit ka --mount=type=secret.

## Secret Build ke Time

Kabhi build mein hi ek secret chahiye hota hai, jaise private package index ka token. ARG TOKEN ya ENV TOKEN kabhi nahi, kyunki wo docker history mein dikh jaata hai. Sahi tareeka BuildKit ka secret mount: Dockerfile mein RUN --mount=type=secret,id=pipcred pip install -r requirements.txt, aur build karte waqt docker build --secret id=pipcred,src=pip.conf .. Secret sirf us ek step ke liye ek file ki tarah dikhta hai, aur kisi layer mein nahi jaata. CI mein wahi secret Jenkins credentials ya Actions ke secrets se aata hai, Session 19 aur 20 ke niyamon ke saath. Aur final check: docker history rooms:1.0 aur Trivy ke secret scan se dekho ki kuch leak to nahi.

## Lab: Build Time Naapo

Lab. Sahi order wali Dockerfile ko time docker build -t rooms:cache . se build karo. Phir app.py mein ek line badlo aur dobara build karo: install step par CACHED likha aayega aur build second mein khatam. Ab Dockerfile mein COPY . . ko install se pehle rakh do, aur wahi karo: install dobara chalega. Dono ka samay note karo. Sirf flask aur gunicorn ke saath farq chhota hai, humne teen second aur aadha second naape. numpy aur pandas jod do, to barah second aur aadhe second se bhi kam. Phir .dockerignore banao, usme .git, __pycache__ aur .env likho, aur build ke context size ka farq dekho. Aakhir mein docker history rooms:cache padho aur dekho ki koi secret ya password to nahi dikh raha. Agle episode mein hum image ka size ghataenge.

## Recap aur Bridge

Recap: cache, ignore aur secrets ka dhyaan. Ab image ko chhota aur surakshit banate hain. Kahaani mein agla kadam: workshop ke aujaar peeche, sirf stall aage, aur bina master key ka kaarigar.

---

# EPISODE 3: Chhoti aur Surakshit Image

## Hello World, 1.6 GB (sirf kahaani)

Ek chhoti si service ki stall, aur wazan 1.6 GB? Kyunki saath mein poora workshop pack ho gaya: aujaar, compilers, faltu parts. Bhaari design dheema aata hai, jagah khata hai, aur har extra cheez ek aur jagah hai jahan se kamzori aa sakti hai; X-ray utni hi zyada kamiyan dikhata hai. Isliye design do hisson mein: pehla workshop wala hissa, jahan maal banta hai, aur doosra stall wala hissa, jo sirf taiyaar maal leta hai. Workshop peeche reh jaata hai. Stall ka kaarigar master key nahi rakhta, taaki koi ghus bhi aaye to nuksaan kam ho. Ek aur jaal: design ek kism ki workforce ke liye bana, aur aisi hall mein bhej diya jahan ki workforce doosri kism ki hai. Wahan koi use chala hi nahi sakta. Hal: dono kism ke liye banao. Aur chalte waqt stall ki fittings band: sirf work desk ka ek kona likhne ke liye khula, khaas ijaazatein waapas, aur stall tay ginti se zyada kaarigar nahi le sakti. Ab asli naam.

## Ab Asli Naam: Multi-stage, Non-root, Architecture, Hardening

Workshop aur stall ke do hisse hain multi-stage build. Bina master key ka kaarigar hai non-root user. Workforce ki kism hai CPU architecture, aur "koi chala nahi sakta" hai exec format error. Band fittings hain --read-only, work desk ka kona --tmpfs, aur khaas ijaazatein hatana --cap-drop ALL.

## Size kyun Maayne Rakhta Hai

Humne python:3.12 ki poori image naapi to lagbhag 1.6 GB nikli, jabki slim sirf lagbhag 200 MB ki thi. Badi image ka matlab dheema download, zyada disk, aur zyada packages, yaani hamle ke zyada raaste. Har extra package ek aur jagah hai jahan se koi kamzori aa sakti hai, aur Session 20 ka Trivy utni hi zyada findings dikhata hai. Chhoti image tez, sasti aur surakshit hoti hai. Teen tareeke: chhota base, multi-stage build, aur non-root user. Aur ek chauthi cheez: image mein sirf wahi jaaye jo app chalane ke liye chahiye, build tools nahi.

## Multi-stage Build

Multi-stage build mein pehla stage build ka hai: saare build tools, compilers aur dependencies. Doosre stage mein sirf runtime: wo cheezein jo chalane ke liye chahiye. COPY --from=build se sirf built files, jaise Python wheels ya ek compiled binary, saath aati hain. Compiler aur tools final image mein jaate hi nahi. Isse image chhoti aur attack surface kam. Ek sachchai: agar aapki Python service ko compiler ki zaroorat nahi, jaise sirf Flask aur gunicorn, to slim base par multi-stage se size lagbhag wahi rehta hai, humne naapa to dono images 227 aur 228 MB ki thi. Multi-stage ka asli fayda tab dikhta hai jab build ko gcc ya headers chahiye, ya Java aur Go mein, jahan akeli binary ya jar aati hai. Java ke liye bhi wahi: pehle stage mein Maven aur JDK, doosre mein sirf JRE aur .jar, jo Session 17 ke artifact ko seedha image mein daalta hai. Go jaisi languages mein ek akeli binary se aur bhi chhoti image milti hai.

## Non-root aur Base ka Chunav

Container ko by default root se chalana khatarnak hai. RUN useradd -m -u 10001 app aur USER app se non-root par chalao, taaki agar service hack ho, to nuksaan kam ho. Session 4 ke service user ka wahi sabak: ek kaam, kam ijaazat. Base ka chunav: slim aksar sahi balance hai. Alpine bahut chhota hai, par musl ki wajah se kabhi kabhi Python packages mein dikkat. Distroless mein shell tak nahi, jo security ke liye achha par debugging ke liye mushkil. Base ko ek tay version par pin karo, jaise python:3.12.7-slim, ya digest se, aur use niyam se update karo, Dependabot ya Renovate se, taaki naye security patches milte rahein.

## Mac par Banao, Server par Chalao: Architecture

Ek jaal jo Mac ya ARM laptop wale ko zaroor milta hai. Image usi CPU architecture ke liye banti hai jis par build hua. M-series Mac par build kiya to arm64 image. Use Intel ya AMD wale EC2 instance par chalao, to "exec format error". Hal: --platform linux/amd64 ke saath build karo, par Mac par ye Docker Desktop ke emulation par tika hai. Humare lab mein wo band tha aur build khud "exec format error" par gira, to emulation chalu karo ya amd64 runner par build karo. Ya docker buildx build --platform linux/amd64,linux/arm64, jo ek hi naam mein dono architectures ki image rakhta hai. Isse Session 10 ke t4g jaise Graviton, yaani ARM, instances par bhi wahi image chal sakti hai, jo aksar saste hote hain. Aur CI mein jo runner hai, wahi architecture banata hai, to wahan ke build par bharosa zyada hota hai.

## Container ko Aur Kasna: Read-only aur Kam Ijaazat

Image ko non-root banane ke baad ek aur parat chalte waqt lagti hai. --read-only container ki file system ko read-only kar deta hai, aur jahan likhna zaroori ho, jaise /tmp, wahan --tmpfs /tmp. Isse koi hamlavar andar aakar kuch likh nahi paata. --cap-drop ALL Linux ki khaas ijaazatein, yaani capabilities, saari hata deta hai, aur jo chahiye wahi --cap-add se wapas. --security-opt no-new-privileges ye rokta hai ki koi process aur zyada ijaazat le le. --memory aur --pids-limit se ek bigda container poore host ko nahi kha sakta. Ek jaal: naye gunicorn mein aisa bhi hota hai ki read-only file system par wo apne home folder mein ek control file likhne ki koshish karta hai, aur log mein Read-only file system ka error dikhta hai, jabki service chalti rehti hai. Isko ya to is feature ko band karke, ya ek aur --tmpfs lagakar sambhalte hain, aur apne gunicorn version ke docs dekh lo. Ye Session 4 ke least privilege ka container wala roop hai, aur Kubernetes mein wahi baatein security context ban jaati hain.

## Lab: Multi-stage aur Non-root

Lab:

Build karo, docker images mein size dekho, aur docker run --rm rooms:slim id se check karo ki user root nahi hai. Agar Trivy install hai, to trivy image rooms:slim chalao aur pehle wali image se findings ki ginti milao. Ek aur test: container ke andar touch /etc/x karo aur dekho ki permission denied aata hai. Aur ek baat: rm -rf /wheels se size nahi ghatta, kyunki wheels COPY ki layer mein pehle hi ja chuki hain.

## Recap aur Bridge

Recap: multi-stage, non-root, base ka chunav aur architecture ka jaal. Ab image par tag lagana aur registry mein rakhna. Kahaani mein agla kadam: edition label, supplier ka catalogue, aur conveyor se seedha catalogue tak.

---

# EPISODE 4: Tags, Registry aur CI se Push

## Halls mein Kaun Sa Edition? (sirf kahaani)

Har hall mein stall par sirf "latest" likha hai. Ek kharabi aayi, aur kisi ko nahi pata ki ye kis revision se aayi, ya wapas kis design par jaana hai. Isliye har design par teen nishaan. Edition label, jaise 1.4.2, logon ke liye. Blueprint ka revision number, jo seedha code tak le jaaye. Aur content number, jo kabhi nahi hilta. Jab owner master ke panne par release ki mohar lagata hai, conveyor design par wahi edition label lagati hai. Supplier ka catalogue pass maangta hai: duty badge chalega, saada password nahi. Catalogue mein chaar sau purane editions ka dher lag jaata hai, to ek niyam: pichhle bees labelled editions rakho, bina label wale ek hafte mein hatao, par jo edition halls mein chal raha hai, wo kabhi nahi. Aur har design ke saath teen kaagaz: X-ray ki report, andar ki har cheez ki parts list, aur conveyor ke dastakhat, jo hall stall lagane se pehle jaanchta hai. Ab asli naam.

## Ab Asli Naam: Tags, Registry Login, Lifecycle, SBOM, Signing

Edition label hai version tag, revision number hai Git SHA tag, aur content number hai digest. Release ki mohar hai Git tag. Catalogue ka pass hai docker login, token ya cloud role ke saath. Purane editions ka niyam hai registry lifecycle policy. Parts list hai SBOM, aur conveyor ke dastakhat hain image signing.

## Production Mein Kaun Sa Version?

Production mein rooms:latest chal raha hai, aur ek bug aaya. Ab kaun sa code chal raha hai? Koi nahi jaanta, kyunki latest badalta rehta hai. Rollback bhi mushkil: pichhla version kaun sa tha? Achhi tagging se aap kisi bhi container ko ek commit tak wapas jod sakte ho, aur rollback ek command ka kaam ban jaata hai. Ye wahi Session 16B ke Git tag ki kahani hai, bas ab usse image ka tag banana hai.

## Tagging ki Strategy

Teen pehchaan saath chalti hain. Semantic version, jaise 1.4.2, jo logon ke liye. Git commit ka SHA, jaise sha-a1b2c3d, jo exact code se jodta hai. Aur digest, sha256:..., jo content ki asli pehchaan hai. Rule: Git tag v1.4.2 lagate hi pipeline wahi image 1.4.2 aur sha-a1b2c3d ke naam se registry mein rakhe. Isse Git ka release aur registry ka tag ek hi kahani kehte hain. Deploy hamesha version, SHA ya digest se, latest se kabhi nahi. Naam ka format hai registry/namespace/name:tag, jaise ghcr.io/atithi/rooms-service:1.4.2.

## Registry aur Login

Registry images ka ghar hai. Docker Hub public aur private dono, GHCR GitHub ke saath, ECR AWS ke liye, Artifact Registry GCP ke liye, ACR Azure ke liye. Flow: docker login, docker tag rooms:1.0 REGISTRY/rooms:1.0, docker push REGISTRY/rooms:1.0. Login ke liye password nahi, token ya cloud ka role. ECR mein: aws ecr get-login-password | docker login --username AWS --password-stdin ACCOUNT.dkr.ecr.REGION.amazonaws.com, aur wo token instance ke IAM role se aata hai, jaise Session 9 mein. Private registry mein extras bhi hote hain: push par scan, tags ko immutable banana, aur purani images ke liye lifecycle rule, jaise Session 12 ke S3 mein.

## Purani Images ka Kachra

Har push ek naya version rakhta hai, aur registry mein purani images ka dher lag jaata hai. Chaar sau versions, har ek saath MB ka, aur har mahine storage ka bill. ECR mein lifecycle policy likho: "pichhli bees tagged images rakho, aur untagged ko saat din baad hatao." Dhyaan: jo version production mein chal raha hai, ya jis par rollback ho sakta hai, wo kabhi na hate. Isliye release tags, jaise 1.4.2, ko alag niyam do. Aur registry mein scanning on rakho, taaki purani image bhi tab pakdi jaaye jab uski nayi kamzori mile, Session 20 ke raat wale scan ki tarah.

## Scan, SBOM aur Signature

Registry mein image jaane se pehle teen cheezein sochne ki hain. Ek, scan: Trivy ki report, aur gate ki wahi niyam jo Session 20 mein tay hue, yaani fixable HIGH aur CRITICAL par fail. Do, SBOM: image ke andar ke har package ki ek soochi. Kal koi nayi kamzori aaye, to aap seedhe dekh sakte ho ki kaun si images mein wo package hai. Teen, signature: cosign jaise signing tool se image par ek digital hastakshar, taaki deploy karne wala check kar sake ki ye image sach mein hamari pipeline se aayi hai, kisi aur ne registry mein chupke se badli nahi. Ye teeno aaj ek lab nahi, par ek achhi aadat ki disha hain, aur bade teams mein ye zaroori hote hain.

## Lab: Actions se Build aur Push

Lab. GitHub repo mein Actions ka ek workflow:

Push karo, aur Packages mein image dikhegi. Ek Git tag v1.0.0 lagao aur dekho ki wahi image 1.0.0 aur sha- wale tag ke saath aati hai. Dhyaan: bina tags ke metadata action v1.0.0 aur latest deta hai, isliye humne tags aur flavor khud likhe. Action versions ke liye docs dekh lena, aur Session 20 ki tarah unhe pin karo. Aakhir mein koi bhi doosra server docker pull karke wahi container chala sakta hai. Ab handover note likho: kaunsi image aur kaunsa tag, kahan se pull hogi, size kitna hai aur kaunsa user chalata hai, undo kaise karte hain, aur known gaps. Yahan gaps ye hain: image signed nahi hai, aur koi gate nahi jo bina scan ke release ko roke.

## Recap aur Bridge

Recap: Docker ka poora safar: Dockerfile likhna, image chhoti aur surakshit banana, tag lagana aur registry mein bhejna. Aur ek sawaal jo ab bada ho gaya hai: sau containers, das servers. Koi gir jaaye to kaun use dobara chalayega? Naya version kaun ek ek karke badlega, bina guests ko roke? Isi kaam ke liye Kubernetes. Agle session se. Kahaani mein agla kadam: expo coordinator.
