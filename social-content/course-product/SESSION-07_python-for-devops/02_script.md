# ✍️ 02: SCRIPT — SESSION-07: Python for DevOps
### *DevOps with AI: Build, Ship, Fix — Original Hinglish Script (Faceless Production Edition)*
*Rules (technical-first, 2026-12-11): open each episode on a real problem; problem → command or code → read the output → next step; hands-on lab in every episode; binge bridge. No story or decoder scenes, no analogy beside code. Outputs come from the tested runs recorded in `03_lab_guide.md` (Ubuntu practice container; boto3 against the `moto` emulator, not a real AWS account; long lines trimmed). Assumes basics from the "Think in Python" course.*

## 🎯 Production Metadata
- **Script ID:** `DEVOPS-S07`
- **Focus:** Why Python after Bash, virtual environments and pip, JSON and YAML, HTTP and APIs with `requests`, `boto3` for AWS, error handling, retry, logging, `argparse`, exit codes, `subprocess`, pytest
- **Lab project:** health checks for the Atithi booking website. Episode 2 needs no cloud account. Episode 3 needs an AWS account and an IAM user with read-only access (or the `moto` emulator from the lab guide), so students who have not reached Sessions 08 and 09 watch it first and run the lab after those sessions.
- **Episodes:**
  - Episode 1: Bash se Python Tak: Bash vs Python, venv aur pip
  - Episode 2: Data Handling: JSON, YAML, files aur requests
  - Episode 3: boto3: Python se AWS
  - Episode 4: Bharosemand Automation: Errors, Retry, Logging aur ek Report Tool

---

# 📺 EPISODE 1: Bash se Python Tak

### [00:00 – 00:25] Scene 1: Script Jise Koi Chhoona Nahi Chahta
**[VISUAL: A long bash script: nested quotes, `awk`, `sed`, and JSON being parsed with `grep`. A comment: "# DO NOT TOUCH".]**

**(Voiceover):**
Bash script do sau line ki ho gayi. JSON `grep` se padha ja raha hai, quotes ke andar quotes, aur upar likha hai "do not touch". API ka jawab thoda badla, script toot gayi, aur kisi ko samajh nahi aa raha kahan. Yahan se kaam Python ka hai.

### [00:25 – 00:55] Scene 2: Kab Bash, Kab Python
**[VISUAL: Decision list. "Kuch commands jodni hain" → Bash. "JSON, API, data structures, tests" → Python. "Naye server par kuch bhi installed nahi" → Bash.]**

**(Voiceover):**
Thumb rule: commands jodni hain, jaise log search ya folder backup, to bash. JSON ya YAML padhna hai, API call karni hai, data ko sambhalna hai, ya code test karna hai, to Python. Aur bilkul naye server par bootstrap ka kaam, jaise Python install karna, bash mein hi rehta hai. DevOps mein dono saath chalte hain.

### [00:55 – 01:40] Scene 3: Virtual Environment aur pip
**[VISUAL: Terminal; the prompt gains `(.venv)`.]**
```text
$ python3 -m venv .venv
$ source .venv/bin/activate
(.venv)$ which python
.../.venv/bin/python
(.venv)$ pip install requests boto3 pyyaml
(.venv)$ pip freeze > requirements.txt
```

**(Voiceover):**
Har project ka alag virtual environment, taaki ek project ke packages doosre ko na todein. Ubuntu par pehle `sudo apt install python3-venv` lag sakta hai. `activate` ke baad `which python` dekho: path `.venv` ke andar hona chahiye. Bahar aane ke liye `deactivate`. Naye Ubuntu par bina venv ke `pip install` karoge to "externally-managed-environment" error aayega, kyunki system ke apne Python packages kharab ho sakte hain. `pip freeze` se versions ki list banti hai, aur doosri machine par `pip install -r requirements.txt`. `.venv` ko `.gitignore` mein daalo.

### [01:40 – 04:10] Scene 4: Lab: Pehli Python Report
**[VISUAL: `sysinfo.py`, then real output with the limit set normally and then to 1.]**
```python
import platform
import shutil

total, used, free = shutil.disk_usage("/")
pct = used / total * 100
print(f"Host: {platform.node()}  OS: {platform.system()}")
print(f"Disk used: {pct:.1f}%")
if pct > 90:
    raise SystemExit("FAIL: disk almost full")
```
```text
$ python sysinfo.py ; echo exit=$?
Host: atithi-web1  OS: Linux
Disk used: 5.9%
exit=0
# limit 1 kar ke:
FAIL: disk almost full
exit=1
```

