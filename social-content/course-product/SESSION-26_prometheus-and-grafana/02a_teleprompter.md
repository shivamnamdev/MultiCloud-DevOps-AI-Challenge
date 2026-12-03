# 🎙️ 02a: TELEPROMPTER / READ-ALOUD SCRIPT: SESSION-26_prometheus-and-grafana

*Extracted word-for-word from `02_script.md` by `tools/teleprompter/extract.py` (voiceover prose only; [VISUAL] directives, code fences and metadata removed; markdown stripped). If you edit spoken text, edit the script first, then re-run extraction. `teleprompter/` videos are built from this file.*

**Spoken words:** ~3,798 · **Episodes:** 4

---

# EPISODE 1: Monitoring kyun

## Guest ko Pehle Pata Chala (sirf kahaani)

Atithi ka expo ab dus services, teen sections aur kai halls par chalta hai. Ek din booking counter dheema hua, aur guests ne desk par shikayat ki, head office ko pata chalne se pehle. Isliye control room. Teen tarah ke saboot. Meters: samay ke saath badalte numbers, jo batate hain kya ho raha hai. Logbooks, jo batate hain kyun. Aur ek guest ka request card, jo har stall se guzarta hai aur batata hai kahan atka. Deewar par chaar gauge: guest kitni der rukta hai, kitne guest aa rahe hain, kitne naraaz laut rahe hain, aur stalls kitni bhari hain. Phir ek wada-board, reservations stall ke liye: "tees din mein 99.5 percent guests khush." Bagal mein chhoot: 0.5 percent galtiyan maaf, aur ek bar jo dikhata hai ki is mahine kitni chhoot kharch ho chuki. Chhoot bachi hai to naya design aazmao; khatam, to pehle sthirta. Aur sau percent ka wada kabhi nahi: wo mehnga hai aur kabhi poora nahi hota. Ab asli naam.

## Ab Asli Naam: Observability, Golden Signals, SLI, SLO

Control room hai monitoring, aur teen saboot hain observability ke teen pillars: metrics, logs aur traces. Chaar gauge hain golden signals. Wada-board hai SLO, jo naapa jaata hai wo SLI, aur chhoot hai error budget.

## Teen Pillars

Atithi ki services ab Kubernetes par chal rahi hain: dus services, kai namespaces, kai nodes. Agar kuch dheema hua, to guests ko pehle pata chalega ya hamein? Session 15 mein humne CloudWatch dekha, jo AWS ka monitoring hai. Ab ek aisa monitoring jo containers ke andar tak dekhe, aur kisi bhi cloud par ek jaisa chale. Observability ka matlab hai ki system ke bahar ke signals dekhkar andar ki halat samajh paao. Iske teen pillars. Metrics: samay ke saath badalte numbers, jaise requests per second; ye batate hain kya ho raha hai. Logs: ghatnaon ke record, jo batate hain kyun. Traces: ek request ka kai services ke beech poora safar, jo batata hai kahan dheema hua. Is session mein hum metrics par dhyaan denge, kyunki Prometheus aur Grafana ki jodi sabse aam hai. Logs ke liye Loki jaise tools, aur traces ke liye OpenTelemetry, aage ki padhai hain.

## Kya Naapein: Golden Signals

Kya naapein? Session 15 ke chaar signals yaad hain: latency, traffic, errors aur saturation. Google ke SRE ne inhe golden signals kaha hai. Latency: request kitni der leti hai. Traffic: kitni aa rahi hain. Errors: kitni fail ho rahi hain. Saturation: system kitna bhara hai. Services ke liye RED: Rate, Errors, Duration. Node jaise resources ke liye USE: Utilization, Saturation, Errors, jo Session 5 ke top, free aur df ka systematic roop hai. Har dashboard inhi se shuru hona chahiye, baaki detail neeche.

## SLI, SLO aur Error Budget

