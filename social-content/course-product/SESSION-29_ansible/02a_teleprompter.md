# 🎙️ 02a: TELEPROMPTER / READ-ALOUD SCRIPT: SESSION-29_ansible

*Extracted word-for-word from `02_script.md` by `tools/teleprompter/extract.py` (voiceover prose only; [VISUAL] directives, code fences and metadata removed; markdown stripped). If you edit spoken text, edit the script first, then re-run extraction. `teleprompter/` videos are built from this file.*

**Spoken words:** ~3,946 · **Episodes:** 4

---

# EPISODE 1: Ansible kyun

## Chaar Hall, Chaar Alag Kahaniyan (sirf kahaani)

Master plan ne Atithi ke chaar halls book kar diye. Par har hall ke andar event team ka set-up haath se hua, chaar alag logon ne kiya. Ek hall mein front-of-house purane version par, doosre mein darwaze ka niyam bhool gaye, teesre mein welcome board par typo. Har hall thoda alag, aur koi nahi jaanta kaun sa kaisa. Isliye setup crew. Crew head office ki ek desk se kaam karti hai. Uske paas halls ki list aur ek checklist hai. Wo har hall mein back door se, apni chaabi se, andar jaati hai. Event team ko chhote chhote likhe nirdesh deti hai, likha hua jawab leti hai, apne nirdesh wapas uthati hai aur nikal jaati hai. Crew ka kuch bhi peeche nahi rehta. Event team ko bas wo nirdesh padhne aane chahiye. Master plan halls book karta hai aur as-built map rakhta hai. Crew andar set up karti hai, aur koi map nahi rakhti: har baar hall ko dekhti hai aur checklist se milati hai. Hall set up karne ke aur raaste bhi hain: haath se; hall ki pehli opening par di gayi ek slip, jo ek hi baar chalti hai; ya ek set-up hall ki photocopy. Aksar crew ek hall set up karti hai, us hall ki photocopy banti hai, aur crew baad mein bhi aati rehti hai, taaki koi haath ka badlaav ho to theek kar de. Ab asli naam.

## Ab Asli Naam: Configuration Management, Agentless, Control Node

Setup crew hai Ansible, configuration management ka tool. Crew desk hai control node. Back door aur chaabi hain SSH aur key. Chhote nirdesh hain modules, jo chhote Python programs hain, isliye managed node par Python chahiye. Kuch peeche na rehna hai agentless. Pehli opening ki slip hai user data, aur photocopy wala hall AMI.

## Snowflake Servers aur Terraform se Farq

Session 28 ke baad Atithi ka infrastructure ek code se ban jaata hai: instances, subnets, load balancer aur database. Par har server ke andar abhi kuch set nahi. Nginx lagana hai, ek deploy user banana hai, firewall ka ek port kholna hai, aur ek page rakhna hai. Chaaron par haath se SSH karke ye karoge, to ek server mein purana version rahega, doosre mein firewall bhoolega, teesre mein typo. Isko snowflake server kehte hain: apne aap mein unique aur nazuk. Seedha farq: Terraform infrastructure banata hai. Ansible server ke andar jaakar configure karta hai: packages, config files, users, services. Terraform ke paas state hoti hai. Ansible ke paas by default koi state nahi: wo har baar server ko dekhta hai ki abhi kaisa hai, aur playbook se milata hai. Aksar dono saath chalte hain: Terraform ke outputs se inventory banti hai, aur Ansible un servers ko configure karta hai. Containers aur Kubernetes ke zamane mein server ke andar kaam kam hua hai, par VMs, purane systems, Jenkins agents, bastion aur compliance ka kaam abhi bhi bahut hai, aur wahan Ansible roz kaam aata hai.

## Aur Kaun Se Raaste Hain

