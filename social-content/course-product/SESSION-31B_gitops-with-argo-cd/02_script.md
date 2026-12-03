# ✍️ 02: SCRIPT — SESSION-31B: GitOps with Argo CD (optional)
### *DevOps with AI: Build, Ship, Fix — Original Hinglish Script (Faceless Production Edition)*
*Rules: 3s visual hook + promise + course story (Atithi Hotels) + hands-on lab in every episode + binge bridge. Topic map: `SYLLABUS_BLUEPRINT.md` (original wording). Story words: `ANALOGY_STORY.md` (version 2). Story scenes use story words only; real names come in a separate "Ab asli naam" scene; teaching and lab scenes use real names only.*

## 🎯 Production Metadata
- **Script ID:** `DEVOPS-S31B`
- **Story version:** v2 (2026-12-03). Capstone module roll-out.
- **Focus:** GitOps (declarative, versioned, pulled, continuously reconciled), push vs pull deploys, two repos (app and config), Argo CD parts, install (and the `--server-side` fix), first login, `Application` (source, destination, project), Sync Status vs Health Status, manual and automated sync, `prune` and `selfHeal`, polling time and webhooks, drift repair, Kustomize base and overlays, promotion by pull request, `argocd app diff`, a bad release and rollback by `git revert`, secrets in Git (never plain), `AppProject`, `ApplicationSet`, repo credentials, how it replaces the deploy step of the capstone, limits
- **Builds on:** Session 16B (pull request, review, revert), Session 20 (secrets, least privilege), Session 22 (image, tag), Session 23 to 25 (Kubernetes, Deployment, Service, namespaces), Session 26 (monitoring), Session 27 (drift), Session 31 (capstone pipeline and its `deploy.sh`)
- **Story position:** Zoom level 3, head office and the expo. Ab foreman har nayi stall khud pahunchane nahi jaata. Expo mein ek **site warden** rehta hai, jo **config vault** mein rakhe standing orders ko asli expo se har kuch minute milata hai, aur farq mile to theek kar deta hai.
- **Story words introduced:** site warden (Argo CD), config vault (the config repo), app vault (the app repo), foreman dhakelta hai, warden kheenchta hai (push vs pull), warden ka daftar (the `argocd` namespace), warden ka assignment card (`Application`), do batti: "vault jaisa?" aur "theek chal raha?" (Sync Status, Health Status), do switch: "jo vault se hata, wo expo se bhi hatao" aur "haath ka badlaav wapas karo" (`prune`, `selfHeal`), warden ki ghanti (webhook to Argo CD), base orders aur section ke badlaav (Kustomize base and overlays), warden ka permit (`AppProject`), ek template se kai assignment cards (`ApplicationSet`). Vault, sudhaar entry, standing order, stall, stall design, edition label, expo sections, expo coordinator, foreman, conveyor, chief architect, key cabinet, read-only vault pass, concierge, control room pichhle sessions se.
- **Lab project:** Atithi's `rooms-service` on a local `kind` cluster, deployed only from a config repo: manual sync, auto-sync with self-heal, dev and prod overlays, a deliberate bad release rolled back by `git revert`, and a project that refuses a wrong namespace.
- **Cost rule:** everything runs on a local `kind` cluster, so nothing is billed. Delete the cluster at the end. If you use a real cloud cluster, delete it the same day.
- **Tested with:** Argo CD 3.6.1 on Kubernetes 1.37 (`kind`), November 2026. Version numbers change quickly, so check the release page before you record or teach.
- **Episodes:**
  - Episode 1: Git hi Sach Hai: GitOps aur Argo CD ka Install
  - Episode 2: Application: Sync, Health, Auto-sync aur Self-heal
  - Episode 3: Naya Version: Overlays, Promotion aur Rollback
  - Episode 4: Guard Rails: Project, ApplicationSet aur Capstone ke Saath

---

# 📺 EPISODE 1: Git hi Sach Hai

### [00:00 – 02:35] Scene 1: Raat ke Teen Baje ka Haath ka Badlaav (sirf kahaani)
**[VISUAL: The production section of the expo at 3 a.m. Someone at the coordinator's reception changes a standing order by hand: "housekeeping stalls: 5". The vault still says 3. A week later the conveyor runs again, the number drops back, and guests queue without anyone knowing why. Then the new way. Four cards: the orders are written down; the written orders live in a vault; someone pulls them in by themselves; and keeps comparing and repairing. Two pictures. Left: the foreman outside the expo carrying a ring of the expo's keys, pushing stalls in. Right: a site warden already living inside the expo, reading a config vault through a thin one-way arrow; the keys never leave. Two vaults: the app vault with the blueprints, where the foreman makes stall designs; and the config vault with only standing orders, which the warden reads. The foreman's last job becomes: put the new design in the catalogue, and change one edition label in the config vault. The question "prod mein ye kisne badla?" is answered in the vault's book, not in someone's memory. The warden's office is its own section of the expo, with a comparer, a vault reader, a front desk and screen, a short-term memory, a login desk, a messenger and a template clerk. Setting up the office: the plain way fails with "Too long"; the server-side way works.]**

**(Voiceover):**
Raat ke teen baje housekeeping par bheed badhi. Kisi ne coordinator ki reception par jaakar haath se standing order badal diya: paanch stalls. Kaam ho gaya. Par vault mein ab bhi teen likha hai. Agle hafte conveyor chali, number wapas teen, aur kisi ko samajh nahi aaya ki guests ki line kyun lambi hai. Sawaal seedha: agar vault hi sach hai, to expo apne aap vault jaisa kyun nahi rehta? Isliye chaar niyam. Orders likhe hue hon. Likhe orders vault mein hon. Koi unhe khud kheench kar lagaye. Aur baar baar milaye aur theek kare. Ab tak foreman expo ke bahar se, expo ki chaabiyon ka guchha lekar, stalls andar dhakelta tha. Workshop par koi daaka dale, to expo ki chaabi bhi gayi. Naya tareeka: ek **site warden**, jo expo ke andar hi rehta hai, aur bahar vault ko padhta hai. Chaabi andar rehti hai. Do vault: app vault, jisme blueprints hain aur jahan foreman stall design banata hai; aur **config vault**, jisme sirf standing orders hain, jo warden padhta hai. Foreman ka aakhri kaam ab bas itna: naya design catalogue mein rakho, aur config vault mein ek edition label badlo. Aur "prod mein ye kisne badla?" ka jawab vault ki book mein hai, kisi ki yaadasht mein nahi. Warden ka apna daftar expo ke ek section mein hai: ek milane wala, vault padhne wala, front desk aur screen, chhoti yaadasht, login desk, sandesh wala, aur template clerk. Daftar lagane ka seedha tareeka "Too long" bolta hai; server ki taraf se lagane wala tareeka chalta hai. Ab asli naam.