Naapna kaafi nahi, ek target bhi chahiye. SLI, Service Level Indicator, wo number jo aap naapte ho: kitne percent requests successful, ya kitne percent 300 ms se tez. SLO, Service Level Objective, wo target: "tees din mein 99.5 percent requests successful." Aur error budget: baaki 0.5 percent, yaani jitni galtiyon ki chhoot hai. Ye budget team ko seedha faisla deta hai. Budget bacha hai to naya release karo, aur budget khatam ho gaya to nayi cheezein roko aur sthirta par kaam karo. Isse "kitna achha kaafi hai" ka jhagda number mein badal jaata hai. Target ko 100 percent mat rakho: wo mehnga hai aur kabhi milta nahi.

## Lab: Paper par SLI aur SLO

Lab, paper par. bookings-service aur rooms-service ke liye teen cheezein likho. Ek SLI: success rate, aur 95th percentile latency. Ek SLO, jaise "tees din mein 99.5 percent successful, aur 95 percent request 300 ms se kam." Aur error budget ko minutes mein badlo: 99.9 percent ka matlab tees din mein lagbhag 43 minute ki chhoot. Phir sochkar likho ki bookings ka SLO rooms ke SLO se zyada sakht kyun hona chahiye. Guest rooms ki list dheemi dekh kar ruk sakta hai, par booking ke beech mein error aaye to wo seedha chala jaata hai. Aur koi bhi SLO bina is jawab ke ki "isko kaun dekhega" adhoora hai.

Is session ka ticket, ATITHI-026. Mrs. Mehta kehti hain: "Guest ko problem dikhne se pehle mujhe pata chal jaye." Done when: Prometheus ko rooms service dikhe, tum ek asli sawaal pooch sako jaise error rate, ek alert kharab release par jale, aur rollback ke baad wo wapas ho. Ant mein handover note likhna, aur usme saaf likhna ki alert abhi phone par nahi jaata.

## Recap aur Bridge

Recap: observability, golden signals aur SLO. Ab Prometheus se milte hain. Kahaani mein agla kadam: meter reader, jo khud chal kar har meter padhta hai.

---

# EPISODE 2: Prometheus

## Meter Reader Khud Aata Hai (sirf kahaani)

Meter reader ka tareeka alag hai. Stalls apne numbers khud nahi bhejti. Reader har pandrah second mein har stall tak jaata hai aur counter par lage numbers ke panne ko padhta hai. Ek faayda: koi stall jawab na de, to uska "zinda" meter turant zero. Jo cheezein khud nahi bolti, jaise hall, unke bagal mein ek meter laga diya jaata hai. Meter teen kism ke. Ek ginti jo sirf badhti hai: ab tak kitne guest serve hue. Ek dial jo upar neeche hota hai: table par kitna stock. Aur khaanon wali ginti: kitne guest sau millisecond se kam ruke, kitne teen sau se kam, kitne ek second se kam. Har reading par tag: kaun sa counter, kya jawab. Par kisi ne har guest ki ID ka alag tag likh diya, aur reader ki notebook phat gayi. Bade screens ke liye reader har minute ek joda hua hisaab pehle se rakh leta hai. Uski notebook kuch hafte hi rakhti hai; lambi history ek alag archive mein. Aur yaad rakho: reader sehat batata hai, backup nahi. Ab asli naam.

## Ab Asli Naam: Pull Model, Exporter, Metric Types, PromQL

Meter reader hai Prometheus, aur khud jaakar padhna pull model. Counter ka panna hai /metrics, aur "zinda" meter up. Hall ke bagal ka meter exporter hai. Teen meter hain counter, gauge aur histogram. Tag hain labels, aur har guest ka tag high cardinality. Joda hua hisaab hai recording rule. Aur reader se sawaal poochhna PromQL.

## Pull Model

Prometheus ka tareeka alag hai. Services apne numbers Prometheus ko bhejti nahi. Prometheus khud har kuch second mein har target ke /metrics endpoint se numbers scrape karta hai. Isse pull model kehte hain. Ek bonus: agar target jawab hi na de, to turant pata chal jaata hai, kyunki uska up metric zero ho jaata hai. Session 11 ke load balancer health check jaisa vichar, bas har metric ke liye. Numbers ek time-series database mein jaate hain, aur har number ke saath samay hota hai.

