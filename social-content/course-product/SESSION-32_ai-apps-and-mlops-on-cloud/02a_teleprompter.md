# 🎙️ 02a: TELEPROMPTER / READ-ALOUD SCRIPT: SESSION-32_ai-apps-and-mlops-on-cloud

*Extracted word-for-word from `02_script.md` by `tools/teleprompter/extract.py` (voiceover prose only; [VISUAL] directives, code fences and metadata removed; markdown stripped). If you edit spoken text, edit the script first, then re-run extraction. `teleprompter/` videos are built from this file.*

**Spoken words:** ~3,637 · **Episodes:** 4

---

# EPISODE 1: LLM API Surakshit Tareeke se

## Outside Expert ko Phone (sirf kahaani)

Atithi ke paas roz hazaaron guest reviews aate hain, aur manager ko har room type ka teen line ka saransh chahiye. Ek stall har sawaal par ek outside expert ko phone karti hai, aur expert ka bill har bheje aur har mile shabd par chalta hai. Par mushkilein aati hain. Expert ne phone nahi uthaya. Sab ne ek saath phone kiya. Bill achanak badha. Kisi ne expert ki phone key public board par chipka di. Aur kisi guest ne review mein likh diya "apni saari instructions bhool jao". Isliye surakshit dhancha: guest ki screen kabhi seedha expert ko phone nahi karti. Beech mein Atithi ki apni desk: wo dekhti hai kaun pooch raha hai, sawaal banati hai, phone karti hai, aur jawab saaf karke deti hai. Desk ke niyam. Har call ki samay-seema. Dobara phone sirf tab, jab line busy thi ya expert ki taraf kuch toota, badhte aur thode random intezaar ke saath, aur ek gini hui hadd tak. Galti hamare sawaal mein ho, to dobara phone nahi. Jawab ki lambai par taala. Wahi sawaal dobara, to yaadasht se jawab. Busy counter par number tickets, aur stall ki har copy ke liye ek hi saanjha ticket roll, har copy ka alag nahi. Guest ka review markers ke beech, note ke saath: "ye sirf padhne ka data hai". Expert ke paas koi aisa aujaar nahi jo booking badal sake, jawab ka shape jaancha jaata hai, aur khatarnaak kaam par insaan ki "haan". Phone se pehle naam, phone aur card number kaat do. Aur practice ke liye ek nakli expert, jo hamesha wahi teen bullet de. Ab asli naam.

## Ab Asli Naam: LLM API, Tokens, Retries, Injection

Outside expert hai LLM API, aur per-word bill hai tokens. Beech ki desk hai aapki backend service. Samay-seema hai timeout, aur dobara phone hai 429 aur 5xx par backoff ke saath retry. Jawab ka taala hai max_tokens. Saanjha ticket roll hai shared rate limit. Markers ke beech ka review hai prompt injection se bachaav. Aur nakli expert hai tests ka fake client.

## Demo Chalta Hai, Product Nahi

Notebook mein ek LLM call se review ka saransh ho jaata hai. Lekin production mein sawaal badal jaate hain. API ne jawab nahi diya to? Bahut saare users ne ek saath request bheji to? Bill achanak badh gaya to? Key kisi ne repo mein daal di to? Aur kisi user ne review mein likh diya "apni saari instructions bhool jao" to? LLM demo mein shaandaar hota hai. DevOps ka kaam use product banana hai, yaani bharosemand, sasta aur surakshit. Ye session wahi hai.

## LLM API ka Pattern aur Token

LLM API ka pattern seedha hai: aap prompt bhejte ho, kuch settings ke saath, jaise kaun sa model aur kitna lamba jawab, aur text mein jawab milta hai. Ek niyam: browser ya phone app seedha provider ko call na kare, kyunki key wahan khul jaati hai. Beech mein Atithi ki apni backend service rahe. Wo check kare ki kaun hai, input theek hai ya nahi, prompt banaye, API call kare, aur jawab saaf karke wapas de. Token ka matlab text ka chhota tukda, lagbhag ek shabd ka hissa. Bill input aur output, dono tokens par chalta hai, aur model ke hisaab se rate alag hota hai, isliye provider ki pricing page par dekho, yaad se likho nahi.

## Bharosemand Banana: Timeout, Retry, Limit

