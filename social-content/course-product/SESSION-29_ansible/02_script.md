# ✍️ 02: SCRIPT — SESSION-29: Ansible
### *DevOps with AI: Build, Ship, Fix — Original Hinglish Script (Faceless Production Edition)*
*Rules: 3s visual hook + promise + course story (Atithi Hotels) + hands-on lab in every episode + binge bridge. Topic map: `SYLLABUS_BLUEPRINT.md` (original wording). Story words: `ANALOGY_STORY.md` (version 2). Story scenes use story words only; real names come in a separate "Ab asli naam" scene; teaching and lab scenes use real names only.*

## 🎯 Production Metadata
- **Script ID:** `DEVOPS-S29`
- **Story version:** v2 (2026-12-03). Terraform and Ansible module roll-out.
- **Focus:** Configuration management and where Ansible sits next to Terraform, images and containers; agentless design (control node, SSH, Python, modules); `ansible.cfg`; inventory (INI, YAML, groups, `group_vars`, `host_vars`, bastion with `ProxyJump`, dynamic inventory); ad-hoc commands and facts; playbooks, idempotency, `changed`, handlers, variables and precedence, `when`, `loop`, `register`, `--check --diff`, tags, error handling; roles; Jinja2 templates; Ansible Vault and `no_log`; `ansible-lint`; Ansible in a pipeline
- **Builds on:** Session 04 (users, groups, `sudo`, SSH keys), Session 05 and 05B (`systemctl`, `ufw`, ports), Session 08 and 10 (instances, user data, AMI), Session 14 (private subnet, bastion, `ssh -J`), Session 17 to 19 (Jenkins credentials and agents), Session 20 (Actions), Session 27 and 28 (Terraform outputs, drift, modules)
- **Story position:** Zoom level 2, the landlord's campus. Master plan ne halls aur passages book kar diye, par har hall ke andar event team ka set-up abhi alag alag hai. **Setup crew** halls ki list ke saath aati hai, hall ke back door se andar jaati hai, checklist ke hisaab se event team ko brief karti hai aur kaam karti hai, aur nikal jaati hai. Master plan book karta hai, setup crew set up karti hai.
- **Story words introduced:** setup crew (Ansible), head office ki crew desk (control node), crew ke chhote nirdesh (modules), halls ki list aur unke group (inventory, groups), group ke notes aur hall ke notes (`group_vars`, `host_vars`), landlord se maangi live list (dynamic inventory), ek baar ka hukm (ad-hoc command), "aisa hona chahiye" (`state=`), hall ki apni jaankari (facts), checklist (playbook), kadam (task), "badla ho to hi" wala kadam (handler), do baar chalao, kuch na badle (idempotency), notes ki seedhi (variable precedence), "pehle dikhao" daura (`--check --diff`), checklist pack (role), khaali form (Jinja2 template), taala-band thaili (Ansible Vault), "zor se mat padho" (`no_log`). Hall, event team, back door, duty manager, gatehouse, first-opening slip, photocopy wala set-up hall, master plan, as-built map, key cabinet, conveyor pichhle sessions se.
- **Lab project:** Atithi's web servers: a control machine and two target servers get nginx, a deploy user, a firewall rule and a page that says which server served the guest. First as ad-hoc commands, then as a playbook, then as a role with a template.
- **Cost rule:** two or three small instances (or local VMs) for a few hours. Stop or destroy them after the lab. Targets in a private subnet need the bastion path from Session 14, so for the first run keep targets in a public subnet or use local VMs.
- **Episodes:**
  - Episode 1: Ansible kyun: Terraform se Farq aur Agentless Design
  - Episode 2: Inventory aur Ad-hoc Commands
  - Episode 3: Playbook, Idempotency aur Handlers
  - Episode 4: Roles, Templates aur Vault

---

# 📺 EPISODE 1: Ansible kyun

