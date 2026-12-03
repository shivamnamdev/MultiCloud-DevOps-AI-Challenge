# ✍️ 02: SCRIPT — SESSION-33: AIOps and MCP Servers
### *DevOps with AI: Build, Ship, Fix — Original Hinglish Script (Faceless Production Edition)*
*Rules: 3s visual hook + promise + course story (Atithi Hotels) + hands-on lab in every episode + binge bridge. Topic map: `SYLLABUS_BLUEPRINT.md` (original wording). Story words: `ANALOGY_STORY.md` (version 2). Story scenes use story words only; real names come in a separate "Ab asli naam" scene; teaching and lab scenes use real names only.*

## 🎯 Production Metadata
- **Script ID:** `DEVOPS-S33`
- **Story version:** v2 (2026-12-03). AI module roll-out.
- **Focus:** AIOps (alert noise, correlation, anomaly detection, root-cause hints, incident summaries, ChatOps), data first and AI second, simple anomaly detection (rolling z-score, same hour last week, Prometheus functions, confirmation window), what an LLM is good and bad at in operations, the autonomy ladder and guardrails for self-healing (allow-list, dry run, approval, rate limit, audit log, kill switch), Model Context Protocol (host, client, server, tools, resources, prompts, transports), MCP security (least privilege, read-only first, tool descriptions and logs as untrusted text, tokens, remote authentication), building a read-only DevOps MCP server (namespace allow-list, input validation, output caps, redaction, tests with a fake `kubectl`, a read-only cluster identity), and the course close
- **Builds on:** Session 04 (least privilege), Session 06 (Bash, exit codes), Session 09 (roles), Session 15 (alarm noise), Session 24 and 25 (pods, `logs`, `rollout`, namespaces, service accounts), Session 26 (Prometheus, Alertmanager, golden signals, runbooks, post-incident review), Session 31 (rollback, deploy log), Session 32 (untrusted text, privacy, fake client, cost)
- **Story position:** Zoom level 3, head office and the expo. Assistant ab **raat ki duty** par control room mein baithta hai: screens padhta hai, alarms ko jodta hai aur pehla jawab deta hai, par faisla duty manager, yaani aapka. Aur hotel ke aujaar tak pahunchne ke liye ek **service hatch** lagti hai, jisse assistant sirf wahi cheezein chhoo sake jo allowed hain.
- **Story words introduced:** raat ki duty (AIOps), ek kaaran ke kai alarm ek parchi par (correlation into one incident), "is ghante ke liye ajeeb" (anomaly), assistant ki chaar seedhiyaan (the autonomy ladder), ijaazat wali list (allow-list), "pehle bolo kya karoge" (dry run), duty manager ki "haan" (approval), tees minute mein ek baar (rate limit), action logbook (audit log), bada laal button (kill switch), service hatch (MCP server), hatch ke teen tarah ke saamaan: kaam, padhne ki cheezein, ready forms (tools, resources, prompts), ticket board aur procedures ki shelf (ticketing, docs), staff chat (an MCP-capable host), kamre ke andar ki hatch aur sadak paar ki hatch (stdio, HTTP), sirf dekhne wali hatch (read-only), stall ka sirf-dekhne wala badge (a read-only service account and Role). Assistant, outside expert, control room, meter reader, alarm desk, screens ki deewar, duty manager ka phone aur likhi hui procedure, bina naam ki review, deploy logbook, stall, stall space, standing order, sections, logbooks, records office, guest ka likha sirf data, nakli expert pichhle sessions se.
- **Lab project:** a small anomaly detector that reads Prometheus, a restart helper that only suggests unless an on-call engineer approves, and a read-only MCP server (`atithi-hatch`) with three tools: list pods, read a few log lines, and ask Prometheus one question.
- **Cost rule:** the lab runs on the local cluster and the local Prometheus from Session 26. If an LLM is used to summarize incidents, use a fake client by default and set a provider budget before a real call (Session 32). Never give the MCP server a write-capable cluster identity in the lab.
- **Episodes:**
  - Episode 1: Raat ki Duty: AIOps kya hai aur kya nahi
  - Episode 2: Pehle Dekho, Phir Suggest Karo, Phir Karo: Anomaly aur Safe Healing
  - Episode 3: Service Hatch ka Standard: MCP
  - Episode 4: Apna MCP Server Banao aur Course ka Antim Sabak

---

# 📺 EPISODE 1: Raat ki Duty

### [00:00 – 01:15] Scene 1: Teen Baje, Do Hazaar Alarm (sirf kahaani)
**[VISUAL: 3 a.m. at the expo. The records office stops answering. In the control room the wall of screens turns red: the billing stall is slow, the reservations stall shows errors, the kitchen stall's queue grows, two old disk warnings blink. The duty manager's phone rings and rings. The assistant sits down for the night duty: it lays the alarms side by side, joins those with one cause onto one slip ("records office band, baaki uska asar"), marks what is strange for this hour, and points at the written procedure. The keys and the final say stay with the duty manager.]**

**(Voiceover):**
Raat ke teen baje Atithi ka records office jawab dena band kar deta hai. Control room mein screens ki deewar laal: billing stall dheemi, reservations stall mein errors, kitchen stall ki line lambi, aur do purani disk ki chetavniyaan alag se. Alarm desk ne kaafi shor roka, phir bhi duty manager ka phone baj raha hai, aur har alarm padhna padta hai. Ab ek naya saathi raat ki duty par: assistant. Wo saare alarm saath rakhta hai. Jinka kaaran ek hai, unhe ek parchi par jodta hai: "records office band, baaki uska asar". Wo batata hai ki kya is ghante ke liye ajeeb hai, aur likhi hui procedure ki sahi line dikhata hai. Par chaabiyan aur aakhri faisla duty manager ke paas. Ab asli naam.

### [01:15 – 01:50] Scene 2: Ab Asli Naam: AIOps
**[VISUAL: A decoder card: the night duty → AIOps (data analysis and AI in operations); the alarms on the wall → alerts from Prometheus and Alertmanager; joining alarms onto one slip → correlation into one incident; "strange for this hour" → anomaly detection; the records office → the database; pointing at the written procedure → linking the runbook; the duty manager → the on-call engineer; keys stay with the duty manager → a human decides.]**

**(Voiceover):**
Raat ki duty hai AIOps: operations mein data analysis aur AI ka upyog. Alarm hain Prometheus aur Alertmanager ke alerts. Ek parchi par jodna hai correlation, aur "is ghante ke liye ajeeb" hai anomaly detection. Likhi hui procedure hai runbook. Duty manager hai on-call engineer, aur faisla hamesha insaan ka. AIOps engineer ki jagah nahi, uski madad hai.