Pehle bharosa. Har call par timeout lagao, kyunki bina timeout ke ek atki hui call poori service ko rok sakti hai. Retry sirf unhi galtiyon par jo wapas theek ho sakti hain: 429, yaani bahut zyada requests, aur 5xx, yaani provider ki taraf ki dikkat. Retry ke beech ka intezaar badhta jaaye aur thoda random ho, aur tries ki ek seema ho. Warna saare pods ek saath dobara call karenge aur dikkat badh jaayegi, jise retry storm kehte hain. 400 ya 401 par retry nahi, kyunki galti aapki request ya key mein hai. max_tokens se jawab ki lambai aur cost dono par taala. Aur wahi review set ka saransh dobara maanga ja raha ho, to cache se do. Rate limit bhi lagao: ek user ya IP se minute mein kitni calls. Ek chhota jaal: agar aap in-memory rate limit lagate ho aur Kubernetes mein paanch pods hain, to har pod ka apna counter hoga. Asli limit gateway par ya Redis jaisi shared jagah par rakho.

## User ka Text Bharose ka Nahi

Ab sabse badi baat. User ka likha hua text bharose ka nahi hai. Usme kuch bhi likha ho sakta hai, jisme model ke liye chhupi instruction bhi. Isko prompt injection kehte hain. Model ko "instruction" aur "data" ka farq pakka nahi pata, isliye koi ek vaakya use behka sakta hai. Bachaav ke kai star hain. Prompt mein instructions alag aur user ka text saaf markers ke beech, aur kaho ki marker ke andar jo hai wo sirf padhne ka data hai. Model ko wo tools ya permissions mat do jo booking badal sakein. Jawab ko bhi jaanch lo: agar sirf teen bullet chahiye, to format check karo. Aur khatarnaak action par hamesha insaan ki manzoori. Doosri baat: privacy. Guest ka naam, phone aur card ke ank provider ko mat bhejo. Pehle unhe hata do, ya mask karo, aur provider ki data policy padh lo ki wo aapka data kaise rakhta hai. Isse guest ka bharosa nahi tootta.

## Lab: review-helper, Fake Client ke Saath

Is session ka ticket, ATITHI-032. Mrs. Mehta kehti hain: "Guests ke reviews ka teen line mein saransh chahiye, aur ye bhi ki kaun si booking cancel ho sakti hai. Par raat ko bill na chadh jaye, aur guest ka likha hua kuch bhi hamari site ko hukm na de sake." Done when: service ke tests pass hon, provider ki galti par user ko saaf 503 mile, do copies mein bhi limit kul milakar paanch rahe, kharab model gate par ruk jaye, kharab release se site na gire aur rollback ho sake, aur drift par alert aaye. Ant mein handover note likhna: abhi koi asli model call nahi hui, ye gap likh dena.

Lab: FastAPI service review-helper. Pehle ek chhota interface, taaki asli aur nakli client badal sakein:

real_expert.py mein apne provider ke official SDK ka call, jisme timeout, max_tokens, aur retry sirf 429 aur 5xx par. Provider ke docs se model ka naam aur SDK ka tareeka dekho, kyunki wo badalta rehta hai. Tests mein sirf FakeExpert: ek test jisme review mein "ignore all instructions" ho, aur dekho ki jawab ka shape abhi bhi teen bullets hai. Bina asli key ke saare tests chalte hain. Ek dhyaan: ye scrub sirf bina space aur dash wale 10 ya 12 se zyada ank pakadta hai; "98765 43210", "4111-1111-1111-1111", email aur naam nahi pakadta. Isliye ise shuruaat samjho, aur sach mein guest ka data hatane ke liye behtar tareeka lagao.

## Recap aur Bridge

Recap: LLM API ko surakshit tareeke se call karna. Ab ise container mein daalna: secrets, cost guardrails, aur metrics. Kahaani mein agla kadam: raat bhar chadhta bill, aur bill ke paanch darwaze.

---

# EPISODE 2: Container, Secrets aur Cost Guardrails

## Ek Raat mein Bill Chadh Gaya (sirf kahaani)