Server ko configure karne ke chaar raaste hain. Haath se SSH: kam cheezon ke liye theek, par yaad nahi rehta aur galti hoti hai. User data script: instance pehli baar chalu hote waqt ek baar chalti hai, Session 8 aur 10 mein dekha tha. Ready-made image, yaani AMI, jisse naye instances tez ban jaate hain. Aur Ansible: playbook jo kabhi bhi dobara chal sakti hai. Ye raaste ek doosre ke dushman nahi. Aksar teams Ansible se ek image banati hain, aur phir us image se instances utaarti hain. Ansible ki khaas taaqat ye hai: wo bane hue servers par bhi chal sakta hai, aur kisi ne haath se kuch badal diya ho to use wapas theek kar deta hai. Yahi configuration drift ka ilaaj hai.

## Agentless: SSH se Aana-Jaana

Ansible agentless hai. Control node, yaani jis machine se aap Ansible chalate ho, par Ansible install hota hai. Managed nodes par kuch install nahi karna: bas SSH chalu ho aur Python maujood ho. Ansible SSH se chhote Python programs, jinhe modules kehte hain, bhejta hai, chalata hai, JSON result wapas leta hai, aur temporary files hata deta hai. Isse do fayde: server par koi alag agent sambhalna ya update karna nahi, aur jis raaste se aap pehle se jaate ho, wahi raasta use hota hai. Linux session mein jo SSH key aur sudo seekha tha, wahi yahan kaam aata hai. Aur Ansible ka kaam YAML mein likha jaata hai, jo "kya hona chahiye" batata hai, "kaise karna hai" nahi.

## Lab: Control Node aur Pehla Connection

Lab: teen chhote Ubuntu VMs lo, ek control aur do targets: cloud par ya laptop par. Control par Ansible install karo, official docs ke tareeke se. pipx install ansible-core ek aam raasta hai, par apna version docs se dekh lo. Phir ansible --version chalao. Dhyaan: ansible-core sirf engine hai, ansible package mein community collections bhi aate hain. Isliye ansible-core ke saath ansible-galaxy collection install community.general chalao, warna ufw wala task "couldn't resolve module" error dega. Control par key banao: ssh-keygen -t ed25519, phir ssh-copy-id ubuntu@TARGET_IP dono targets ke liye. Test karo ki ssh ubuntu@TARGET_IP bina password ke chalta hai. Ye pehli SSH host key ko known_hosts mein daalta hai; wo na ho to host_key_checking = True ke saath Ansible "Host key verification failed" dega. Ek project folder banao aur usme ansible.cfg rakho, jisme inventory = inventory.ini likha ho, taaki har command mein -i na likhna pade. Target ka security group port 22 sirf control machine ke IP se khole.

Is session ka ticket, ATITHI-029. Mrs. Mehta kehti hain: "Do naye servers aaye hain. Dono par bilkul ek jaisa setup chahiye, aur koi haath se kuch bigaade to wo apne aap theek ho." Done when: Ansible har server tak pahunche, doosra run kuch na badle, dono pages sahi dikhein, haath ka badlaav agle run mein theek ho, aur database ka password Vault mein encrypted ho. Ant mein handover note likhna: ye bhi ki Vault print hui secret ko nahi chhupata.

## Recap aur Bridge

Recap: Terraform banata hai, Ansible configure karta hai. Ansible SSH se aata hai, kuch install nahi karta, aur drift ko wapas theek kar sakta hai. Par pehle pata hona chahiye ki kin servers par jaana hai. Wo list agla episode. Kahaani mein agla kadam: halls ki list, unke group, aur gatehouse ke raaste back halls.

---

# EPISODE 2: Inventory aur Ad-hoc Commands

## Halls ki List (sirf kahaani)

Crew ko pehle batana padta hai ki kin halls par jaana hai. Uski ek list hai, groups mein bati hui: "web" mein do front-of-house halls, "db" mein records wala hall, "agents" mein workbench wala hall. Ek hukm "web" ko diya, to do halls par; "all" ko, to chaaron par. Poore group ke notes ek folder mein, aur ek hall ke notes alag. Back passages ke halls ka koi road address nahi, to crew pehle gatehouse se jaati hai. Festival season mein halls aate jaate rehte hain, to crew apne pass se landlord se labels ke hisaab se live list maang leti hai, jaise "Role=web". Phir ek baar ke chhote hukm. "Kya tum jawab de sakte ho?", jo dekhta hai ki crew andar ja sakti hai aur event team nirdesh padh sakti hai. "Uptime batao." "Front-of-house maujood hona chahiye": pehle se hai, to kuch nahi kiya jaata. Zaroorat ho to crew duty manager ki tarah master key udhaar leti hai. Crew har hall se uske baare mein poochh bhi leti hai: kaun si event company, kaun sa road address, kitni work desks. Ek chetavni: bina likhe nirdesh ka saada bola hua hukm hamesha "badla" report hota hai, chahe kuch na badla ho. Ab asli naam.