### [01:50 – 02:55] Scene 3: AIOps ke Paanch Kaam
**[VISUAL: Five cards. 1 Correlation: many alerts, one incident. 2 Anomaly detection: unusual for this hour. 3 Root-cause hints: what broke first, what was deployed. 4 Summaries and ChatOps: "what happened in the last hour?". 5 Automatic fixes (faded, with a warning sign).]**

**(Voiceover):**
AIOps ke paanch kaam. Ek, correlation: ek hi kaaran ke kai alerts ek incident mein. Do, anomaly detection: wo pattern jo us samay ke liye normal nahi, jahan fixed threshold kamzor padte hain. Teen, root-cause ke ishare: kaun si service pehle bigdi, aur us se thodi der pehle kya deploy hua, jaise Session 31 ka deploy log. Chaar, summary aur ChatOps: "pichhle ek ghante mein kya hua?" ka saaf jawab. Aur paanch, automatic fix, jo sabse risky hai, aur jisse hum guardrails ke saath dekhenge. Ek niyam: jitna zyada kaam badle, utna zyada bharosa chahiye, isliye pehle teen kaam aasaan hain aur paanchva sabse mushkil.

### [02:55 – 03:50] Scene 4: Pehle Data, Phir AI
**[VISUAL: A pyramid. Base: reliable metrics, logs and traces. Next: labels, ownership and service names. Next: clean alerts, SLOs, runbooks. Top: AI on top, small. A box: "an LLM reads what you give it; give it nothing and it will guess".]**

**(Voiceover):**
Ek sacchai: AIOps ki neev achhi observability hai. Agar saaf metrics, logs, labels aur service ke maalik ka naam nahi, to AI bhi andhera hi dikhayega, aur andhere mein LLM aksar andaza lagata hai, jo sunne mein sahi lagta hai par galat hota hai. Isliye is course mein pehle monitoring, Session 26, aaya, aur AIOps ab. Pehle labels aur ownership theek karo, SLO tay karo, alerts saaf karo, runbook likho. Phir AI ke paas padhne ke liye kuch bharosemand hoga. Aur wahi runbook AI ko batayega ki is alert par kya karna hai.

### [03:50 – 04:55] Scene 5: LLM Kahan Achha, Kahan Nahi
**[VISUAL: Two columns. Good: summarize a log excerpt, explain an unfamiliar error, draft a post-incident review from a timeline, translate PromQL, suggest what to check next. Bad: do exact arithmetic on metrics, decide the severity alone, run commands unsupervised, remember what it was never shown. A note: "always show the source lines it used".]**

**(Voiceover):**
LLM kahan achha hai: log ke tukde ka saransh, anjaan error ka matlab, timeline se post-incident review ka pehla draft, PromQL samjhana, aur "agla kya dekhna chahiye" ka suggestion. Kahan nahi: metrics par sahi hisaab, akele severity tay karna, bina nigrani ke commands chalana, aur wo cheezein jo use dikhayi hi nahi gayi. Hisaab ke liye code use karo, jaise agle episode ka z-score. Aur ek niyam jo bahut kaam aata hai: LLM jab kuch kahe, to saath mein wo lines bhi dikhaye jin par uska andaza tika hai, taaki on-call engineer ek nazar mein jaanch sake. Bina saboot ka jawab, chahe kitna bhi saaf bole, sirf ek raay hai.

### [04:55 – 09:00] Scene 6: Lab: Do Hazaar Mein Se Bees
**[VISUAL: A sheet with twenty sample alerts from a made-up incident: times, service, alert name, and a dependency map. The learner groups them by time window and dependency, finds the first alert, and strikes out noise. A second column: "what runbook line applies".]**

**(Voiceover):**
Lab (kaagaz par): ek kalpanik incident ke bees alerts: database ki latency, bookings ke 5xx, queue lag, frontend errors, aur do disk ke jo pehle se chal rahe the. Unhe time aur dependency se group karo. Pehla alert kaun sa tha? Kaun sa sirf shor tha? Root cause kya ho sakta hai, aur kya saboot hai? Phir har group ke saamne likho ki Session 26 ke runbook ki kaun si line lagegi. Ye haath se kiya hua kaam hi samjhata hai ki correlation ka asli maqsad kya hai: on-call engineer ko ek incident dikhana, bees alert nahi. Agle episode mein isi kaam ka ek chhota hissa code mein karte hain.

Is session ka ticket, ATITHI-033. Mrs. Mehta kehti hain: "Raat ko do hazaar alert aate hain aur koi dekhta nahi. Mujhe ek madadgaar chahiye jo pehle batayen ki asli baat kya hai, par wo khud kuch bigad na sake." Done when: bees alert ek incident ban jayein, detector asli Prometheus par kaam kare, restart helper sirf insaan ki ijazat se chale aur har koshish log mein likhi jaye, aur MCP server sirf padh sake, likh nahi. Ant mein handover note likhna: abhi kisi asli AI host ne MCP server use nahi kiya, ye gap likh dena.

### [09:00 – 09:20] Scene 7: Recap aur Bridge
**[VISUAL: A card: "AIOps = less noise, more insight · correlation, anomaly, hints, summaries · data first · LLM for words, code for math · show the evidence".]**

**(Voiceover):**
Recap: AIOps kya hai, uski neev, aur LLM ki jagah. Ab hands-on: anomaly detection aur surakshit healing. Kahaani mein agla kadam: assistant ki chaar seedhiyaan, aur bada laal button.

---

# 📺 EPISODE 2: Pehle Dekho, Phir Suggest Karo, Phir Karo