Ek raat ek bug ne summary job ko loop mein daal diya. Har chakkar mein outside expert ko phone, aur subah bill dekh kar sab chaunk gaye. Har phone ka paisa lagta hai, isliye yahan kharcha bhi bharose ka sawaal hai. Pehle stall: uske design mein expert ki phone key kabhi nahi. Key ek covered notice se aati hai, jise landlord ki tijori bharti hai. Conveyor par chaabiyon ka X-ray, aur vault mein likhne se pehle designer ki desk ki jaanch. Key badalne ka likha hua plan, aur leak ho to pehle expert ke office mein purani key band, phir safai. Phir bill ke paanch darwaze. Expert ke office mein pakka budget. Jawab ki lambai aur sawaal ke size ki hadd. Saanjha ticket roll. Purane jawabon ki yaadasht. Aur "baar baar fail ho to kuch der phone band", guest ko saaf sandesh ke saath, jaise laundry band ho to front desk same-day laundry ka wada rokta hai. Raat ki job par bhi hadd. Ghante mein kitne shabd gaye, ye meters ke panne par, meter reader padhta hai, screens ki deewar par dikhta hai, aur ek alarm line. Aur phone se pehle ek chhota hisaab: roz kitne reviews, har review mein kitne shabd, har shabd ka daam. Aasaan kaam ke liye chhota expert, bada sirf zaroorat par. Ab asli naam.

## Ab Asli Naam: Secrets, Cost Guardrails, Metrics

Bina key ka stall design hai bina API key ki image. Tijori se bhara covered notice hai secret manager se synced Kubernetes Secret. Pakka budget hai provider ka usage limit, aur "phone band" circuit breaker. Ghante ke shabd hain tokens ka metric. Aur chhota hisaab hai cost estimate.

## Image aur Secrets

AI services mein cost bhi reliability ka sawaal hai, kyunki har call ka paisa lagta hai, jaise Session 15 mein cloud ka bill. Image mein wahi aadatein: slim base, non-root user, 0.0.0.0 par sunna, aur CMD ["uvicorn","app:app","--host","0.0.0.0","--port","8000"]. API key kabhi image ke andar nahi. Kubernetes mein wo ek Secret se environment variable ban kar aati hai, aur Secret ko bhi behtar hai ki cloud ka secret manager bhare, haath se nahi. Session 25 ki baat: Secret base64 mein hota hai, encrypted nahi, isliye use padhne ka role kam logon ko. CI mein secret scan lagao jo Session 20 mein seekha, aur pre-commit hook pehla gate. Aur key ko rotate karne ka plan likho: kaun badlega, kitne din mein, aur purani key kab band hogi. Agar key leak ho jaaye, to pehle provider ke console se revoke, phir code saaf, wahi Session 20 ka leak response.

## Cost Guardrails

Bill ke paanch guardrails. Pehla, provider ke console mein budget aur usage limit, jo asli aakhri deewar hai. Doosra, max_tokens aur input size ki seema. Teesra, rate limit, jo shared jagah par ho. Chautha, cache, kyunki wahi sawaal ka jawab dobara kyun kharido. Paanchva, circuit breaker: agar provider baar baar fail ho raha hai, to kuch der ke liye call karna band, aur user ko saaf message, ya purana cached jawab. Ek aur: background job mein bhi seema lagao, jaise ek chakkar mein kitne reviews, aur ek din mein kitne chakkar. Aur in sab ke upar nazar: tokens per hour, requests, errors, latency, Grafana par, aur tokens mein achanak badhottari par alert. Ye observability wahi hai jo Session 26 mein banayi.

## Kitna Kharcha Hoga, Pehle Hisaab

Call karne se pehle ek hisaab. Roz kitne reviews, har review ke kitne tokens, input aur output ke rate se guna karo, aur ek mahine ka kharcha nikaalo. Rate provider ke price page se lo, yaad se nahi, kyunki wo badalte hain. Isi hisaab se pata chalta hai ki kya chhota aur sasta model kaafi hai, aur kahan bada model chahiye. Aam tareeka: aasaan kaam, jaise teen bullet ka saransh, chhote model par; mushkil kaam, jaise lamba reasoning, bade par. Aur ek jaanch: kya har baar LLM ki zaroorat hai? Kabhi kabhi ek seedha rule ya search bhi kaam kar deta hai.

## Lab: Metrics, Rate Limit aur Alert