### [02:35 – 03:10] Scene 2: Ab Asli Naam: GitOps, Argo CD, Push vs Pull
**[VISUAL: A decoder card: written orders in a vault, pulled and compared → GitOps (declarative, versioned, pulled, continuously reconciled); the hand change → drift; the site warden → Argo CD; the foreman pushing with the expo's keys → push deploys with cluster credentials in CI; the warden inside → pull deploys; the app vault / config vault → the app repo / the config repo of manifests; the warden's office → the `argocd` namespace; comparer, vault reader, front desk, memory, login desk, messenger, template clerk → application controller, repo server, API server and UI, Redis, Dex, notifications, ApplicationSet controller; the server-side way → `kubectl apply --server-side --force-conflicts`.]**

**(Voiceover):**
Likhe hue, vault mein rakhe, kheenche aur baar baar milaye gaye orders hain GitOps. Site warden hai Argo CD. Foreman ka dhakelna hai push deploy, warden ka kheenchna pull deploy. App vault aur config vault hain app repo aur config repo. Warden ka daftar hai `argocd` namespace, aur server ki taraf se lagana `--server-side` apply.

### [03:10 – 04:05] Scene 3: Raat ke Teen Baje, Ek `kubectl edit`
**[VISUAL: A production namespace at 3 a.m. An engineer runs `kubectl edit deployment rooms` and changes the replica count. Git still says 3. A diff icon between the repo and the live cluster glows red, but nobody is looking at it.]**

**(Voiceover):**
Raat ke teen baje, rooms-service par load badha. Ek engineer ne jaldi mein `kubectl edit` kiya aur replicas badha diye. Kaam ho gaya. Par Git mein ab bhi purana number hai. Agle hafte pipeline chali, number wapas ghat gaya, aur kisi ko samajh nahi aaya ki users ki line kyun lambi ho gayi. Ye wahi drift hai jo Session 27 mein Terraform ke saath dekha tha, ab Kubernetes ke andar. Sawaal: agar Git hi sach hai, to cluster apne aap Git jaisa kyun nahi rehta? Is session ka jawab GitOps hai.

### [04:05 – 05:05] Scene 4: GitOps ke Chaar Niyam
**[VISUAL: Four cards in a row: "described in files" (declarative), "kept in Git" (versioned), "pulled automatically", "continuously compared and repaired". Under them a loop: Git → agent → cluster → compare → fix.]**

**(Voiceover):**
GitOps ke chaar niyam. Ek: jo cluster mein hona chahiye, wo files mein likha ho, yaani manifests, jaise Session 24 ke Deployment aur Service. Do: wo files Git mein rahein, to har badlaav ka naam, tareekh aur review ho. Teen: koi agent unhe khud kheench kar lagaye. Chaar: wo agent baar baar milaye ki asli cluster Git jaisa hai ya nahi, aur farq ho to theek kare. Chaar niyam milkar ek simple baat banate hain: Git mein change karo, cluster apne aap badal jaata hai, aur cluster mein haath se change karo to wo wapas ho jaata hai.

### [05:05 – 06:35] Scene 5: Push vs Pull, aur Do Repo
**[VISUAL: Left, "push": Jenkins outside the cluster with cluster credentials, pushing a release in. Right, "pull": Argo CD inside the cluster reading a config repo, with a thin one-way arrow from Git. A red label on the left: "cluster credentials live in CI". A green label on the right: "credentials stay inside".]**

**(Voiceover):**
Session 31 mein Jenkins ne `deploy.sh` ke saath container ko server par bheja. Isse push kehte hain, aur uske liye Jenkins ke paas target ki credentials chahiye: Kubernetes par cluster ke credentials, CI ke andar. Agar CI par hamla ho, to cluster ki chaabi bhi gayi. Pull ulta hai: Argo CD cluster ke andar rehta hai, aur bahar Git ko padhta hai. Credentials andar hi rehti hain, aur CI ko sirf config repo mein likhne ka haq chahiye. Isliye do repo rakhte hain. Ek app repo, jisme code hai, jis par CI test aur image banata hai. Aur ek config repo, jisme sirf manifests hain, jo Argo CD padhta hai. CI ka kaam banta hai: nayi image registry mein rakho, aur config repo mein image tag badlo. Ek aur faayda: "prod mein ye kisne badla?" ka jawab `git log` mein hota hai, kisi ke terminal history mein nahi.

### [06:35 – 07:50] Scene 6: Argo CD ke Hisse aur Install
**[VISUAL: The `argocd` namespace with seven small boxes: application controller (compares), repo server (reads Git and builds manifests), API server and UI, Redis (cache), Dex (login), notifications, ApplicationSet controller. Then the terminal: `kubectl create namespace argocd`, and the `kubectl apply --server-side` command. A red error for the plain `kubectl apply`.]**

**(Voiceover):**
Argo CD cluster ke andar apne namespace `argocd` mein chalta hai. Uske hisse: application controller, jo Git aur cluster ko milata hai. Repo server, jo Git padhkar manifests banata hai. API server aur UI. Redis cache ke liye, Dex login ke liye, aur notifications aur ApplicationSet ke controller. Install ek manifest se hota hai, par ek jaal hai. Seedha `kubectl apply` karo to ApplicationSet ki CRD par error aata hai: `Too long: may not be more than 262144 bytes`, kyunki client-side apply ek bada annotation likhta hai. Hal: `kubectl apply --server-side --force-conflicts`. Aur URL mein `stable` ki jagah ek pakka version likho, taaki aaj aur kal ka install ek jaisa ho. Humare test mein sab pods ek minute mein Running ho gaye.

### [07:50 – 11:50] Scene 7: Lab: kind par Argo CD
**[VISUAL: `kind create cluster --name argo`, then the namespace and the server-side apply with a pinned version, then `kubectl -n argocd get pods`. The initial password command, `kubectl port-forward svc/argocd-server -n argocd 8080:443`, the browser on `https://localhost:8080` with a certificate warning, the login page.]**