## Exporter, Metric ke Types aur Labels

Service ke paas ek /metrics page hota hai, jisme uske numbers text mein hote hain. Jo cheezein khud numbers nahi deti, unke liye exporter: node ke CPU, memory aur disk ke liye node exporter, jo Session 5 ke top aur df ko numbers mein badalta hai. Kubernetes mein service discovery se targets apne aap milte hain. Metric ke teen type. Counter: sirf badhta hai, jaise kul requests. Gauge: upar neeche hota hai, jaise memory. Histogram: values ko buckets mein ginta hai, jisse latency ke percentiles nikalte hain. Labels metric ko dimension dete hain, jaise method="GET" aur status="500". Ek dhyaan: label ki values bahut zyada hon, jaise har guest ka ID, to Prometheus ki memory phat jaati hai. Ise cardinality ka khatra kehte hain.

## Apni Service mein Metrics

Apni service ke metrics khud lagane padte hain. Python mein prometheus_client library: ek Counter http_requests_total labels method, path aur status ke saath, ek Histogram http_request_duration_seconds, aur ek /metrics route jo generate_latest() ka jawab de. Har request ke baad counter ek badhao, aur samay histogram mein daalo. Label mein route ka template rakho, jaise /rooms/<id>, guest ya room ki asli ID nahi. Wahi cardinality ka sabak. Ye Session 22 ki rooms-service ka chhota sa sudhaar hai, aur Session 7 ke Python ka seedha upyog.

## PromQL ki Basics

PromQL Prometheus ki query language hai. up batata hai kaun se targets zinda hain. Counter ko seedha nahi dekhte, uski rate dekhte hain: rate(http_requests_total[5m]) pichhle paanch minute mein per second requests. sum by (status)(...) unhe status ke hisaab se jodta hai. Error ratio ke liye 5xx ki rate ko poori rate se divide karo: sum(rate(...{status=~"5.."}[5m])) / sum(rate(...[5m])). Aur latency ke liye histogram_quantile(0.95, ...). Ek aam galti: counter ko bina rate ke plot karna, jo bas ek badhti hui line dikhata hai aur kuch nahi batata. Aur [5m] ka window bahut chhota rakhoge to graph jhatke maarega. Ek aur jaal: jab koi 5xx hai hi nahi, to error ratio ki query khaali aati hai, zero nahi, aur panel mein "No data" dikhta hai. Query ke aakhir mein or vector(0) lagao.

## Recording Rule aur Retention

Do baatein jo dashboard badhne par dikhti hain. Ek: bhaari query. Agar ek dashboard har baar sau pods par histogram_quantile chalaye, to wo dheema ho jaata hai. Recording rule us query ka natija Prometheus khud har minute ek naye metric mein rakh deta hai, jaise job:http_requests:rate5m, aur dashboard use seedha padhta hai. Do: retention. Prometheus ka apna storage kuch hafte ke liye hota hai. Helm chart ke default mein wo emptyDir par hai, yaani pod gaya to data gaya; PVC chahiye to storage khud tay karna padta hai, Session 25 jaisa. Lambi history, jaise ek saal, ya kai clusters ek jagah, ke liye alag long-term store chahiye, jaise Thanos ya Mimir ya cloud ki managed service. Aur ek dhyaan: Prometheus aapka backup system nahi hai. Wo sehat batata hai, saal bhar ki audit nahi.

## Lab: Prometheus ko Service Dikhao

Lab. rooms-service mein /metrics jodo, aur container chalao. prometheus.yml:

Dono ko ek hi Docker network par chalao, jaise Session 21 mein (Mac par port 5000 AirPlay ke paas hota hai, to -p 5050:5000 aur curl localhost:5050): docker run -d --name prom --network appnet -p 9090:9090 -v "PWD/prometheus.yml:/etc/prometheus/prometheus.yml" prom/prometheus. UI mein Status, Targets dekho aur dono UP hone chahiye. Ek chhota loop for i in (seq 200); do curl -s localhost:5000/ >/dev/null; done chalao aur rate(http_requests_total[1m]) ka graph dekho. Phir rooms container band karo aur dekho ki up zero ho jaata hai. Safai: docker rm -f prom.