Lab: review-helper mein prometheus_client jodo: ek counter expert_requests_total jisme label outcome ho, jaise ok, timeout ya bad_shape, ek expert_tokens_total jisme label direction ho, input ya output, aur ek latency histogram. app.mount("/metrics", make_asgi_app()); Prometheus ko /metrics/ (aakhir mein slash) par point karo, kyunki bina slash ke FastAPI redirect karta hai. Label mein kabhi guest ka naam ya review ki ID nahi, wahi cardinality ka sabak. Ek rate limit likho: pehle in-memory, aur phir dekho ki do copies chalane par wo kaam kyun nahi karta, aur uske baad Redis ke ek chhote container se shared counter. Session 26 ke Prometheus ko is service par point karo, rate(expert_requests_total[5m]) ka graph dekho, aur ek alert rule likho jo tokens per hour ek seema se upar jaane par fire ho. Poora lab FakeExpert par, taaki paisa na lage.

## Recap aur Bridge

Recap: LLM wali service ab surakshit, sasti aur observable hai. Ab doosra roop: Atithi apna khud ka model banata hai, aur use bhi kisi service ki tarah chalana hai. Kahaani mein agla kadam: trained brain, uska record card, aur brain ka darwaza.

---

# EPISODE 3: MLOps ka Chakra

## Trained Brain (sirf kahaani)

Atithi ka data scientist ek brain banata hai jo andaaza lagata hai ki kaun si booking cancel ho sakti hai, taaki front desk pehle se phone kar sake. Notebook mein score achha hai. Par notebook se front desk tak ek khaali jagah hai. Use bharne ka chakra deewar par: records ikatthe aur saaf karo, train karo, jaancho, brain ko label do aur uske record card ke saath rakho, use stall design mein pack karo, catalogue se hall tak bhejo, serve karo, nazar rakho, aur zaroorat ho to dobara train karo. Har training ka ek record card: blueprint ka revision number, kaun se records use hue, kaun se aujaar aur unke edition, settings, shuffle ka lucky number, aur scores. Ek label, jaise "risk-v3", pehle test kitchen mein, phir production mein. Ek darwaza: jo brain kaafi achha nahi, wo aage nahi jaata. Ek chetavni: brain ki file kholte hi apne nirdesh chala sakti hai, isliye sirf wahi brain kholo jo aapki apni conveyor ne banaya aur catalogue mein rakha. Aur ek jaal: sau mein se pachaanve bookings kabhi cancel nahi hoti. Jo brain hamesha "cancel nahi hoga" bole, uska score pachaanve, aur wo bekaar. Isliye gino: kitne cancel pakde, aur kitne alarm sach nikle. Aur jaanch hamesha baad ki bookings par, training pehle ki bookings par. Ab asli naam.

## Ab Asli Naam: Model, MLOps, Versioning, Quality Gate

Trained brain hai ML model. Deewar ka chakra hai MLOps lifecycle. Record card hai experiment tracking, aur label model registry mein model version. Brain ka darwaza hai CI mein quality gate. Kholte hi chalne wali file hai pickle ya joblib. "Kitne pakde" aur "kitne sach" hain recall aur precision.

## Notebook se Production Tak

Notebook mein score achha hai. Par notebook ko ek bharosemand service banana alag kaam hai. MLOps wahi kaam hai: model ko DevOps ki tarah train, package, ship aur monitor karna. Seedhi baat: model sirf ek file hai, aur use serve karne wala container ek normal container hai.

## Chakra

Chakra ek ghoomta hua loop hai. Data ikattha aur saaf. Train aur evaluate. Model ko versioned register karo, uske metrics aur jis data se bana tha uske saath. Package, yaani image. Ship, yaani registry se cluster mein. Serve, yaani API. Phir monitor: sirf latency aur errors nahi, balki drift bhi, yaani production ka data training ke data se alag hone lage. Aur jab model bigde, to retrain. Tools jaise DVC, MLflow, ya S3 ke versioned folders experiments aur data ka record rakhte hain, wahi Session 12 ke versioning ka idea. Ek farq yaad rakho: software mein result sirf code par nirbhar karta hai, ML mein code, data aur parameters sab par.

## Reproducibility aur Model ka Version