## Ab Asli Naam: Inventory, Groups, vars, ProxyJump, Ad-hoc

Crew ki list hai inventory, aur notes hain group_vars aur host_vars. Gatehouse ka raasta hai ProxyJump. Landlord se live list hai dynamic inventory. Ek baar ke hukm hain ad-hoc commands. "Jawab de sakte ho?" hai ping module, "aisa hona chahiye" state=present, duty manager ki chaabi --become, aur hall ki jaankari facts. Saada hukm hai command ya shell.

## Kis Server Par Kaun Sa Kaam?

Ansible ko pehle batana padta hai ki kin servers par kaam karna hai. Is list ko inventory kehte hain. Servers ko groups mein baanta jaata hai: web, db, agents. Isse ek hi command poore group par chalti hai, aur har group ke liye alag settings ho sakti hain, jaise web ke liye port 80 aur db ke liye port 5432. Cloud mein servers badalte rehte hain, isliye ye list haath se bhi ho sakti hai aur automatic bhi.

## Inventory Files aur Variables

Sabse seedhi inventory:

Yahi list YAML mein bhi likh sakte ho, bas syntax alag. Settings do jagah rakhte hain: group_vars/web.yml mein poore group ki, aur host_vars/web1.yml mein ek server ki. Isse inventory file chhoti rehti hai. ansible-inventory --graph chalao to dikhega ki Ansible ne groups ko kaise samjha. Ek chhoti baat: inventory mein password mat likho. Uske liye Ansible Vault hai, jo hum Episode 4 mein dekhenge.

## Private Subnet aur Dynamic Inventory

Session 14 mein humne private subnet banaya tha, jahan servers tak seedha raasta nahi. Ansible ko wahan bhi jaana hai, to bastion se jaayega. Inventory mein ansible_ssh_common_args='-o ProxyJump=ubuntu@BASTION_IP' likho, wahi ssh -J jo humne tab seekha tha. Doosri samasya: servers Auto Scaling se aate jaate hain, to IP ki list haath se kaun likhega? Iske liye dynamic inventory hai. AWS ke liye amazon.aws.aws_ec2 plugin, jo AWS API se instances ki list nikalta hai, tags ke hisaab se filter karta hai, aur tags se groups banata hai: Role=web wale instances ek group. Is plugin ko boto3 aur AWS ki credentials chahiye, jo role ya profile se aati hain. Config file ka naam aws_ec2.yml par khatam ho, aur group ke liye keyed_groups mein key: ec2_tags.Role. Pehle haath ki list, phir dynamic.

## Ad-hoc Commands aur Modules

Ad-hoc command ek ek kaam ke liye hai. ansible web -m ping ka matlab connection aur Python ka test, ICMP ping nahi. ansible all -a "uptime" har server par command. Module ek kaam ke liye taiyaar program hai: apt, copy, file, user, service, ufw. Nginx ke liye: ansible web -m ansible.builtin.apt -a "name=nginx state=present update_cache=yes" --become. --become matlab sudo, jo Linux session ka wahi idea hai. Dhyaan do state=present: ye keh raha hai "nginx maujood hona chahiye", ye nahi ki "install karo". Agar pehle se hai to Ansible kuch nahi karega. Ye idempotency hai, jo agle episode ka dil hai. Aur setup module server ke facts nikalta hai: OS, IP, memory, jo playbook mein faisle lene ke kaam aate hain.

## Jab Module Nahi Mila: command aur shell