### [00:00 – 02:20] Scene 1: Chaar Hall, Chaar Alag Kahaniyan (sirf kahaani)
**[VISUAL: Four halls booked from the master plan. Inside, four event teams set up by four different people by hand: one front-of-house service on an old version, one without the door rule, one with a typo on the welcome board. A red tag: "snowflake". Then the setup crew: from a crew desk at head office it reads a list of halls and one checklist, enters each hall by the back door with a key, hands the event team small instruction notes, waits for a written reply, takes its notes away and leaves; nothing of the crew stays behind. The event team only has to be able to read the notes. Two lanes: the master plan books halls and keeps an as-built map; the crew sets up the inside and keeps no map, it looks at the hall every time and compares with the checklist. Other ways to set up a hall: by hand; a slip handed over at the hall's first opening (runs once); a set-up hall photocopied. Often a crew sets up one hall, that hall is photocopied, and the crew still visits later to fix hand changes.]**

**(Voiceover):**
Master plan ne Atithi ke chaar halls book kar diye. Par har hall ke andar event team ka set-up haath se hua, chaar alag logon ne kiya. Ek hall mein front-of-house purane version par, doosre mein darwaze ka niyam bhool gaye, teesre mein welcome board par typo. Har hall thoda alag, aur koi nahi jaanta kaun sa kaisa. Isliye **setup crew**. Crew head office ki ek desk se kaam karti hai. Uske paas halls ki list aur ek checklist hai. Wo har hall mein back door se, apni chaabi se, andar jaati hai. Event team ko chhote chhote likhe nirdesh deti hai, likha hua jawab leti hai, apne nirdesh wapas uthati hai aur nikal jaati hai. Crew ka kuch bhi peeche nahi rehta. Event team ko bas wo nirdesh padhne aane chahiye. Master plan halls book karta hai aur as-built map rakhta hai. Crew andar set up karti hai, aur koi map nahi rakhti: har baar hall ko dekhti hai aur checklist se milati hai. Hall set up karne ke aur raaste bhi hain: haath se; hall ki pehli opening par di gayi ek slip, jo ek hi baar chalti hai; ya ek set-up hall ki photocopy. Aksar crew ek hall set up karti hai, us hall ki photocopy banti hai, aur crew baad mein bhi aati rehti hai, taaki koi haath ka badlaav ho to theek kar de. Ab asli naam.

### [02:20 – 02:50] Scene 2: Ab Asli Naam: Configuration Management, Agentless, Control Node
**[VISUAL: A decoder card: the setup crew → Ansible (configuration management); the crew desk at head office → the control node; the list of halls → the inventory; the checklist → a playbook; the back door and its key → SSH with a key; small instruction notes → modules (small Python programs); "the event team can read the notes" → Python on the managed node; nothing stays behind → agentless; the master plan books / the crew sets up → Terraform provisions / Ansible configures; no map, compares every time → no state file; the first-opening slip → EC2 user data; the photocopied set-up hall → an AMI; a hand change fixed → configuration drift corrected.]**

**(Voiceover):**
Setup crew hai Ansible, configuration management ka tool. Crew desk hai control node. Back door aur chaabi hain SSH aur key. Chhote nirdesh hain modules, jo chhote Python programs hain, isliye managed node par Python chahiye. Kuch peeche na rehna hai agentless. Pehli opening ki slip hai user data, aur photocopy wala hall AMI.

### [02:50 – 04:40] Scene 3: Snowflake Servers aur Terraform se Farq
**[VISUAL: Two lanes. Terraform: "build the infrastructure" (VPC, subnets, instances, ALB, RDS), code, state. Ansible: "configure the servers" (packages, files, users, services), playbook, no state. A thin overlap marked "user data". An arrow: Terraform output (IP list) → Ansible inventory.]**

**(Voiceover):**
Session 28 ke baad Atithi ka infrastructure ek code se ban jaata hai: instances, subnets, load balancer aur database. Par har server ke andar abhi kuch set nahi. Nginx lagana hai, ek deploy user banana hai, firewall ka ek port kholna hai, aur ek page rakhna hai. Chaaron par haath se SSH karke ye karoge, to ek server mein purana version rahega, doosre mein firewall bhoolega, teesre mein typo. Isko snowflake server kehte hain: apne aap mein unique aur nazuk. Seedha farq: Terraform infrastructure banata hai. Ansible server ke andar jaakar configure karta hai: packages, config files, users, services. Terraform ke paas state hoti hai. Ansible ke paas by default koi state nahi: wo har baar server ko dekhta hai ki abhi kaisa hai, aur playbook se milata hai. Aksar dono saath chalte hain: Terraform ke outputs se inventory banti hai, aur Ansible un servers ko configure karta hai. Containers aur Kubernetes ke zamane mein server ke andar kaam kam hua hai, par VMs, purane systems, Jenkins agents, bastion aur compliance ka kaam abhi bhi bahut hai, aur wahan Ansible roz kaam aata hai.

### [04:40 – 05:55] Scene 4: Aur Kaun Se Raaste Hain
**[VISUAL: Four ways to configure a server. 1. By hand over SSH (fragile). 2. Instance user data: a script at first boot (runs once). 3. A ready-made image: an AMI (Session 10). 4. Ansible with a playbook, run any time. A small table: runs once vs repeatable, good for first boot vs ongoing.]**

**(Voiceover):**
Server ko configure karne ke chaar raaste hain. Haath se SSH: kam cheezon ke liye theek, par yaad nahi rehta aur galti hoti hai. User data script: instance pehli baar chalu hote waqt ek baar chalti hai, Session 8 aur 10 mein dekha tha. Ready-made image, yaani AMI, jisse naye instances tez ban jaate hain. Aur Ansible: playbook jo kabhi bhi dobara chal sakti hai. Ye raaste ek doosre ke dushman nahi. Aksar teams Ansible se ek image banati hain, aur phir us image se instances utaarti hain. Ansible ki khaas taaqat ye hai: wo bane hue servers par bhi chal sakta hai, aur kisi ne haath se kuch badal diya ho to use wapas theek kar deta hai. Yahi configuration drift ka ilaaj hai.

### [05:55 – 07:05] Scene 5: Agentless: SSH se Aana-Jaana
**[VISUAL: A control node with Ansible installed. SSH arrows to three managed nodes with nothing installed. A small Python script (module) travels over SSH, runs, returns a JSON result, and is deleted. Tags: "control node: Ansible + Python", "managed node: SSH + Python only".]**

**(Voiceover):**
Ansible agentless hai. Control node, yaani jis machine se aap Ansible chalate ho, par Ansible install hota hai. Managed nodes par kuch install nahi karna: bas SSH chalu ho aur Python maujood ho. Ansible SSH se chhote Python programs, jinhe modules kehte hain, bhejta hai, chalata hai, JSON result wapas leta hai, aur temporary files hata deta hai. Isse do fayde: server par koi alag agent sambhalna ya update karna nahi, aur jis raaste se aap pehle se jaate ho, wahi raasta use hota hai. Linux session mein jo SSH key aur `sudo` seekha tha, wahi yahan kaam aata hai. Aur Ansible ka kaam YAML mein likha jaata hai, jo "kya hona chahiye" batata hai, "kaise karna hai" nahi.

### [07:05 – 11:30] Scene 6: Lab: Control Node aur Pehla Connection
**[VISUAL: A control VM and two target VMs. `pipx install ansible-core`, or the distribution package. `ansible --version`. `ssh-keygen -t ed25519` on control; `ssh-copy-id ubuntu@TARGET_IP`. An `ansible.cfg` with `inventory = inventory.ini` and `host_key_checking = True`. Reminder: security group allows port 22 from control only.]**

**(Voiceover):**
Lab: teen chhote Ubuntu VMs lo, ek control aur do targets: cloud par ya laptop par. Control par Ansible install karo, official docs ke tareeke se. `pipx install ansible-core` ek aam raasta hai, par apna version docs se dekh lo. Phir `ansible --version` chalao. Dhyaan: `ansible-core` sirf engine hai, `ansible` package mein community collections bhi aate hain. Isliye `ansible-core` ke saath `ansible-galaxy collection install community.general` chalao, warna `ufw` wala task "couldn't resolve module" error dega. Control par key banao: `ssh-keygen -t ed25519`, phir `ssh-copy-id ubuntu@TARGET_IP` dono targets ke liye. Test karo ki `ssh ubuntu@TARGET_IP` bina password ke chalta hai. Ye pehli SSH host key ko `known_hosts` mein daalta hai; wo na ho to `host_key_checking = True` ke saath Ansible "Host key verification failed" dega. Ek project folder banao aur usme `ansible.cfg` rakho, jisme `inventory = inventory.ini` likha ho, taaki har command mein `-i` na likhna pade. Target ka security group port 22 sirf control machine ke IP se khole.

Is session ka ticket, ATITHI-029. Mrs. Mehta kehti hain: "Do naye servers aaye hain. Dono par bilkul ek jaisa setup chahiye, aur koi haath se kuch bigaade to wo apne aap theek ho." Done when: Ansible har server tak pahunche, doosra run kuch na badle, dono pages sahi dikhein, haath ka badlaav agle run mein theek ho, aur database ka password Vault mein encrypted ho. Ant mein handover note likhna: ye bhi ki Vault print hui secret ko nahi chhupata.

### [11:30 – 12:05] Scene 7: Recap aur Bridge
**[VISUAL: A card: "Terraform builds · Ansible configures · agentless over SSH · module = small Python program · no state, always compares · ansible.cfg".]**

**(Voiceover):**
Recap: Terraform banata hai, Ansible configure karta hai. Ansible SSH se aata hai, kuch install nahi karta, aur drift ko wapas theek kar sakta hai. Par pehle pata hona chahiye ki kin servers par jaana hai. Wo list agla episode. Kahaani mein agla kadam: halls ki list, unke group, aur gatehouse ke raaste back halls.

---

# 📺 EPISODE 2: Inventory aur Ad-hoc Commands

### [00:00 – 02:00] Scene 1: Halls ki List (sirf kahaani)
**[VISUAL: The crew's list: two front-of-house halls in group "web", one records hall in group "db", one workbench hall in group "agents". One order to "web" reaches two halls; to "all", four. Notes for a whole group and notes for one hall, kept in separate folders. Back halls on back passages have no road address: the crew goes through the gatehouse first. Halls come and go in festival season, so the crew can ask the landlord for a live list by labels ("Role=web"), using its own pass. Quick one-off orders: "kya tum jawab de sakte ho?" (a check that the crew can get in and the team can read the notes), "uptime batao", "front-of-house maujood hona chahiye" (if it already is, nothing is done). The crew may act as the duty manager, borrowing the master key. The crew asks each hall about itself: which event company, which road address, how many desks. A plain spoken order with no instruction note is always reported as "changed", even when nothing changed.]**

**(Voiceover):**
Crew ko pehle batana padta hai ki kin halls par jaana hai. Uski ek list hai, groups mein bati hui: "web" mein do front-of-house halls, "db" mein records wala hall, "agents" mein workbench wala hall. Ek hukm "web" ko diya, to do halls par; "all" ko, to chaaron par. Poore group ke notes ek folder mein, aur ek hall ke notes alag. Back passages ke halls ka koi road address nahi, to crew pehle gatehouse se jaati hai. Festival season mein halls aate jaate rehte hain, to crew apne pass se landlord se labels ke hisaab se live list maang leti hai, jaise "Role=web". Phir ek baar ke chhote hukm. "Kya tum jawab de sakte ho?", jo dekhta hai ki crew andar ja sakti hai aur event team nirdesh padh sakti hai. "Uptime batao." "Front-of-house maujood hona chahiye": pehle se hai, to kuch nahi kiya jaata. Zaroorat ho to crew duty manager ki tarah master key udhaar leti hai. Crew har hall se uske baare mein poochh bhi leti hai: kaun si event company, kaun sa road address, kitni work desks. Ek chetavni: bina likhe nirdesh ka saada bola hua hukm hamesha "badla" report hota hai, chahe kuch na badla ho. Ab asli naam.

### [02:00 – 02:35] Scene 2: Ab Asli Naam: Inventory, Groups, vars, ProxyJump, Ad-hoc
**[VISUAL: A decoder card: the crew's list → the inventory (INI or YAML); groups → `[web]`, `[db]`, `all`; group notes / hall notes → `group_vars/`, `host_vars/`; through the gatehouse → `ProxyJump` to the bastion; a live list from the landlord by labels → the `amazon.aws.aws_ec2` dynamic inventory plugin with `keyed_groups`; one-off orders → ad-hoc commands (`ansible web -m ...`); "can you answer?" → the `ping` module (SSH and Python, not ICMP); "should be present" → `state=present`; acting as duty manager → `--become` (sudo); the hall's own facts → the `setup` module (facts); a plain spoken order → `command` / `shell` (not idempotent).]**

**(Voiceover):**
Crew ki list hai inventory, aur notes hain `group_vars` aur `host_vars`. Gatehouse ka raasta hai `ProxyJump`. Landlord se live list hai dynamic inventory. Ek baar ke hukm hain ad-hoc commands. "Jawab de sakte ho?" hai `ping` module, "aisa hona chahiye" `state=present`, duty manager ki chaabi `--become`, aur hall ki jaankari facts. Saada hukm hai `command` ya `shell`.

### [02:35 – 03:20] Scene 3: Kis Server Par Kaun Sa Kaam?
**[VISUAL: A list: web1 and web2 under group `web`, db1 under `db`, jenkins-agent1 under `agents`. A command aimed at `web` reaches two servers; a command aimed at `all` reaches four.]**

**(Voiceover):**
Ansible ko pehle batana padta hai ki kin servers par kaam karna hai. Is list ko inventory kehte hain. Servers ko groups mein baanta jaata hai: `web`, `db`, `agents`. Isse ek hi command poore group par chalti hai, aur har group ke liye alag settings ho sakti hain, jaise web ke liye port 80 aur db ke liye port 5432. Cloud mein servers badalte rehte hain, isliye ye list haath se bhi ho sakti hai aur automatic bhi.

### [03:20 – 04:10] Scene 4: Inventory Files aur Variables
**[VISUAL: An `inventory.ini` with `[web]`, `[db]`, `[all:vars]`. Beside it the same in YAML. A folder layout: `inventory.ini`, `group_vars/web.yml`, `host_vars/web1.yml`. A command `ansible-inventory --graph`.]**

**(Voiceover):**
Sabse seedhi inventory:
```ini
[web]
web1 ansible_host=10.0.1.10
web2 ansible_host=10.0.1.11

[db]
db1 ansible_host=10.0.2.10

[all:vars]
ansible_user=ubuntu
ansible_ssh_private_key_file=~/.ssh/id_ed25519
```
Yahi list YAML mein bhi likh sakte ho, bas syntax alag. Settings do jagah rakhte hain: `group_vars/web.yml` mein poore group ki, aur `host_vars/web1.yml` mein ek server ki. Isse inventory file chhoti rehti hai. `ansible-inventory --graph` chalao to dikhega ki Ansible ne groups ko kaise samjha. Ek chhoti baat: inventory mein password mat likho. Uske liye Ansible Vault hai, jo hum Episode 4 mein dekhenge.

### [04:10 – 05:25] Scene 5: Private Subnet aur Dynamic Inventory
**[VISUAL: Left: control node reaching the private subnet through the bastion. `ansible_ssh_common_args='-o ProxyJump=ubuntu@BASTION_IP'`. Right: an `aws_ec2.yml` inventory plugin config filtering by tag `Env=dev` and grouping by tag `Role`. A terminal showing `ansible-inventory --graph` with groups `role_web`, `role_db`.]**

**(Voiceover):**
Session 14 mein humne private subnet banaya tha, jahan servers tak seedha raasta nahi. Ansible ko wahan bhi jaana hai, to bastion se jaayega. Inventory mein `ansible_ssh_common_args='-o ProxyJump=ubuntu@BASTION_IP'` likho, wahi `ssh -J` jo humne tab seekha tha. Doosri samasya: servers Auto Scaling se aate jaate hain, to IP ki list haath se kaun likhega? Iske liye dynamic inventory hai. AWS ke liye `amazon.aws.aws_ec2` plugin, jo AWS API se instances ki list nikalta hai, tags ke hisaab se filter karta hai, aur tags se groups banata hai: `Role=web` wale instances ek group. Is plugin ko `boto3` aur AWS ki credentials chahiye, jo role ya profile se aati hain. Config file ka naam `aws_ec2.yml` par khatam ho, aur group ke liye `keyed_groups` mein `key: ec2_tags.Role`. Pehle haath ki list, phir dynamic.

### [05:25 – 06:35] Scene 6: Ad-hoc Commands aur Modules
**[VISUAL: `ansible web -m ping`, `ansible all -a "uptime"`, `ansible web -m ansible.builtin.apt -a "name=nginx state=present update_cache=yes" --become`. A module catalogue: apt, dnf, copy, file, user, service, template, lineinfile, ufw. `ansible web -m setup -a "filter=ansible_distribution*"`.]**

**(Voiceover):**
Ad-hoc command ek ek kaam ke liye hai. `ansible web -m ping` ka matlab connection aur Python ka test, ICMP ping nahi. `ansible all -a "uptime"` har server par command. Module ek kaam ke liye taiyaar program hai: `apt`, `copy`, `file`, `user`, `service`, `ufw`. Nginx ke liye: `ansible web -m ansible.builtin.apt -a "name=nginx state=present update_cache=yes" --become`. `--become` matlab `sudo`, jo Linux session ka wahi idea hai. Dhyaan do `state=present`: ye keh raha hai "nginx maujood hona chahiye", ye nahi ki "install karo". Agar pehle se hai to Ansible kuch nahi karega. Ye idempotency hai, jo agle episode ka dil hai. Aur `setup` module server ke facts nikalta hai: OS, IP, memory, jo playbook mein faisle lene ke kaam aate hain.

### [06:35 – 07:20] Scene 7: Jab Module Nahi Mila: command aur shell
**[VISUAL: A side-by-side. Left: `ansible web -m ansible.builtin.service -a "name=nginx state=started"` result "ok" the second time. Right: `ansible web -m ansible.builtin.shell -a "systemctl start nginx"` always shows "changed". A small note: `creates=` or `changed_when` to teach it.]**

**(Voiceover):**
Kabhi kabhi koi module nahi milta. Tab `command` ya `shell` hain. Par ye idempotent nahi: har baar chalenge aur har baar "changed" bolenge, chahe kuch na badla ho. Isliye pehle module dhoondho, aur shell tabhi jab koi aur raasta na ho. Aur agar shell chalana hi pada, to Ansible ko sikhao ki kab "changed" maane: `creates=/path` ya `changed_when`. Aur `shell` mein pipes ya user ka text ho, to injection ka khatra, isliye `command` ko tarjeeh do.

### [07:20 – 10:25] Scene 8: Lab: Poori Fleet par Ek Command
**[VISUAL: Create `inventory.ini` and `group_vars/web.yml`. Run `ansible all -m ping`: "pong" from both. Run the nginx command once: "changed". Run it again: "ok". `ansible web -m ansible.builtin.service -a "name=nginx state=started enabled=yes" --become`. Browser to both IPs shows the nginx welcome page. A third command opens port 80 with `ufw`.]**

**(Voiceover):**
Lab: upar wali inventory apne targets ke IP se banao. `ansible all -m ping`: dono se "pong" aana chahiye. Fail ho to sabse pehle `ssh` haath se try karo, aur `-vvv` lagao. Phir `ansible web -m ansible.builtin.apt -a "name=nginx state=present update_cache=yes" --become`. Pehli baar "changed". Wahi command dobara: "ok", kyunki kuch badalna nahi tha. Phir `ansible web -m ansible.builtin.service -a "name=nginx state=started enabled=yes" --become`. Dono IP browser mein kholo: nginx ka welcome page. Cloud par security group ka port 80 bhi kholna padega. Ek server par haath se `sudo systemctl stop nginx` karo, aur wahi service wali command dobara chalao: Ansible use phir chalu kar dega. Ek command, poori fleet.

### [10:25 – 10:50] Scene 9: Recap aur Bridge
**[VISUAL: A card: "inventory = list + groups · group_vars / host_vars · ProxyJump for private subnets · dynamic plugin from tags · ad-hoc for quick checks · state= not 'do this' · avoid shell".]**

**(Voiceover):**
Recap: inventory, groups, variables, ad-hoc. Ad-hoc command chhote kaam ke liye theek hai, par asli kaam ek likhi hui playbook hai jo Git mein rahe. Wo agla episode. Kahaani mein agla kadam: checklist, aur "badla ho to hi" wala kadam.

---

# 📺 EPISODE 3: Playbook aur Idempotency

### [00:00 – 02:20] Scene 1: Pandrah Hukm, Ek Checklist (sirf kahaani)
**[VISUAL: Fifteen one-off orders scattered on scraps; nobody knows tomorrow which hall got what. They become one checklist with named steps, kept in the vault and reviewed like any blueprint. The checklist says which group of halls, whether to act as duty manager, its notes, the steps, and at the end a "badla ho to hi" step: "agar welcome board badla, to front-of-house ko halke se dobara chalu karo". First visit: four steps changed. Second visit: nothing changed, because everything already matched. A ladder of notes from weakest to strongest: the pack's own defaults, group notes, hall notes, the checklist's notes, a note shouted on the spot. A step that runs only if the hall's event company is of one kind; one step repeated for each new duty staff member; a step whose answer is remembered for later. A preview round that walks every hall, reports what would change and shows the before-and-after, without touching anything; it may skip plain spoken orders. One hall only; one tagged part only. Someone changes the welcome board in hall two by hand; the next visit changes only hall two. A step that is allowed to fail, and a try-and-recover pair of steps.]**

**(Voiceover):**
Pandrah ek baar ke hukm, alag alag kaagzon par, aur kal koi nahi jaanta kis hall mein kya hua. Isliye ek checklist: naam wale kadam, vault mein rakhi, aur blueprint ki tarah review hui. Checklist batati hai kaun sa group, kya duty manager ki tarah kaam karna hai, uske notes, kadam, aur aakhir mein ek "badla ho to hi" wala kadam: agar welcome board badla, to front-of-house ko halke se dobara chalu karo. Pehli visit: chaar kadam badle. Doosri visit: kuch nahi badla, kyunki sab pehle se milta tha. Notes ki ek seedhi hai, kamzor se mazboot: pack ke apne default, group ke notes, hall ke notes, checklist ke notes, aur maukay par chillaya gaya note. Jo jitna khaas, wo utna upar. Kuch kadam sirf tab, jab hall ki event company ek khaas kism ki ho. Ek kadam har naye duty staff ke liye dohraya. Ek kadam ka jawab aage ke liye yaad rakha. Phir ek preview daura: har hall par jaao, bataao kya badlega, pehle aur baad ka farq dikhao, par kuch mat chhuo; ye saade bole hue hukm aksar chhod deta hai. Sirf ek hall par, ya sirf ek tag wale hisse par bhi chal sakta hai. Kisi ne hall do ka welcome board haath se badal diya: agli visit sirf hall do mein badlaav karti hai. Aur kuch kadam fail hone ki chhoot ke saath, aur ek koshish-aur-sambhalo wala joda. Ab asli naam.

### [02:20 – 02:45] Scene 2: Ab Asli Naam: Playbook, Task, Handler, Idempotency, Precedence
**[VISUAL: A decoder card: the checklist → a playbook (YAML); which group → `hosts:`; act as duty manager → `become: true`; steps → `tasks`; the "badla ho to hi" step → a handler called by `notify`; nothing changed on the second visit → idempotency, `changed=0`; the ladder of notes → variable precedence (role defaults < group_vars < host_vars < play vars < `-e`); only for one kind → `when`; repeated → `loop`; remembered → `register`; the preview round → `--check --diff`; one hall / one part → `--limit`, `--tags`; hand change fixed → drift corrected; allowed to fail / try-and-recover → `failed_when`, `ignore_errors`, `block` and `rescue`.]**

**(Voiceover):**
Checklist hai playbook, aur kadam tasks. "Badla ho to hi" wala kadam hai handler. Doosri visit mein kuch na badalna hai idempotency. Notes ki seedhi hai variable precedence. Shart, dohrana aur yaad rakhna hain `when`, `loop` aur `register`. Preview daura hai `--check --diff`.

### [02:45 – 03:35] Scene 3: Pandrah Command Ek File Mein
**[VISUAL: A scroll of fifteen ad-hoc commands in a shell history. They become one YAML file with named tasks. The file is committed to the Atithi repo; a Git log shows who changed what.]**

**(Voiceover):**
Ad-hoc commands shell history mein reh jaate hain, aur kal koi nahi jaanta ki kaun se server par kya chala tha. Asli setup, yaani nginx lagana, user banana, firewall kholna, page rakhna, ek file mein likha hona chahiye, jo Git mein jaaye aur jis par pull request mein review ho. Is file ko playbook kehte hain: ek YAML jisme tasks ki list hoti hai, jo ek ya zyada groups par chalti hai. Ab Atithi ka server setup bhi Git ki history mein hai, Session 16 jaisa.

### [03:35 – 04:55] Scene 4: Playbook ka Dhancha
**[VISUAL: An annotated playbook. `- name`, `hosts: web`, `become: true`, `vars`, `tasks` each with a name, module and arguments; a `notify`; a `handlers` section. Callouts: "play = which servers", "task = one step", "module = how".]**

**(Voiceover):**
Playbook:
```yaml
- name: Configure the web servers
  hosts: web
  become: true
  vars:
    app_port: 80
  tasks:
    - name: Install nginx
      ansible.builtin.apt:
        name: nginx
        state: present
        update_cache: true
        cache_valid_time: 3600

    - name: Deploy the welcome page
      ansible.builtin.copy:
        content: "Atithi Hotels, served by {{ inventory_hostname }}\n"
        dest: /var/www/html/index.html
        mode: "0644"
      notify: Reload nginx

    - name: Allow HTTP
      community.general.ufw:
        rule: allow
        port: "{{ app_port }}"
        proto: tcp

    - name: Keep nginx running
      ansible.builtin.service:
        name: nginx
        state: started
        enabled: true

  handlers:
    - name: Reload nginx
      ansible.builtin.service:
        name: nginx
        state: reloaded
```
Upar play hai, yaani kin servers par. Har task ka naam, ek module, aur uske arguments. Ufw ka rule tabhi lagao jab `ufw` ko sach mein use kar rahe ho, aur dhyaan rakho ki SSH ka port pehle khula ho, warna Ansible apna hi raasta band kar dega.

### [04:55 – 06:10] Scene 5: Idempotency aur Handlers
**[VISUAL: First run summary: `changed=4`. Second run: `changed=0`. A handler box that lights up only when the page task shows "changed". A caution: handlers run at the end of the play; `meta: flush_handlers` runs them earlier.]**

**(Voiceover):**
Idempotency ka matlab: playbook jitni baar chalao, natija ek jaisa. Pehli baar `changed=4`, doosri baar `changed=0`. Ansible ne dekha ki sab pehle se theek hai, to haath nahi lagaya. Isliye Ansible ko roz, ya har deploy par, chalana safe hai. Handler ek khaas task hai jo tabhi chalta hai jab use notify karne wala task sach mein kuch badle. Page badla, to nginx reload. Page nahi badla, to reload nahi. Do baatein yaad rakho. Handler play ke aakhir mein chalte hain, beech mein nahi, aur agar beech mein koi task fail ho jaye, to handler chalne se pehle hi play ruk sakti hai. Zaroorat ho to `meta: flush_handlers`. Aur `notify` mein naam bilkul wahi likhna padta hai jo handler ka hai, ek akshar bhi alag to kuch nahi chalega.

### [06:10 – 07:25] Scene 6: Variables, Conditions aur Loops
**[VISUAL: A precedence ladder from weakest to strongest: role defaults, group_vars, host_vars, play vars, `-e` extra vars. Code: `when: ansible_facts['os_family'] == "Debian"`; `loop: [ops1, ops2]` creating users; `register: result` then `debug: var=result.stdout`.]**

**(Voiceover):**
Variables kai jagah se aa sakte hain. Role ke defaults sabse kamzor, phir `group_vars`, phir `host_vars`, phir play ke `vars`, aur command line ka `-e` sabse upar. Seedha yaad rakhne ka tareeka: jo jitna specific, wo utna upar. Agar ek hi variable do jagah mila, to ladder dekho. `when` se task sirf tab chalta hai jab shart sach ho, jaise `when: ansible_facts['os_family'] == "Debian"`, taaki ek hi playbook `apt` aur `dnf` dono ke liye chale. `loop` se ek task kai cheezon par chalta hai: do ya teen ops users ek hi task se. `register` se kisi task ka result variable mein rakh lo aur aage use karo. Users `user` module aur `authorized_key` module se bante hain, aur wahi `sudo` group, jo hum Session 04 mein jaante hain.

### [07:25 – 08:30] Scene 7: Pehle Dekho, Phir Karo: check, diff, tags
**[VISUAL: `ansible-playbook site.yml --check --diff`: lines removed in red, added in green, tasks marked "changed". `--limit web1`. `--tags page`. `--start-at-task`. A warning: check mode can skip `command` tasks.]**

**(Voiceover):**
Production par seedha chalane se pehle dry run: `ansible-playbook site.yml --check --diff`. Ye batata hai ki kya badlega, aur file ka diff bhi dikhata hai, bina kuch badle. Ek chhoti sachchai: jo tasks `command` ya `shell` hain, wo check mode mein aksar skip hote hain, isliye dry run poori kahani nahi batata. `--limit web1` se sirf ek server par chalao, jo pehle ek server par aazmane ke kaam aata hai. Tasks par `tags` laga do, jaise `page`, to `--tags page` se sirf wahi chalega. Aur jab playbook beech mein ruk jaye, to log mein dekho kaun sa task fail hua. Ansible ke error aksar saaf hote hain, bas upar se poora padho.

### [08:30 – 09:35] Scene 8: Drift ka Ilaaj aur Galti Sambhalna
**[VISUAL: Someone edits `/var/www/html/index.html` by hand on web2. The next run shows `changed=2` on web2 only (the page and the nginx reload), with the diff restoring the page. Then `ignore_errors`, `failed_when`, `block` and `rescue` shown briefly.]**

**(Voiceover):**
Ab drift ka ilaaj dekhte hain. Kisi ne web2 par haath se page badal diya. Playbook dobara chalao: sirf web2 par `changed=2`, yaani page aur nginx reload, aur page wapas theek. Jis server par kuch nahi badla, wahan kuch nahi hua. Yahi Ansible ki sabse badi taaqat hai. Kabhi kisi task ka fail hona normal ho sakta hai. `ignore_errors` har galti ko dabata hai, isliye kam use karo. Behtar hai `failed_when` ya `changed_when` se batana ki asli naakaami kya hai. Aur `block` ke saath `rescue` se wahi try aur recover ka pattern milta hai jo Bash mein tha. Rule: playbook aise likho ki wo kam bole aur jo bole, wo sach ho.

### [09:35 – 12:40] Scene 9: Lab: Web Fleet Ek Playbook se
**[VISUAL: `ansible-playbook site.yml --check --diff`, then a real run with `changed=4` on both servers, then a second run with `changed=0`. Browser shows each server's name on its page. A manual stop of nginx on web2 fixed by the next run. The playbook committed to Git.]**

**(Voiceover):**
Lab: upar wali playbook `site.yml` mein rakho. Pehle `ansible-playbook site.yml --check --diff`, dekho ki kya badlega. Taaze server par ye service wale task par ruk sakta hai: nginx abhi laga nahi. Phir asli run. Dono IP browser mein kholo: har ek par apne server ka naam. Wahi playbook dobara: `changed=0`. Ab web2 par haath se `sudo systemctl stop nginx` aur page ki file badal do. Playbook phir chalao: Ansible dono cheezein wapas theek karta hai, aur sirf web2 par. Ek task mein jaan-boojh kar galat package ka naam do aur dekho ki error kaisa dikhta hai. Aakhir mein `site.yml` aur inventory Git mein commit karo.

### [12:40 – 13:05] Scene 10: Recap aur Bridge
**[VISUAL: A card: "playbook = play + tasks + handlers · idempotent: second run changed=0 · handlers on change · vars precedence · when / loop / register · --check --diff · --limit and tags".]**

**(Voiceover):**
Recap: playbook, idempotency, handler, variables, dry run. Par ek playbook agar paanch sau line ki ho jaaye, to padhna mushkil. Wahan roles aur templates kaam aate hain, aur secrets ke liye Vault. Agla episode. Kahaani mein agla kadam: checklist pack, khaali form, aur taala-band thaili.

---

# 📺 EPISODE 4: Roles, Templates aur Vault

### [00:00 – 02:15] Scene 1: Paanch Sau Line ki Checklist (sirf kahaani)
**[VISUAL: One giant checklist: front-of-house, staff IDs, door rules, meters, workbench tools, all mixed. It is split into checklist packs, one per job: "baseline", "front-of-house", "stall desk"; two different checklists reuse the same "baseline" pack. Each pack has standard drawers: steps, "badla ho to hi" steps, blank forms, defaults anyone may change, notes that are hard to change, files to copy as they are. A blank form with gaps ("is hall ka naam ___", "darwaza number ___", a list of who to talk to), filled differently for each hall; the form can be checked before it is put up. A database password in a locked pouch inside the group's notes; the pouch's own key is never in the vault. A step that uses the password is marked "zor se mat padho". A note: the pouch hides the password at rest; it does not hide what a step prints. Last, the crew joins the conveyor: tidy-check, a quick read-through, a preview visit on staging, an approval, then the real visit; once a week the crew visits anyway to undo hand changes. The crew's key goes in the key cabinet.]**

**(Voiceover):**
Atithi ki checklist badhti gayi: front-of-house, staff ID, darwaze ke niyam, meters, workbench ke aujaar. Sab milkar paanch sau line, aur ek badlaav doosri jagah tod deta hai. Isliye checklist pack: har kaam ka ek pack. "Baseline" pack, "front-of-house" pack, "stall desk" pack. Do alag checklists ek hi baseline pack dobara use karti hain. Har pack ke standard khaane hain: kadam, "badla ho to hi" kadam, khaali form, wo default jo koi bhi badal sake, wo notes jo mushkil se badlein, aur seedhi copy hone wali files. Khaali form mein jagah chhooti hai: "is hall ka naam ___", "darwaza number ___", aur kis kis se baat karni hai ki list. Har hall ke liye form alag bharta hai, aur lagaane se pehle jaancha ja sakta hai. Database ka password group ke notes mein ek taala-band thaili mein. Thaili ki apni chaabi kabhi vault mein nahi. Jo kadam password use karta hai, us par likha hai "zor se mat padho". Yaad rakho, thaili rakhi hui cheez ko chhupati hai; koi kadam khud password chhaap de, to thaili kuch nahi kar sakti. Aur aakhir mein crew bhi conveyor mein: saaf-jaanch, ek jaldi padhna, staging par preview visit, approval, phir asli visit. Hafte mein ek baar crew vaise bhi jaati hai, taaki haath ke badlaav mit jaayein. Crew ki chaabi key cabinet mein. Ab asli naam.

### [02:15 – 02:40] Scene 2: Ab Asli Naam: Roles, Templates, Vault, Lint
**[VISUAL: A decoder card: a checklist pack → a role (`ansible-galaxy init`); its drawers → `tasks/`, `handlers/`, `templates/`, `defaults/`, `vars/`, `files/`; the blank form → a Jinja2 template (`{{ }}`, `{% for %}`) rendered by the `template` module; checking the form → the `validate` argument; the locked pouch → Ansible Vault (`ansible-vault encrypt_string`); the pouch's key → the vault password file, kept out of Git; "zor se mat padho" → `no_log: true`; the crew in the conveyor → `ansible-lint`, `--syntax-check`, `--check --diff` on staging, approval; the crew's key → the SSH key and vault password in Jenkins or Actions credentials.]**

**(Voiceover):**
Checklist pack hai role, aur khaali form Jinja2 template. Taala-band thaili hai Ansible Vault, aur thaili ki chaabi vault password file, jo Git se bahar. "Zor se mat padho" hai `no_log: true`. Aur conveyor mein crew hai `ansible-lint`, `--syntax-check` aur `--check --diff`.

### [02:40 – 03:25] Scene 3: Paanch Sau Line ki Playbook
**[VISUAL: One giant playbook scrolls past: nginx, users, firewall, monitoring, Java, Docker all mixed. A tidy set of roles replaces it: `baseline`, `nginx`, `docker`. Two different playbooks use the same `baseline` role.]**

**(Voiceover):**
Atithi ki playbook badhti gayi: users, firewall, nginx, Docker, Jenkins agent ke liye Java. Ek file mein sab milkar paanch sau line, aur koi change ek jagah chhooe to doosri toot jaye. Isliye role. Ek role ek kaam ka package hai: baseline ka role, nginx ka role, docker ka role. Har role apni jagah, aur kai playbooks mein dobara use hota hai. Ye wahi soch hai jo Terraform ke module mein thi.

### [03:25 – 04:35] Scene 4: Role ka Dhancha
**[VISUAL: `ansible-galaxy init roles/nginx` produces `tasks/`, `handlers/`, `templates/`, `defaults/`, `files/`, `vars/`, `meta/`. Callouts: "defaults = weakest, easy to override", "vars = hard to override". A site playbook calling `roles: [baseline, nginx]`.]**

**(Voiceover):**
Role ka standard dhancha: `tasks/main.yml` mein kaam, `handlers/main.yml` mein handler, `templates/` mein templates, `defaults/main.yml` mein wo variables jo koi bhi badal sake, aur `files/` mein seedhi copy hone wali files. `ansible-galaxy init roles/nginx` ye dhancha khud bana deta hai. Ek niyam: jo cheez badalni ho, use `defaults` mein rakho. `vars` ka variable bahut upar ki precedence rakhta hai, to use badalna mushkil hota hai. Role ka naam ek kaam batata ho, aur uska ek chhota README ho, jisme likha ho ki kaun se variables hain. Phir `site.yml` bas itna: `hosts: web`, `roles: [baseline, nginx]`. Ansible Galaxy aur collections se doosron ke roles bhi milte hain. Par unhe chalane se pehle padho, kyunki wo aapke servers par `root` banke chalte hain.

### [04:35 – 06:10] Scene 5: Jinja2 Template
**[VISUAL: `templates/atithi.conf.j2` with `listen {{ app_port }};` and `server_name {{ server_name }};`, plus a `{% for %}` loop over upstream backends. A task `ansible.builtin.template` with `src`, `dest`, `mode`, `notify`. Output shows the rendered file on web1 and web2 differ in the server name.]**

**(Voiceover):**
Ek config file har server ke liye thodi alag hoti hai: port, server ka naam, kisse baat karni hai. Iske liye Jinja2 template. Template mein khaali jagah `{{ variable }}` ki tarah likhi jaati hai, aur loops `{% for %}` se. Misaal:
```jinja
server {
    listen {{ app_port }};
    server_name {{ server_name }};
    root /var/www/html;
    location /health { return 200 "ok\n"; }
}
```
Task:
```yaml
- name: Render the site config
  ansible.builtin.template:
    src: atithi.conf.j2
    dest: /etc/nginx/conf.d/atithi.conf
    mode: "0644"
  notify: Reload nginx
```
`template` module template ko bharkar server par rakh deta hai. Agar file badli to handler reload karta hai. Agar kisi file ko rakhne se pehle jaanchne ka koi command ho, to task mein `validate` argument lagao, jisme `%s` temporary file ki jagah aata hai. Nginx ki ek `conf.d` file akeli `nginx -t` se nahi jaanchi ja sakti, isliye yahan hum reload ke baad `curl /health` se check karte hain. Isse ek galat config ko pakadna aasaan hota hai.

### [06:10 – 07:20] Scene 6: Ansible Vault
**[VISUAL: `ansible-vault encrypt_string 'S3cret' --name db_password` produces an encrypted block pasted into `group_vars/db.yml`. `ansible-playbook site.yml --ask-vault-pass`, or `--vault-password-file ~/.vault_pass` (not in Git). A task with `no_log: true`. A line: "Production: cloud secret manager".]**

**(Voiceover):**
Secrets, jaise database ka password, plain YAML mein Git par nahi jaane chahiye. Ansible Vault unhe encrypt karta hai: `ansible-vault encrypt_string 'S3cret' --name db_password`, aur output ko `group_vars/db.yml` mein paste karo. Chalate waqt `--ask-vault-pass`, ya password ki file, jo khud Git mein nahi jaati. Do galtiyan jo aksar hoti hain. Pehli: password ki file `.gitignore` mein nahi. Doosri: log mein secret dikh jaana. Isliye jis task mein secret chalta ho, us par `no_log: true`. Aur ek sachchai: Vault ek encrypted file hai, poori secrets management nahi. Production mein secrets aksar cloud ke secret manager se aate hain, jaise Session 13 mein Secrets Manager, aur Ansible unhe chalate waqt padhta hai. Vault ka password Jenkins ya Actions ke credentials mein rakho.

### [07:20 – 08:20] Scene 7: Roz ka Tareeka: Lint, Test aur Pipeline
**[VISUAL: A Jenkins or Actions stage: `ansible-lint`, `ansible-playbook --syntax-check`, `--check --diff` against staging, then a run on approval. A small box: "Molecule: test a role in a container". A calendar: weekly run to catch drift.]**

**(Voiceover):**
Ansible ko bhi pipeline mein lagao. Jab koi playbook ya role badle, pull request par `ansible-lint` aur `ansible-playbook --syntax-check` chalein, Session 18 aur 20 wale stages ki tarah. Phir staging par `--check --diff`, aur approval ke baad asli run. Roles ko container mein aazmane ke liye Molecule jaisa tool hota hai, par shuru mein zaroori nahi. Kuch teams playbook ko hafte mein ek baar bhi chalati hain, taaki jo servers drift ho gaye hon wo wapas theek ho jayein. Dhyaan: Ansible jo SSH key use karta hai, wo bahut taaqatwar hai, isliye use pipeline ke credentials mein rakho, aur sirf pipeline ko chalane do.

### [08:20 – 11:45] Scene 8: Lab: Nginx ka Role
**[VISUAL: `ansible-galaxy init roles/nginx`. Tasks, handlers and defaults moved in; `templates/atithi.conf.j2` added. `site.yml` shrinks to `roles: [nginx]`. A run with `-e app_port=8080` re-renders the config and reloads. An encrypted `db_password` in `group_vars/db.yml`. `ansible-lint` output.]**

**(Voiceover):**
Lab: `ansible-galaxy init roles/nginx` chalao. Pichhli playbook ke tasks `tasks/main.yml` mein, handler `handlers/main.yml` mein, aur `defaults/main.yml` mein `app_port: 80` aur `server_name: atithi.example`. Phir `templates/atithi.conf.j2`, jo upar wala template hai. `site.yml` mein sirf `hosts: web`, `become: true`, `roles: [nginx]`. Chalao. Ab `-e app_port=8080` ke saath chalao aur dekho ki config badli aur nginx reload hua. Ubuntu ki default nginx site port 80 par pehle se hai, isliye role mein ek task jodo jo `/etc/nginx/sites-enabled/default` hata de, tab `curl /health` par `ok` milega, warna 404. Phir `ansible-vault encrypt_string` se ek `db_password` banao, `group_vars/db.yml` mein rakho, aur ek task banao jisme `no_log: true` ho. `pipx install ansible-lint` karke `ansible-lint` chalao, aur jo cheezein wo batata hai unhe theek karo. `ansible-galaxy init` ki khaali meta aur tests files par bhi wo shikayat karega, aur role ke variables par `nginx_` jaisa prefix maangega, isliye asli roles mein `nginx_app_port` likhte hain.

### [11:45 – 12:25] Scene 9: Recap aur Bridge
**[VISUAL: A card: "role · defaults for what changes · Jinja2 template · vault + no_log · lint + syntax-check + check in pipeline · Terraform builds, Ansible configures".]**

**(Voiceover):**
Recap: roles, templates, Vault aur pipeline. Ab Atithi ke paas poora infrastructure hai, jise Terraform banata hai aur Ansible configure karta hai. Dono AWS par. Par Atithi ab ek doosre cloud ke saath bhi kaam karne wala hai: Azure. Wahi VMs, wahi networks, bas naam alag. Aur uske saath ek ready-made DevOps platform. Agla session. Kahaani mein agla kadam: doosra landlord, aur uska ready-made head office.

---

# 📎 Student handout: Session 29 cheat sheet
*Not spoken. Shown on screen at the end, or given as a download.*

| Cheez | Yaad rakho |
|---|---|
| Terraform vs Ansible | Terraform banata hai (state hai); Ansible configure karta hai (state nahi, har baar compare) |
| Agentless | Control node par Ansible; servers par sirf SSH aur Python |
| `ansible.cfg` | `inventory`, `host_key_checking`; har command mein `-i` nahi |
| Inventory | Groups, `group_vars/`, `host_vars/`; password nahi |
| Private subnet | `ansible_ssh_common_args='-o ProxyJump=...'` |
| Dynamic inventory | `amazon.aws.aws_ec2` plugin, tags se groups |
| Ad-hoc | `ansible web -m MODULE -a "..." --become`; `ping` = connection test |
| `state=` | "aisa hona chahiye", "karo" nahi |
| `command`/`shell` | Idempotent nahi; `creates` ya `changed_when`; pehle module dhoondho |
| Playbook | `hosts` + `become` + `vars` + `tasks` + `handlers` |
| Idempotency | Doosri run: `changed=0` |
| Handler | Sirf tab jab notify karne wala task `changed`; play ke aakhir mein |
| Variable precedence | defaults < group_vars < host_vars < play vars < `-e` |
| `when`, `loop`, `register` | Shart, dohrana, result rakhna |
| Dry run | `--check --diff`; `command` tasks skip ho sakte hain |
| Chhota daayra | `--limit web1`, `--tags page` |
| Role | `ansible-galaxy init`; defaults mein badalne wali cheezein |
| Template | Jinja2 `{{ }}`, `{% for %}`; `template` module; `validate` |
| Vault | `ansible-vault encrypt_string`; password Git mein nahi; `no_log: true` |
| Pipeline | `ansible-lint`, `--syntax-check`, `--check --diff`, approval, phir run |
| Safai | Lab VMs stop ya destroy |

**Kahaani se asli naam (notebook ke liye):**

| Kahaani | Asli naam |
|---|---|
| Setup crew, crew desk | Ansible, control node |
| Back door aur chaabi | SSH and a key |
| Chhote likhe nirdesh, event team unhe padh sake | Modules, Python on the managed node |
| Kuch peeche nahi rehta | Agentless |
| Pehli opening ki slip, photocopy wala hall | User data, AMI |
| Halls ki list aur groups | Inventory, groups |
| Group ke notes, hall ke notes | `group_vars`, `host_vars` |
| Gatehouse ka raasta | `ProxyJump` to a bastion |
| Landlord se live list | Dynamic inventory (`aws_ec2`) |
| Ek baar ka hukm, "jawab de sakte ho?" | Ad-hoc command, `ping` module |
| "Aisa hona chahiye", duty manager ki chaabi | `state=present`, `--become` |
| Hall ki apni jaankari, saada bola hukm | Facts, `command` / `shell` |
| Checklist, kadam | Playbook, tasks |
| "Badla ho to hi" kadam | Handler (`notify`) |
| Doosri visit mein kuch na badle | Idempotency |
| Notes ki seedhi | Variable precedence |
| Preview daura | `--check --diff` |
| Checklist pack, khaali form | Role, Jinja2 template |
| Taala-band thaili, uski chaabi | Ansible Vault, vault password file |
| "Zor se mat padho" | `no_log: true` |