**(Voiceover):**
Lab. `shutil.disk_usage` se total aur used bytes milte hain, bina `df` ka text kaate. `raise SystemExit` message print karke exit code 1 deta hai. `if pct > 90` ko `if pct > 1` karo, chalao, aur `echo $?` dekho. Cron aur pipeline message nahi, yahi number padhte hain.

Is session ka ticket, ATITHI-007. Mrs. Mehta kehti hain: "Ye kaam ab Python mein ho, taaki doosre servers aur AWS par bhi chale. Aur galti ho to chupchap na nikal jaye." Done when: virtual environment alag ho, health checker UP aur do tarah ke DOWN dikhaye, report mein Owner tag ke bina wala instance flag ho, aur pytest mein do test pass hon. Ant mein handover note likhna: AWS ka kaam emulator par hua hai, asli account par nahi, ye gap likhna.

### [04:10 – 04:25] Scene 5: Recap aur Bridge
**[VISUAL: A card: "bash = commands jodna · Python = data aur logic · venv · requirements.txt · exit code". Then a JSON API reply.]**

**(Voiceover):**
Recap: kab bash kab Python, venv, requirements aur exit code. Ab wahi cheez jisme bash atakta hai: JSON, YAML aur API. Agle episode mein.

---

# 📺 EPISODE 2: Data Handling

### [00:00 – 00:25] Scene 1: API Ka Jawab, Aur Aapko Ek Value Chahiye
**[VISUAL: A deeply nested JSON reply; one field highlighted.]**

**(Voiceover):**
API ne sau line ka JSON bheja, aur aapko usme se ek value chahiye. `grep` aaj chal jaayega, kal format badla to nahi. AWS aur GitHub JSON bolte hain; Kubernetes aur CI ki files YAML hoti hain. Inhe data ki tarah padhna seekhte hain.

### [00:25 – 01:05] Scene 2: JSON aur YAML
**[VISUAL: JSON and the same data as YAML; then real output.]**
```python
data = json.load(f)
json.dumps(data, indent=2)
cfg = yaml.safe_load(text)
```
```text
yaml.load without a Loader: load() missing 1 required positional argument: 'Loader'
safe_load refused: ConstructorError
yaml.load(UnsafeLoader): /home/ubuntu
```

**(Voiceover):**
`json` Python ke saath aata hai: `load` file se dictionary, `dumps` dictionary se text. YAML ke liye `pyyaml`, aur hamesha `safe_load`. Neeche ka output isi ki wajah hai. Ek YAML file mein Python ka tag likha tha. `safe_load` ne mana kar diya. `UnsafeLoader` ne use sach mein chala diya aur current folder print ho gaya. Wahan koi khatarnaak command bhi ho sakti thi. YAML mein structure spaces se banta hai, tab se nahi.

### [01:05 – 01:45] Scene 3: requests se API Call
**[VISUAL: Code and real results; a status code card.]**
```text
requests.get(url, timeout=2)    ReadTimeout after 2.0s
status 404
raise_for_status: 404 Client Error: Not Found for url: https://example.com/mis...
```

**(Voiceover):**
`requests.get` mein `timeout` hamesha do. Humne ek jaan boojh kar slow server call kiya: 2 second par `ReadTimeout`. Bina timeout ke script jawab ka intezaar hi karti reh sakti hai. 404 par `get` khud error nahi deta; `raise_for_status()` deta hai. `resp.json()` jawab ko dictionary banata hai. Codes: 200 theek, 401 pehchaan nahi, 404 mila nahi, 429 bahut zyada requests, 500 server ki galti. Token kabhi code mein nahi: `os.environ["TOKEN"]`, aur `.env` Git se bahar.

### [01:45 – 02:15] Scene 4: Files aur Folders: with aur pathlib
**[VISUAL: Code and real output.]**
```python
for p in sorted(Path("logs").glob("*.log")):
    errs = [l for l in p.read_text().splitlines() if "ERROR" in l]
    print(p.name, p.stat().st_size, "bytes", errs)
```
```text
a.log 19 bytes ['ERROR boom']
b.log 10 bytes []
```