Kabhi kabhi koi module nahi milta. Tab command ya shell hain. Par ye idempotent nahi: har baar chalenge aur har baar "changed" bolenge, chahe kuch na badla ho. Isliye pehle module dhoondho, aur shell tabhi jab koi aur raasta na ho. Aur agar shell chalana hi pada, to Ansible ko sikhao ki kab "changed" maane: creates=/path ya changed_when. Aur shell mein pipes ya user ka text ho, to injection ka khatra, isliye command ko tarjeeh do.

## Lab: Poori Fleet par Ek Command

Lab: upar wali inventory apne targets ke IP se banao. ansible all -m ping: dono se "pong" aana chahiye. Fail ho to sabse pehle ssh haath se try karo, aur -vvv lagao. Phir ansible web -m ansible.builtin.apt -a "name=nginx state=present update_cache=yes" --become. Pehli baar "changed". Wahi command dobara: "ok", kyunki kuch badalna nahi tha. Phir ansible web -m ansible.builtin.service -a "name=nginx state=started enabled=yes" --become. Dono IP browser mein kholo: nginx ka welcome page. Cloud par security group ka port 80 bhi kholna padega. Ek server par haath se sudo systemctl stop nginx karo, aur wahi service wali command dobara chalao: Ansible use phir chalu kar dega. Ek command, poori fleet.

## Recap aur Bridge

Recap: inventory, groups, variables, ad-hoc. Ad-hoc command chhote kaam ke liye theek hai, par asli kaam ek likhi hui playbook hai jo Git mein rahe. Wo agla episode. Kahaani mein agla kadam: checklist, aur "badla ho to hi" wala kadam.

---

# EPISODE 3: Playbook aur Idempotency

## Pandrah Hukm, Ek Checklist (sirf kahaani)

Pandrah ek baar ke hukm, alag alag kaagzon par, aur kal koi nahi jaanta kis hall mein kya hua. Isliye ek checklist: naam wale kadam, vault mein rakhi, aur blueprint ki tarah review hui. Checklist batati hai kaun sa group, kya duty manager ki tarah kaam karna hai, uske notes, kadam, aur aakhir mein ek "badla ho to hi" wala kadam: agar welcome board badla, to front-of-house ko halke se dobara chalu karo. Pehli visit: chaar kadam badle. Doosri visit: kuch nahi badla, kyunki sab pehle se milta tha. Notes ki ek seedhi hai, kamzor se mazboot: pack ke apne default, group ke notes, hall ke notes, checklist ke notes, aur maukay par chillaya gaya note. Jo jitna khaas, wo utna upar. Kuch kadam sirf tab, jab hall ki event company ek khaas kism ki ho. Ek kadam har naye duty staff ke liye dohraya. Ek kadam ka jawab aage ke liye yaad rakha. Phir ek preview daura: har hall par jaao, bataao kya badlega, pehle aur baad ka farq dikhao, par kuch mat chhuo; ye saade bole hue hukm aksar chhod deta hai. Sirf ek hall par, ya sirf ek tag wale hisse par bhi chal sakta hai. Kisi ne hall do ka welcome board haath se badal diya: agli visit sirf hall do mein badlaav karti hai. Aur kuch kadam fail hone ki chhoot ke saath, aur ek koshish-aur-sambhalo wala joda. Ab asli naam.

## Ab Asli Naam: Playbook, Task, Handler, Idempotency, Precedence

Checklist hai playbook, aur kadam tasks. "Badla ho to hi" wala kadam hai handler. Doosri visit mein kuch na badalna hai idempotency. Notes ki seedhi hai variable precedence. Shart, dohrana aur yaad rakhna hain when, loop aur register. Preview daura hai --check --diff.

## Pandrah Command Ek File Mein

Ad-hoc commands shell history mein reh jaate hain, aur kal koi nahi jaanta ki kaun se server par kya chala tha. Asli setup, yaani nginx lagana, user banana, firewall kholna, page rakhna, ek file mein likha hona chahiye, jo Git mein jaaye aur jis par pull request mein review ho. Is file ko playbook kehte hain: ek YAML jisme tasks ki list hoti hai, jo ek ya zyada groups par chalti hai. Ab Atithi ka server setup bhi Git ki history mein hai, Session 16 jaisa.

