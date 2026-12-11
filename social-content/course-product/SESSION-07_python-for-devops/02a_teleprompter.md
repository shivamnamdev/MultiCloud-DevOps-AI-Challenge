# 🎙️ 02a: TELEPROMPTER / READ-ALOUD SCRIPT: SESSION-07_python-for-devops

*Extracted word-for-word from `02_script.md` by `tools/teleprompter/extract.py` (voiceover prose only; [VISUAL] directives, code fences and metadata removed; markdown stripped). If you edit spoken text, edit the script first, then re-run extraction. `teleprompter/` videos are built from this file.*

**Spoken words:** ~1,330 · **Episodes:** 4

---

# EPISODE 1: Bash se Python Tak

## Script Jise Koi Chhoona Nahi Chahta

Bash script do sau line ki ho gayi. JSON grep se padha ja raha hai, quotes ke andar quotes, aur upar likha hai "do not touch". API ka jawab thoda badla, script toot gayi, aur kisi ko samajh nahi aa raha kahan. Yahan se kaam Python ka hai.

## Kab Bash, Kab Python

Thumb rule: commands jodni hain, jaise log search ya folder backup, to bash. JSON ya YAML padhna hai, API call karni hai, data ko sambhalna hai, ya code test karna hai, to Python. Aur bilkul naye server par bootstrap ka kaam, jaise Python install karna, bash mein hi rehta hai. DevOps mein dono saath chalte hain.

## Virtual Environment aur pip

Har project ka alag virtual environment, taaki ek project ke packages doosre ko na todein. Ubuntu par pehle sudo apt install python3-venv lag sakta hai. activate ke baad which python dekho: path .venv ke andar hona chahiye. Bahar aane ke liye deactivate. Naye Ubuntu par bina venv ke pip install karoge to "externally-managed-environment" error aayega, kyunki system ke apne Python packages kharab ho sakte hain. pip freeze se versions ki list banti hai, aur doosri machine par pip install -r requirements.txt. .venv ko .gitignore mein daalo.

## Lab: Pehli Python Report

Lab. shutil.disk_usage se total aur used bytes milte hain, bina df ka text kaate. raise SystemExit message print karke exit code 1 deta hai. if pct > 90 ko if pct > 1 karo, chalao, aur echo $? dekho. Cron aur pipeline message nahi, yahi number padhte hain.

Is session ka ticket, ATITHI-007. Mrs. Mehta kehti hain: "Ye kaam ab Python mein ho, taaki doosre servers aur AWS par bhi chale. Aur galti ho to chupchap na nikal jaye." Done when: virtual environment alag ho, health checker UP aur do tarah ke DOWN dikhaye, report mein Owner tag ke bina wala instance flag ho, aur pytest mein do test pass hon. Ant mein handover note likhna: AWS ka kaam emulator par hua hai, asli account par nahi, ye gap likhna.

## Recap aur Bridge

Recap: kab bash kab Python, venv, requirements aur exit code. Ab wahi cheez jisme bash atakta hai: JSON, YAML aur API. Agle episode mein.

---

# EPISODE 2: Data Handling

## API Ka Jawab, Aur Aapko Ek Value Chahiye

API ne sau line ka JSON bheja, aur aapko usme se ek value chahiye. grep aaj chal jaayega, kal format badla to nahi. AWS aur GitHub JSON bolte hain; Kubernetes aur CI ki files YAML hoti hain. Inhe data ki tarah padhna seekhte hain.

## JSON aur YAML

json Python ke saath aata hai: load file se dictionary, dumps dictionary se text. YAML ke liye pyyaml, aur hamesha safe_load. Neeche ka output isi ki wajah hai. Ek YAML file mein Python ka tag likha tha. safe_load ne mana kar diya. UnsafeLoader ne use sach mein chala diya aur current folder print ho gaya. Wahan koi khatarnaak command bhi ho sakti thi. YAML mein structure spaces se banta hai, tab se nahi.

## requests se API Call

requests.get mein timeout hamesha do. Humne ek jaan boojh kar slow server call kiya: 2 second par ReadTimeout. Bina timeout ke script jawab ka intezaar hi karti reh sakti hai. 404 par get khud error nahi deta; raise_for_status() deta hai. resp.json() jawab ko dictionary banata hai. Codes: 200 theek, 401 pehchaan nahi, 404 mila nahi, 429 bahut zyada requests, 500 server ki galti. Token kabhi code mein nahi: os.environ["TOKEN"], aur .env Git se bahar.

## Files aur Folders: with aur pathlib

File likhni ho to with open(...) as f:; block khatam hote hi file band, error aaye tab bhi. Paths ke liye pathlib: glob("*.log") saari log files, read_text() content, st_size size, aur Path.home() / "atithi-booking" se path jodo. Upar ke chaar line wahi kaam karte hain jo bash mein for aur grep karte, par result list mein hai, aage use karne ke liye.

## Lab: Booking Site ka Health Checker

Lab. Poora script lab_files mein hai. Chalao aur teeno lines ka farq padho. HTTPError: server mila, par usne error code diya, to application ya path dekho. ConnectionError: server tak pahunche hi nahi, to DNS, network ya firewall dekho. Ping sirf itna batata tha ki machine zinda hai; ye batata hai ki website jawab de rahi hai. Asli site aane par sirf services.yaml mein URL badalna hai.

