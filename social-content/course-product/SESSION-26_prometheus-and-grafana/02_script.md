# ✍️ 02: SCRIPT — SESSION-26: Prometheus and Grafana
### *DevOps with AI: Build, Ship, Fix — Original Hinglish Script (Faceless Production Edition)*
*Rules: 3s visual hook + promise + course story (Atithi Hotels) + hands-on lab in every episode + binge bridge. Topic map: `SYLLABUS_BLUEPRINT.md` (original wording). Story words: `ANALOGY_STORY.md` (version 2). Story scenes use story words only; real names come in a separate "Ab asli naam" scene; teaching and lab scenes use real names only.*

## 🎯 Production Metadata
- **Script ID:** `DEVOPS-S26`
- **Story version:** v2 (2026-12-03). Docker and Kubernetes module roll-out.
- **Focus:** Observability (metrics, logs, traces), golden signals, RED and USE, SLI, SLO and error budget, Prometheus pull model, exporters, metric types, labels and cardinality, instrumenting a Python service, PromQL (`rate`, `sum by`, `histogram_quantile`), recording rules and retention, `kube-prometheus-stack` with Helm, ServiceMonitor, Grafana panels, variables and dashboards as code, blackbox probes, alert rules, Alertmanager (grouping, routing, silence, inhibition), symptom-based alerts, burn rate, runbooks, blameless reviews
- **Builds on:** Session 05 (`top`, `free`, `df`), Session 11 (load balancer health check), Session 15 (CloudWatch metrics, alarms, noise), Session 22 (`rooms-service`, `/health`), Session 24 and 25 (pods, namespaces, Helm, PVC, troubleshooting table)
- **Story position:** Zoom level 3, head office and the expo. Control room khulta hai: ek **meter reader** jo har meter ko har kuch second mein padhta hai, ek alarm desk jo sahi duty manager ko phone karta hai, aur live screens ki deewar. Sab ek franchise kit se lagta hai.
- **Story words introduced:** control room (monitoring), meter reader (Prometheus), meter aur meter ka panna (metrics, `/metrics`), jo khud nahi bolte unke bagal mein lagaye meter (exporters), sirf badhne wali ginti, upar-neeche wala dial, khaanon wali ginti (counter, gauge, histogram), har guest ka alag meter (high cardinality), wada-board aur chhoot (SLO, error budget), reader ka pehle se joda hua hisaab (recording rule), reader ki diary ki meyaad (retention), "kin extensions ko padhna hai" wala note (ServiceMonitor), screens ki deewar (Grafana), bahar se aaya mystery guest (blackbox probe), alarm desk (Alertmanager), phone ke bagal ki likhi vidhi (runbook), hamesha bajne wali ghanti (Watchdog), budget jalne ki raftaar (burn rate), bina dosh ki review (blameless postmortem). Franchise kit (Helm), sealed envelope (TLS), duty manager (you, on call) pichhle sessions se.
- **Lab project:** Atithi's `rooms-service` gets a `/metrics` page, Prometheus reads it, Grafana shows request rate, errors and latency, and an alert reaches Alertmanager when guests see errors.
- **Cost rule:** the monitoring stack is heavy for a laptop cluster (give it memory) and is billed like any workload on a cloud cluster, including its disks. Delete the stack and its volumes at the end of the lab.
- **Episodes:**
  - Episode 1: Monitoring kyun: Observability aur Golden Signals
  - Episode 2: Prometheus, Exporter aur PromQL
  - Episode 3: Helm Stack aur Grafana
  - Episode 4: Alerts, Alertmanager aur Runbook

---

# 📺 EPISODE 1: Monitoring kyun