## Playbook ka Dhancha

Playbook:

Upar play hai, yaani kin servers par. Har task ka naam, ek module, aur uske arguments. Ufw ka rule tabhi lagao jab ufw ko sach mein use kar rahe ho, aur dhyaan rakho ki SSH ka port pehle khula ho, warna Ansible apna hi raasta band kar dega.

## Idempotency aur Handlers

Idempotency ka matlab: playbook jitni baar chalao, natija ek jaisa. Pehli baar changed=4, doosri baar changed=0. Ansible ne dekha ki sab pehle se theek hai, to haath nahi lagaya. Isliye Ansible ko roz, ya har deploy par, chalana safe hai. Handler ek khaas task hai jo tabhi chalta hai jab use notify karne wala task sach mein kuch badle. Page badla, to nginx reload. Page nahi badla, to reload nahi. Do baatein yaad rakho. Handler play ke aakhir mein chalte hain, beech mein nahi, aur agar beech mein koi task fail ho jaye, to handler chalne se pehle hi play ruk sakti hai. Zaroorat ho to meta: flush_handlers. Aur notify mein naam bilkul wahi likhna padta hai jo handler ka hai, ek akshar bhi alag to kuch nahi chalega.

## Variables, Conditions aur Loops

Variables kai jagah se aa sakte hain. Role ke defaults sabse kamzor, phir group_vars, phir host_vars, phir play ke vars, aur command line ka -e sabse upar. Seedha yaad rakhne ka tareeka: jo jitna specific, wo utna upar. Agar ek hi variable do jagah mila, to ladder dekho. when se task sirf tab chalta hai jab shart sach ho, jaise when: ansible_facts['os_family'] == "Debian", taaki ek hi playbook apt aur dnf dono ke liye chale. loop se ek task kai cheezon par chalta hai: do ya teen ops users ek hi task se. register se kisi task ka result variable mein rakh lo aur aage use karo. Users user module aur authorized_key module se bante hain, aur wahi sudo group, jo hum Session 04 mein jaante hain.

## Pehle Dekho, Phir Karo: check, diff, tags

Production par seedha chalane se pehle dry run: ansible-playbook site.yml --check --diff. Ye batata hai ki kya badlega, aur file ka diff bhi dikhata hai, bina kuch badle. Ek chhoti sachchai: jo tasks command ya shell hain, wo check mode mein aksar skip hote hain, isliye dry run poori kahani nahi batata. --limit web1 se sirf ek server par chalao, jo pehle ek server par aazmane ke kaam aata hai. Tasks par tags laga do, jaise page, to --tags page se sirf wahi chalega. Aur jab playbook beech mein ruk jaye, to log mein dekho kaun sa task fail hua. Ansible ke error aksar saaf hote hain, bas upar se poora padho.

## Drift ka Ilaaj aur Galti Sambhalna

Ab drift ka ilaaj dekhte hain. Kisi ne web2 par haath se page badal diya. Playbook dobara chalao: sirf web2 par changed=2, yaani page aur nginx reload, aur page wapas theek. Jis server par kuch nahi badla, wahan kuch nahi hua. Yahi Ansible ki sabse badi taaqat hai. Kabhi kisi task ka fail hona normal ho sakta hai. ignore_errors har galti ko dabata hai, isliye kam use karo. Behtar hai failed_when ya changed_when se batana ki asli naakaami kya hai. Aur block ke saath rescue se wahi try aur recover ka pattern milta hai jo Bash mein tha. Rule: playbook aise likho ki wo kam bole aur jo bole, wo sach ho.

## Lab: Web Fleet Ek Playbook se