## Recap aur Bridge

Recap: pull model, exporter, metric ke types, PromQL aur retention. Ab Kubernetes ke liye poora monitoring stack ek Helm chart se. Kahaani mein agla kadam: franchise kit se poora control room, aur screens ki deewar.

---

# EPISODE 3: Helm Stack aur Grafana

## Poora Control Room, Ek Hukm (sirf kahaani)

Control room haath se lagana ek din ka kaam hai, aur ek jagah galti ho to adhura. Franchise kit se ek hukm, aur apne section mein poora control room: meter reader, alarm desk, screens ki deewar, har hall ke bagal mein meter, aur ek clerk jo coordinator ke apne hukmon ki ginti deta hai: kitni stall spaces khuli, kitni intezaar mein. Reader ko ek note batata hai ki kin extensions ko padhna hai. Par reader wahi note maanta hai jis par kit ka apna tag laga ho. Note extension ki taraf ishaara kare, stall space ki taraf nahi, aur extension ke port ka naam likhe. Screens ki deewar par upar chaar bade gauge, neeche detail, aur dropdown se section ya stall chuno. Screens ke layout vault mein rakho. Ek purana udhaar ka layout purane tag ke naam se chalta hai, aur "No data" dikhata hai jab tak tag theek na ho. Aur ek mystery guest bahar se har kuch minute aata hai: public darwaza khatkhatata hai, jawab ka samay naapta hai, aur dekhta hai ki sealed envelope kitne din mein expire hoga. Andar har stall kehti hai "zinda", par bahar ka guest andar nahi aa pata. Isliye ek doosra mystery guest, doosre sheher se, taaki ek hi outage dono ko na chhupa le. Aur kit ka default darwaza code sabko pata hai, use sabse pehle badlo. Ab asli naam.

## Ab Asli Naam: kube-prometheus-stack, ServiceMonitor, Grafana, Blackbox

Control room ka franchise kit hai Helm chart kube-prometheus-stack. Coordinator ki ginti wala clerk hai kube-state-metrics, aur har hall ka meter node exporter. Extensions wala note hai ServiceMonitor, aur kit ka tag release: monitoring. Screens ki deewar hai Grafana. Mystery guest hai blackbox exporter, aur envelope ki meyaad TLS certificate ki expiry.

## Poora Stack, Ek Command

Kubernetes cluster ko monitor karne ke liye Prometheus, Alertmanager, Grafana, node exporter aur kube-state-metrics, sab chahiye. Haath se lagana ek din ka kaam hai. Helm mein ek community chart hai, kube-prometheus-stack, jo ye sab ek command mein lagata hai, Session 25 ke Helm ka seedha upyog. Har cluster mein wahi monitoring, ek jaisi.

## kube-prometheus-stack ke Hisse

Chart mein Prometheus Operator hota hai, jo Kubernetes ke objects se Prometheus ko chalata hai. ServiceMonitor aur PodMonitor naye objects hain jinse aap batate ho ki kaun si service ya pod scrape karni hai, bina prometheus.yml ko haath se badle. PrometheusRule se alerts. Node exporter har node par, aur kube-state-metrics jo Kubernetes ke objects ke numbers deta hai: kitne pods Ready, kitne Pending. Grafana mein cluster ke liye pehle se bane dashboards aate hain. Production mein values file se retention aur storage tay karo, kyunki default mein Prometheus ka data emptyDir par hota hai, PVC tabhi banti hai jab storageSpec do, aur default admin password turant badlo. Standard GKE cluster par humne ye chart chalaya: node exporter har node par aur kubelet ke numbers sab up the, jo Autopilot chhupa leta hai. Grafana ko LoadBalancer par rakhna ho to pehle default password prom-operator badlo aur source range sirf apne address tak rakho, kyunki wo password sabko pata hai.