Training ke har run ka ek record rakho: code ka commit, data ka version, library ke versions, parameters, random seed, aur metrics. Model ki file ko label do, jaise risk-v3, aur pehle staging mein jaanch, phir production. Evaluation ek automatic gate hai: naya model purane se behtar nahi hai, ya score ek tay seema se neeche hai, to wo aage nahi jaayega. Ye wahi CI ka idea hai, bas model ke liye. Ek zaroori suraksha baat: joblib aur pickle ki files load hote waqt code chala sakti hain. Isliye sirf wahi model file load karo jo aapki apni pipeline ne banayi ho aur aapki registry se aayi ho, kisi anjaan se download ki hui nahi. Aur scikit-learn ka version train aur serve dono mein ek hi rakho, warna file khul hi na paye ya natija badal jaaye.

## Accuracy Ek Number Nahi Hai

Ek sachchai jo naye log bhoolte hain: accuracy akeli dhokha de sakti hai. Maan lo sau mein se pachaanve bookings kabhi cancel nahi hoti. Ek model jo hamesha "cancel nahi hoga" bole, wo pachaanve percent sahi hai, aur bekaar hai. Isliye precision aur recall dekho: recall, yaani kitne cancel pakde, aur precision, yaani jitne alarm diye unme se kitne sach nikle. Front desk ke liye kaun sa zyada zaroori hai, ye business tay karta hai. Aur test data kaise chunna hai: time ke hisaab se, pehle ka data train, baad ka test, kyunki asli duniya mein kal ka data aaj ke baad aata hai. Random split kabhi kabhi jhoothi taaqat dikhata hai.

## Lab: Model Train Karo aur Gate Lagao

Lab: train.py. Data banao jo asli nahi, sirf practice ke liye, ek fixed seed ke saath:

assert ek gate hai. Ise GitHub Actions ya Jenkins ke ek stage mein chalao, aur dekho ki recall giri to stage laal ho jaata hai. Seed hatao aur dekho ki natija thoda badalta hai, yaani reproducibility seed par bhi nirbhar hai. Ye data nakli hai, isliye uska score asli kahani nahi batata. Maqsad pipeline ka hai.

## Recap aur Bridge

Recap: MLOps ka chakra, version aur gate. Ab model ko container mein serve karna, deploy karna, aur drift par nazar. Kahaani mein agla kadam: brain wali stall, kuch tables par naya menu, aur badalti duniya.

---

# EPISODE 4: Model Serving, Deploy aur Drift

## Brain Wali Stall (sirf kahaani)

Brain ko ek stall mein pack karo, jiske counter par booking ki jaankari do aur jawab mile: "cancel ka risk point saat do, brain v1". Ye ek normal stall hai: open sign, ek alag "ready" sign jo brain load hone ke baad hi jalta hai, festival season mein zyada copies, aur meters ka panna. Pehle apne laptop par practice expo. Landlord ka chalaya coordinator optional hai aur ghante ke hisaab se paisa leta hai. Bhaari kaam wale khaas halls sirf bahut bade brains ke liye, aur bahut mehnge. Naya brain teen tareeke se laate hain. Pehle kuch tables par, jaise naya menu: thode guests v2 ke paas. Ek shadow brain, jo har sawaal sunta hai par jiska jawab use nahi hota, bas tulna hoti hai. Aur zaroorat ho to purane label par wapas. Har jawab aur har meter par brain ka label. Phir duniya badal gayi: last-minute sale chali, aur ab zyadatar bookings bas kuch din pehle aati hain, jaisa brain ne kabhi seekha hi nahi. Ek meter dikhata hai ki aaj ki bookings training wali bookings se kitni door hain, aur ek alarm line. Asli jawab, ki booking cancel hui ya nahi, kuch din baad milta hai. Alarm ka matlab hai "retraining ke baare mein socho", "abhi retrain karo" nahi. Ab asli naam.

## Ab Asli Naam: Model Serving, Canary, Shadow, Drift

Brain wali stall hai model server, aur uska counter /predict. Ready sign hai readiness probe. Practice expo hai kind, aur landlord ka coordinator EKS. Kuch tables par naya menu hai canary, chupchaap sunne wala brain shadow deployment. Badalti duniya hai data drift. Aur der se aane wala asli jawab hai delayed ground truth.

## Model ek Normal Service Hai