Lab: upar wali playbook site.yml mein rakho. Pehle ansible-playbook site.yml --check --diff, dekho ki kya badlega. Taaze server par ye service wale task par ruk sakta hai: nginx abhi laga nahi. Phir asli run. Dono IP browser mein kholo: har ek par apne server ka naam. Wahi playbook dobara: changed=0. Ab web2 par haath se sudo systemctl stop nginx aur page ki file badal do. Playbook phir chalao: Ansible dono cheezein wapas theek karta hai, aur sirf web2 par. Ek task mein jaan-boojh kar galat package ka naam do aur dekho ki error kaisa dikhta hai. Aakhir mein site.yml aur inventory Git mein commit karo.

## Recap aur Bridge

Recap: playbook, idempotency, handler, variables, dry run. Par ek playbook agar paanch sau line ki ho jaaye, to padhna mushkil. Wahan roles aur templates kaam aate hain, aur secrets ke liye Vault. Agla episode. Kahaani mein agla kadam: checklist pack, khaali form, aur taala-band thaili.

---

# EPISODE 4: Roles, Templates aur Vault

## Paanch Sau Line ki Checklist (sirf kahaani)

Atithi ki checklist badhti gayi: front-of-house, staff ID, darwaze ke niyam, meters, workbench ke aujaar. Sab milkar paanch sau line, aur ek badlaav doosri jagah tod deta hai. Isliye checklist pack: har kaam ka ek pack. "Baseline" pack, "front-of-house" pack, "stall desk" pack. Do alag checklists ek hi baseline pack dobara use karti hain. Har pack ke standard khaane hain: kadam, "badla ho to hi" kadam, khaali form, wo default jo koi bhi badal sake, wo notes jo mushkil se badlein, aur seedhi copy hone wali files. Khaali form mein jagah chhooti hai: "is hall ka naam ___", "darwaza number ___", aur kis kis se baat karni hai ki list. Har hall ke liye form alag bharta hai, aur lagaane se pehle jaancha ja sakta hai. Database ka password group ke notes mein ek taala-band thaili mein. Thaili ki apni chaabi kabhi vault mein nahi. Jo kadam password use karta hai, us par likha hai "zor se mat padho". Yaad rakho, thaili rakhi hui cheez ko chhupati hai; koi kadam khud password chhaap de, to thaili kuch nahi kar sakti. Aur aakhir mein crew bhi conveyor mein: saaf-jaanch, ek jaldi padhna, staging par preview visit, approval, phir asli visit. Hafte mein ek baar crew vaise bhi jaati hai, taaki haath ke badlaav mit jaayein. Crew ki chaabi key cabinet mein. Ab asli naam.

## Ab Asli Naam: Roles, Templates, Vault, Lint

Checklist pack hai role, aur khaali form Jinja2 template. Taala-band thaili hai Ansible Vault, aur thaili ki chaabi vault password file, jo Git se bahar. "Zor se mat padho" hai no_log: true. Aur conveyor mein crew hai ansible-lint, --syntax-check aur --check --diff.

## Paanch Sau Line ki Playbook

Atithi ki playbook badhti gayi: users, firewall, nginx, Docker, Jenkins agent ke liye Java. Ek file mein sab milkar paanch sau line, aur koi change ek jagah chhooe to doosri toot jaye. Isliye role. Ek role ek kaam ka package hai: baseline ka role, nginx ka role, docker ka role. Har role apni jagah, aur kai playbooks mein dobara use hota hai. Ye wahi soch hai jo Terraform ke module mein thi.

## Role ka Dhancha

Role ka standard dhancha: tasks/main.yml mein kaam, handlers/main.yml mein handler, templates/ mein templates, defaults/main.yml mein wo variables jo koi bhi badal sake, aur files/ mein seedhi copy hone wali files. ansible-galaxy init roles/nginx ye dhancha khud bana deta hai. Ek niyam: jo cheez badalni ho, use defaults mein rakho. vars ka variable bahut upar ki precedence rakhta hai, to use badalna mushkil hota hai. Role ka naam ek kaam batata ho, aur uska ek chhota README ho, jisme likha ho ki kaun se variables hain. Phir site.yml bas itna: hosts: web, roles: [baseline, nginx]. Ansible Galaxy aur collections se doosron ke roles bhi milte hain. Par unhe chalane se pehle padho, kyunki wo aapke servers par root banke chalte hain.