**(Voiceover):**
File likhni ho to `with open(...) as f:`; block khatam hote hi file band, error aaye tab bhi. Paths ke liye `pathlib`: `glob("*.log")` saari log files, `read_text()` content, `st_size` size, aur `Path.home() / "atithi-booking"` se path jodo. Upar ke chaar line wahi kaam karte hain jo bash mein `for` aur `grep` karte, par result list mein hai, aage use karne ke liye.

### [02:15 – 04:45] Scene 5: Lab: Booking Site ka Health Checker
**[VISUAL: `services.yaml`, `health_checker.py`, real output.]**
```yaml
services:
  - name: booking-home
    url: https://example.com
  - name: booking-api
    url: https://example.com/missing
  - name: not-a-site
    url: https://this-site-does-not-exist.invalid
```
```python
for s in cfg["services"]:
    start = time.time()
    try:
        r = requests.get(s["url"], timeout=5)
        r.raise_for_status()
        print(f'UP   {s["name"]} {time.time() - start:.2f}s')
    except requests.RequestException as e:
        print(f'DOWN {s["name"]} {e.__class__.__name__}')
```
```text
UP   booking-home 0.06s
DOWN booking-api HTTPError
DOWN not-a-site ConnectionError
```

**(Voiceover):**
Lab. Poora script `lab_files` mein hai. Chalao aur teeno lines ka farq padho. `HTTPError`: server mila, par usne error code diya, to application ya path dekho. `ConnectionError`: server tak pahunche hi nahi, to DNS, network ya firewall dekho. Ping sirf itna batata tha ki machine zinda hai; ye batata hai ki website jawab de rahi hai. Asli site aane par sirf `services.yaml` mein URL badalna hai.

### [04:45 – 04:55] Scene 6: Recap aur Bridge
**[VISUAL: A card: "json · yaml.safe_load · timeout · raise_for_status · env vars · pathlib". Then the AWS console with a long list of instances.]**

**(Voiceover):**
Recap: JSON, YAML, requests aur files. Ab API call AWS ko: console ke bina, Python se. Agle episode mein boto3.

---

# 📺 EPISODE 3: boto3

### [00:00 – 00:20] Scene 1: Pachaas Instances, Kiska Kaun Sa?
**[VISUAL: AWS console, a long instance list, many with no name and no tags. A bill line growing.]**

**(Voiceover):**
Account mein pachaas instances hain, bill badh raha hai, aur kisi ko nahi pata kaun sa kiska hai. Console mein ek ek khologe to ghante lagenge aur kuch chhoot jaayega. Python se yahi ek loop hai.

### [00:20 – 01:05] Scene 2: boto3, Credentials aur Client
**[VISUAL: Script → boto3 → credential search order → AWS API. Real errors.]**
```text
botocore.exceptions.NoRegionError: You must specify a region.
botocore.exceptions.NoCredentialsError: Unable to locate credentials
```

**(Voiceover):**
boto3 AWS ka Python SDK hai, aur `boto3.client("ec2")` ke methods API calls hain. Pehli baar aksar ye do errors milte hain: region nahi diya, ya credentials nahi mile. `aws configure` dono set karta hai. boto3 credentials ek kram mein dhoondhta hai: environment variables, phir `~/.aws/credentials`, aur EC2 par chal rahe ho to instance ka IAM role. Humne dekha: environment variable file par bhaari padta hai. Keys kabhi code ya Git mein nahi. Aur lab ke liye sirf padhne wale haq ka IAM user.

### [01:05 – 01:30] Scene 3: Instances ki List, Tags aur Pagination
**[VISUAL: The nested response: Reservations → Instances. A paginator snippet.]**
```python
ec2.get_paginator("describe_instances").paginate(
    Filters=[{"Name": "tag:Env", "Values": ["dev"]}])
```

**(Voiceover):**
`describe_instances` ka jawab nested hai: `Reservations` ke andar `Instances`. Tags list ke roop mein aate hain, `Key` aur `Value`. Filter se sirf `Env=dev` wale maango. Aur bade account mein jawab ek page mein poora nahi aata. Paginator agle pages khud laata hai; bina uske report chupchap adhoori rehti hai.