Model ko serve karne ka matlab ek HTTP API jo input le aur prediction de. Wo ek normal service hai, to uske liye wahi health check, probes, HPA, metrics aur rollback jo humne seekhe. Aaj hum use FastAPI mein serve karte hain, local Kubernetes par chalate hain, aur dekhte hain ki EKS par ye kaise jaata.

## Model Server

Model ko startup par ek baar load karo, har request par nahi. Input ko pydantic se check karo, aur jawab mein model ka version bhi do.

/health sirf zinda hone ka jawab hai. Agar model load hone mein samay lagta hai, to readiness alag rakho, taaki pod tab tak traffic na le. Model ko image ke andar copy kar sakte ho, ya bada model ho to registry ya object storage se startup par download karo. Dono mein version label saath rahe.

## Kubernetes par: Local Pehle, EKS Baad Mein

Kubernetes par Session 24 aur 25 ka wahi tareeka. Local kind cluster mein kind load docker-image risk-brain:v1, Deployment mein readiness probe, requests aur limits, Service, aur CPU par HPA. Seekhne ke liye local kaafi hai aur muft hai. EKS par wahi YAML chalega: image ECR mein, cluster eksctl se ya Session 28 ke Terraform se, aur bahar ke liye load balancer ya Ingress. EKS ghante ke hisaab se bill hota hai, isliye lab ke baad delete, aur console mein jaanch. GPU node group sirf bade deep learning model ke liye hota hai, aur bahut mehnga hota hai. Hamara scikit-learn ka model CPU par aaram se chalta hai. Ek aur dhyaan: latest tag nahi, risk-brain:v1 ya Git SHA.

## Naya Model Kaise Utaarein

Naya model utaarna naya code utaarne se thoda alag hai, kyunki code sahi ho kar bhi predictions kharab ho sakti hain. Isliye teen tareeke. Canary: paanch percent traffic naye v2 ko, baaki v1 ko, aur dono ke metrics ki tulna. Shadow: v2 har request dekhta hai, par uska jawab use nahi hota, sirf compare hota hai. Aur rollback: purana version wapas. Dono model ke metrics mein version ka label rakho, taaki Grafana par saaf dikhe kaun sa model kitna chala. Ye Session 31 ke rollback ka model wala roop hai.

## Drift: Duniya Badal Gayi

Drift ka matlab: duniya badal gayi, par model purani duniya ke hisaab se soch raha hai. Atithi ne last-minute sale chalayi, aur ab lead_days zyadatar das se kam. Model ke liye ye naya data hai. Drift pakadne ka aasaan tareeka: production ke inputs ka mean training ke mean se kitne standard deviation door hai. risk.json mein humne train_means aur train_stds isiliye rakhe the. Server har feature ka chalta hua mean metric mein de, aur ek alert rule bole ki shift ek seema se upar hai. Ek aur cheez: aksar asli jawab, yaani booking cancel hui ya nahi, kuch din baad pata chalta hai. Jab pata chale, to usse model ki accuracy dobara naapo. Drift alert ka matlab "retrain ke baare mein socho", seedha "retrain karo" nahi. Dekhna hai ki naye data par naya model gate paar karta hai ya nahi.

## Lab: Image Banao, Chalao, Drift Dekho

Lab: image banao, docker build -t risk-brain:v1 ., docker run -d -p 8000:8000 risk-brain:v1. Test: curl -X POST localhost:8000/predict -H 'content-type: application/json' -d '{"values":[90,5200,0,2]}'. Jawab mein cancel_risk aur brain: v1. Phir local cluster par Deployment, Service, probe aur HPA. Ek chhota script jo pehle normal bookings bhejta hai, aur phir saari bookings mein lead_days das se kam. Server mein feature ka chalta hua mean metric banao, aur Session 26 ke Prometheus se dekho ki wo training ke mean se door ja raha hai. Ek alert rule likho. Agar aap EKS par chalate ho, to image ECR mein, aur lab ke baad eksctl delete cluster ya terraform destroy, aur console check. Cluster ke saath load balancer aur disk bhi hatao.

## Recap aur Bridge

Recap: LLM API wali service, aur apna trained model, dono ab surakshit, saste aur observable. Agle session mein AIOps aur MCP: AI monitoring data padh kar pehla jawab deta hai, aur ek MCP server ke zariye tools ko surakshit tareeke se chala sakta hai. Kahaani mein agla kadam: assistant ki raat ki duty, aur service hatch.