## ServiceMonitor ka Jaal

ServiceMonitor banate waqt ek chhota jaal hai. Aap ek ServiceMonitor likhte ho, selector mein app: rooms, endpoint mein port ka naam aur /metrics, aur Prometheus ke Targets page par rooms dikhta hi nahi. Wajah: Operator sirf un monitors ko uthata hai jinke paas chart ka tay kiya hua label ho, aksar release: monitoring. Aur ye bhi dhyaan rakho ki ServiceMonitor ka selector Service ke labels dekhta hai, pod ke nahi, aur port ka naam Service mein bhi likha hona chahiye. Session 23 ka wahi label aur selector wala sabak: ek akshar ka farq aur chupchap khaali. Pehle Targets page dekho, phir labels.

## Grafana: Panel, Variable aur Dashboard

Grafana mein Prometheus data source hota hai. Panel mein ek PromQL query aur ek visualization: time series, stat, gauge, table. Variables se dashboard dynamic banta hai: dropdown se namespace ya pod chuno aur saare panels badal jaate hain. Achha dashboard ek kahani batata hai. Upar golden signals: request rate, error percent, latency, saturation. Neeche detail, jaise pod-wise CPU. Zyada panels mat daalo, kyunki raat ke do baje jab koi dekhta hai, to use jaldi samajh aana chahiye ki guests ko dikkat hai ya nahi. Aur dashboard ko JSON ya ConfigMap mein save karo, taaki wo Git repo mein rahe, review ho, aur cluster dobara bane to wapas aa jaaye. Community dashboard, jaise number 11594, import ho jaata hai, par purane dashboard mein purane label hote hain: usme container_name tha, jo ab container hai. Humare cluster par bees mein se das queries ne data diya, aur label badalne par barah. To No data dikhe, pehle Explore mein label dekho.

## Guest ki Nazar se: Blackbox Probe

Ab tak hum andar se dekh rahe the. Ho sakta hai ki saare targets up = 1 dikhayen, aur phir bhi guest ko page na khule: certificate expire ho gaya, ya Ingress ka rule galat ho gaya, ya DNS toot gaya. Isliye bahar se bhi dekho. Blackbox exporter Prometheus ki taraf se ek probe chalata hai: public URL par HTTPS call, jawab ka code, kitna samay laga, aur certificate kitne din mein expire hoga. Alert: "certificate das din mein expire" ek ticket hai, aur "public page fail" ek page. Ye Session 11 ke load balancer health check ka bahar wala bhai hai, aur wahi sawaal: guest ko kya dikhta hai? Ek aur tareeka: ek bahar ki cloud ya doosri region se probe lagao, taaki ek hi jagah ka outage dono ko ek saath na chhupa le.

## Lab: Cluster ko Dekho aur Apna Panel Banao

Lab. helm repo add prometheus-community https://prometheus-community.github.io/helm-charts, phir helm install monitoring prometheus-community/kube-prometheus-stack -n monitoring --create-namespace. Pods Running hone mein kuch minute lagte hain. Phir kubectl port-forward -n monitoring svc/monitoring-grafana 3000:80, browser mein localhost:3000, aur admin password Secret se nikalo: kubectl get secret -n monitoring monitoring-grafana -o jsonpath="{.data.admin-password}" | base64 --decode. Chart ke naye versions install ke baad apna command bhi print karte hain, use dekh lo. Built-in dashboards kholo. Ab rooms-service ke liye ServiceMonitor lagao, label release: monitoring ke saath, aur Targets page par uska UP hona dekho. Dhyaan: label ke bina target aata hi nahi, aur label lagane ke baad bhi operator ko config reload karne mein aksar ek do minute lagte hain; humare lab mein chhappan second lage, to turant na ghabrao. Ek aur baat: Prometheus ka job label Service ke naam se banta hai, isliye alert ke job="rooms" ke liye Service ka naam rooms hona chahiye, warna query mein apna Service ka naam likho. Aur agar service gunicorn ke kai workers par chalti hai, to har worker ke apne counters hote hain; seedhe lab ke liye ek worker rakho, ya prometheus_client ka multiprocess mode docs se padho. Ek apna panel banao: sum by (status)(rate(http_requests_total{namespace="atithi"}[5m])). Aakhir mein stack hatao: helm uninstall monitoring -n monitoring. Default install mein PVC hoti hi nahi. storageSpec ke saath PVC banti hai, aur wo uninstall ke baad bhi bachi rehti hai, aur CRDs bhi, to unhe haath se hatao.