### [01:30 – 02:10] Scene 4: Kuch Badalna: DryRun aur Waiters
**[VISUAL: Code and results from the emulator.]**
```python
ec2.stop_instances(InstanceIds=[iid], DryRun=True)   # ClientError: DryRunOperation
ec2.stop_instances(InstanceIds=[iid])
ec2.get_waiter("instance_stopped").wait(InstanceIds=[iid])
```

**(Voiceover):**
Dev instances raat ko band karke bill bachana hai. Pehle `DryRun=True`. Yahan ajeeb baat: sab theek ho to bhi error aata hai, code `DryRunOperation`, matlab "ye ho jaata", aur instance chalta rehta hai. `UnauthorizedOperation` aaye to aapko ijaazat nahi. Phir asli call. Instance turant band nahi hota, isliye waiter: jab tak state `stopped` na ho, script rukti hai. Ye hamara test emulator par tha; IAM wala inkaar asli account par hi dikhega.

### [02:10 – 04:40] Scene 5: Lab: Bina Owner Tag ke Instances
**[VISUAL: The script, then output with one flagged line.]**
```python
ec2 = boto3.client("ec2")
for page in ec2.get_paginator("describe_instances").paginate():
    for r in page["Reservations"]:
        for i in r["Instances"]:
            tags = {t["Key"]: t["Value"] for t in i.get("Tags", [])}
            flag = "" if "Owner" in tags else "  <- no Owner tag"
            print(i["InstanceId"], i["InstanceType"], i["State"]["Name"], tags.get("Name", "-"), flag)
```
```text
i-1d25...7c8 t3.small running web2   <- no Owner tag
```

**(Voiceover):**
Lab. Ye script sirf padhti hai, kuch badalti nahi. Tags ko dictionary banaya, aur jisme `Owner` nahi, us par nishaan. Humne emulator mein teen instances banaye the, nishaan sirf bina Owner wale par aaya. Khaali account mein kuch print nahi hoga, wo error nahi. Emulator use karo to baad mein `unset AWS_ENDPOINT_URL`.

### [04:40 – 04:55] Scene 6: Recap aur Bridge
**[VISUAL: A card: "client · credentials order · paginate · tags · DryRun · waiter · read-only first". Then a cron log with one error and silence after it.]**

**(Voiceover):**
Recap: client, credentials, pagination, DryRun aur waiter. Ab maan lo ye script raat ko cron se chalti hai aur network ek pal ke liye toot jaata hai. Tab? Agle episode mein.

---

# 📺 EPISODE 4: Bharosemand Automation

### [00:00 – 00:20] Scene 1: Hafte Bhar Chupchap Fail
**[VISUAL: A log with one `ConnectionError` on day 1; day 7: "no backup found".]**

**(Voiceover):**
Pehle din ek `ConnectionError` aaya. Kisi ne nahi dekha. Saatve din pata chala ki hafte bhar kaam hua hi nahi. Bharosemand script teen kaam karti hai: galti pakadti hai, log likhti hai, aur sahi exit code deti hai.

### [00:20 – 00:55] Scene 2: try/except aur Retry
**[VISUAL: A retry function; real output.]**
```text
WARNING attempt 1 failed (connection dropped), waiting 1s
WARNING attempt 2 failed (connection dropped), waiting 2s
answered after 3.0s and 3 calls
```

**(Voiceover):**
Wahi galti pakdo jiska ilaaj aapko pata hai, jaise `ConnectionError`, `requests.RequestException` ya boto3 ka `ClientError`. Khaali `except:` mat likho; humare test mein usne ek typo wali galti bhi nigal li. Temporary dikkat par retry with backoff: 1 second, phir 2, phir 4. Aakhri koshish bhi fail ho to error ko bahar jaane do. Chhupana nahi. `else` tab chalta hai jab error nahi aaya, `finally` har haal mein.

### [00:55 – 01:40] Scene 3: logging, argparse aur subprocess
**[VISUAL: Code and real results.]**
```python
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
r = subprocess.run(["systemctl", "is-active", "nginx"], capture_output=True, text=True)
```
```text
nginx: 0 'active'
missing service: 4 'inactive'
shell=True with joined text:   hello
                               INJECTED
list form, no shell:           hello; echo INJECTED
```