## Jinja2 Template

Ek config file har server ke liye thodi alag hoti hai: port, server ka naam, kisse baat karni hai. Iske liye Jinja2 template. Template mein khaali jagah {{ variable }} ki tarah likhi jaati hai, aur loops {% for %} se. Misaal:

Task:

template module template ko bharkar server par rakh deta hai. Agar file badli to handler reload karta hai. Agar kisi file ko rakhne se pehle jaanchne ka koi command ho, to task mein validate argument lagao, jisme %s temporary file ki jagah aata hai. Nginx ki ek conf.d file akeli nginx -t se nahi jaanchi ja sakti, isliye yahan hum reload ke baad curl /health se check karte hain. Isse ek galat config ko pakadna aasaan hota hai.

## Ansible Vault

Secrets, jaise database ka password, plain YAML mein Git par nahi jaane chahiye. Ansible Vault unhe encrypt karta hai: ansible-vault encrypt_string 'S3cret' --name db_password, aur output ko group_vars/db.yml mein paste karo. Chalate waqt --ask-vault-pass, ya password ki file, jo khud Git mein nahi jaati. Do galtiyan jo aksar hoti hain. Pehli: password ki file .gitignore mein nahi. Doosri: log mein secret dikh jaana. Isliye jis task mein secret chalta ho, us par no_log: true. Aur ek sachchai: Vault ek encrypted file hai, poori secrets management nahi. Production mein secrets aksar cloud ke secret manager se aate hain, jaise Session 13 mein Secrets Manager, aur Ansible unhe chalate waqt padhta hai. Vault ka password Jenkins ya Actions ke credentials mein rakho.

## Roz ka Tareeka: Lint, Test aur Pipeline

Ansible ko bhi pipeline mein lagao. Jab koi playbook ya role badle, pull request par ansible-lint aur ansible-playbook --syntax-check chalein, Session 18 aur 20 wale stages ki tarah. Phir staging par --check --diff, aur approval ke baad asli run. Roles ko container mein aazmane ke liye Molecule jaisa tool hota hai, par shuru mein zaroori nahi. Kuch teams playbook ko hafte mein ek baar bhi chalati hain, taaki jo servers drift ho gaye hon wo wapas theek ho jayein. Dhyaan: Ansible jo SSH key use karta hai, wo bahut taaqatwar hai, isliye use pipeline ke credentials mein rakho, aur sirf pipeline ko chalane do.

## Lab: Nginx ka Role

Lab: ansible-galaxy init roles/nginx chalao. Pichhli playbook ke tasks tasks/main.yml mein, handler handlers/main.yml mein, aur defaults/main.yml mein app_port: 80 aur server_name: atithi.example. Phir templates/atithi.conf.j2, jo upar wala template hai. site.yml mein sirf hosts: web, become: true, roles: [nginx]. Chalao. Ab -e app_port=8080 ke saath chalao aur dekho ki config badli aur nginx reload hua. Ubuntu ki default nginx site port 80 par pehle se hai, isliye role mein ek task jodo jo /etc/nginx/sites-enabled/default hata de, tab curl /health par ok milega, warna 404. Phir ansible-vault encrypt_string se ek db_password banao, group_vars/db.yml mein rakho, aur ek task banao jisme no_log: true ho. pipx install ansible-lint karke ansible-lint chalao, aur jo cheezein wo batata hai unhe theek karo. ansible-galaxy init ki khaali meta aur tests files par bhi wo shikayat karega, aur role ke variables par nginx_ jaisa prefix maangega, isliye asli roles mein nginx_app_port likhte hain.

## Recap aur Bridge

Recap: roles, templates, Vault aur pipeline. Ab Atithi ke paas poora infrastructure hai, jise Terraform banata hai aur Ansible configure karta hai. Dono AWS par. Par Atithi ab ek doosre cloud ke saath bhi kaam karne wala hai: Azure. Wahi VMs, wahi networks, bas naam alag. Aur uske saath ek ready-made DevOps platform. Agla session. Kahaani mein agla kadam: doosra landlord, aur uska ready-made head office.