## Recap aur Bridge

Recap: Helm stack, ServiceMonitor, Grafana aur blackbox. Ab ek kadwi sachchai: dashboards ko raat ko koi nahi dekhta. Alerts chahiye. Kahaani mein agla kadam: alarm desk, aur duty manager ka phone.

---

# EPISODE 4: Alerts aur Alertmanager

## Do Sau Ghantiyan, Ek Raat (sirf kahaani)

Ek raat mein duty manager ka phone do sau baar bajta hai, un cheezon ke liye jo kisi guest ne mehsoos hi nahi ki. Ek mahine mein phone silent, aur ek din asli problem aati hai, koi nahi dekhta. Isliye alarm desk ke niyam. Ghanti sirf us cheez ke liye jo guest ko mehsoos ho: "guests ko errors dikh rahe hain". Aur tab, jab dikkat kuch minute tak bani rahe. Phone ke bagal mein likhi vidhi: pehle kya dekhna hai. Alarm desk ek hall ki sau ghantiyan ek message mein jodta hai, zaroori phone par, chhoti din ki list mein, jo hall pehle se band hai uski stalls ke baare mein chup, aur planned kaam ke waqt chup rehne ka hukm bhi maanta hai. Ek ghanti aisi bhi jo hamesha bajti hai; jis din wo chup ho, ek bahar ki seva shor machati hai, kyunki ho sakta hai alarm desk khud gir gaya ho. Wada-board ki chhoot ek ghante mein tezi se jal rahi ho, to kisi ko jagao. Chhe ghante se dheere jal rahi ho, to din ka ticket. Aur agli subah ek chhoti review, bina kisi ka naam liye: guests ne kya dekha, humne kya kiya, kyun hua, aur hum kya badlenge. Ab asli naam.

## Ab Asli Naam: Alert Rule, Alertmanager, Watchdog, Burn Rate

Ghanti ke niyam hain alert rules, aur likhi vidhi runbook. Alarm desk hai Alertmanager: grouping, routing, inhibition aur silence. Hamesha bajne wali ghanti hai Watchdog alert, yaani dead man's switch. Chhoot ka jalna hai burn-rate alert, aur bina naam ki review blameless postmortem.

## Alert Fatigue

Do sau alerts roz raat, aur ek mahine baad on-call engineer phone silent kar deta hai. Phir ek asli alert aata hai aur koi nahi dekhta. Ye alert fatigue hai, aur monitoring ka sabse bada dushman. Session 15 ke alarm ka wahi niyam yahan bhi: jis alert par koi kuch nahi karta, wo shor hai. Achha alert kam hota hai, zaroori hota hai, aur uske saath runbook hota hai: pehle kya check karna hai, likha hua.

## Achhe Alert ke Niyam

Niyam. Symptom par alert do, kaaran par nahi. "Guests ko errors dikh rahe hain" ya "booking ka SLO jal raha hai" page-worthy hai. "CPU 80 percent" aksar nahi, kyunki ho sakta hai kisi guest ko asar hi na ho. Har alert actionable ho: koi kuch kar sake. Severity tay karo: page jo raat ko jagaaye, aur ticket jo din mein dekha jaaye. for: duration lagao, taaki ek second ke spike par alert na aaye. Aur har alert ke saath ek runbook ka link, jisme likha ho pehle kya check karna hai. Isse naya on-call engineer bhi, jo us raat pehli baar aaya hai, kaam shuru kar sakta hai.