### [00:00 – 01:55] Scene 1: Chaar Seedhiyaan aur Laal Button (sirf kahaani)
**[VISUAL: The night duty again. The assistant notices that the rooms stall's errors are strange for 3 a.m., though the same number would be normal at the evening rush; it waits for three readings in a row before it speaks. A ladder with four steps: only watch and tell; suggest a fix with the evidence; fix after the duty manager's "haan"; fix alone, only small jobs that can be undone, like reopening one stuck stall. A red zone above: never alone (throwing records away, shrinking the records office, changing door rules, spending money). Around the fix: a permission list of exact jobs, "pehle bolo kya karoge", the duty manager's "haan", at most once in thirty minutes per stall, one line in an action logbook for every try, and a big red button that stops everything. The stall's own badge lets it reopen only those stalls. The assistant also writes a short night summary from the alarm, the last line of the deploy logbook and a few logbook lines; a guest's note in a logbook is only data.]**

**(Voiceover):**
Raat ki duty phir se. Rooms stall mein errors hain. Shaam ki bheed mein itne errors normal hote, par raat teen baje ajeeb hain. Assistant ek baar dekh kar nahi bolta, lagaatar teen baar dekh kar bolta hai. Ab sawaal: kya wo khud kuch karega? Iske liye chaar seedhiyaan. Pehli: sirf dekhna aur batana. Doosri: fix suggest karna, saboot ke saath. Teesri: duty manager ki "haan" ke baad fix. Chauthi: sirf chhote, ulte ho sakne wale kaam khud karna, jaise ek atki hui stall dobara kholna. Upar ek laal hissa: records phenkna, records office chhota karna, darwaze ke niyam badalna, paisa kharchna, ye kabhi akele nahi. Har fix ke saath pehre: ijaazat wali list, "pehle bolo kya karoge", duty manager ki "haan", ek stall ko tees minute mein ek baar se zyada nahi, har koshish ki action logbook mein ek line, aur ek bada laal button jo sab rok de. Aur helper ka apna badge bhi sirf wahi stalls dobara khol sake. Subah ke liye assistant ek chhota saransh likhta hai: alarm, deploy logbook ki aakhri line, aur kuch logbook ki lines. Logbook mein guest ka likha bhi sirf data hai. Ab asli naam.

### [01:55 – 02:40] Scene 2: Ab Asli Naam: Anomaly, Autonomy, Guardrails
**[VISUAL: A decoder card: strange for this hour → anomaly detection (z-score, same hour last week); three readings in a row → a confirmation window; the four steps → the autonomy ladder (observe, suggest, approve, small auto); reopening a stuck stall → `kubectl rollout restart` of a Deployment; the permission list → an allow-list; "pehle bolo" → a dry run; the duty manager's "haan" → an `--approve` flag; once in thirty minutes → a rate limit or cooldown; the action logbook → an audit log; the big red button → a kill switch; the stall's own badge → a service account with a narrow Kubernetes Role; the night summary → an LLM incident summary with evidence; a guest's note in a logbook → log lines are untrusted text (prompt injection).]**

**(Voiceover):**
"Is ghante ke liye ajeeb" hai anomaly detection, aur teen baar lagaatar hai confirmation window. Chaar seedhiyaan hain autonomy ladder. Stall dobara kholna hai `kubectl rollout restart`. Ijaazat wali list hai allow-list, "pehle bolo" dry run, "haan" approval, tees minute wala niyam rate limit, action logbook audit log, aur laal button kill switch. Badge hai service account aur uska chhota Kubernetes Role. Aur raat ka saransh hai saboot wala LLM summary, jisme log ki lines untrusted text hain.

### [02:40 – 03:30] Scene 3: Threshold Kamzor Kyun
**[VISUAL: A latency graph with a daily wave: high every evening, low at night. A fixed line at one level alarms every evening and misses a small, strange bump at 3 a.m. that is abnormal for that hour.]**

**(Voiceover):**
Fixed threshold, jaise "CPU 80% se upar", har jagah sahi nahi. Shaam ke peak mein 80% normal ho sakta hai, aur raat ke teen baje 40% bhi ajeeb. Booking website ka traffic roz ek lahar ki tarah chalta hai, aur weekend par alag. Anomaly detection ye dekhta hai ki value us samay ke liye normal se alag hai ya nahi. Aur ek chhota sa statistics bhi aksar kaafi madad karta hai, isliye bade ML model se pehle usi se shuru karo.

### [03:30 – 04:45] Scene 4: Seedha Tareeka: z-score aur Pichhle Hafte ka Ghanta
**[VISUAL: A line with a band of the rolling mean plus and minus three standard deviations. A point outside the band is circled. A second chart compares today's 8 p.m. value with the same hour on previous weeks. Notes: "confirm over several points", "flat series need care".]**

**(Voiceover):**
Sabse saral tareeka: rolling average aur standard deviation. Agar naya value average se teen standard deviation se zyada door ho, to anomaly. Isko z-score kehte hain. Roz ki lahar wale data ke liye aur behtar: aaj ke shaam aath baje ko pichhle hafte ke usi ghante se milao. Prometheus ke andar bhi `stddev_over_time` aur `avg_over_time` hain, aur `predict_linear` aage ka raasta dikhata hai, jaise disk kab bharegi. Teen jaal. Ek, ek hi point par alarm mat bajao: kai points tak anomaly rahe tab. Do, jo series bilkul seedhi ho, usme standard deviation sifar hota hai aur z-score fat jaata hai, isliye wahan alag rule. Teen, naye service par detector chup rahe, kyunki history kam hai. Bade ML model tabhi, jab ye saral tareeke kaafi na hon.

### [04:45 – 05:55] Scene 5: Autonomy ki Seedhi
**[VISUAL: A ladder with four steps. 1 Observe and report. 2 Suggest a fix with evidence. 3 Fix after an on-call engineer's approval. 4 Fix alone, only for low-risk, reversible actions. A red zone at the top: "never alone: delete data, scale a database down, change security rules, spend money".]**

**(Voiceover):**
Automatic fix ek seedhi par chadhta hai. Pehla paaydaan: sirf dekhna aur batana. Doosra: fix suggest karna, saboot ke saath. Teesra: on-call engineer ki manzoori ke baad fix. Aur sabse upar: sirf kam khatre aur ulte ho sakne wale kaam khud karna, jaise ek atke hue pod ko restart karna. Bahut si teams doosre ya teesre paaydaan par hi rukti hain, aur ye bilkul theek hai. Upar ke lal hisse mein kuch kaam kabhi akele nahi: data delete karna, database chhota karna, security ke niyam badalna, aur wo kaam jisme paisa lagta ho. Seedhi ek ek paaydaan chadho, aur har paaydaan par pehle kuch hafte sirf record karo ki AI kya karta, aur engineer kya karta.

### [05:55 – 07:10] Scene 6: Guardrails
**[VISUAL: Six guards around an action box. Allow-list of exact actions. Dry run first. Approval flag. Rate limit (at most one restart per thirty minutes). Audit log line for every attempt. A kill switch file that stops everything. A seventh: "least-privilege identity: the helper's cluster role can restart only these deployments".]**

**(Voiceover):**
Guardrails, ek ek karke. Allow-list: sirf wahi exact actions jinki ijaazat hai, jaise `atithi` namespace ki do services ka restart. Dry run pehle: pehle bolo ki kya karoge. Approval: bina `--approve` ya engineer ke "haan" ke nahi. Rate limit: ek service ko tees minute mein ek baar se zyada restart nahi, warna restart ka loop ban jaata hai. Audit log: har koshish ki ek line, kisne, kya, kab. Kill switch: ek file ya flag jo sab band kar de. Aur sabse zaroori: code ke guardrail ke saath cluster ki taraf se bhi guardrail. Helper ka apna service account, aur uska Kubernetes Role, sirf wahi deployments restart kar sake. Code mein bug ho to bhi Role ki seema bachati hai. Ye Session 4 aur 9 ka least privilege hi hai.

### [07:10 – 08:25] Scene 7: Incident ka Saransh: Saboot ke Saath
**[VISUAL: A pipeline: alert + last deploy line + last thirty log lines + three metric values → a prompt with markers → the LLM API → a summary that cites the lines it used → on-call engineer. A warning: "log lines are untrusted text".]**

**(Voiceover):**
Ab LLM ka sahi upyog. Alert ke saath ye cheezein jodo: sabse haali deploy ki line, kuch log ki lines, aur teen chaar metric ke numbers. Inhe ek prompt mein markers ke beech rakho, aur kaho ki saransh dena hai aur har dawe ke saath wo line batani hai jis par wo tika hai. Phir ye on-call engineer ko jaaye, runbook ke link ke saath. Ek khaas chetavani, jo Session 32 se aati hai: log ki lines bhi untrusted text hain. Kisi user ke naam ya request mein chhupi instruction log mein aa sakti hai, aur wo summary tool ko behka sakti hai. Isliye markers, tools ke bina, aur jawab sirf ek suggestion, kabhi seedha action nahi. Aur personal data log se pehle hata do.

### [08:25 – 14:20] Scene 8: Lab: Detector aur Safe Restart
**[VISUAL: `detect.py` queries Prometheus's `query_range`, computes the z-score per series, ignores flat series, needs three bad points in a row. `safe_restart.py` prints the planned `kubectl rollout restart` command, refuses services not on the allow-list, refuses a second restart within thirty minutes, runs only with `--approve`, and logs every attempt.]**

**(Voiceover):**
Lab. Pehle detector:
```python
import requests, statistics as st

def series(prom, query, start, end, step=60):
    r = requests.get(f"{prom}/api/v1/query_range", timeout=10,
                     params={"query": query, "start": start, "end": end, "step": step})
    r.raise_for_status()
    result = r.json()["data"]["result"]
    return {tuple(sorted(s["metric"].items())): [float(v) for _, v in s["values"]] for s in result}

def anomalies(values, window=30, z=3.0, need=3):
    run, hits = 0, []
    for i in range(window, len(values)):
        w = values[i - window:i]
        mu, sd = st.mean(w), st.pstdev(w)
        if sd < 1e-9:
            run = 0
            continue
        run = run + 1 if abs(values[i] - mu) / sd > z else 0
        if run >= need:
            hits.append((i, values[i]))
    return hits
```
Prometheus ka URL aur ek query do, jaise `sum(rate(http_requests_total{status=~"5.."}[1m]))`, aur har series par `anomalies` chalao. Local Session 26 ki `rooms-service` par load script se jaan-boojh kar errors bhejo, aur dekho ki detector tab bolta hai. Do seemayein yaad rakho jo hamare test mein dikhin: jo series hamesha sifar rehti hai (koi error nahi) wo achanak badhe to detector chup rehta hai, kyunki standard deviation sifar hai; aur kuch der ke baad window naye, bure level ko hi normal maan leta hai, isliye alarm band ho jaata hai jabki error ab bhi zyada hain. Ab restart helper:
```python
import argparse, subprocess, sys, time, pathlib
ALLOWED = {("atithi", "rooms-service"), ("atithi", "bookings-service")}
LOG = pathlib.Path("aiops-actions.log")

ap = argparse.ArgumentParser()
ap.add_argument("namespace"); ap.add_argument("deployment")
ap.add_argument("--approve", action="store_true")
a = ap.parse_args()

if (a.namespace, a.deployment) not in ALLOWED:
    sys.exit("not on the allow-list")
if pathlib.Path("KILL").exists():
    sys.exit("kill switch is on")
recent = [l for l in LOG.read_text().splitlines()] if LOG.exists() else []
now = time.time()
for l in recent:
    t, ns, dep, outcome = l.split(",")
    if (ns, dep) == (a.namespace, a.deployment) and outcome == "done" and now - float(t) < 1800:
        sys.exit("restarted recently, ask a human")
cmd = ["kubectl", "rollout", "restart", f"deployment/{a.deployment}", "-n", a.namespace]
print("PLAN:", " ".join(cmd))
if not a.approve:
    sys.exit("dry run only, add --approve")
subprocess.run(cmd, check=True, timeout=30)
LOG.open("a").write(f"{now},{a.namespace},{a.deployment},done\n")
```
Chalao bina `--approve` ke: sirf plan. Do kamiyan hamare test mein dikhin: `LOG` aur `KILL` relative path hain, isliye helper ko kisi aur folder se chalao to cooldown aur kill switch kaam hi nahi karte; aur log mein sirf safal restart aati hai, jabki guardrail kehta hai har koshish. Lab ki `safe_restart_v2.py` dono theek karti hai. Allow-list ke bahar ki service do: mana. Do baar jaldi jaldi `--approve`: doosri baar mana. Ek `KILL` file banao aur dekho ki sab ruk jaata hai.

### [14:20 – 14:40] Scene 9: Recap aur Bridge
**[VISUAL: A card: "z-score plus same-hour compare · confirm over several points · ladder: observe, suggest, approve, small auto · allow-list, dry run, rate limit, audit, kill switch, least-privilege role · summaries with evidence".]**

**(Voiceover):**
Recap: saral anomaly detection aur surakshit healing. Ab ek naya standard jo AI apps ko tools se jodta hai: MCP. Kahaani mein agla kadam: service hatch.

---

# 📺 EPISODE 3: Service Hatch ka Standard

### [00:00 – 01:55] Scene 1: Har Assistant ke Liye Alag Taar? (sirf kahaani)
**[VISUAL: Atithi now has three assistants: one beside the designers, one in the staff chat, one on night duty. And five things they need: the vault, the expo coordinator, the meter reader, the ticket board and the procedure shelf. Fifteen custom wires tangle between them. Then one standard service hatch in the middle: three assistants on one side, five hatches on the other, eight connections. Each hatch offers three kinds of things: jobs it can do, things to read, and ready forms. A hatch inside the same room, and a hatch across the road that needs a login. Dangers on a board: an unknown hatch fitted in your own room, a hatch label with a hidden order written in small print, a logbook page with a hidden order, a hatch that can change things when it only needed to look, a hatch across the road with no login, a hatch with a hole that lets you do anything. The first hatch on paper: three looking-only windows (list the stall spaces of a section, read a few logbook lines, ask the meter reader one question); a fourth window, "stall dobara kholo", crossed out for now.]**

**(Voiceover):**
Atithi mein ab teen assistant hain: ek designers ke paas, ek staff chat mein, ek raat ki duty par. Aur paanch cheezein jinki unhe zaroorat hai: vault, expo coordinator, meter reader, ticket board aur procedures ki shelf. Har assistant ko har cheez se alag taar se jodo, to pandrah taar ka jaal. Isliye ek standard service hatch. Ek taraf teen assistant, doosri taraf paanch hatch, aur pandrah ki jagah aath jod. Har hatch teen tarah ka saamaan deti hai: kaam jo wo kar sakti hai, padhne ki cheezein, aur ready forms. Kuch hatch usi kamre mein lagti hain, aur kuch sadak paar, jahan login zaroori hai. Khatre bhi hain. Anjaan hatch apne kamre mein lagana. Hatch ke label par baarik akshar mein chhupa hukum. Logbook ke panne mein chhupa hukum. Jahan sirf dekhna tha, wahan badalne wali hatch. Sadak paar bina login ki hatch. Aur aisi hatch jisme ek ched ho jisse kuch bhi kiya ja sake. Isliye pehli hatch kaagaz par: teen khidkiyaan, sirf dekhne ki. Ek section ki stall spaces ki list, logbook ki kuch lines, aur meter reader se ek sawaal. Chauthi khidki, "stall dobara kholo", abhi nahi. Ab asli naam.

### [01:55 – 02:35] Scene 2: Ab Asli Naam: MCP
**[VISUAL: A decoder card: the assistants → AI apps (hosts) with an MCP client inside; the service hatch → an MCP server; the vault, coordinator, meter reader, ticket board, procedure shelf → Git, Kubernetes, Prometheus, ticketing, docs; jobs, things to read, ready forms → tools, resources, prompts; a hatch in the same room / across the road with a login → stdio transport / HTTP transport with authentication; the hidden order on a label or a logbook page → prompt injection in a tool description or tool output; looking-only → read-only, least privilege; the hole that does anything → a tool that runs any shell command; the three windows → `list_pods`, `get_pod_logs`, `query_prometheus`.]**

**(Voiceover):**
Assistant hain AI apps, jinhe MCP mein host kehte hain, aur service hatch hai MCP server. Kaam, padhne ki cheezein aur ready forms hain tools, resources aur prompts. Kamre ki hatch hai stdio, sadak paar wali HTTP, authentication ke saath. Label ya logbook mein chhupa hukum hai prompt injection. Sirf dekhne ki hatch hai read-only. Aur teen khidkiyaan hain `list_pods`, `get_pod_logs` aur `query_prometheus`.

### [02:35 – 03:35] Scene 3: Har App, Har Tool ke Liye Alag Wiring?
**[VISUAL: Three AI apps and five tools joined by a tangle of fifteen custom wires. Then a standard protocol in the middle: three plugs on one side, five on the other, eight connections.]**

**(Voiceover):**
Maan lo Atithi mein teen alag AI apps hain: ek IDE mein, ek chat mein, ek monitoring ke liye. Aur paanch tools: Git, Kubernetes, Prometheus, ticketing aur docs. Har app ko har tool se alag jodna, pandrah alag integrations. Model Context Protocol, yaani MCP, ek standard hai jisse AI apps tools aur data se ek hi tareeke se jud sakti hain. Isse pandrah ki jagah aath: har app ek baar MCP client se, har tool ek baar MCP server se. Jaise USB: ek port, kai device. Aur har MCP server apne tool ke niyam khud tay karta hai.

### [03:35 – 04:50] Scene 4: MCP ke Hisse
**[VISUAL: Host (an AI app) containing an MCP client. The client connects to one or more MCP servers. A server exposes three kinds of things: tools (actions), resources (data to read), prompts (ready templates). Two transports: stdio for local, HTTP for remote.]**

**(Voiceover):**
MCP mein teen bhumikayein. Host wo AI app hai jisse aap baat karte ho. Host ke andar MCP client hota hai, jo server se jud jaata hai. MCP server wo program hai jo capabilities deta hai. Server teen cheezein de sakta hai: tools, yaani kaam jaise "pods ki list do"; resources, yaani padhne layak data jaise "ek log ka snapshot"; aur prompts, yaani ready templates. Transport ke do tareeke: local ke liye stdio, jahan host server ko apni hi machine par ek process ki tarah chalata hai, aur remote ke liye HTTP, jahan server network par kahin aur hai aur wahan authentication zaroori hai. Model tool chunta hai, par host ke control mein, aur host aksar insaan se manzoori maangta hai.

### [04:50 – 06:00] Scene 5: MCP ki Suraksha
**[VISUAL: A list of dangers. An unknown server run on your machine. A tool description that contains hidden instructions. A tool returning log lines that contain hidden instructions. A token with write access. A remote server with no login. A tool that can run any shell command.]**

**(Voiceover):**
Pehla: koi anjaan server apne host se jodna, matlab anjaan program apni machine par chalana. Doosra: tool ke description mein ya uske jawab mein chhupi instruction ho sakti hai, jise model padhta hai, isliye server ka source dekho aur sirf bharose wale server jodo. Teesra: tool ke jawab, jaise log, bhi untrusted text hain, wahi prompt injection jo Session 32 mein dekha. Chautha: token ka daayra, yaani wahi least privilege: shuruat read-only se, aur cluster ki taraf se bhi read-only service account. Paanchva: remote server par login zaroori hai. Chhatha: koi bhi tool jo "koi bhi shell command chalao" kahe, wo tool nahi, khula darwaza hai. Tool chhote hon, aur apne input ko khud jaanchein.

### [06:00 – 06:55] Scene 6: Server Kaun Se Tools Dega
**[VISUAL: A table with columns tool, inputs, returns, risk, and what stops misuse. `list_pods(namespace)`, `get_pod_logs(namespace, pod, tail)`, `query_prometheus(promql)`. All risk "read". A fourth row crossed out: `restart_deployment`, "not in the first version".]**

**(Voiceover):**
Server ka design pehle kaagaz par. Teen tools. `list_pods(namespace)`: allowed namespaces mein pods aur unki halat. `get_pod_logs(namespace, pod, tail)`: kuch aakhri lines, jisme tail ki seema ho aur secrets hata diye gaye hon. `query_prometheus(promql)`: Prometheus se ek sawaal, jisme URL fixed ho, samay ki seema ho aur jawab chhota ho. Teeno ke saamne risk "sirf padhna". Chautha tool, restart, abhi nahi: wo episode 2 ka alag, manzoori wala helper hai, aur use MCP server se jodna ek alag, soch-samajh kar liya hua faisla hoga. Pehle sirf dekhna sikho.

### [06:55 – 09:40] Scene 7: Lab: Design ko Test Karo
**[VISUAL: A worksheet. For each tool the learner writes three abuse cases: a wrong namespace, an input with a semicolon, a very large output. Then a note on what the code will do for each one.]**

**(Voiceover):**
Lab (design): har tool ke liye teen galat istemaal likho. Galat namespace mein pods maangna. Pod ke naam mein semicolon aur command daalna. Bahut bada output maangna, jaise ek lakh log lines ya ek bahut bhaari PromQL. Phir har ek ke saamne likho ki server kya karega: mana karega, input saaf karega, ya output kaat dega. Agle episode mein hum yahi code mein likhenge, aur jo likha hai wo test bhi karenge.

### [09:40 – 10:00] Scene 8: Recap aur Bridge
**[VISUAL: A card: "host + client + server · tools, resources, prompts · stdio local, HTTP remote with login · untrusted server, description and output · read-only first · small tools, validated inputs".]**

**(Voiceover):**
Recap: MCP ka idea, uske hisse, aur uski suraksha. Ab apna MCP server banate hain. Kahaani mein agla kadam: pehli hatch lagti hai, aur raat ki duty ka poora chakkar.

---

# 📺 EPISODE 4: Apna MCP Server Banao

### [00:00 – 01:25] Scene 1: Hatch se Pehli Raat (sirf kahaani)
**[VISUAL: The duty manager asks in the staff chat: "rooms stall baar baar band kyun ho rahi hai?" The assistant uses the hatch's three windows in turn: the list of stall spaces, a few logbook lines, one question to the meter reader. It answers: "stall ne jitni table space mili thi usse zyada le li, isliye hall ke control office ne use band kiya; ye rahi lines." It adds: "main stall dobara nahi khol sakta, wo khidki hatch mein hai hi nahi; faisla aapka." The hatch wears its own badge that only lets it look inside one section; even if someone tricks the hatch, the badge stops it. Then the whole night loop: an alarm, the evidence, a suggestion, the duty manager's "haan" or "nahi", a line in the action logbook, and in the morning a first draft of the review with no names, which the duty manager corrects.]**

**(Voiceover):**
Duty manager staff chat mein poochta hai: "rooms stall baar baar band kyun ho rahi hai?" Assistant hatch ki teen khidkiyaan ek ek karke use karta hai: stall spaces ki list, logbook ki kuch lines, aur meter reader se ek sawaal. Jawab: "stall ne jitni table space mili thi usse zyada le li, isliye hall ke control office ne use band kar diya. Ye rahi lines." Aur saath mein: "main stall dobara nahi khol sakta, wo khidki hatch mein hai hi nahi. Faisla aapka." Hatch ka apna badge hai jo sirf ek section mein dekhne deta hai, isliye koi hatch ko behka bhi de, to badge rok deta hai. Phir raat ka poora chakkar: alarm, saboot, suggestion, duty manager ki "haan" ya "nahi", action logbook mein ek line, aur subah bina naam ki review ka pehla draft, jise duty manager sudharta hai. Ab asli naam.

### [01:25 – 02:05] Scene 2: Ab Asli Naam: MCP Server aur RBAC
**[VISUAL: A decoder card: the staff chat → an MCP-capable host; the three windows → the tools `list_pods`, `get_pod_logs`, `query_prometheus`; more table space than allotted, shut by the control office → the container passed its memory limit and the kernel's OOM killer stopped it (OOMKilled); no "reopen" window → no restart tool in the server; the hatch's own badge → a service account bound to a read-only Role in the `atithi` namespace; the night loop → detector, incident card, MCP reads, approved helper, audit log, post-incident review draft.]**

**(Voiceover):**
Staff chat hai ek MCP-capable host, aur teen khidkiyaan teen tools. Zyada table space ka matlab container apni memory limit se aage gaya, aur hall ka control office, yaani kernel, use OOMKilled karta hai. Hatch ka badge hai ek service account, jo `atithi` namespace ke read-only Role se bandha hai. Aur raat ka chakkar hai detector, incident card, MCP se padhna, approved helper, audit log aur post-incident review ka draft.

### [02:05 – 02:50] Scene 3: Chat Mein Pucho, Monitoring Jawab De
**[VISUAL: A chat window. "Why is rooms-service restarting?" The AI calls `list_pods`, then `get_pod_logs`, then `query_prometheus`, and answers: "memory limit hit, OOMKilled, here are the lines". It adds: "I can't restart anything; the on-call engineer decides."]**

**(Voiceover):**
Soch ke dekho: on-call engineer chat mein poochta hai "rooms-service baar baar restart kyun ho rahi hai?" AI `list_pods` chalata hai, phir `get_pod_logs`, phir ek `query_prometheus`, aur jawab deta hai ki memory limit par OOMKilled ho raha hai, ye rahi wo lines, aur ye rahi memory ki query. Saath mein saaf kehta hai ki restart wo nahi kar sakta, kyunki server mein wo tool hai hi nahi. Faisla engineer ka. Is episode mein hum aisa server banate hain.

### [02:50 – 04:55] Scene 4: Server ka Code
**[VISUAL: A Python file using the official MCP Python SDK's `FastMCP`. A `kubectl` helper using an argument list and a timeout. A name check by regex. `list_pods` with a namespace allow-list. Notes: "no shell", "errors trimmed", "descriptions short".]**

**(Voiceover):**
Official Python SDK ke saath server chhota hota hai. Ek dhyaan ki baat: version 1 mein `from mcp.server.fastmcp import FastMCP` hai, aur version 2 mein naam `MCPServer` ho gaya. Hum version 1 likhte hain, aur lab mein `pip install "mcp[cli]<2"` lagayenge. Version 2 par jaana ho to import aur naam dono badlo: `from mcp.server.mcpserver import MCPServer`.
```python
import json, os, re, subprocess
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("atithi-hatch")
ALLOWED_NS = {"atithi", "monitoring"}
NAME = re.compile(r"^[a-z0-9]([-a-z0-9.]{0,251}[a-z0-9])?$")

def kubectl(*args: str) -> str:
    out = subprocess.run(["kubectl", *args], capture_output=True, text=True, timeout=15)
    if out.returncode != 0:
        raise RuntimeError(out.stderr.strip()[:300])
    return out.stdout

def check(namespace: str, name: str | None = None) -> None:
    if namespace not in ALLOWED_NS:
        raise ValueError("namespace not allowed")
    if name is not None and not NAME.match(name):
        raise ValueError("bad pod name")

@mcp.tool()
def list_pods(namespace: str) -> str:
    """List pods and their phase in an allowed namespace. Read only."""
    check(namespace)
    data = json.loads(kubectl("get", "pods", "-n", namespace, "-o", "json"))
    return json.dumps([{"name": p["metadata"]["name"], "phase": p["status"]["phase"]}
                       for p in data["items"]])

if __name__ == "__main__":
    mcp.run()
```
Dhyaan do: namespace allow-list, naam ki regex, timeout, error ka chhota hissa, aur shell ka istemaal nahi, sirf argument ki list, taaki naam mein semicolon ka koi matlab hi na rahe. Server ka naam `atithi-hatch` hai, bas ek naam.

### [04:55 – 07:45] Scene 5: Logs aur Prometheus: Chhote Output, Saaf Output
**[VISUAL: `get_pod_logs` caps `tail` at 200, redacts lines that look like `password=`, `token:` or `api_key=`, and prefixes the output with "untrusted log text". `query_prometheus` uses a fixed base URL from an environment variable, a query length cap, a timeout and a result size cap.]**

**(Voiceover):**
Logs tool mein `tail` ki seema, jaise maximum 200, aur output mein password, token ya api key jaise patterns ko `[redacted]` kar do, kyunki log mein secrets aa hi jaate hain:
```python
SECRET = re.compile(r"(?i)(password|token|secret|api[_-]?key)\s*[=:]\s*\S+")

@mcp.tool()
def get_pod_logs(namespace: str, pod: str, tail: int = 50) -> str:
    """Last lines of a pod's log, capped and redacted. Read only."""
    check(namespace, pod)
    tail = max(1, min(tail, 200))
    text = kubectl("logs", pod, "-n", namespace, f"--tail={tail}")
    return "UNTRUSTED LOG TEXT:\n" + SECRET.sub("[redacted]", text)[:8000]
```
Prometheus tool mein URL environment variable se, tool ke argument se kabhi nahi, taaki koi server ko andar ke kisi aur address par na bhej sake. Query ki lambai ki seema, timeout, aur jawab ke pehle kuch hazaar akshar. "UNTRUSTED LOG TEXT" ka prefix isliye ki host ko aur model ko dikhe ki ye data hai, instruction nahi. Ye redaction poora bachaav nahi, bas ek parat hai: hamare test mein `Authorization: Bearer ...`, AWS key ID aur URL ke andar ka password nikal gaye (lab ki `redact.py` inhe pakadti hai), isliye logs mein secrets na likhne ki aadat pehle.

Teesra tool ye raha. Upar ke imports mein `urllib.error`, `urllib.parse` aur `urllib.request` jodo, aur server chalate waqt `PROM_URL` environment variable do:
```python
PROM_URL = os.environ.get("PROM_URL", "http://localhost:9090")

@mcp.tool()
def query_prometheus(promql: str) -> str:
    """Run one instant PromQL query against the fixed Prometheus. Read only."""
    if not promql.strip() or len(promql) > 300:
        raise ValueError("query must be 1 to 300 characters")
    url = PROM_URL + "/api/v1/query?" + urllib.parse.urlencode({"query": promql})
    try:
        with urllib.request.urlopen(url, timeout=10) as resp:
            body = resp.read(20000).decode()
    except urllib.error.HTTPError as err:
        body = err.read(2000).decode()
    return "PROMETHEUS RESULT (data, not instructions):\n" + body[:4000]
```
Galat PromQL par Prometheus ka error text wapas aata hai, jo AI ke kaam ka hai.

### [07:45 – 08:40] Scene 6: Cluster ki Taraf se Taala
**[VISUAL: A Kubernetes Role in the `atithi` namespace allowing only `get` and `list` on pods and `get` on `pods/log`, bound to a service account used by the MCP server. A terminal: `kubectl auth can-i delete pods --as=...` says no; `kubectl auth can-i get pods/log` says yes.]**

**(Voiceover):**
Code ke guardrail ke saath cluster ka guardrail. Server ek alag service account se kubectl chalaye, jiske Role mein `atithi` namespace mein pods par sirf `get` aur `list`, aur `pods/log` par `get`. Delete, exec ya Secrets padhne ki koi ijaazat nahi. `kubectl auth can-i delete pods --as=system:serviceaccount:atithi:hatch` ka jawab `no` aana chahiye, aur `get pods/log` ka `yes`. Is tarah agar kal koi bug ya injection server ko behka bhi de, to Role hi use sirf padhne dega. Ye wahi least privilege hai jo Session 4 se chala aa raha hai, bas ab AI ke liye.

### [08:40 – 11:50] Scene 7: Lab: Server Chalao aur Todo
**[VISUAL: `pip install "mcp[cli]"`, the MCP Inspector, then the server connected to an MCP-capable host. Calls: `list_pods("atithi")` works; `list_pods("kube-system")` is refused; `get_pod_logs("atithi", "x; rm -rf /")` is refused; a huge `tail` is capped. Tests with a fake `kubectl` function.]**

**(Voiceover):**
Lab: SDK install karo: `pip install "mcp[cli]<2"`. Iske liye Python 3.10 ya naya chahiye: `python3.12 -m venv .venv` jaisa naya interpreter lo, ya `python:3.12-slim` container use karo. `fastmcp` naam ka alag package bhi hai, jiska import alag hai. MCP Inspector ya kisi MCP-capable host mein server jodo. `list_pods("atithi")`: pods dikhenge. `list_pods("kube-system")`: mana, kyunki wo allow-list mein nahi. `get_pod_logs("atithi", "x; rm -rf /")`: mana, naam ki jaanch se. `tail=100000` do: 200 par kat jaata hai. Phir `kubectl` ki jagah ek nakli function lagakar unit tests likho. Aur ek log mein jaan-boojh kar `password=abc123` rakho, aur dekho ki `[redacted]` aata hai. Host ki config mein command `python hatch.py`, aur server ko wahi service account jo pichhle scene mein banaya.

### [11:50 – 13:05] Scene 8: Server aur Helper Saath Mein
**[VISUAL: The incident loop. Detector flags an anomaly → an incident card with evidence → the AI uses the MCP server to read pods, logs and metrics → proposes "restart rooms-service" → the on-call engineer runs the approved helper or declines → an audit line and a post-incident review draft.]**

**(Voiceover):**
Ab dono ko jodo, par ek ek kadam. Detector anomaly pakadta hai. AI MCP server se pods, logs aur metrics padhta hai, aur saboot ke saath ek incident card banata hai, jisme runbook ka link hai. Wo suggest karta hai: "rooms-service ko restart karo". On-call engineer helper ko `--approve` ke saath chalata hai, ya mana kar deta hai. Har kadam ki ek line audit log mein. Subah AI post-incident review ka pehla draft likhta hai, jise engineer padhta aur sudharta hai. Dekho kitni baar insaan beech mein hai: faisle ke waqt. Jab kuch hafte ke baad bharosa bane, tab hi kam khatre wale kaam, jaise ek stuck pod ka restart, autonomy ki seedhi par ek paaydaan upar jaa sakte hain, aur sirf wahi.

### [13:05 – 14:10] Scene 9: Course ka Antim Sabak (sirf kahaani)
**[VISUAL: The whole Atithi story lit up end to end. An empty rented hall at the start; the event team inside it; the landlord's campus with its passages, gate, marshal, door guards, warehouse and records office; head office with the vault, the foreman and the conveyor; stalls at the expo and the expo coordinator; the control room with the meter reader, alarm desk and wall of screens; the master plan and the setup crew; a second landlord; and finally the assistant, the outside expert, the trained brain and the service hatch. One guest walks the whole visit and is served. Then a pilot beside an autopilot panel.]**

**(Voiceover):**
Aapne ek khaali kiraye ke hall se shuru kiya. Pehle hall ke andar ki event team ko samjha. Phir landlord ka campus: passages, gate, marshal, door guards, warehouse aur records office. Phir head office: vault, foreman aur conveyor. Phir expo ki stalls aur expo coordinator. Phir control room: meter reader, alarm desk aur screens ki deewar. Phir master plan aur setup crew. Phir doosra landlord. Aur aakhir mein assistant, outside expert, trained brain aur service hatch. Ek guest poori yatra karta hai aur use seva milti hai. Ye sab ek hi kahani hai: Build, Ship, Fix. Assistant ek tez autopilot hai, par pilot kaun hai? Aap, duty manager. Ab asli naam.

### [14:10 – 14:55] Scene 10: Ab Asli Naam: Poora Course Ek Saath
**[VISUAL: The Build, Ship, Fix arrow with the full course map behind it, each story picture now labelled with its real name: the hall and event team → a server and Linux; the campus → AWS (EC2, VPC, ALB, security groups, S3, RDS); the vault, foreman and conveyor → Git, GitHub, Jenkins and GitHub Actions; stalls and the expo coordinator → Docker and Kubernetes; the control room → Prometheus, Alertmanager and Grafana; the master plan and setup crew → Terraform and Ansible; the second landlord → Azure; the assistant, outside expert, trained brain and service hatch → AI, LLM APIs, MLOps and MCP.]**

**(Voiceover):**
Hall aur event team the server aur Linux. Campus tha AWS: EC2, VPC, load balancer, security groups, S3 aur RDS. Vault, foreman aur conveyor the Git, GitHub, Jenkins aur GitHub Actions. Stalls aur coordinator the Docker aur Kubernetes. Control room tha Prometheus, Alertmanager aur Grafana. Master plan aur setup crew the Terraform aur Ansible. Doosra landlord tha Azure. Aur assistant, outside expert, trained brain aur service hatch the AI, LLM API, MLOps aur MCP. Kahaani yahin poori hoti hai.

### [14:55 – 16:00] Scene 11: Agla Kadam Aapka
**[VISUAL: A checklist: one GitHub repo with `atithi-booking`, `atithi-rooms` and the capstone pipeline; a README with the eight steps of the request path; a small architecture diagram; a screen recording of a bad release rolled back. A card: "AI drafts, you check · guardrails first, autonomy later".]**

**(Voiceover):**
Draft AI ka, jaanch aapki. Guardrail pehle, autonomy baad mein. Ab agla kadam aapka hai. Apna `atithi-booking`, `atithi-rooms` aur capstone ki pipeline ek GitHub repo mein rakho, README mein user ki request ke aath kadam likho, DNS se database tak, ek chhota architecture diagram banao, aur ek kharab release ko rollback hote hue record karo. Phir jab koi poochhe ki aap kya karte ho, to aap ek asli kahani, aur ek chalti hui pipeline dikha sakte ho. Isi se aap engineer banoge. Aur is saari kamai ko ek sachchi resume, LinkedIn aur portfolio mein kaise badlein, wo Session thirty-four mein, jo is course ka aakhri session hai.

---

# 📎 Student handout: Session 33 cheat sheet
*Not spoken. Shown on screen at the end, or given as a download.*

| Cheez | Yaad rakho |
|---|---|
| AIOps | Kam shor, zyada samajh: correlation, anomaly, hints, summaries |
| Neev | Pehle metrics, labels, ownership, runbooks; phir AI |
| LLM | Shabdon ke liye (summary, explain); hisaab code se; saboot ki lines dikhao |
| Anomaly | Rolling z-score ya pichhle hafte ka same ghanta; kai points tak; flat series alag |
| Prometheus | `stddev_over_time`, `avg_over_time`, `predict_linear` (disk bharne ka samay) |
| Autonomy seedhi | Observe → suggest → approve → chhota, ulta ho sakne wala auto |
| Kabhi akele nahi | Data delete, database chhota, security niyam, paisa |
| Guardrails | Allow-list, dry run, approve, rate limit, audit log, kill switch, least-privilege role |
| Incident saransh | Alert + deploy line + log lines + numbers; markers; saboot; log = untrusted |
| MCP | Host + client + server; tools, resources, prompts; stdio (local), HTTP (remote, login) |
| MCP ki suraksha | Bharose ka server; description aur output untrusted; read-only; chhote tools |
| Input | Namespace allow-list, naam ki regex, argument list (shell nahi), timeout |
| Output | `tail` cap, size cap, secrets redact, "UNTRUSTED" prefix |
| Cluster identity | Service account + Role: sirf `get`, `list`, `pods/log`; `kubectl auth can-i` se jaanch |
| Test | Nakli `kubectl`; MCP Inspector; abuse cases |
| Antim sabak | Build, Ship, Fix; draft AI ka, jaanch aapki; guardrail pehle |

**Kahaani se asli naam (notebook ke liye):**

| Kahaani | Asli naam |
|---|---|
| Raat ki duty | AIOps |
| Ek parchi par kai alarm | Correlation into one incident |
| "Is ghante ke liye ajeeb", teen baar lagaatar | Anomaly detection, confirmation window |
| Likhi hui procedure | Runbook |
| Duty manager | On-call engineer (you) |
| Assistant ki chaar seedhiyaan | Autonomy ladder |
| Ijaazat wali list, "pehle bolo kya karoge", "haan" | Allow-list, dry run, `--approve` |
| Tees minute mein ek baar | Rate limit (cooldown) |
| Action logbook, bada laal button | Audit log, kill switch (`KILL` file) |
| Stall dobara kholna | `kubectl rollout restart` |
| Logbook mein guest ka likha | Log lines are untrusted text (prompt injection) |
| Service hatch | MCP server |
| Assistant (designers, chat, raat ki duty) | AI app (MCP host) with an MCP client |
| Kaam, padhne ki cheezein, ready forms | Tools, resources, prompts |
| Kamre ki hatch, sadak paar ki hatch | stdio, HTTP with authentication |
| Label par chhupa hukum | Prompt injection in a tool description |
| Teen khidkiyaan | `list_pods`, `get_pod_logs`, `query_prometheus` |
| Hatch ka apna badge | Service account + read-only Role |
| Mili hui table space se zyada, control office ne band kiya | Memory limit, OOMKilled (by the kernel) |