**(Voiceover):**
`print` ki jagah `logging`: time, level aur message. Log error stream mein jaata hai, to asli output alag pipe ho sakta hai. Settings code mein nahi, `argparse` se. Shell command chalani ho to `subprocess.run` list ke saath, aur `returncode` dekho; `systemctl` 0 ke alawa alag alag number deta hai, to `== 0` hi test karo. Aakhri teen lines dhyaan se: `shell=True` ke saath user ka text jodne par doosri command bhi chal gayi. List wale tareeke mein wahi text sirf text raha.

### [01:40 – 04:10] Scene 4: Lab: Disk Report Tool
**[VISUAL: `check.py` core part, then real runs.]**
```python
def is_ok(pct, limit):
    return pct < limit

p.add_argument("--threshold", type=int, default=90)
p.add_argument("--json", action="store_true")
...
sys.exit(0 if ok else 1)
```
```text
$ python check.py --path / --threshold 99 ; echo exit=$?
... INFO disk / used 5.9% (limit 99%)
exit=0
$ python check.py --threshold 1 --json 2>/dev/null | jq .
{ "path": "/", "used_percent": 5.9, "threshold": 1, "ok": false }
```

**(Voiceover):**
Lab. Poora `check.py` `lab_files` mein hai. Limit 99 par pass, exit 0. Limit 1 aur `--json` par fail, exit 1. `2>/dev/null` ne log hata diya aur `jq` ko saaf JSON mila. Aakhir mein `if __name__ == "__main__":` zaroor rakho. Uske bina `from check import is_ok` karte hi poori script chal padti hai, aur pytest argument error par gir jaata hai.

### [04:10 – 04:30] Scene 5: Apne Code ka Test: pytest
**[VISUAL: `test_check.py`, then the result.]**
```python
from check import is_ok

def test_pass():
    assert is_ok(50, 90)

def test_fail():
    assert not is_ok(95, 90)
```
```text
$ pytest
2 passed in 0.01s
```

**(Voiceover):**
Faisle wala logic chhote function mein rakha, isliye test aasaan hai. `pip install pytest`, `pytest`, do pass. Ab koi `<` ko galti se ulta kar de to test turant fail hoga. Aage Jenkins pipeline mein yahi tests har badlaav par chalenge.

### [04:30 – 04:50] Scene 6: Recap aur Bridge
**[VISUAL: A card: "specific except · backoff · logging · argparse · subprocess list · exit codes · pytest". Then the AWS console "Launch instance" button.]**

**(Voiceover):**
Recap: galti pakdo, retry samajhdaari se, log likho, sahi exit code do, aur logic ko test karo. Ab tak hum ek server ke andar the. Agle session mein AWS, aur cloud par aapka pehla server: EC2.

---

# 📎 Student handout: Session 07 cheat sheet
*Not spoken. Shown on screen at the end, or given as a download.*

| Kaam | Command ya code |
|---|---|
| Virtual environment | `python3 -m venv .venv`, `source .venv/bin/activate` |
| Install aur list | `pip install requests boto3 pyyaml`, `pip freeze > requirements.txt`, `pip install -r requirements.txt` |
| JSON | `json.load(f)`, `json.dumps(data, indent=2)` |
| YAML | `yaml.safe_load(text)` |
| HTTP call | `requests.get(url, timeout=5)`, `resp.raise_for_status()`, `resp.json()` |
| Secret padhna | `os.environ["TOKEN"]` |
| boto3 client | `boto3.client("ec2")`, setup: `aws configure` |
| Panne wala jawab | `client.get_paginator("describe_instances").paginate()` |
| Kuch badalne se pehle | `DryRun=True`, phir waiter |
| Sirf ye galti pakdo | `except requests.RequestException`, `except botocore.exceptions.ClientError` |
| Retry | 1 s, 2 s, 4 s ruk kar; limit ke baad galti uthao |
| Log | `logging.info / warning / error` |
| Command line options | `argparse`: `add_argument("--path")`, `type=int`, `action="store_true"` |
| Shell command | `subprocess.run([...], capture_output=True, text=True)`, `returncode == 0` |
| Exit code | `sys.exit(0)` theek, `sys.exit(1)` galti, `raise SystemExit("msg")` |
| Test | `pytest` |