## Alert Rule aur Alertmanager

Prometheus rule mein ek expression hoti hai, jaise "5xx ratio 5 percent se upar", ek for: 5m, labels aur annotations. Condition sahi hote hi alert Pending hota hai, aur for ke baad Firing, aur wo Alertmanager ke paas jaata hai. Alertmanager ke kaam. Group: sau pods ke sau alerts ek message mein. Route: label ke hisaab se sahi jagah, jaise severity: page on-call tool ko, aur ticket chat channel ko. Inhibit: jab poora node gir gaya ho, to us par chalne wale pods ke alerts band. Aur silence: maintenance ke dauran ek tay samay ke liye band. Ek alert jo na kisi ko jagata hai na kuch kehta hai, use delete kar do.

## Watchdog aur SLO Burn Rate

Ek chhupa sawaal: agar Alertmanager hi gir jaaye, to kaun batayega? Isliye ek Watchdog alert hota hai jo hamesha fire karta hai, aur jab wo aana band ho jaaye to ek bahar ka service shor machata hai. Chart mein ye pehle se hota hai. Aur ek behtar tareeka SLO par alert: burn rate. Maan lo error budget tees din ka hai. Agar pichhle ek ghante mein budget bahut tez jal raha hai, to ye page hai. Agar dheere, par chhe ghante se lagataar, to ye ticket. Isse chhoti spike par raat ko nahi jaagna padta, par lambi dheemi dikkat bhi nahi chhootti. Ye Session 15 ke "kitni readings ke liye" wale alarm ka samajhdar roop hai.

## Lab: Alert Jalao

Lab. Ek PrometheusRule likho, label release: monitoring ke saath. Lab cluster par kind mein control-plane ke kuch default alerts, jaise etcdInsufficientMembers ya TargetDown, bhi bajte hain, kyunki wo components bahar se scrape nahi hote. Ye shor hai, asli problem nahi, aur yahi alert-noise ki baat hai. Apna alert Watchdog ke saath Alertmanager mein dikhna chahiye:

rooms-service ko jaan boojh kar tod do, jaise ek / route jo 500 de, aur curl ke loop se traffic do. Prometheus ke Alerts page par alert Pending se Firing hota dekho, aur Alertmanager UI mein bhi. Humne todne ke teen minute baad Pending aur paanch minute baad Firing dekha, kyunki rate ki paanch minute ki window bharni padti hai, aur rollback ke baad bhi lagbhag paanch minute tak Firing raha. Phir ek chhota runbook likho: pehle kya dekhna hai, kaise rollback karna hai, Session 24 ke rollout undo ke saath. Aakhir mein Alertmanager mein ek silence lagao aur dekho ki alert chup ho gaya.

## Raat ke Baad: Seekh, Dosh Nahi

Alert ne jagaya, on-call ne rollback kiya, aur site wapas. Kaam khatam? Nahi. Agle din ek chhoti review likho. Guests ne kya dekha, kab se kab tak. Humne kya kiya. Kyun hua. Aur hum kya badlenge: ek alert, ek test, ek runbook ka hissa. Review mein koi naam nahi liya jaata, kyunki sawaal "kisne galti ki" nahi, "system ne ye galti hone kyun di" hai. Isse error budget bhi samajh aata hai, aur wahi budget agle release ka faisla bhi karta hai. Aur ek aadat: har incident ke baad ek alert ya dashboard mein ek sudhaar, taaki wahi raat dobara na aaye.

## Recap aur Bridge

Recap: monitoring ka poora chakra: dekho, naapo, alert karo, aur seekho. Ab ek aur kaam: ab tak Atithi ke EC2 instances, VPC aur cluster haath se, console mein click karke bane. Wahi problem, jo is poore course ki shuruaat mein thi: "staging production jaisa kyun nahi?" Agle session mein infrastructure ek file mein likhenge, aur Terraform use bana dega. Kahaani mein agla kadam: halls aur passages ka master plan.