## Recap aur Bridge

Recap: JSON, YAML, requests aur files. Ab API call AWS ko: console ke bina, Python se. Agle episode mein boto3.

---

# EPISODE 3: boto3

## Pachaas Instances, Kiska Kaun Sa?

Account mein pachaas instances hain, bill badh raha hai, aur kisi ko nahi pata kaun sa kiska hai. Console mein ek ek khologe to ghante lagenge aur kuch chhoot jaayega. Python se yahi ek loop hai.

## boto3, Credentials aur Client

boto3 AWS ka Python SDK hai, aur boto3.client("ec2") ke methods API calls hain. Pehli baar aksar ye do errors milte hain: region nahi diya, ya credentials nahi mile. aws configure dono set karta hai. boto3 credentials ek kram mein dhoondhta hai: environment variables, phir ~/.aws/credentials, aur EC2 par chal rahe ho to instance ka IAM role. Humne dekha: environment variable file par bhaari padta hai. Keys kabhi code ya Git mein nahi. Aur lab ke liye sirf padhne wale haq ka IAM user.

## Instances ki List, Tags aur Pagination

describe_instances ka jawab nested hai: Reservations ke andar Instances. Tags list ke roop mein aate hain, Key aur Value. Filter se sirf Env=dev wale maango. Aur bade account mein jawab ek page mein poora nahi aata. Paginator agle pages khud laata hai; bina uske report chupchap adhoori rehti hai.

## Kuch Badalna: DryRun aur Waiters

Dev instances raat ko band karke bill bachana hai. Pehle DryRun=True. Yahan ajeeb baat: sab theek ho to bhi error aata hai, code DryRunOperation, matlab "ye ho jaata", aur instance chalta rehta hai. UnauthorizedOperation aaye to aapko ijaazat nahi. Phir asli call. Instance turant band nahi hota, isliye waiter: jab tak state stopped na ho, script rukti hai. Ye hamara test emulator par tha; IAM wala inkaar asli account par hi dikhega.

## Lab: Bina Owner Tag ke Instances

Lab. Ye script sirf padhti hai, kuch badalti nahi. Tags ko dictionary banaya, aur jisme Owner nahi, us par nishaan. Humne emulator mein teen instances banaye the, nishaan sirf bina Owner wale par aaya. Khaali account mein kuch print nahi hoga, wo error nahi. Emulator use karo to baad mein unset AWS_ENDPOINT_URL.

## Recap aur Bridge

Recap: client, credentials, pagination, DryRun aur waiter. Ab maan lo ye script raat ko cron se chalti hai aur network ek pal ke liye toot jaata hai. Tab? Agle episode mein.

---

# EPISODE 4: Bharosemand Automation

## Hafte Bhar Chupchap Fail

Pehle din ek ConnectionError aaya. Kisi ne nahi dekha. Saatve din pata chala ki hafte bhar kaam hua hi nahi. Bharosemand script teen kaam karti hai: galti pakadti hai, log likhti hai, aur sahi exit code deti hai.

## try/except aur Retry

Wahi galti pakdo jiska ilaaj aapko pata hai, jaise ConnectionError, requests.RequestException ya boto3 ka ClientError. Khaali except: mat likho; humare test mein usne ek typo wali galti bhi nigal li. Temporary dikkat par retry with backoff: 1 second, phir 2, phir 4. Aakhri koshish bhi fail ho to error ko bahar jaane do. Chhupana nahi. else tab chalta hai jab error nahi aaya, finally har haal mein.

## logging, argparse aur subprocess

print ki jagah logging: time, level aur message. Log error stream mein jaata hai, to asli output alag pipe ho sakta hai. Settings code mein nahi, argparse se. Shell command chalani ho to subprocess.run list ke saath, aur returncode dekho; systemctl 0 ke alawa alag alag number deta hai, to == 0 hi test karo. Aakhri teen lines dhyaan se: shell=True ke saath user ka text jodne par doosri command bhi chal gayi. List wale tareeke mein wahi text sirf text raha.

## Lab: Disk Report Tool

Lab. Poora check.py lab_files mein hai. Limit 99 par pass, exit 0. Limit 1 aur --json par fail, exit 1. 2>/dev/null ne log hata diya aur jq ko saaf JSON mila. Aakhir mein if __name__ == "__main__": zaroor rakho. Uske bina from check import is_ok karte hi poori script chal padti hai, aur pytest argument error par gir jaata hai.

## Apne Code ka Test: pytest

Faisle wala logic chhote function mein rakha, isliye test aasaan hai. pip install pytest, pytest, do pass. Ab koi < ko galti se ulta kar de to test turant fail hoga. Aage Jenkins pipeline mein yahi tests har badlaav par chalenge.

## Recap aur Bridge

Recap: galti pakdo, retry samajhdaari se, log likho, sahi exit code do, aur logic ko test karo. Ab tak hum ek server ke andar the. Agle session mein AWS, aur cloud par aapka pehla server: EC2.