**(Voiceover):**
Is session ka ticket, ATITHI-031B. Mrs. Mehta kehti hain: "Naya feature jaldi aaye, par site tootay nahi, aur raat ko koi haath se kuch badal de to wo apne aap theek ho jaye." Done when: Application Git ke folder ko follow kare, haath ka badlaav selfHeal se wapas ho, ek commit sirf dev badle, aur kharab release `git revert` se theek ho. Ant mein handover note likhna.

Lab. Session 23 ka `kind` cluster banao: `kind create cluster --name argo`. Phir:
```bash
kubectl create namespace argocd
kubectl apply -n argocd --server-side --force-conflicts \
  -f https://raw.githubusercontent.com/argoproj/argo-cd/v3.6.1/manifests/install.yaml
kubectl -n argocd get pods
```
Jab sab Running ho, pehla password nikalo: `kubectl -n argocd get secret argocd-initial-admin-secret -o jsonpath='{.data.password}' | base64 -d`, ya `argocd admin initial-password -n argocd`. Phir `kubectl port-forward svc/argocd-server -n argocd 8080:443` aur browser mein `https://localhost:8080`. Certificate ki chetavani local test mein normal hai. User `admin`, wahi password. Terminal ke liye `argocd` CLI bhi lagao aur `argocd login localhost:8080 --username admin --insecure` se login karo. Pehli cheez: password badlo, aur initial secret hata do, kyunki wo ek khula taala hai. Ek GitHub repo `atithi-config` banao, aur usme `rooms/deployment.yaml` aur `rooms/service.yaml` rakho, jaise Session 24 mein likhe the, jisme CPU request ho.

### [11:50 – 12:15] Scene 8: Recap aur Bridge
**[VISUAL: A card: "Git = truth · pull, not push · app repo + config repo · Argo CD inside the cluster · install server-side · pin the version".]**

**(Voiceover):**
Recap: GitOps ka matlab hai Git hi sach. Argo CD kheenchta hai, credentials andar rehti hain, aur do repo. Install server-side, aur version pakka. Ab Argo CD ko pehla kaam do: ek Application. Kahaani mein agla kadam: warden ka assignment card, aur uski do batti.

---

# 📺 EPISODE 2: Application

### [00:00 – 02:00] Scene 1: Assignment Card aur Do Batti (sirf kahaani)
**[VISUAL: The warden's assignment card with three questions: where are the orders (which vault, which edition, which folder), where to apply them (which expo, which section), under which permit. Two lights on the card. First light: "vault jaisa hai?" (matches / does not match / unknown). Second light: "theek chal raha hai?" (healthy / starting / broken / missing). Four combinations in a small grid. Applying orders by hand with a button, or automatically. Two switches next to "automatic": "jo vault se hataya, wo expo se bhi hatao" and "haath ka badlaav wapas karo"; both off unless turned on. The warden puts a small tag on everything it owns. A clock: the warden walks to the vault about every three minutes; a bell from the vault brings it at once. Someone sets housekeeping to five stalls by hand: with the second switch off, the light shows "not like the vault" but nothing changes; with it on, the number snaps back in seconds. A stall's extension removed by hand comes back too.]**

**(Voiceover):**
Warden ko kaam dene ke liye ek assignment card. Usme teen sawaal. Orders kahan hain: kaun sa vault, kaun sa edition, kaun sa folder. Kahan lagane hain: kaun sa expo, kaun sa section. Aur kis permit ke saath. Card par do batti. Pehli: kya expo vault jaisa hai? Doosri: kya jo chal raha hai, wo theek chal raha hai? In dono ko mila dena sabse aam galti hai. Orders lagane ke do tareeke: haath se button dabao, ya apne aap. "Apne aap" ke saath do switch. Ek: jo vault se hata, wo expo se bhi hatao. Do: haath ka badlaav wapas karo. Dono tab tak band, jab tak aap chalu na karo. Warden har cheez par ek chhota tag lagata hai, taaki pata rahe kaun si cheez uski hai. Warden lagbhag har teen minute vault tak jaata hai; vault ghanti bajaye to turant. Ab kisi ne haath se housekeeping ki stalls paanch kar di. Doosra switch band ho, to batti kehti hai "vault jaisa nahi", par expo waisa hi rehta hai. Switch chalu, to kuch second mein number wapas. Aur kisi ne stall ka extension number hi hata diya, to wo bhi wapas aa jaata hai. Ab asli naam.