### [00:00 – 01:40] Scene 1: Guest ko Pehle Pata Chala (sirf kahaani)
**[VISUAL: The expo running with ten services, three sections and many halls. The booking counter slows; guests complain at the desk before anyone at head office knows. Then the control room opens. Three kinds of evidence: meters (numbers over time, "kya ho raha hai"), the logbooks ("kyun"), and one guest's request card followed through every stall ("kahan atka"). Four gauges on the wall: how long a guest waits, how many guests come, how many leave unhappy, how full the stalls are. A promise board for the reservations stall: "tees din mein 99.5 percent guests khush"; beside it, the allowed misses, 0.5 percent, and a bar of how much of that allowance is already used this month. A sign: "100 percent ka wada mat karo".]**

**(Voiceover):**
Atithi ka expo ab dus services, teen sections aur kai halls par chalta hai. Ek din booking counter dheema hua, aur guests ne desk par shikayat ki, head office ko pata chalne se pehle. Isliye control room. Teen tarah ke saboot. Meters: samay ke saath badalte numbers, jo batate hain kya ho raha hai. Logbooks, jo batate hain kyun. Aur ek guest ka request card, jo har stall se guzarta hai aur batata hai kahan atka. Deewar par chaar gauge: guest kitni der rukta hai, kitne guest aa rahe hain, kitne naraaz laut rahe hain, aur stalls kitni bhari hain. Phir ek wada-board, reservations stall ke liye: "tees din mein 99.5 percent guests khush." Bagal mein chhoot: 0.5 percent galtiyan maaf, aur ek bar jo dikhata hai ki is mahine kitni chhoot kharch ho chuki. Chhoot bachi hai to naya design aazmao; khatam, to pehle sthirta. Aur sau percent ka wada kabhi nahi: wo mehnga hai aur kabhi poora nahi hota. Ab asli naam.

### [01:40 – 02:00] Scene 2: Ab Asli Naam: Observability, Golden Signals, SLI, SLO
**[VISUAL: A decoder card: the control room → monitoring and observability; meters → metrics; logbooks → logs; the request card through every stall → traces; the four gauges → the golden signals (latency, traffic, errors, saturation), RED for services and USE for resources; the promise board → an SLO; what is measured for it → an SLI; the allowed misses → the error budget.]**

**(Voiceover):**
Control room hai monitoring, aur teen saboot hain observability ke teen pillars: metrics, logs aur traces. Chaar gauge hain golden signals. Wada-board hai SLO, jo naapa jaata hai wo SLI, aur chhoot hai error budget.

### [02:00 – 03:30] Scene 3: Teen Pillars
**[VISUAL: Three pillars. Metrics: numbers over time ("what is happening"). Logs: records of events ("why"). Traces: the journey of one request across services ("where it got slow"). One sample question under each.]**

**(Voiceover):**
Atithi ki services ab Kubernetes par chal rahi hain: dus services, kai namespaces, kai nodes. Agar kuch dheema hua, to guests ko pehle pata chalega ya hamein? Session 15 mein humne CloudWatch dekha, jo AWS ka monitoring hai. Ab ek aisa monitoring jo containers ke andar tak dekhe, aur kisi bhi cloud par ek jaisa chale. Observability ka matlab hai ki system ke bahar ke signals dekhkar andar ki halat samajh paao. Iske teen pillars. Metrics: samay ke saath badalte numbers, jaise requests per second; ye batate hain kya ho raha hai. Logs: ghatnaon ke record, jo batate hain kyun. Traces: ek request ka kai services ke beech poora safar, jo batata hai kahan dheema hua. Is session mein hum metrics par dhyaan denge, kyunki Prometheus aur Grafana ki jodi sabse aam hai. Logs ke liye Loki jaise tools, aur traces ke liye OpenTelemetry, aage ki padhai hain.

### [03:30 – 04:20] Scene 4: Kya Naapein: Golden Signals
**[VISUAL: Four gauges: Latency, Traffic, Errors, Saturation. Beneath, RED for services (Rate, Errors, Duration) and USE for resources (Utilization, Saturation, Errors).]**

**(Voiceover):**
Kya naapein? Session 15 ke chaar signals yaad hain: latency, traffic, errors aur saturation. Google ke SRE ne inhe golden signals kaha hai. Latency: request kitni der leti hai. Traffic: kitni aa rahi hain. Errors: kitni fail ho rahi hain. Saturation: system kitna bhara hai. Services ke liye RED: Rate, Errors, Duration. Node jaise resources ke liye USE: Utilization, Saturation, Errors, jo Session 5 ke `top`, `free` aur `df` ka systematic roop hai. Har dashboard inhi se shuru hona chahiye, baaki detail neeche.

### [04:20 – 05:25] Scene 5: SLI, SLO aur Error Budget
**[VISUAL: A worksheet for `bookings-service`. SLI: "good requests / all requests" and "95% of requests under 300 ms". SLO: "99.5% good over 30 days". Error budget: "0.5% of requests may fail". A bar showing budget used so far this month.]**

**(Voiceover):**
Naapna kaafi nahi, ek target bhi chahiye. SLI, Service Level Indicator, wo number jo aap naapte ho: kitne percent requests successful, ya kitne percent 300 ms se tez. SLO, Service Level Objective, wo target: "tees din mein 99.5 percent requests successful." Aur error budget: baaki 0.5 percent, yaani jitni galtiyon ki chhoot hai. Ye budget team ko seedha faisla deta hai. Budget bacha hai to naya release karo, aur budget khatam ho gaya to nayi cheezein roko aur sthirta par kaam karo. Isse "kitna achha kaafi hai" ka jhagda number mein badal jaata hai. Target ko 100 percent mat rakho: wo mehnga hai aur kabhi milta nahi.

### [05:25 – 09:10] Scene 6: Lab: Paper par SLI aur SLO
**[VISUAL: A fill-in sheet for `rooms-service` and `bookings-service`: which SLI, which target, what the error budget is in minutes per month. A line "99.9% over 30 days is about 43 minutes of failure".]**

**(Voiceover):**
Lab, paper par. `bookings-service` aur `rooms-service` ke liye teen cheezein likho. Ek SLI: success rate, aur 95th percentile latency. Ek SLO, jaise "tees din mein 99.5 percent successful, aur 95 percent request 300 ms se kam." Aur error budget ko minutes mein badlo: 99.9 percent ka matlab tees din mein lagbhag 43 minute ki chhoot. Phir sochkar likho ki bookings ka SLO rooms ke SLO se zyada sakht kyun hona chahiye. Guest rooms ki list dheemi dekh kar ruk sakta hai, par booking ke beech mein error aaye to wo seedha chala jaata hai. Aur koi bhi SLO bina is jawab ke ki "isko kaun dekhega" adhoora hai.

Is session ka ticket, ATITHI-026. Mrs. Mehta kehti hain: "Guest ko problem dikhne se pehle mujhe pata chal jaye." Done when: Prometheus ko rooms service dikhe, tum ek asli sawaal pooch sako jaise error rate, ek alert kharab release par jale, aur rollback ke baad wo wapas ho. Ant mein handover note likhna, aur usme saaf likhna ki alert abhi phone par nahi jaata.

### [09:10 – 09:30] Scene 7: Recap aur Bridge
**[VISUAL: A card: "metrics = what, logs = why, traces = where · golden signals · RED and USE · SLI measure, SLO target, error budget decides release speed".]**

**(Voiceover):**
Recap: observability, golden signals aur SLO. Ab Prometheus se milte hain. Kahaani mein agla kadam: meter reader, jo khud chal kar har meter padhta hai.

---

# 📺 EPISODE 2: Prometheus

### [00:00 – 01:45] Scene 1: Meter Reader Khud Aata Hai (sirf kahaani)
**[VISUAL: A meter reader walks to every stall every fifteen seconds and reads a page of numbers pinned at the counter. One stall does not answer; its "zinda" meter drops to zero. Things that cannot speak, such as a hall, get a meter fitted beside them. Three kinds of meter: a tally that only goes up (all guests ever served), a dial that goes up and down (stock on the table), and a tally in boxes by waiting time (under 100 ms, under 300 ms, under 1 s). Each reading carries tags: which counter, which answer. Someone writes one tag per guest ID, and the reader's notebook bursts. The reader keeps a pre-added summary every minute for the big screens. The notebook keeps only a few weeks; long history goes to a separate archive. A sign: "reader sehat batata hai, backup nahi".]**

**(Voiceover):**
Meter reader ka tareeka alag hai. Stalls apne numbers khud nahi bhejti. Reader har pandrah second mein har stall tak jaata hai aur counter par lage numbers ke panne ko padhta hai. Ek faayda: koi stall jawab na de, to uska "zinda" meter turant zero. Jo cheezein khud nahi bolti, jaise hall, unke bagal mein ek meter laga diya jaata hai. Meter teen kism ke. Ek ginti jo sirf badhti hai: ab tak kitne guest serve hue. Ek dial jo upar neeche hota hai: table par kitna stock. Aur khaanon wali ginti: kitne guest sau millisecond se kam ruke, kitne teen sau se kam, kitne ek second se kam. Har reading par tag: kaun sa counter, kya jawab. Par kisi ne har guest ki ID ka alag tag likh diya, aur reader ki notebook phat gayi. Bade screens ke liye reader har minute ek joda hua hisaab pehle se rakh leta hai. Uski notebook kuch hafte hi rakhti hai; lambi history ek alag archive mein. Aur yaad rakho: reader sehat batata hai, backup nahi. Ab asli naam.

### [01:45 – 02:20] Scene 2: Ab Asli Naam: Pull Model, Exporter, Metric Types, PromQL
**[VISUAL: A decoder card: the meter reader → Prometheus; walking to each stall → the pull model (scrape every 15 s); the page at the counter → the `/metrics` endpoint; the "zinda" meter → `up`; a meter fitted beside a hall → an exporter (node exporter); tally / dial / boxed tally → counter / gauge / histogram; tags → labels; one tag per guest ID → high cardinality; the pre-added summary → a recording rule; the notebook's weeks → local retention; the archive → a long-term store (Thanos, Mimir, a managed service); asking the reader a question → PromQL.]**

**(Voiceover):**
Meter reader hai Prometheus, aur khud jaakar padhna pull model. Counter ka panna hai `/metrics`, aur "zinda" meter `up`. Hall ke bagal ka meter exporter hai. Teen meter hain counter, gauge aur histogram. Tag hain labels, aur har guest ka tag high cardinality. Joda hua hisaab hai recording rule. Aur reader se sawaal poochhna PromQL.

### [02:20 – 03:10] Scene 3: Pull Model
**[VISUAL: A Prometheus server visiting apps every 15 seconds: "give me your numbers" to a `/metrics` page, storing the replies in a time-series database. One app does not answer, and its `up` turns to 0.]**

**(Voiceover):**
Prometheus ka tareeka alag hai. Services apne numbers Prometheus ko bhejti nahi. Prometheus khud har kuch second mein har target ke `/metrics` endpoint se numbers scrape karta hai. Isse pull model kehte hain. Ek bonus: agar target jawab hi na de, to turant pata chal jaata hai, kyunki uska `up` metric zero ho jaata hai. Session 11 ke load balancer health check jaisa vichar, bas har metric ke liye. Numbers ek time-series database mein jaate hain, aur har number ke saath samay hota hai.

### [03:10 – 06:25] Scene 4: Exporter, Metric ke Types aur Labels
**[VISUAL: Components: Prometheus server (scrape, storage, PromQL), `/metrics` pages, a node exporter beside a node, service discovery in Kubernetes. Metric types: Counter, Gauge, Histogram. Labels such as `method="GET"` and `status="500"`.]**

**(Voiceover):**
Service ke paas ek `/metrics` page hota hai, jisme uske numbers text mein hote hain. Jo cheezein khud numbers nahi deti, unke liye exporter: node ke CPU, memory aur disk ke liye node exporter, jo Session 5 ke `top` aur `df` ko numbers mein badalta hai. Kubernetes mein service discovery se targets apne aap milte hain. Metric ke teen type. Counter: sirf badhta hai, jaise kul requests. Gauge: upar neeche hota hai, jaise memory. Histogram: values ko buckets mein ginta hai, jisse latency ke percentiles nikalte hain. Labels metric ko dimension dete hain, jaise `method="GET"` aur `status="500"`. Ek dhyaan: label ki values bahut zyada hon, jaise har guest ka ID, to Prometheus ki memory phat jaati hai. Ise cardinality ka khatra kehte hain.

### [06:25 – 07:15] Scene 5: Apni Service mein Metrics
**[VISUAL: A Python snippet with `prometheus_client`: a `Counter('http_requests_total', ..., ['method','path','status'])`, a `Histogram('http_request_duration_seconds', ...)`, and a route `/metrics` returning `generate_latest()`. A note: "label by route, never by guest id".]**

**(Voiceover):**
Apni service ke metrics khud lagane padte hain. Python mein `prometheus_client` library: ek Counter `http_requests_total` labels `method`, `path` aur `status` ke saath, ek Histogram `http_request_duration_seconds`, aur ek `/metrics` route jo `generate_latest()` ka jawab de. Har request ke baad counter ek badhao, aur samay histogram mein daalo. Label mein route ka template rakho, jaise `/rooms/<id>`, guest ya room ki asli ID nahi. Wahi cardinality ka sabak. Ye Session 22 ki rooms-service ka chhota sa sudhaar hai, aur Session 7 ke Python ka seedha upyog.

### [07:15 – 08:30] Scene 6: PromQL ki Basics
**[VISUAL: Queries and results. `up`. `rate(http_requests_total[5m])`. `sum by (status)(rate(http_requests_total[5m]))`. An error ratio with `status=~"5.."`. `histogram_quantile(0.95, sum by (le)(rate(http_request_duration_seconds_bucket[5m])))`.]**

**(Voiceover):**
PromQL Prometheus ki query language hai. `up` batata hai kaun se targets zinda hain. Counter ko seedha nahi dekhte, uski rate dekhte hain: `rate(http_requests_total[5m])` pichhle paanch minute mein per second requests. `sum by (status)(...)` unhe status ke hisaab se jodta hai. Error ratio ke liye 5xx ki rate ko poori rate se divide karo: `sum(rate(...{status=~"5.."}[5m])) / sum(rate(...[5m]))`. Aur latency ke liye `histogram_quantile(0.95, ...)`. Ek aam galti: counter ko bina `rate` ke plot karna, jo bas ek badhti hui line dikhata hai aur kuch nahi batata. Aur `[5m]` ka window bahut chhota rakhoge to graph jhatke maarega. Ek aur jaal: jab koi 5xx hai hi nahi, to error ratio ki query khaali aati hai, zero nahi, aur panel mein "No data" dikhta hai. Query ke aakhir mein `or vector(0)` lagao.

### [08:30 – 09:50] Scene 7: Recording Rule aur Retention
**[VISUAL: A heavy PromQL query that takes seconds on a big dashboard, replaced by a stored result from a recording rule `job:http_requests:rate5m`. Beside it, a storage bar: "15 days local retention" and an arrow to a long-term store.]**

**(Voiceover):**
Do baatein jo dashboard badhne par dikhti hain. Ek: bhaari query. Agar ek dashboard har baar sau pods par `histogram_quantile` chalaye, to wo dheema ho jaata hai. Recording rule us query ka natija Prometheus khud har minute ek naye metric mein rakh deta hai, jaise `job:http_requests:rate5m`, aur dashboard use seedha padhta hai. Do: retention. Prometheus ka apna storage kuch hafte ke liye hota hai. Helm chart ke default mein wo emptyDir par hai, yaani pod gaya to data gaya; PVC chahiye to storage khud tay karna padta hai, Session 25 jaisa. Lambi history, jaise ek saal, ya kai clusters ek jagah, ke liye alag long-term store chahiye, jaise Thanos ya Mimir ya cloud ki managed service. Aur ek dhyaan: Prometheus aapka backup system nahi hai. Wo sehat batata hai, saal bhar ki audit nahi.

### [09:50 – 13:00] Scene 8: Lab: Prometheus ko Service Dikhao
**[VISUAL: `rooms-service` exposing `/metrics`. A `prometheus.yml` with two jobs and `docker run -p 9090:9090 prom/prometheus`. The Prometheus UI Targets page shows both UP. A query graph of request rate after `curl` loops.]**

**(Voiceover):**
Lab. `rooms-service` mein `/metrics` jodo, aur container chalao. `prometheus.yml`:
```yaml
global: { scrape_interval: 15s }
scrape_configs:
  - job_name: prometheus
    static_configs: [{ targets: ['localhost:9090'] }]
  - job_name: rooms
    static_configs: [{ targets: ['rooms:5000'] }]
```
Dono ko ek hi Docker network par chalao, jaise Session 21 mein (Mac par port 5000 AirPlay ke paas hota hai, to `-p 5050:5000` aur `curl localhost:5050`): `docker run -d --name prom --network appnet -p 9090:9090 -v "$PWD/prometheus.yml:/etc/prometheus/prometheus.yml" prom/prometheus`. UI mein Status, Targets dekho aur dono UP hone chahiye. Ek chhota loop `for i in $(seq 200); do curl -s localhost:5000/ >/dev/null; done` chalao aur `rate(http_requests_total[1m])` ka graph dekho. Phir rooms container band karo aur dekho ki `up` zero ho jaata hai. Safai: `docker rm -f prom`.

### [13:00 – 13:20] Scene 9: Recap aur Bridge
**[VISUAL: A card: "pull `/metrics` · exporter for what cannot speak · counter, gauge, histogram · labels but not unbounded · `rate()` on counters · `up` = alive".]**

**(Voiceover):**
Recap: pull model, exporter, metric ke types, PromQL aur retention. Ab Kubernetes ke liye poora monitoring stack ek Helm chart se. Kahaani mein agla kadam: franchise kit se poora control room, aur screens ki deewar.

---

# 📺 EPISODE 3: Helm Stack aur Grafana

### [00:00 – 02:15] Scene 1: Poora Control Room, Ek Hukm (sirf kahaani)
**[VISUAL: One franchise kit command, and a control room appears in its own section: the meter reader, the alarm desk, the wall of screens, a meter beside every hall, and a clerk who counts the coordinator's own orders (how many stall spaces open, how many waiting). A note tells the reader which extensions to read; the reader ignores any note that does not carry the kit's own tag. The note must point at the extension, not at a stall space, and use the extension's port name. The wall of screens: four big gauges on top, detail below, dropdowns to pick a section or a stall. The screen layouts are kept in the vault. An old borrowed screen layout uses an old tag name and shows "No data" until the tag is fixed. Then a mystery guest comes from outside every few minutes: knocks at the public door, times the answer, and checks how many days the sealed envelope has left. Inside, every stall says "zinda"; outside, the mystery guest cannot get in. A second mystery guest from another city, so one outage cannot hide both. The kit's default door code is known to everyone and is changed first.]**

**(Voiceover):**
Control room haath se lagana ek din ka kaam hai, aur ek jagah galti ho to adhura. Franchise kit se ek hukm, aur apne section mein poora control room: meter reader, alarm desk, screens ki deewar, har hall ke bagal mein meter, aur ek clerk jo coordinator ke apne hukmon ki ginti deta hai: kitni stall spaces khuli, kitni intezaar mein. Reader ko ek note batata hai ki kin extensions ko padhna hai. Par reader wahi note maanta hai jis par kit ka apna tag laga ho. Note extension ki taraf ishaara kare, stall space ki taraf nahi, aur extension ke port ka naam likhe. Screens ki deewar par upar chaar bade gauge, neeche detail, aur dropdown se section ya stall chuno. Screens ke layout vault mein rakho. Ek purana udhaar ka layout purane tag ke naam se chalta hai, aur "No data" dikhata hai jab tak tag theek na ho. Aur ek mystery guest bahar se har kuch minute aata hai: public darwaza khatkhatata hai, jawab ka samay naapta hai, aur dekhta hai ki sealed envelope kitne din mein expire hoga. Andar har stall kehti hai "zinda", par bahar ka guest andar nahi aa pata. Isliye ek doosra mystery guest, doosre sheher se, taaki ek hi outage dono ko na chhupa le. Aur kit ka default darwaza code sabko pata hai, use sabse pehle badlo. Ab asli naam.

### [02:15 – 02:45] Scene 2: Ab Asli Naam: kube-prometheus-stack, ServiceMonitor, Grafana, Blackbox
**[VISUAL: A decoder card: the franchise kit for the control room → the Helm chart `kube-prometheus-stack`; the clerk who counts the coordinator's orders → kube-state-metrics; a meter beside every hall → node exporter (a DaemonSet); the note of which extensions to read → a ServiceMonitor (or PodMonitor); the kit's own tag → the `release: monitoring` label; port name → the Service's named port; the wall of screens → Grafana; dropdowns → dashboard variables; layouts in the vault → dashboards as code (JSON, ConfigMap); the old tag name → a renamed label (`container_name` → `container`); the mystery guest → the blackbox exporter probe; the sealed envelope's days left → TLS certificate expiry; the default door code → Grafana's default admin password.]**

**(Voiceover):**
Control room ka franchise kit hai Helm chart `kube-prometheus-stack`. Coordinator ki ginti wala clerk hai kube-state-metrics, aur har hall ka meter node exporter. Extensions wala note hai ServiceMonitor, aur kit ka tag `release: monitoring`. Screens ki deewar hai Grafana. Mystery guest hai blackbox exporter, aur envelope ki meyaad TLS certificate ki expiry.

### [02:45 – 03:15] Scene 3: Poora Stack, Ek Command
**[VISUAL: A `helm install` command and then pods appearing in a `monitoring` namespace: prometheus, alertmanager, grafana, node-exporter, kube-state-metrics.]**

**(Voiceover):**
Kubernetes cluster ko monitor karne ke liye Prometheus, Alertmanager, Grafana, node exporter aur kube-state-metrics, sab chahiye. Haath se lagana ek din ka kaam hai. Helm mein ek community chart hai, `kube-prometheus-stack`, jo ye sab ek command mein lagata hai, Session 25 ke Helm ka seedha upyog. Har cluster mein wahi monitoring, ek jaisi.

### [03:15 – 04:50] Scene 4: kube-prometheus-stack ke Hisse
**[VISUAL: `helm repo add prometheus-community ...`, `helm install monitoring prometheus-community/kube-prometheus-stack -n monitoring --create-namespace`. A diagram: Prometheus Operator, ServiceMonitor and PodMonitor objects, PrometheusRule, Grafana with prebuilt dashboards, node exporter on every node, kube-state-metrics.]**

**(Voiceover):**
Chart mein Prometheus Operator hota hai, jo Kubernetes ke objects se Prometheus ko chalata hai. ServiceMonitor aur PodMonitor naye objects hain jinse aap batate ho ki kaun si service ya pod scrape karni hai, bina `prometheus.yml` ko haath se badle. PrometheusRule se alerts. Node exporter har node par, aur kube-state-metrics jo Kubernetes ke objects ke numbers deta hai: kitne pods Ready, kitne Pending. Grafana mein cluster ke liye pehle se bane dashboards aate hain. Production mein values file se retention aur storage tay karo, kyunki default mein Prometheus ka data emptyDir par hota hai, PVC tabhi banti hai jab `storageSpec` do, aur default admin password turant badlo. Standard GKE cluster par humne ye chart chalaya: node exporter har node par aur kubelet ke numbers sab up the, jo Autopilot chhupa leta hai. Grafana ko LoadBalancer par rakhna ho to pehle default password `prom-operator` badlo aur source range sirf apne address tak rakho, kyunki wo password sabko pata hai.

### [04:50 – 05:50] Scene 5: ServiceMonitor ka Jaal
**[VISUAL: A ServiceMonitor with `selector.matchLabels: app: rooms` and `endpoints: port: http, path: /metrics`. A red callout: the operator only picks up monitors that carry the label `release: monitoring`. In Prometheus Targets the rooms job is missing, then appears after the label is added.]**

**(Voiceover):**
ServiceMonitor banate waqt ek chhota jaal hai. Aap ek ServiceMonitor likhte ho, selector mein `app: rooms`, endpoint mein port ka naam aur `/metrics`, aur Prometheus ke Targets page par rooms dikhta hi nahi. Wajah: Operator sirf un monitors ko uthata hai jinke paas chart ka tay kiya hua label ho, aksar `release: monitoring`. Aur ye bhi dhyaan rakho ki ServiceMonitor ka selector Service ke labels dekhta hai, pod ke nahi, aur port ka naam Service mein bhi likha hona chahiye. Session 23 ka wahi label aur selector wala sabak: ek akshar ka farq aur chupchap khaali. Pehle Targets page dekho, phir labels.

### [05:50 – 07:25] Scene 6: Grafana: Panel, Variable aur Dashboard
**[VISUAL: Grafana. A Prometheus data source. A dashboard with a stat panel for error percent, a time series for request rate by status, a gauge for CPU, a table of top pods. Dropdown variables `namespace` and `pod`. A row layout: signals on top, detail below.]**

**(Voiceover):**
Grafana mein Prometheus data source hota hai. Panel mein ek PromQL query aur ek visualization: time series, stat, gauge, table. Variables se dashboard dynamic banta hai: dropdown se namespace ya pod chuno aur saare panels badal jaate hain. Achha dashboard ek kahani batata hai. Upar golden signals: request rate, error percent, latency, saturation. Neeche detail, jaise pod-wise CPU. Zyada panels mat daalo, kyunki raat ke do baje jab koi dekhta hai, to use jaldi samajh aana chahiye ki guests ko dikkat hai ya nahi. Aur dashboard ko JSON ya ConfigMap mein save karo, taaki wo Git repo mein rahe, review ho, aur cluster dobara bane to wapas aa jaaye. Community dashboard, jaise number 11594, import ho jaata hai, par purane dashboard mein purane label hote hain: usme `container_name` tha, jo ab `container` hai. Humare cluster par bees mein se das queries ne data diya, aur label badalne par barah. To No data dikhe, pehle Explore mein label dekho.

### [07:25 – 08:45] Scene 7: Guest ki Nazar se: Blackbox Probe
**[VISUAL: Two views of the same outage. Inside view: every pod shows `up = 1`. Outside view: a probe from the internet calls the public address and gets a certificate error. A blackbox exporter checking the HTTPS page and its certificate expiry date.]**

**(Voiceover):**
Ab tak hum andar se dekh rahe the. Ho sakta hai ki saare targets `up = 1` dikhayen, aur phir bhi guest ko page na khule: certificate expire ho gaya, ya Ingress ka rule galat ho gaya, ya DNS toot gaya. Isliye bahar se bhi dekho. Blackbox exporter Prometheus ki taraf se ek probe chalata hai: public URL par HTTPS call, jawab ka code, kitna samay laga, aur certificate kitne din mein expire hoga. Alert: "certificate das din mein expire" ek ticket hai, aur "public page fail" ek page. Ye Session 11 ke load balancer health check ka bahar wala bhai hai, aur wahi sawaal: guest ko kya dikhta hai? Ek aur tareeka: ek bahar ki cloud ya doosri region se probe lagao, taaki ek hi jagah ka outage dono ko ek saath na chhupa le.

### [08:45 – 13:05] Scene 8: Lab: Cluster ko Dekho aur Apna Panel Banao
**[VISUAL: `helm repo add`, `helm install monitoring ...`, `kubectl get pods -n monitoring`, `kubectl port-forward -n monitoring svc/monitoring-grafana 3000:80`, a secret read for the admin password, built-in dashboard "Kubernetes / Compute Resources / Namespace (Pods)", a custom panel with the rooms request rate.]**

**(Voiceover):**
Lab. `helm repo add prometheus-community https://prometheus-community.github.io/helm-charts`, phir `helm install monitoring prometheus-community/kube-prometheus-stack -n monitoring --create-namespace`. Pods Running hone mein kuch minute lagte hain. Phir `kubectl port-forward -n monitoring svc/monitoring-grafana 3000:80`, browser mein `localhost:3000`, aur admin password Secret se nikalo: `kubectl get secret -n monitoring monitoring-grafana -o jsonpath="{.data.admin-password}" | base64 --decode`. Chart ke naye versions install ke baad apna command bhi print karte hain, use dekh lo. Built-in dashboards kholo. Ab `rooms-service` ke liye ServiceMonitor lagao, label `release: monitoring` ke saath, aur Targets page par uska UP hona dekho. Dhyaan: label ke bina target aata hi nahi, aur label lagane ke baad bhi operator ko config reload karne mein aksar ek do minute lagte hain; humare lab mein chhappan second lage, to turant na ghabrao. Ek aur baat: Prometheus ka `job` label Service ke naam se banta hai, isliye alert ke `job="rooms"` ke liye Service ka naam `rooms` hona chahiye, warna query mein apna Service ka naam likho. Aur agar service gunicorn ke kai workers par chalti hai, to har worker ke apne counters hote hain; seedhe lab ke liye ek worker rakho, ya `prometheus_client` ka multiprocess mode docs se padho. Ek apna panel banao: `sum by (status)(rate(http_requests_total{namespace="atithi"}[5m]))`. Aakhir mein stack hatao: `helm uninstall monitoring -n monitoring`. Default install mein PVC hoti hi nahi. `storageSpec` ke saath PVC banti hai, aur wo uninstall ke baad bhi bachi rehti hai, aur CRDs bhi, to unhe haath se hatao.

### [13:05 – 13:25] Scene 9: Recap aur Bridge
**[VISUAL: A card: "kube-prometheus-stack · ServiceMonitor + the right label · Grafana variables · signals on top, detail below · dashboards as code · blackbox from outside · uninstall also the volumes".]**

**(Voiceover):**
Recap: Helm stack, ServiceMonitor, Grafana aur blackbox. Ab ek kadwi sachchai: dashboards ko raat ko koi nahi dekhta. Alerts chahiye. Kahaani mein agla kadam: alarm desk, aur duty manager ka phone.

---

# 📺 EPISODE 4: Alerts aur Alertmanager

### [00:00 – 02:05] Scene 1: Do Sau Ghantiyan, Ek Raat (sirf kahaani)
**[VISUAL: The duty manager's phone rings two hundred times in one night for things no guest noticed. The phone goes on silent; a real problem arrives, unseen. Then the alarm desk: it rings only for what guests feel ("guests ko errors dikh rahe hain"), after the problem has lasted a few minutes, with a written procedure next to the phone. It groups a hundred rings from one hall into one message, sends urgent ones to the phone and small ones to a daytime list, stays quiet about stalls in a hall that is already known to be down, and can be told to stay quiet during planned work. A bell that rings all the time; if it ever goes quiet, a separate service outside shouts, because the alarm desk itself may be down. The promise board's allowance burning fast in one hour wakes someone; burning slowly for six hours makes a daytime ticket. The next morning, a short review with no names: what guests saw, what we did, why it happened, what we change.]**

**(Voiceover):**
Ek raat mein duty manager ka phone do sau baar bajta hai, un cheezon ke liye jo kisi guest ne mehsoos hi nahi ki. Ek mahine mein phone silent, aur ek din asli problem aati hai, koi nahi dekhta. Isliye alarm desk ke niyam. Ghanti sirf us cheez ke liye jo guest ko mehsoos ho: "guests ko errors dikh rahe hain". Aur tab, jab dikkat kuch minute tak bani rahe. Phone ke bagal mein likhi vidhi: pehle kya dekhna hai. Alarm desk ek hall ki sau ghantiyan ek message mein jodta hai, zaroori phone par, chhoti din ki list mein, jo hall pehle se band hai uski stalls ke baare mein chup, aur planned kaam ke waqt chup rehne ka hukm bhi maanta hai. Ek ghanti aisi bhi jo hamesha bajti hai; jis din wo chup ho, ek bahar ki seva shor machati hai, kyunki ho sakta hai alarm desk khud gir gaya ho. Wada-board ki chhoot ek ghante mein tezi se jal rahi ho, to kisi ko jagao. Chhe ghante se dheere jal rahi ho, to din ka ticket. Aur agli subah ek chhoti review, bina kisi ka naam liye: guests ne kya dekha, humne kya kiya, kyun hua, aur hum kya badlenge. Ab asli naam.

### [02:05 – 02:30] Scene 2: Ab Asli Naam: Alert Rule, Alertmanager, Watchdog, Burn Rate
**[VISUAL: A decoder card: the rules for ringing → alert rules (symptom over cause, actionable, severity, `for:`); the written procedure → a runbook (`runbook_url`); the alarm desk → Alertmanager; joining many rings → grouping and deduplication; phone vs daytime list → routing by `severity` label; quiet about a hall already down → inhibition; quiet during planned work → a silence; the bell that always rings → the Watchdog alert (a dead man's switch); the allowance burning fast or slow → multi-window burn-rate alerts on the SLO; the review with no names → a blameless postmortem.]**

**(Voiceover):**
Ghanti ke niyam hain alert rules, aur likhi vidhi runbook. Alarm desk hai Alertmanager: grouping, routing, inhibition aur silence. Hamesha bajne wali ghanti hai Watchdog alert, yaani dead man's switch. Chhoot ka jalna hai burn-rate alert, aur bina naam ki review blameless postmortem.

### [02:30 – 03:15] Scene 3: Alert Fatigue
**[VISUAL: A phone buzzing two hundred times in a night with low-value alerts. An engineer silences the phone. A real critical alert arrives, unseen.]**

**(Voiceover):**
Do sau alerts roz raat, aur ek mahine baad on-call engineer phone silent kar deta hai. Phir ek asli alert aata hai aur koi nahi dekhta. Ye alert fatigue hai, aur monitoring ka sabse bada dushman. Session 15 ke alarm ka wahi niyam yahan bhi: jis alert par koi kuch nahi karta, wo shor hai. Achha alert kam hota hai, zaroori hota hai, aur uske saath runbook hota hai: pehle kya check karna hai, likha hua.

### [03:15 – 04:20] Scene 4: Achhe Alert ke Niyam
**[VISUAL: A checklist. Symptom over cause. Actionable. Severity levels. A `for:` duration. A runbook link. Two examples: "page: guests see errors", "ticket: disk 80%".]**

**(Voiceover):**
Niyam. Symptom par alert do, kaaran par nahi. "Guests ko errors dikh rahe hain" ya "booking ka SLO jal raha hai" page-worthy hai. "CPU 80 percent" aksar nahi, kyunki ho sakta hai kisi guest ko asar hi na ho. Har alert actionable ho: koi kuch kar sake. Severity tay karo: page jo raat ko jagaaye, aur ticket jo din mein dekha jaaye. `for:` duration lagao, taaki ek second ke spike par alert na aaye. Aur har alert ke saath ek runbook ka link, jisme likha ho pehle kya check karna hai. Isse naya on-call engineer bhi, jo us raat pehli baar aaya hai, kaam shuru kar sakta hai.

### [04:20 – 05:30] Scene 5: Alert Rule aur Alertmanager
**[VISUAL: A PrometheusRule YAML with `expr`, `for`, `labels: severity: page`, `annotations: summary, runbook_url`. A flow: Prometheus evaluates the rule → Pending → Firing → Alertmanager groups, deduplicates, routes to chat, email or an on-call tool. A silence and an inhibition rule are shown.]**

**(Voiceover):**
Prometheus rule mein ek expression hoti hai, jaise "5xx ratio 5 percent se upar", ek `for: 5m`, labels aur annotations. Condition sahi hote hi alert Pending hota hai, aur `for` ke baad Firing, aur wo Alertmanager ke paas jaata hai. Alertmanager ke kaam. Group: sau pods ke sau alerts ek message mein. Route: label ke hisaab se sahi jagah, jaise `severity: page` on-call tool ko, aur `ticket` chat channel ko. Inhibit: jab poora node gir gaya ho, to us par chalne wale pods ke alerts band. Aur silence: maintenance ke dauran ek tay samay ke liye band. Ek alert jo na kisi ko jagata hai na kuch kehta hai, use delete kar do.

### [05:30 – 06:40] Scene 6: Watchdog aur SLO Burn Rate
**[VISUAL: A "watchdog" alert that always fires. If the alerting pipeline stops delivering it, a separate service shouts. Next: an error-budget burn chart, a fast burn over one hour and a slow burn over six hours, each with its own severity.]**

**(Voiceover):**
Ek chhupa sawaal: agar Alertmanager hi gir jaaye, to kaun batayega? Isliye ek Watchdog alert hota hai jo hamesha fire karta hai, aur jab wo aana band ho jaaye to ek bahar ka service shor machata hai. Chart mein ye pehle se hota hai. Aur ek behtar tareeka SLO par alert: burn rate. Maan lo error budget tees din ka hai. Agar pichhle ek ghante mein budget bahut tez jal raha hai, to ye page hai. Agar dheere, par chhe ghante se lagataar, to ye ticket. Isse chhoti spike par raat ko nahi jaagna padta, par lambi dheemi dikkat bhi nahi chhootti. Ye Session 15 ke "kitni readings ke liye" wale alarm ka samajhdar roop hai.

### [06:40 – 10:30] Scene 7: Lab: Alert Jalao
**[VISUAL: A PrometheusRule `RoomsHighErrorRate` with `for: 2m` and `severity: page`. `rooms-service` is switched to a build that returns 500. In Prometheus the alert moves Pending → Firing, and appears in the Alertmanager UI. A runbook page is linked in the annotation.]**

**(Voiceover):**
Lab. Ek PrometheusRule likho, label `release: monitoring` ke saath. Lab cluster par `kind` mein control-plane ke kuch default alerts, jaise `etcdInsufficientMembers` ya `TargetDown`, bhi bajte hain, kyunki wo components bahar se scrape nahi hote. Ye shor hai, asli problem nahi, aur yahi alert-noise ki baat hai. Apna alert `Watchdog` ke saath Alertmanager mein dikhna chahiye:
```yaml
expr: sum(rate(http_requests_total{job="rooms",status=~"5.."}[5m])) / sum(rate(http_requests_total{job="rooms"}[5m])) > 0.05
for: 2m
labels: { severity: page }
annotations: { summary: "rooms errors above 5%", runbook_url: "RUNBOOK-LINK" }
```
`rooms-service` ko jaan boojh kar tod do, jaise ek `/` route jo 500 de, aur `curl` ke loop se traffic do. Prometheus ke Alerts page par alert Pending se Firing hota dekho, aur Alertmanager UI mein bhi. Humne todne ke teen minute baad Pending aur paanch minute baad Firing dekha, kyunki rate ki paanch minute ki window bharni padti hai, aur rollback ke baad bhi lagbhag paanch minute tak Firing raha. Phir ek chhota runbook likho: pehle kya dekhna hai, kaise rollback karna hai, Session 24 ke `rollout undo` ke saath. Aakhir mein Alertmanager mein ek silence lagao aur dekho ki alert chup ho gaya.

### [10:30 – 11:30] Scene 8: Raat ke Baad: Seekh, Dosh Nahi
**[VISUAL: A timeline of an incident: alert fired, acknowledged, mitigated by rollback, resolved. A short review page with headings: what guests saw, what we did, why it happened, what we change. A banner: "blameless".]**

**(Voiceover):**
Alert ne jagaya, on-call ne rollback kiya, aur site wapas. Kaam khatam? Nahi. Agle din ek chhoti review likho. Guests ne kya dekha, kab se kab tak. Humne kya kiya. Kyun hua. Aur hum kya badlenge: ek alert, ek test, ek runbook ka hissa. Review mein koi naam nahi liya jaata, kyunki sawaal "kisne galti ki" nahi, "system ne ye galti hone kyun di" hai. Isse error budget bhi samajh aata hai, aur wahi budget agle release ka faisla bhi karta hai. Aur ek aadat: har incident ke baad ek alert ya dashboard mein ek sudhaar, taaki wahi raat dobara na aaye.

### [11:30 – 12:10] Scene 9: Recap aur Bridge
**[VISUAL: A card: "alert on symptoms · actionable · for: · severity routing · runbook link · watchdog · burn-rate alerts · blameless review".]**

**(Voiceover):**
Recap: monitoring ka poora chakra: dekho, naapo, alert karo, aur seekho. Ab ek aur kaam: ab tak Atithi ke EC2 instances, VPC aur cluster haath se, console mein click karke bane. Wahi problem, jo is poore course ki shuruaat mein thi: "staging production jaisa kyun nahi?" Agle session mein infrastructure ek file mein likhenge, aur Terraform use bana dega. Kahaani mein agla kadam: halls aur passages ka master plan.

---

# 📎 Student handout: Session 26 cheat sheet
*Not spoken. Shown on screen at the end, or given as a download.*

| Cheez | Yaad rakho |
|---|---|
| Teen pillars | Metrics = kya, logs = kyun, traces = kahan |
| Golden signals | Latency, traffic, errors, saturation; RED services ke liye, USE resources ke liye |
| SLI / SLO / budget | Naap / target / chhoot; budget release ki raftaar tay karta hai |
| 99.9% | Tees din mein lagbhag 43 minute ki chhoot |
| Pull model | Prometheus `/metrics` scrape karta hai; jawab nahi to `up = 0` |
| Exporter | Jo khud numbers nahi deta (node exporter) |
| Metric types | Counter (badhta), gauge (upar neeche), histogram (buckets) |
| Labels | Dimension dete hain; unbounded values nahi (cardinality) |
| PromQL | `rate()` counter par; `sum by`; `histogram_quantile(0.95, ...)`; `or vector(0)` |
| Retention | Recording rules; local kuch hafte; long-term store alag; backup nahi |
| Instrument | `prometheus_client`, `/metrics`, label route template se |
| kube-prometheus-stack | Operator, ServiceMonitor, PrometheusRule, Grafana, exporters |
| ServiceMonitor jaal | Chart ka label (`release: ...`); Service ke labels aur port ka naam |
| Grafana | Variables, signals upar detail neeche, dashboards as code; default password badlo |
| Blackbox | Bahar se HTTPS probe; certificate expiry |
| Alert niyam | Symptom, actionable, severity, `for:`, runbook |
| Alertmanager | Group, route, inhibit, silence; watchdog |
| Burn rate | Tez jalna = page; dheere jalna = ticket |
| Safai | `helm uninstall`, PVCs, CRDs, port-forward band |

**Kahaani se asli naam (notebook ke liye):**

| Kahaani | Asli naam |
|---|---|
| Control room | Monitoring |
| Meters, logbooks, request card | Metrics, logs, traces |
| Chaar gauge | Golden signals |
| Wada-board, chhoot | SLO, error budget |
| Meter reader, khud jaakar padhna | Prometheus, pull model |
| Counter ka panna, "zinda" meter | `/metrics`, `up` |
| Hall ke bagal ka meter | Exporter (node exporter) |
| Sirf badhne wali ginti, dial, khaanon wali ginti | Counter, gauge, histogram |
| Har guest ka alag tag | High cardinality |
| Pehle se joda hisaab, diary ki meyaad | Recording rule, retention |
| Franchise kit se control room | `kube-prometheus-stack` (Helm) |
| Coordinator ki ginti wala clerk | kube-state-metrics |
| Extensions wala note, kit ka tag | ServiceMonitor, `release: monitoring` |
| Screens ki deewar | Grafana |
| Mystery guest, envelope ki meyaad | Blackbox exporter, certificate expiry |
| Alarm desk | Alertmanager |
| Ghanti ke niyam, phone ke bagal ki vidhi | Alert rules, runbook |
| Hamesha bajne wali ghanti | Watchdog |
| Chhoot ka tez ya dheere jalna | Burn-rate alerts |
| Bina naam ki review | Blameless postmortem |