### [02:00 – 02:20] Scene 2: Ab Asli Naam: Application, Sync, Health, Auto-sync
**[VISUAL: A decoder card: the assignment card → an `Application` (`source`: repo, revision, path; `destination`: cluster, namespace; `project`); first light → Sync Status (Synced, OutOfSync, Unknown); second light → Health Status (Healthy, Progressing, Degraded, Missing); the button → manual sync (`argocd app sync`); automatic → `syncPolicy.automated`; "remove what the vault removed" → `prune: true`; "undo hand changes" → `selfHeal: true`; the small tag → the `argocd.argoproj.io/tracking-id` annotation; every three minutes → the default poll (about 3 minutes, with jitter); the vault's bell → a webhook to Argo CD.]**

**(Voiceover):**
Assignment card hai `Application`. Pehli batti hai Sync Status, doosri Health Status. Button hai manual sync, aur "apne aap" hai `automated`. Do switch hain `prune` aur `selfHeal`. Chhota tag hai tracking annotation, aur vault ki ghanti webhook.

### [02:20 – 03:15] Scene 3: Application ka YAML
**[VISUAL: An `Application` card with three questions: "where is the manifest?" (repo, revision, path), "where should it run?" (cluster, namespace), "who may do this?" (project). Beside it the YAML.]**

**(Voiceover):**
Argo CD ko teen sawaal ka jawab chahiye. Manifest kahan rakha hai: repo, branch aur folder. Kahan lagana hai: kaun sa cluster aur kaun sa namespace. Aur kis ijaazat ke saath: project. Ye teen jawab ek `Application` object mein likhte hain:
```yaml
apiVersion: argoproj.io/v1alpha1
kind: Application
metadata:
  name: rooms
  namespace: argocd
spec:
  project: default
  source:
    repoURL: https://github.com/YOUR_ORG/atithi-config.git
    targetRevision: main
    path: rooms
  destination:
    server: https://kubernetes.default.svc
    namespace: atithi
  syncPolicy:
    syncOptions:
      - CreateNamespace=true
```
`https://kubernetes.default.svc` ka matlab wahi cluster jisme Argo CD khud chal raha hai. `CreateNamespace=true` se namespace khud ban jaata hai.

### [03:15 – 04:05] Scene 4: Synced Hai Ya Healthy?
**[VISUAL: The Application tile with two badges. Sync Status: Synced, OutOfSync, Unknown. Health Status: Healthy, Progressing, Degraded, Missing. A 2 by 2 grid showing four combinations with one-line meanings.]**

**(Voiceover):**
Application par do alag badge dikhte hain. Sync Status poochta hai: cluster Git se milta hai ya nahi, yaani Synced ya OutOfSync. Health Status poochta hai: jo chal raha hai wo theek chal raha hai ya nahi: Healthy, Progressing, Degraded ya Missing. Pehle sync se pehle Application OutOfSync aur Missing dikhta hai, kyunki Git mein manifest hai par cluster mein kuch nahi. Sync ke baad Synced aur Progressing, aur pods ready hote hi Healthy. Aage dekhenge: ek kharab release Synced bhi ho sakta hai aur Healthy nahi.

### [04:05 – 05:05] Scene 5: Sync: Haath Se, Phir Apne Aap
**[VISUAL: `argocd app sync rooms` and the UI Sync button. A diff panel before sync. Then the `syncPolicy.automated` block with `prune` and `selfHeal`, each with a one-line description. A tracking annotation `argocd.argoproj.io/tracking-id` on the Deployment.]**

**(Voiceover):**
Sync ka matlab hai Git ke manifest ko cluster par lagana. Haath se: UI ka Sync button, ya `argocd app sync rooms`. Argo CD har object par ek annotation `argocd.argoproj.io/tracking-id` lagata hai, taaki jaane ki kaun si cheez uski hai. Automatic ke liye `syncPolicy` mein `automated` likhte hain. Do switch ka dhyaan: `prune: true` ka matlab hai ki jo cheez Git se hat gayi, wo cluster se bhi hat jaaye. `selfHeal: true` ka matlab hai ki cluster mein haath se kuch badla to wapas Git jaisa ho. Dono default mein band hain, yaani sirf `automated` likhna kaafi nahi.

### [05:05 – 06:15] Scene 6: Kitni Jaldi Pata Chalta Hai, aur Drift ka Ilaaj
**[VISUAL: A timeline. A commit at 0:00. Argo CD's poll arrives later; a bar labelled "about 3 minutes, sometimes more" and a bolt labelled "webhook: seconds". Then `kubectl scale deployment rooms --replicas=5`: OutOfSync with self-heal off, and the number snapping back in seconds with self-heal on.]**

**(Voiceover):**
Git mein badlaav karo to Argo CD ko kitni der mein pata chalta hai? Default mein wo har teen minute ke aas paas repo ko dekhta hai, jitter ke saath. Humare test mein ek commit ko cluster tak pahunchne mein lagbhag paanch minute lage. Usse pehle chahiye to UI mein refresh dabao, ya repo mein webhook lagao, jo seconds mein bata deta hai. Ab drift. `selfHeal` band ho aur aap `kubectl scale` se replicas paanch kar do, to Application OutOfSync dikhata hai, par cluster ko wahin chhod deta hai. `selfHeal` chalu karo, to kuch seconds mein replicas wapas Git wale number par aa jaate hain. Humare test mein haath se hataya hua Service bhi kuch seconds mein wapas aa gaya.

### [06:15 – 09:15] Scene 7: Lab: Pehla Sync aur Drift
**[VISUAL: Apply the `Application`. The tile turns OutOfSync and Missing. Click Sync, it turns Synced and Healthy. Change `replicas` in Git, wait or refresh. Then `kubectl scale` by hand, then `selfHeal: true` added and the number snapping back.]**

**(Voiceover):**
Lab. Upar wala Application apne repo ke URL ke saath `kubectl apply -f` karo. Tile OutOfSync aur Missing dikhegi. Sync dabao: Synced, phir Healthy, aur `kubectl -n atithi get pods` mein do pods. Ab Git mein `replicas` ko teen karo, commit karo, aur refresh dabao ya intezaar karo. Phir `syncPolicy` mein `automated: {prune: true}` jodo. `kubectl -n atithi scale deploy rooms --replicas=5` karo: OutOfSync, par number wahin atka rehta hai. Ab `selfHeal: true` jodo, aur dekho ki number kuch seconds mein teen par wapas. Aakhir mein `kubectl -n atithi delete svc rooms` karo aur dekho ki Service wapas aa jaati hai.

### [09:15 – 09:45] Scene 8: Recap aur Bridge
**[VISUAL: A card: "Application = where, what, who · Sync vs Health · automated needs prune and selfHeal switches · poll ≈ 3 min, webhook = seconds · drift heals".]**

**(Voiceover):**
Recap: Application, do alag badge, auto-sync ke do switch, aur drift ka ilaaj. Ab ek asli sawaal: naya version dev se prod tak kaise jaaye, aur kuch kharab ho to wapas kaise aayein. Kahaani mein agla kadam: base orders, har section ka badlaav, aur sudhaar entry se wapasi.

---

# 📺 EPISODE 3: Naya Version

### [00:00 – 04:55] Scene 1: Naya Edition Label Kahan Se Aata Hai (sirf kahaani)
**[VISUAL: The foreman's conveyor from the app vault: inspect, make the stall design, X-ray, catalogue. Its last station only opens a review request in the config vault that changes one edition label; the conveyor has no arrow into the expo. The chief architect reviews, the request joins the master, the warden brings the new design into the expo. In the config vault: base orders shared by every section, and a small page of changes per section: dev (one stall, section "atithi-dev"), prod (three stalls, section "atithi-prod"). Promotion: the label changes first on the dev page; when dev is fine, the same one line on the prod page. Before joining, the warden shows a preview of exactly what will change in prod. A bad release: an edition label that is not in the catalogue. The first light says "vault jaisa", the second says "abhi shuru ho raha hai"; a new stall cannot get its design, the old stalls still serve guests. Going back: a correction entry in the config vault; in seconds the second light turns healthy. The warden's own "go back" button is refused while automatic is on, because the warden would undo it at once. Two more ways shown small: two full sets of stalls with the extension switched from one to the other; a few new stalls among many old ones. A password written plain in the config vault is crossed out; three ways to keep it locked: a pouch only the expo can open, a reference to the landlord's safe, a file locked with the team's key.]**

**(Voiceover):**
Naya version aise chalta hai. App vault mein badlaav, foreman ki conveyor jaanch karti hai, stall design banati hai, X-ray karti hai, aur catalogue mein edition label ke saath rakhti hai, bilkul Session 31 jaisa. Aakhri station alag hai: wo config vault mein sirf ek line badalta hai, naya edition label, aur ek review request kholta hai. Conveyor ke paas expo ki koi chaabi nahi. Chief architect review karta hai, request master mein milti hai, aur warden naya design expo mein laata hai. Config vault mein base orders, jo har section ke liye same hain, aur har section ka ek chhota badlaav ka panna: dev mein ek stall, prod mein teen. Promotion ka matlab: pehle dev ke panne par label badlo, dev theek ho, to prod ke panne par wahi ek line. Milane se pehle warden ek preview dikhata hai ki prod mein bilkul kya badlega. Ab kharab release: aisa edition label jo catalogue mein hai hi nahi. Pehli batti kehti hai "vault jaisa", doosri kehti hai "abhi shuru ho raha hai": nayi stall ko design nahi mila, aur purani stalls guests ko serve kar rahi hain. "Vault jaisa" ka matlab sahi nahi, bas vault jaisa. Wapasi config vault mein ek sudhaar entry se, aur kuch second mein doosri batti hari. Warden ka apna "wapas jao" button, automatic ke saath, mana hai, kyunki warden use turant undo kar dega. Do aur tareeke chhote mein: stalls ke do poore set, aur extension ko ek se doosre par badal do; ya bahut purani stalls ke beech kuch nayi. Aur config vault mein saaf likha password kabhi nahi. Teen taala-band raaste: ek thaili jise sirf expo khol sake, landlord ki tijori ka hawala, ya team ki chaabi se band file. Ab asli naam.

### [04:55 – 05:30] Scene 2: Ab Asli Naam: Overlays, Promotion, Rollback, Secrets
**[VISUAL: A decoder card: the conveyor's last station → CI updates the image tag in the config repo by pull request; base orders → a Kustomize `base`; the section's page → an overlay (`overlays/dev`, `overlays/prod`); the edition label line → `images: newTag`; promotion → a pull request to dev, then to prod; the warden's preview → `argocd app diff --refresh`; a label not in the catalogue → `ImagePullBackOff`; "vault jaisa" but starting → Synced and Progressing; the correction entry → `git revert`; the refused button → `argocd app rollback` with auto-sync on; two full sets → blue-green by switching the Service selector; a few new among old → a canary by pod count; the three locked ways → Sealed Secrets, External Secrets with a cloud secret manager, SOPS.]**

**(Voiceover):**
Conveyor ka aakhri station hai config repo mein image tag ka pull request. Base orders hain Kustomize `base`, aur section ka panna overlay. Warden ka preview hai `argocd app diff`. Synced par Progressing ka matlab: Git jaisa, par theek nahi. Sudhaar entry hai `git revert`. Teen taala-band raaste hain Sealed Secrets, External Secrets aur SOPS.

### [05:30 – 06:20] Scene 3: Naya Image Tag Kahan Se Aata Hai
**[VISUAL: A CI pipeline from the app repo: test, image, scan, registry. A last stage "update config repo" opens a pull request that changes one image tag in the config repo. Argo CD then rolls it out. The pipeline has no arrow into the cluster.]**

**(Voiceover):**
GitOps mein naya version aise chalta hai. App repo mein badlaav, CI pipeline test karti hai, image banati hai, scan karti hai, aur registry mein tag ke saath rakhti hai, bilkul Session 31 jaisa. Aakhri stage alag hai: wo config repo mein sirf ek line badalta hai, naya image tag, aur ek pull request kholta hai. Reviewer use review karta hai, jaise Session 16B mein. Merge hote hi Argo CD naya tag cluster par lagata hai. Pipeline ko cluster ke credentials kabhi nahi chahiye.

### [06:20 – 06:50] Scene 4: Base aur Overlay: Dev aur Prod
**[VISUAL: A folder tree. `base/` with `deployment.yaml`, `service.yaml`, `kustomization.yaml`. `overlays/dev/kustomization.yaml` (replicas 1, namespace `atithi-dev`) and `overlays/prod/kustomization.yaml` (replicas 3, namespace `atithi-prod`). Two Applications pointing at the two overlay folders.]**

**(Voiceover):**
Dev aur prod mein zyadatar cheezein ek jaisi hoti hain, bas replicas, namespace aur image tag alag. Isliye Kustomize: ek `base` folder mein common manifests, aur har environment ka ek chhota overlay. Argo CD Kustomize aur Helm dono ko seedha samajhta hai, kuch extra install nahi karna.
```yaml
# overlays/prod/kustomization.yaml
resources:
  - ../../base
namespace: atithi-prod
replicas:
  - name: rooms
    count: 3
images:
  - name: rooms
    newTag: "1.0.0"
```
`overlays/dev` mein wahi, par `count: 1` aur `namespace: atithi-dev`. Phir do Application, ek `overlays/dev` par aur ek `overlays/prod` par. Image tag sirf `images` mein badalta hai.

### [06:50 – 07:45] Scene 5: Promotion: Pehle Dev, Phir Prod, Diff ke Saath
**[VISUAL: A pull request that changes `newTag` in `overlays/dev`. Dev turns green. A second pull request changes the same line in `overlays/prod`. Before merging, `argocd app diff rooms-prod --refresh` prints the one-line image change.]**

**(Voiceover):**
Promotion ka matlab hai wahi image tag pehle dev mein, aur jab dev theek ho, prod mein. Har step ek pull request: dev ki file badlo, Argo CD dev par lagata hai, tum dekhte ho. Phir prod ki file mein wahi ek line, review ke saath. Merge se pehle `argocd app diff rooms-prod --refresh` chalao: wo bilkul batata hai ki cluster mein kya badlega, humare test mein sirf `image: rooms:s22` se `rooms:s31`. Yaani prod mein kya jaa raha hai, ye deploy se pehle review mein dikh jaata hai.

### [07:45 – 10:35] Scene 6: Kharab Release aur Rollback: Git Revert
**[VISUAL: A commit with an image tag that does not exist. The tile says Synced but Progressing, and one new pod is `ImagePullBackOff` while the two old pods still serve users. `argocd app rollback` refused. Then `git revert` and the tile healing in seconds.]**

**(Voiceover):**
Ab jaan-boojh kar kharab release: image tag jo registry mein hai hi nahi. Application dikhata hai Synced, kyunki cluster Git jaisa hi hai, par Health Progressing, kyunki naya pod `ImagePullBackOff` mein hai. Rolling update ki wajah se purane pods abhi users ko serve kar rahe hain. Synced ka matlab sahi nahi hota, Git jaisa hota hai. Rollback ka natural tareeka Git mein hai: `git revert` aur push. Humare test mein revert ke kuch seconds baad Application wapas Healthy tha. Ek jaal: `argocd app rollback rooms 1` auto-sync ke saath mana hai, error aata hai ki rollback cannot be initiated when auto-sync is enabled, kyunki Argo CD use turant undo kar deta. Isliye rollback hamesha Git ka badlaav hai. `argocd app history rooms` purane syncs ki list dikhata hai.

Kharab release se bachne ke do aur tareeke, jo lab guide mein optional hain. Blue-green: purana aur naya version dono chalte hain, aur Service ka selector ek se doosre par badal do. Humare test mein chaalis mein se chaalis requests naye version par chali gayin, aur selector wapas karte hi sab purane par. Yahi turant rollback hai, bas ek line ka badlaav, aur GitOps mein wo line Git mein jaati hai. Ek baat: patch ke turant baad ek baar purana jawab dikha, to kuch second ruk ke check karo. Canary: naye version ke sirf kuch pods. Plain Service sirf pods ki ginti se baantti hai: das mein se ek pod par do sau mein se satrah requests, yaani saade aath percent, aur teen mein se ek par chhattis percent. To paanch percent chahiye to bees mein ek pod. Sahi percent ke liye Gateway API ya service mesh chahiye, jo humne nahi aazmaya.

### [10:35 – 11:35] Scene 7: Secrets Git Mein Nahi
**[VISUAL: A Kubernetes Secret manifest with a base64 value, crossed out in red in the config repo. Next to it three options: an encrypted secret that only the cluster can open, a reference to a cloud secret manager, and an encrypted file with a team key.]**

**(Voiceover):**
Ek sawaal turant uthta hai: secrets ka kya? Secret ka manifest Git mein plain mat daalo, base64 sirf encoding hai, Session 25 aur Session 20 ki wahi baat. Teen raaste hain, aur teeno alag tool hain jo Argo CD ke saath chalte hain. Sealed Secrets, jise sirf cluster khol sake. External Secrets, jo cloud ke secret manager se padhta hai. Ya SOPS jaisi encrypted file, jo team ki key se khulti hai. Tool apni team ke saath chuno, aur uska doc padho. Sabka niyam ek hai: config repo mein jo bhi hai, wo public hone par bhi nuksaan na kare.

### [11:35 – 14:30] Scene 8: Lab: Overlay, Promotion aur Revert
**[VISUAL: Restructure the repo into `base` and `overlays`. Two Applications. A commit changing the dev tag. A bad tag in prod, Progressing. `git revert`, Healthy again. `argocd app diff` before a change.]**

**(Voiceover):**
Lab. Config repo ko `base` aur `overlays/dev`, `overlays/prod` mein baanto, jaise upar. Do Application banao. Dono Synced aur Healthy: dev mein ek pod, prod mein teen. Dev ki `newTag` badlo aur dekho ki sirf dev badalta hai. Phir prod ke liye pehle `argocd app diff rooms-prod --refresh`, phir badlao. Ab jaan-boojh kar prod mein `newTag` mein aisa tag likho jo registry mein nahi hai. Dekho Synced aur Progressing, `kubectl -n atithi-prod get pods` mein `ImagePullBackOff`. `argocd app rollback` try karke error padho. Phir `git revert HEAD` aur push, aur Healthy wapas aate dekho.

### [14:30 – 15:05] Scene 9: Recap aur Bridge
**[VISUAL: A card: "CI writes the tag, never the cluster · base + overlays · promote by pull request · diff before merge · Synced ≠ Healthy · rollback = git revert · no plain secrets".]**

**(Voiceover):**
Recap: CI sirf tag likhti hai. Base aur overlay, promotion pull request se, diff pehle, rollback `git revert` se, aur secrets Git mein plain nahi. Ab Argo CD ko kuch limit chahiye: wo kis repo se, kis namespace mein, kya laga sakta hai. Kahaani mein agla kadam: warden ka permit, aur ek template se kai cards.

---

# 📺 EPISODE 4: Guard Rails

### [00:00 – 02:55] Scene 1: Warden ki Hadd (sirf kahaani)
**[VISUAL: The warden is powerful: it can set up anything anywhere in the expo. So every assignment card carries a permit: which vaults it may read, which sections ("atithi-*") it may touch, which kinds of things it may set up. A card aimed at the coordinator's own section is stopped at the gate with a written refusal. The default permit allows everything, so Atithi writes its own. A template clerk turns one template and a list ("dev", "prod") into two cards by itself; lists can also come from vault folders or from a list of expos. The warden's own office door: login through the company's sign-in desk, roles, the starter "admin" key switched off, the front desk not open to the street but behind the concierge with a sealed envelope. For a private config vault, a read-only vault pass kept in the warden's office. The vault rings the warden's bell for instant work. The warden's own settings and cards are kept in the config vault too. Then the capstone again: the old last station (a deploy slip carried over the back door to an app hall) is replaced by "update the config vault", and the warden's second light confirms health; the control room is unchanged. A board of limits: the warden does not make stall designs (the foreman does), does not book halls and passages (the master plan does), and without a bell it waits minutes. Two other names on the board: another warden from another company, and a helper for slow, step-by-step stall swaps. Last: an emergency hand change at night with the "undo hand changes" switch on is reversed in two seconds; the emergency path is a vault entry.]**

**(Voiceover):**
Warden bahut taaqatwar hai: expo mein kahin bhi kuch bhi laga sakta hai. Isliye har assignment card ke saath ek permit. Kaun se vault padh sakta hai, kaun se sections chhoo sakta hai, jaise sirf "atithi-" wale, aur kaun si cheezein laga sakta hai. Koi card coordinator ke apne section ki taraf jaaye, to gate par likha hua inkaar. Default permit sab kuch allow karta hai, isliye Atithi apna permit likhta hai. Ek template clerk ek template aur ek list, "dev", "prod", se do cards khud bana deta hai; list vault ke folders se ya expos ki list se bhi aa sakti hai. Warden ke daftar ka darwaza bhi surakshit: company ki sign-in desk se login, roles, shuruaati "admin" chaabi band, aur front desk sadak par nahi, concierge ke peeche, sealed envelope ke saath. Private config vault ho, to warden ke daftar mein ek read-only vault pass. Turant kaam ke liye vault warden ki ghanti bajata hai. Aur warden ki apni settings aur cards bhi config vault mein. Ab capstone phir se: purana aakhri station, deploy ki slip ko back door se app hall tak le jaana, uski jagah "config vault update karo", aur warden ki doosri batti sehat batati hai; control room waisa hi. Hadd ka board: warden stall design nahi banata, wo foreman ka kaam hai; halls aur passages book nahi karta, wo master plan ka kaam hai; aur ghanti ke bina kuch minute rukta hai. Board par do aur naam: doosri company ka ek aur warden, aur ek madadgaar jo stalls ko dheere, kadam ba kadam badalta hai. Aakhir mein: raat ko emergency mein haath ka badlaav, "haath ka badlaav wapas karo" switch chalu ke saath, do second mein ulta. Emergency ka raasta bhi vault ki ek entry hai. Ab asli naam.

### [02:55 – 03:20] Scene 2: Ab Asli Naam: AppProject, ApplicationSet, Access, Capstone
**[VISUAL: A decoder card: the permit → an `AppProject` (`sourceRepos`, `destinations` with namespace `atithi-*`, `clusterResourceWhitelist`); the refusal → `InvalidSpecError` ("do not match any of the allowed destinations"); the template clerk → an `ApplicationSet` with a list generator (also Git and cluster generators); the sign-in desk → SSO through Dex, RBAC, `admin` disabled; behind the concierge → Ingress with HTTPS; the read-only vault pass → a deploy key as a repository credential; the warden's bell → a webhook to the Argo CD API; the replaced last station → CI updating the config repo instead of `deploy.sh`; another warden → Flux; the step-by-step helper → Argo Rollouts.]**

**(Voiceover):**
Permit hai `AppProject`, aur inkaar `InvalidSpecError`. Template clerk hai `ApplicationSet`. Sign-in desk hai Dex ke zariye SSO, aur read-only vault pass deploy key. Capstone mein `deploy.sh` ki jagah config repo ka update. Doosra warden hai Flux, aur dheere badalne wala madadgaar Argo Rollouts.

### [03:20 – 04:30] Scene 3: AppProject: Argo CD ki Hadd
**[VISUAL: An `AppProject` card: allowed source repos, allowed destination namespaces `atithi-*`, allowed object kinds. An Application trying to deploy into `kube-system` is stopped with the error text.]**

**(Voiceover):**
Argo CD bahut taaqatwar hai, wo cluster mein kuch bhi laga sakta hai. Isliye har Application ek project ke andar chalta hai, aur project batata hai: kaun se repo, kaun se namespace, aur kaun se object allowed hain. Ye Session 9 ka least privilege hai, Argo CD ke andar.
```yaml
apiVersion: argoproj.io/v1alpha1
kind: AppProject
metadata:
  name: atithi
  namespace: argocd
spec:
  sourceRepos:
    - https://github.com/YOUR_ORG/atithi-config.git
  destinations:
    - server: https://kubernetes.default.svc
      namespace: "atithi-*"
  clusterResourceWhitelist: []
```
Is project mein koi Application `kube-system` mein lagana chahe, to Argo CD mana karta hai: `application destination ... do not match any of the allowed destinations in project 'atithi'`. Default project sab kuch allow karta hai, isliye asli kaam ke liye apna project banao.

### [04:30 – 05:35] Scene 4: ApplicationSet: Ek Template, Kai Application
**[VISUAL: An `ApplicationSet` with a list generator of two elements, `dev` and `prod`, feeding one template. Two Applications appear in the UI. A note: "other generators: Git folders, clusters".]**

**(Voiceover):**
Dev aur prod ke liye do alag Application likhna theek hai. Par das services aur teen environments ho jaayein, to tees file. ApplicationSet ek template aur ek list se Applications khud banata hai:
```yaml
apiVersion: argoproj.io/v1alpha1
kind: ApplicationSet
metadata:
  name: rooms
  namespace: argocd
spec:
  generators:
    - list:
        elements:
          - env: dev
          - env: prod
  template:
    metadata:
      name: "rooms-{{env}}"
    spec:
      project: atithi
      source:
        repoURL: https://github.com/YOUR_ORG/atithi-config.git
        targetRevision: main
        path: "overlays/{{env}}"
      destination:
        server: https://kubernetes.default.svc
        namespace: "atithi-{{env}}"
      syncPolicy:
        automated: {prune: true, selfHeal: true}
        syncOptions: [CreateNamespace=true]
```
Humare test mein `rooms-dev` aur `rooms-prod` is ek file se khud ban gaye. List ke alawa folders ya clusters par bhi generator hota hai.

### [05:35 – 06:50] Scene 5: Kaun Andar Aa Sakta Hai, aur Private Repo
**[VISUAL: The Argo CD login page with SSO through Dex. A read-only deploy key added to the config repo, and the private half in the `argocd` namespace as a repository credential. A webhook from GitHub to the Argo CD API. A padlock on the API server, not exposed to the internet.]**

**(Voiceover):**
Argo CD ka apna access bhi surakshit rakho. `admin` account sirf shuruaat ke liye hai: SSO se login, role ke hisaab se access, aur `admin` ko band karo. UI aur API ko seedha internet par mat kholo; Ingress aur HTTPS ke peeche, jaise Session 25 mein. Agar config repo private hai, to Argo CD ko ek read-only deploy key do, wahi Session 17 ka sabak: sirf padhne ki key, aur wo Argo CD ke repository credential mein. Instant sync chahiye to repo ka webhook Argo CD ke API ko bhejo. Exact steps apne version ke docs mein dekho, kyunki settings badalti rehti hain. Aur Argo CD ki apni settings aur Applications bhi config repo mein rakho, taaki Argo CD par bhi wahi review lage jo app par lagta hai.

### [06:50 – 07:50] Scene 6: Capstone Mein Kahan Baithta Hai
**[VISUAL: The Session 31 pipeline. The old last stage, `deploy.sh` over SSH to an app server, is replaced by "update config repo", then Argo CD syncs and the Health badge confirms. Prometheus and Grafana remain unchanged.]**

**(Voiceover):**
Session 31 mein aakhri stage `deploy.sh` tha: SSH se server par jaao, container badlo, health check karo. Kubernetes par wahi stage config repo ka update ban jaata hai. Pipeline config repo ko clone karti hai, `overlays/dev/kustomization.yaml` mein `newTag` ko naye image tag se badalti hai, commit aur push karti hai. Baaki kaam Argo CD ka: naya tag lagana, aur health batana. Health check aur rollback ab Argo CD ke Health aur `git revert` mein hain. Monitoring, yaani Prometheus aur Grafana, jaise the waise rehte hain. Pehle dev par aazmao, aur prod ke liye pull request zaroori rakho.

### [07:50 – 08:55] Scene 7: Kab Nahi, aur Kya Alag Hai
**[VISUAL: A two-column board. Left "Argo CD is good at": Kubernetes manifests, many environments, audit by Git. Right "it is not": building images, infrastructure like Terraform's, instant deploys without a webhook. Small tags: Flux (another GitOps tool), Argo Rollouts (canary and blue-green).]**

**(Voiceover):**
Argo CD sab kaam ka tool nahi hai. Wo Kubernetes ke manifests lagane mein achha hai, kai environments ke saath, aur har badlaav Git mein record hota hai. Wo image nahi banata, wo CI ka kaam hai. Wo infrastructure, yaani Terraform ka kaam, nahi karta. Aur pull ka matlab hai thodi der: webhook ke bina kuch minute. Do naam jo aap sunoge: Flux, ek aur GitOps tool jo isi vichar par chalta hai, aur Argo Rollouts, jo dheere dheere ya canary rollout deta hai, jaise Session 11 ke weighted target groups, par Kubernetes ke andar. Pehle Argo CD ke ye basics seekho, phir aage ke tools dekhna.

### [08:55 – 12:10] Scene 8: Lab: Project aur ApplicationSet
**[VISUAL: Apply the `AppProject`. An Application aimed at `kube-system` shows `InvalidSpecError`. Delete the two hand-made Applications and apply the `ApplicationSet`. Two Applications appear, both Synced and Healthy. `kind delete cluster --name argo`.]**

**(Voiceover):**
Lab. Upar wala `AppProject` apply karo. Ek Application banao jo `kube-system` mein lagana chahe, aur dekho ki wo `InvalidSpecError` ke saath ruk jaata hai. Phir do haath se banaye Application hata do, `ApplicationSet` apply karo, aur dekho ki `rooms-dev` aur `rooms-prod` khud ban gaye, dono Synced aur Healthy. Ek aakhri sawaal: prod mein `selfHeal` ke saath aap emergency mein `kubectl edit` karo to kya hoga? Aazma kar dekho, kyunki asli raat ke teen baje yahi sawaal aayega. Humare test mein haath ka badlaav do second mein wapas ho gaya, aur ApplicationSet wale Application par `argocd app set --sync-policy none` bhi kaam nahi karta, kyunki set use wapas likh deta hai. Emergency ka raasta Git commit hai. Safai: `kind delete cluster --name argo`.

### [12:10 – 12:45] Scene 9: Recap aur Bridge
**[VISUAL: A card: "Git = truth · Argo CD pulls · Sync ≠ Health · rollback = git revert · project limits Argo CD · ApplicationSet = template · no plain secrets".]**

**(Voiceover):**
Recap: Git hi sach hai. Argo CD kheenchta hai, Sync aur Health alag hain, rollback `git revert` hai, project Argo CD ki hadd tay karta hai, aur ApplicationSet ek template se kai Application banata hai. Agle session mein AI apps aur MLOps. Kahaani mein agla kadam: head office ka bahut padha-likha assistant, phone par bahari expert, aur ek trained brain wali stall.

---

# 📎 Student handout: Session 31B cheat sheet
*Not spoken. Shown on screen at the end, or given as a download.*

| Cheez | Yaad rakho |
|---|---|
| GitOps | Declarative, Git mein, kheench kar lagao, baar baar milao |
| Push vs pull | Push: CI ke paas cluster ki chaabi. Pull: Argo CD andar, CI sirf config repo mein likhta hai |
| Do repo | App repo (code) aur config repo (manifests) |
| Install | `kubectl apply -n argocd --server-side --force-conflicts -f .../v3.6.1/manifests/install.yaml`; seedha `apply` par "Too long" |
| Pehla login | `kubectl -n argocd get secret argocd-initial-admin-secret ...`; password badlo, secret hatao |
| UI | `kubectl port-forward svc/argocd-server -n argocd 8080:443` |
| Application | `source` (repo, revision, path), `destination` (cluster, namespace), `project` |
| Do badge | Sync Status (Synced, OutOfSync) aur Health (Healthy, Progressing, Degraded, Missing) |
| Auto-sync | `automated`; `prune` aur `selfHeal` alag switch, default band |
| Kitni jaldi | Poll lagbhag teen minute (test mein paanch ke aas paas); webhook seconds |
| Drift | `selfHeal` ke saath haath ka badlaav seconds mein wapas |
| Overlay | `base` + `overlays/dev`, `overlays/prod`; `images: newTag` |
| Promotion | Dev ka pull request, phir prod ka; `argocd app diff NAME --refresh` |
| Rollback | `git revert` aur push; `argocd app rollback` auto-sync ke saath mana |
| Secrets | Git mein plain nahi; Sealed Secrets, External Secrets ya SOPS |
| AppProject | Allowed repos, namespaces aur kinds; galat namespace par `InvalidSpecError` |
| ApplicationSet | Ek template + generator se kai Application |
| Safai | `kind delete cluster --name argo`; real cluster ho to usi din hatao |

**Kahaani se asli naam (notebook ke liye):**

| Kahaani | Asli naam |
|---|---|
| Site warden, uska daftar | Argo CD, the `argocd` namespace |
| App vault, config vault | App repo, config repo |
| Foreman dhakelta hai, warden kheenchta hai | Push deploy, pull deploy (GitOps) |
| Assignment card | `Application` |
| "Vault jaisa?" batti, "theek chal raha?" batti | Sync Status, Health Status |
| Button, "apne aap" | Manual sync, automated sync |
| Do switch | `prune`, `selfHeal` |
| Warden ki ghanti | Webhook to Argo CD |
| Base orders, section ka panna | Kustomize base, overlay |
| Warden ka preview | `argocd app diff` |
| Sudhaar entry | `git revert` |
| Teen taala-band raaste | Sealed Secrets, External Secrets, SOPS |
| Warden ka permit, gate par inkaar | `AppProject`, `InvalidSpecError` |
| Template clerk | `ApplicationSet` |
| Read-only vault pass | Deploy key (repository credential) |
| Doosra warden, dheere badalne wala madadgaar | Flux, Argo Rollouts |
