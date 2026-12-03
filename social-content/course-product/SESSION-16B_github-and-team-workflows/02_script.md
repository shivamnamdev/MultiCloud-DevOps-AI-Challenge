# ✍️ 02: SCRIPT — SESSION-16 (Part B): GitHub and Team Workflows
### *DevOps with AI: Build, Ship, Fix — Original Hinglish Script (Faceless Production Edition)*
*Rules: 3s visual hook + promise + course story (Atithi Hotels) + hands-on lab in every episode + binge bridge. Topic map: `SYLLABUS_BLUEPRINT.md` (original wording). Story words: `ANALOGY_STORY.md` (version 2). Story scenes use story words only; real names come in a separate "Ab asli naam" scene; teaching and lab scenes use real names only. Teaching order and scenarios: the author's own Git cohort, days 10 to 16 (`GIT_NOTES_INTEGRATION_MAP.md`).*

## 🎯 Production Metadata
- **Script ID:** `DEVOPS-S16B`
- **Story version:** v2 (2026-12-03). Git and Jenkins module roll-out.
- **Focus:** Remotes (push/fetch/pull/clone), pull request workflow, push rejected and stale branches, branch protection, stash, detached HEAD, cherry-pick, undo (restore/reset/revert), forks, tags
- **Continues from:** `SESSION-16_git-and-github` (Part A)
- **Story position:** Zoom level 3, head office. Atithi Hotels ek central vault banata hai jahan saare designers milte hain, aur master mein kuch bhi chief architect ke review ke bina nahi jaata.
- **Story words introduced:** vault (GitHub, the remote), vault ka chhota naam (`origin`), vault ka pass (SSH key or token), side shelf (`origin/main`), chief architect ka review (pull request), master par taala (branch protection), designer ki daraaz (stash), archive ka reading room (detached HEAD), ek panna utha kar lagana (cherry-pick), apne unshared panne hatana (reset), sudhaar entry (revert), baahar ka contractor aur uski apni copy (fork), release ki mohar (tag). Revision book, draft, master, drawing table, approval tray Session 16A se.
- **Lab project:** `atithi-booking`, Atithi ki booking website (same repo as Part A)
- **Episodes:**
  - Episode 1: GitHub: Remote, Push, Fetch, Pull, Clone
  - Episode 2: Pull Request aur Branch Protection
  - Episode 3: Adhoora Kaam: Stash, Detached HEAD, Cherry-Pick
  - Episode 4: Undo ka Naksha aur Poori Team ka Ek Din

---

# 📺 EPISODE 1: GitHub

### [00:00 – 01:30] Scene 1: Ek Laptop, Poori History (sirf kahaani)
**[VISUAL: A designer's laptop with the `atithi-booking` revision book inside it. Coffee spills; the screen goes black. Three other designers stand around with nothing to work on. Then a vault door opens at head office, with a shelf for every project's revision book. A designer shows a pass at the door. Four moves at the vault: sending new revisions in; bringing the vault's new revisions out onto a side shelf, the designer's own book untouched; bringing them and adding them to the book; and a new designer walking out with a full copy of the book.]**

**(Voiceover):**
Pichhle session mein humne dekha tha ki poori revision book ek hi laptop mein hai. Ab socho us laptop par coffee gir gayi. Do hafte ki history gayi. Aur agar laptop theek bhi ho, to teen aur designers us blueprint ko dekhenge kaise? Atithi Hotels iska hal head office mein banata hai: ek central vault, jahan har project ki revision book ki ek copy rehti hai. Har designer ki book vault se judi hai, aur vault ka pata wo ek chhote naam se yaad rakhta hai. Vault mein ghusne ke liye har designer ke paas apna pass hai. Chaar kaam hote hain. Apne naye revisions vault mein bhejna. Vault ke naye revisions laakar pehle ek side shelf par rakhna, taaki apni book ko chhue bina dekh sako. Laakar seedha apni book mein jodna. Aur naya designer aaye to vault se poori book ki copy, saari history ke saath, le jaana. Ab asli naam.

### [01:30 – 02:05] Scene 2: Ab Asli Naam: GitHub, Remote, Push, Fetch, Pull, Clone
**[VISUAL: A decoder card: the vault → GitHub, a hosting service for Git repositories (GitLab and Bitbucket are others); the book's link to the vault → a remote; the vault's short name → `origin`; the pass → an SSH key or a personal access token; sending revisions in → `git push`; bringing them to a side shelf → `git fetch` and `origin/main`; bringing and adding to the book → `git pull`; a full copy for a new designer → `git clone`.]**

**(Voiceover):**
Vault hai GitHub. Aapki repository ka GitHub se rishta ek remote hai, aur `origin` us remote ka chhota naam. Pass hai SSH key ya personal access token. Bhejna hai `git push`. Laakar side shelf par rakhna hai `git fetch`, aur wo shelf hai `origin/main`. Laakar milana hai `git pull`. Aur poori copy utaarna hai `git clone`.

### [02:05 – 03:25] Scene 3: Git vs GitHub, aur `origin`
**[VISUAL: Left: a laptop labelled "Git = tool". Right: GitHub labelled "hosting". A phone contact card: name `origin`, number `git@github.com:you/atithi-booking.git`. Terminal: `git remote add origin ...`, `git remote -v`. A small card: "SSH key (Session 4) → GitHub Settings → SSH and GPG keys → `ssh -T git@github.com`".]**

**(Voiceover):**
Pehle fark saaf kar lo. Git wo tool hai jo aapke laptop par chalta hai. GitHub ek service hai jahan repositories online rehti hain; GitLab aur Bitbucket bhi aisi hi hain. GitHub se judne ke liye aap ek remote banate ho: `git remote add origin` aur repo ka URL. `origin` sirf ek naam hai. Jaise phone mein number ke saath naam save karte ho taaki har baar poora number na likhna pade. `git remote -v` dikhata hai kaun sa naam kis URL par hai. Aur GitHub par push karne ke liye pehchaan chahiye. GitHub password se push nahi leta. Do raaste hain: HTTPS ke saath personal access token, ya SSH key. Session 4 mein jo key banayi thi, uski public key GitHub ki settings mein jodo, aur `ssh -T git@github.com` se jaanch lo.

### [03:25 – 04:50] Scene 4: Push, Fetch, Pull, Clone
**[VISUAL: Four arrows between laptop and GitHub. `git push -u origin main` (laptop → GitHub). `git fetch` (GitHub → `origin/main`, working directory untouched). `git pull` (fetch + merge into the current branch). `git clone` (GitHub → a brand-new laptop, complete with history).]**

**(Voiceover):**
Chaar commands, chaar disha. `git push -u origin main` aapke commits GitHub par bhejta hai. `-u` ek baar ka rishta banata hai: aapka `main` remote ke `main` se juda hai, isliye agli baar sirf `git push` kaafi hai. Aur Git har baar poora project nahi bhejta, sirf wo commits jo remote ke paas nahi hain. `git fetch` remote se naye commits le aata hai, par aapki working directory ko haath nahi lagata. Wo unhe `origin/main` naam ke remote-tracking branch mein rakh deta hai taaki aap pehle dekh sako. `git pull` fetch karta hai aur phir un commits ko aapki current branch mein merge bhi kar deta hai. Yaani fetch: laao aur dekho. Pull: laao aur lagao. Aur `git clone` poori repository ek naye laptop par utaarta hai, history aur `origin` ke saath. Clone ke baad `git init` ki zaroorat nahi.

### [04:50 – 08:50] Scene 5: Lab: Repository ko GitHub par Rakhna
**[VISUAL: GitHub: New repository `atithi-booking`, public, no README. Terminal: `git remote add origin`, `git push -u origin main`. Browser: the pencil icon edits `README.md` and commits on GitHub. Terminal: `git fetch`, `git log --oneline main..origin/main`, `git diff main origin/main`, `git pull`. Then `git clone` into a second folder and `git log --oneline` there.]**

**(Voiceover):**
Lab. GitHub par ek naya public repo banao, `atithi-booking`, bina README ke. Local folder mein `git remote add origin` aur URL, phir `git push -u origin main`. Browser refresh karo: aapki files aur poori history wahan hain. Ab ek teammate ban jao: GitHub par hi pencil icon se README mein ek line jodo aur commit karo. Wapas terminal mein `git fetch`. Kuch badla nahi dikhta, par `git log --oneline main..origin/main` batata hai ki remote par ek commit hai jo aapke paas nahi. `git diff main origin/main` se dekho kya hai, aur phir `git pull`. Ab wo aapki working directory mein bhi hai. Aakhir mein ek doosre folder mein `git clone` karo aur `git log --oneline` chalao: naya laptop, poori history.

Is session ka ticket, ATITHI-016B. Mrs. Mehta kehti hain: "Kam se kam do log ek saath kaam karenge. Ek ki galti poori site tak na pahunche, aur kuch bigde to uska asar wapas ho sake." Done when: purana push refuse ho, main par seedha push na ho, failing check merge rok de, merged PR ko revert minus em one se wapas lo, aur fork se upstream ko PR jaaye. Ant mein handover note likhna aur saaf likhna ki reviewer approval hamne test nahi kiya.

### [08:50 – 09:35] Scene 6: Recap aur Bridge
**[VISUAL: A card: "`origin` = remote ka naam · push = bhejo · fetch = laao aur dekho · pull = laao aur lagao · clone = poora utaaro".]**

**(Voiceover):**
Recap: Git aapka tool hai, GitHub hosting. `origin` remote ka naam, push bhejta hai, fetch laata hai, pull laakar merge karta hai, aur clone poora utaarta hai. Ab repo par paanch log hain, aur sab seedha `main` mein push kar sakte hain. Ek shukravaar ki shaam koi adhoora kaam `main` mein daal deta hai, aur booking site band. Agle episode mein: pull request aur branch protection. Kahaani mein agla kadam: master par taala, aur chief architect ka review.

---

# 📺 EPISODE 2: Pull Request

### [00:00 – 01:05] Scene 1: Shukravaar ki Shaam (sirf kahaani)
**[VISUAL: Friday 6 PM. A designer adds a half-done revision straight into the master book. The booking counter in every hall shows an error. Five phones ring. Then a lock goes on the master in the vault, with a sign: "Master mein seedha kuch nahi. Pehle review." A new path: a draft goes into the vault, a request reaches the chief architect, the architect comments on one line, the designer adds a fix to the same draft, the architect approves, and only then the draft joins the master.]**

**(Voiceover):**
Shukravaar, shaam chhah baje. Ek designer jaldi mein apna kaam seedha master mein daal deta hai. Kisi ne dekha nahi, kisi ne jaancha nahi. Har hall ke booking counter par error, aur paanch phone ek saath bajte hain. Us din head office ek rule banata hai: master par taala. Har kaam apne draft par hoga, draft vault mein jaayega, aur chief architect ko ek nivedan jaayega: "please review karo." Architect har badli line dekhta hai, kisi line par apni baat likhta hai. Designer usi draft par sudhaar jodta hai, naya nivedan nahi banata. Architect haan kehta hai, tabhi draft master mein milta hai. Ab asli naam.

### [01:05 – 01:35] Scene 2: Ab Asli Naam: Pull Request aur Branch Protection
**[VISUAL: A decoder card: the request to the chief architect → a pull request (PR); the chief architect → a reviewer; a note on one line → a review comment in "Files changed"; adding a fix to the same draft → a new commit pushed to the same branch; "haan" → Approve; joining the master → Merge; the lock on the master → a branch protection rule (or ruleset) on `main`.]**

**(Voiceover):**
Chief architect ko nivedan hai pull request, yaani PR. Reviewer har line "Files changed" mein dekhta hai aur review comment likhta hai. Sudhaar usi branch par naya commit hai. Approve ke baad merge. Aur master par taala hai branch protection: `main` par ek rule jo seedha push rokta hai aur PR zaroori banata hai.

### [01:35 – 02:55] Scene 3: Branch se `main` tak ka Safar
**[VISUAL: A flow strip: `git switch main` + `git pull` → `git switch -c feature/offers-page` → commits → `git push -u origin feature/offers-page` → "Compare & pull request" → Files changed (red/green) → review comment → new commit pushed to the same branch → Approve → Merge → `git switch main`, `git pull`, `git branch -d`.]**

**(Voiceover):**
Safar aise chalta hai. Hamesha taaze `main` se shuru karo: `git switch main`, `git pull`. Phir apni branch: `git switch -c feature/offers-page`. Kaam karo, commit karo, aur branch ko GitHub par bhejo: `git push -u origin feature/offers-page`. GitHub turant ek button dikhata hai, "Compare and pull request". Title saaf likho, description mein batao kya badla aur kyun. Ab reviewer "Files changed" mein har line dekhta hai, kisi line par comment karta hai, aur ya to approve karta hai ya badlaav maangta hai. Badlaav maange gaye to naya PR nahi banta: usi branch par ek aur commit karo aur push karo, PR khud update ho jaata hai. Approve ke baad merge. Merge ke teen tareeke hain, merge commit, squash aur rebase; team ek chun leti hai. Pull request sirf merge ka button nahi, baatcheet aur jaanch hai.

### [02:55 – 05:10] Scene 4: Do Rukawatein, aur `main` par Protection
**[VISUAL: Terminal 1: `git push` → "rejected ... fetch first". Fix: `git pull`, then `git push`. Screen 2: a PR page saying "This branch is out-of-date with the base branch" with an "Update branch" button; terminal alternative `git switch feature/...`, `git merge main`, `git push`. Screen 3: Settings → Branches → rule on `main`: "Require a pull request before merging".]**

**(Voiceover):**
Pehli rukawat: aap push karte ho aur Git kehta hai "rejected, fetch first". Matlab remote ki branch aage badh chuki hai, kisi ne aapse pehle push kar diya. Hal: pehle `git pull`, zaroorat ho to conflict suljhao, phir `git push`. Agar pull poochhe ki milana kaise hai, to ek baar `git config --global pull.rebase false` set kar do, yaani merge. Zabardasti mat karo. Agar apni hi branch par force karna pade, to `git push --force-with-lease` use karo: wo tabhi push karta hai jab remote par kisi aur ka naya kaam na aaya ho (par fetch karne ke baad ye jaanch bhi paas ho jaati hai, isliye pehle dekho kya fetch hua), jabki seedha `--force` doosre ka kaam mita sakta hai. `main` par force push ko to protection rule ne hi rok diya hai. Yaani force wahi, jahan sirf aapka apna kaam daanv par ho. Doosri rukawat: aapki branch purane `main` se nikli thi, aur PR par likha aata hai ki branch out-of-date hai. Hal: apni branch par `git merge main` karo aur push karo, ya conflict na ho to GitHub ka "Update branch" button. Aur ab protection: repo ki settings mein `main` par rule lagao, "Require a pull request before merging". Ab Shukravaar wali galti ho hi nahi sakti. Is chhote, seedhe tareeke ka naam GitHub Flow hai: `main` hamesha chalne layak, har kaam ek chhoti branch par.

### [05:10 – 08:30] Scene 5: Lab: Pehla Pull Request
**[VISUAL: Terminal: `git switch main`, `git pull`, `git switch -c feature/offers-page`, create `offers.html`, commit, `git push -u origin feature/offers-page`. Browser: open PR, write description, add a review comment on one line, push a fix commit, merge, delete branch. Terminal: `git switch main`, `git pull`, `git branch -d feature/offers-page`. Then a direct `git push` to `main` is refused by the rule.]**

**(Voiceover):**
Lab. `atithi-booking` mein `git switch main`, `git pull`, phir `git switch -c feature/offers-page`. Ek `offers.html` banao, commit karo, aur `git push -u origin feature/offers-page`. Browser mein PR kholo. Description mein teen line: kya badla, kyun, aur kaise jaancha. "Files changed" mein apni hi ek line par comment likho, jaise "heading mein hotel ka naam jodo". Terminal mein wo sudhaar karo, commit, push, aur dekho PR mein naya commit aa gaya. Merge karo aur branch hata do. Local mein `git switch main`, `git pull`, `git branch -d feature/offers-page`. Ab `main` par protection rule lagao, saath mein "Do not allow bypassing the above settings" bhi chuno taaki rule owner par bhi lage, aur seedha `main` mein push karke dekho: GitHub mana kar dega. Review ko zaroori banane ke liye doosra account chahiye, isliye ek dost ko collaborator bana lo.

### [08:30 – 09:25] Scene 6: Recap aur Bridge
**[VISUAL: A card: "taaza main → branch → push → PR → review → merge → sync · rejected? pehle pull · out-of-date? `merge main`".]**

**(Voiceover):**
Recap: taaze `main` se branch, branch GitHub par, PR, review, merge, aur wapas sync. Push rejected ho to pehle pull. Branch purani ho to usme `main` milao. Aur `main` par protection. Ye tareeka tab tak aaram se chalta hai jab tak koi beech mein na toke. Par asli din aise nahi hote: aap aadhe kaam mein ho aur phone aata hai, "production down hai, abhi dekho". Agle episode mein: adhoora kaam sambhalna. Kahaani mein agla kadam: designer ki daraaz, archive ka reading room, aur ek panna utha kar lagana.

---

# 📺 EPISODE 3: Adhoora Kaam

### [00:00 – 01:30] Scene 1: "Sab Chhodo, Master Toota Hai" (sirf kahaani)
**[VISUAL: A designer mid-work: three sheets on the drawing table, one in the approval tray, the blueprint half drawn. A message pops up: "Booking counter band. Abhi master par sudhaar chahiye." Three moves follow. The designer sweeps the half-drawn sheets into a personal desk drawer and the table is clean. Later the manager asks to see yesterday's page, and the designer sits in the archive reading room with a sign: "Dekho, yahan draw mat karo". Finally the designer lifts one finished page out of a draft and pins a copy of it into the master, leaving the unfinished page behind.]**

**(Voiceover):**
Designer ek naye feature ke beech mein hai. Teen sheets table par badli padi hain, ek tray mein hai, aur blueprint abhi adhoora hai. Tabhi message: booking counter band, abhi master par sudhaar chahiye. Adhoora kaam book mein likh nahi sakta, kyunki wo toota hua hai. Chhod bhi nahi sakta, do ghante ki mehnat hai. To wo sheets apni desk ki daraaz mein rakh deta hai, table saaf, aur master par kaam karta hai. Daraaz sirf uski hai: vault mein kabhi nahi jaati. Shaam ko manager kehta hai: kal wala contact page behtar tha, zara dikhao. Designer archive ke reading room mein jaata hai, purana panna dekhta hai, par wahan kuch draw nahi karta, kyunki wahan likha kaam kisi draft ka nahi hota. Aur jab owner ko ek draft ka sirf ek tayaar panna chahiye, adhoore panne nahi, to designer wahi ek panna utha kar uski copy master mein lagata hai. Ab asli naam.

### [01:30 – 02:05] Scene 2: Ab Asli Naam: Stash, Detached HEAD, Cherry-Pick
**[VISUAL: A decoder card: the designer's drawer → `git stash` (local only, never pushed); taking the sheets back out → `git stash pop`; the archive reading room → detached HEAD (HEAD points at a commit, not a branch); drawing in the reading room → a commit that no branch points to; lifting one page into the master → `git cherry-pick` (a copy with a new hash).]**

**(Voiceover):**
Daraaz hai `git stash`, aur wapas nikaalna `git stash pop`. Stash local hai, push nahi hota. Archive ka reading room hai detached HEAD: `HEAD` kisi branch par nahi, seedha ek commit par hai. Wahan bana commit kisi branch se juda nahi hota. Aur ek panna utha kar lagana hai `git cherry-pick`: ek commit ka badlaav doosri branch par, naye hash ke saath.

### [02:05 – 03:25] Scene 3: Stash
**[VISUAL: Terminal: `git stash push -m "WIP: room filter"`, `git status` (clean), `git switch main`, fix, commit, `git switch feature/room-filter`, `git stash list`, `git stash pop`. A note: "`-u` = nayi files bhi".]**

**(Voiceover):**
`git stash` adhoore kaam ko working directory aur staging area dono se utha kar alag rakh deta hai, aur working directory saaf ho jaati hai. Naam ke saath rakho: `git stash push -m "WIP: room filter"`. Ab `git switch main`, bug theek karo, commit karo. Wapas apni branch par aao aur `git stash pop`: aapka saara adhoora kaam wapas. Staged cheezein staged hi chahiye to `git stash pop --index`. `git stash list` saare stash dikhata hai, sabse naya `stash@{0}`. `pop` stash lagata hai aur list se hata deta hai; `git stash apply` lagata hai par stash list mein rehne deta hai. Do baatein yaad rakho. Ek: stash nayi, untracked files ko nahi uthata jab tak `-u` na lagao. Do: stash local hai. Wo kabhi push nahi hota, isliye use lambe samay ka store mat banao.

### [03:25 – 04:40] Scene 4: Detached HEAD
**[VISUAL: Terminal: `git log --oneline`, `git checkout <hash>` prints "You are in 'detached HEAD' state". `cat .git/HEAD` shows a raw hash. Then `git switch main`. A rescue path: `git switch -c rescue-idea`.]**

**(Voiceover):**
Kal wala contact page dekhna hai. `git log --oneline` se commit hash lo aur `git checkout` wo hash, ya naye tareeke se `git switch --detach`. Git ek lamba sa message deta hai: detached HEAD. Ghabrao mat. Matlab sirf itna hai ki `HEAD` ab kisi branch par nahi, seedha ek purane commit par hai. `cat .git/HEAD` mein ab branch ka naam nahi, hash hai. Dekh sakte ho, chala kar parakh sakte ho, par yahan naya kaam mat karo. Kyunki yahan bana commit kisi branch ka nahi hota, aur wapas jaate hi use koi branch point nahi karti. Dekh liya to `git switch main`. Aur agar wahan kuch kaam ka ban gaya ho, to jaane se pehle `git switch -c rescue-idea`: ab us par ek branch hai aur wo surakshit hai.

### [04:40 – 08:05] Scene 5: Lab: Cherry-Pick, Sirf Tayaar Commit
**[VISUAL: Branch `feature/homepage` with two commits: "Add offer heading" (ticked, ready) and "Try homepage animation" (experimental). Terminal: `git log --oneline`, `git switch main`, `git pull`, `git switch -c pick/offer-heading`, `git cherry-pick <hash>`, `git push -u origin pick/offer-heading`, PR opened. A note: "naya hash, wahi badlaav".]**

**(Voiceover):**
Lab. Ek branch banao, `feature/homepage`, aur us par do commits: pehla ek tayaar heading, doosra ek adhoora animation. Owner ko heading aaj hi chahiye. Poori branch merge karoge to adhoora animation bhi `main` mein chala jaayega. Hal: `git cherry-pick`. Pehle `git log --oneline` se heading wale commit ka hash note karo. Phir `git switch main`, `git pull`, aur ek chhoti branch: `git switch -c pick/offer-heading`. Ab `git cherry-pick` aur wo hash. Sirf wahi ek badlaav yahan aa gaya. Dhyan do: ye copy hai, aur jab base alag ho, jaise team mein aksar hota hai, iska hash naya hoga. Is branch ko push karo aur PR banao, taaki ye bhi review se hi `main` mein jaaye. Merge poori branch laata hai; cherry-pick ek commit. Hotfix aur production patch aise hi jaate hain. Conflict aaye to suljha kar `git cherry-pick --continue`.

### [08:05 – 09:00] Scene 6: Recap aur Bridge
**[VISUAL: A card: "stash = local, `pop` se wapas · detached HEAD = dekho, branch bana kar bachao · cherry-pick = ek commit, naya hash".]**

**(Voiceover):**
Recap: `git stash` adhoora kaam alag rakhta hai aur `pop` wapas laata hai. Detached HEAD purana commit dekhne ke liye hai; kuch banaya to branch bana kar bachao. Cherry-pick poori branch ki jagah ek commit laata hai. Ye sab rukawaton ke auzaar the. Ab galtiyon ki baari: galat file commit ho gayi, galat commit push ho gaya, galat PR merge ho gaya. Agle episode mein undo ka poora naksha, aur phir paanch logon ki team ka ek poora din. Kahaani mein agla kadam: galti kahan tak pahunchi, aur book mein sudhaar entry.

---

# 📺 EPISODE 4: Undo ka Naksha aur Poori Team ka Ek Din

### [00:00 – 02:00] Scene 1: Teesra Hafta, Ek Ghanta, Chaar Galtiyan (sirf kahaani)
**[VISUAL: A new designer, week three. In one hour: rubs out three good lines on the drawing table, puts the wrong sheet in the approval tray, writes a broken revision in the book, and sends it to the vault. A message from the lead: "Master ko kya hua?" A ladder of four places appears: drawing table, approval tray, own book, vault. For the book: removing one's own pages that nobody else has seen. For the vault: a new correction entry added at the end, "pichhla badlaav ulta karo", with no page torn out. Then a team day: an outside contractor with no vault pass makes an own copy of the vault and sends work from it; at the end the owner stamps the master page "v1.0".]**

**(Voiceover):**
Naukri ka teesra hafta. Ek ghante mein chaar galtiyan: table par teen sahi lines mit gayi, galat sheet tray mein chali gayi, toota hua revision book mein likh diya, aur wo vault mein bhi chala gaya. Lead ka message: master ko kya hua? Darr ye nahi ki galti hui. Darr ye hai ki theek karte hue aur bigad na jaaye. Har galti ka ilaaj hai, par ilaaj is par nirbhar hai ki galti kahan tak pahunchi: table par, tray mein, apni book mein, ya vault mein. Jab tak panne sirf apni book mein hain aur kisi ne dekhe nahi, designer unhe hata sakta hai. Par jo vault mein pahunch gaya aur doosre designers ne apni books mein utaar liya, us panne ko phaadna sabki books ko alag kar dega. Wahan book ke ant mein ek sudhaar entry jodi jaati hai: "pichhla badlaav ulta karo". Koi panna nahi phatta. Aur team ke din mein do aur log hain: ek baahar ka contractor, jiske paas vault ka pass nahi, wo vault ki apni copy bana kar wahan se kaam bhejta hai. Aur din ke ant mein owner master ke panne par release ki mohar lagata hai: v1.0. Ab asli naam.

### [02:00 – 02:40] Scene 2: Ab Asli Naam: restore, reset, revert, fork aur tag
**[VISUAL: A decoder card: mistake on the drawing table → `git restore`; in the tray → `git restore --staged`; removing own unshared pages → `git reset` (before push); a correction entry at the end → `git revert` (a new commit that undoes an old one, safe after push); the contractor's own copy of the vault → a fork, with the original added as `upstream`; release stamp → a tag (`git tag -a v1.0`).]**

**(Voiceover):**
Working directory ki galti `git restore` se, staging ki `git restore --staged` se. Apne unshared commits hatana hai `git reset`, sirf push se pehle. Sudhaar entry hai `git revert`: ek naya commit jo purane badlaav ko ulta karta hai, push ke baad bhi surakshit. Contractor ki apni copy hai fork, aur asli repo use `upstream` naam se jodna padta hai. Aur release ki mohar hai tag.

### [02:40 – 04:05] Scene 3: Galti Kahan Hai? Working Directory, Staging ya Commit
**[VISUAL: A decision ladder, read top-down. "Push ho gayi?" → next scene. "Commit hui?" → `git reset` with three columns: `--soft` (commit hata, staging bhara), `--mixed` (commit hata, staging khaali, files surakshit), `--hard` (sab hata). "Staged hai?" → `git restore --staged`. "Sirf working directory mein?" → `git restore`. Side note: `git commit --amend`, `git reflog`.]**

**(Voiceover):**
Sawaal upar se neeche poochho. Sirf working directory mein galti hai? `git restore file`. Stage ho gayi? `git restore --staged file`. Commit ho gayi par push nahi hui? Yahan `git reset` aata hai, teen roop mein. `git reset --soft HEAD~1`: aakhri commit hat jaata hai, par saara kaam staged rehta hai. Tab kaam ka jab jaldi mein commit kar diya ya ek file reh gayi. `git reset HEAD~1`, yaani mixed: commit hata, staging khaali, par files working directory mein surakshit. Tab kaam ka jab galat files ek saath commit ho gayi. `git reset --hard HEAD~1`: commit bhi gaya aur working directory ka kaam bhi. Ise tabhi chalao jab sach mein kuch nahi chahiye. Sirf aakhri commit ka message ya ek chhooti file sudharni ho to `git commit --amend`. Aur agar reset mein kuch kho jaaye, `git reflog` `HEAD` ke pichhle saare padaav dikhata hai.

### [04:05 – 05:40] Scene 4: Push ho Chuki Galti: `git revert`
**[VISUAL: Three histories side by side after a local reset + force push: yours (C1-C2-C3), GitHub (forced to C1-C2-C3), teammate (C1-C2-C3-C4, now out of line, red). Then the safe way: `git revert <hash>` adds C5 "Revert ..." and all three histories agree. GitHub: a merged PR with a "Revert" button. A red card: "Secret push ho gaya? Pehle key radd karo."]**

**(Voiceover):**
Ab chautha sawaal: galti push ho chuki hai. Yahan reset mat karo. Reset aapki branch ki history chhoti kar dega, phir aapko `git push --force` karna padega, aur jin teammates ne wo commit pull kar liya tha unki history remote se alag ho jaayegi. Share ho chuki history ko dobara likhna team ko todta hai. Sahi tareeka: `git revert` aur us commit ka hash; agar wo merge commit hai, to `git revert -m 1 hash`, warna Git mana kar deta hai. Ye kuch mitata nahi. Ye ek naya commit banata hai jo us badlaav ko ulta kar deta hai, aur sabki history ek jaisi rehti hai. Galat PR merge ho gaya? GitHub par us PR ke neeche "Revert" button hai, jo ek revert PR bana deta hai. Aur ek khaas case: password ya API key push ho gayi. Pehla kaam history saaf karna nahi, wo key turant radd karna hai. Ise Session 20 mein poora dekhenge.

### [05:40 – 09:30] Scene 5: Lab: Paanch Roles, Ek Repo
**[VISUAL: One repo `atithi-team-site`, five lanes. Owner: creates repo, protects `main`, adds collaborators, later `git tag -a v1.0`. Lead developer: `feature/about-page` → PR → merged. Senior developer: edits `index.html` while the owner also changes it on `main` → conflict → `git merge main` locally → resolved → push. Junior developer: bad change merged → "Revert" on GitHub → `git pull`. Outside contributor: Fork → `git clone` → `git remote add upstream` → `git fetch upstream` → `git merge upstream/main` → branch → PR from fork.]**

**(Voiceover):**
Lab: ek repo, paanch roles. Dost hon to baant lo, akele ho to do folders aur ek doosre account se khelo. Owner repo banata hai, `main` par protection lagata hai aur collaborators jodta hai. Lead developer saaf raasta chalta hai: branch, about page, PR, review, merge, cleanup. Senior developer `index.html` badalta hai, aur usi beech owner bhi `main` par wahi file badal deta hai. PR par conflict. Wo apni branch par `git merge main` karta hai, suljhata hai, push karta hai. Junior developer ka toota hua badlaav merge ho jaata hai; team GitHub ke Revert button se use ulta karti hai aur sab `git pull` karte hain. Paanchva outside contributor hai, jiske paas repo par push ka access nahi. Wo repo ko fork karta hai, yaani apne account mein apni copy, use clone karta hai, `git remote add upstream` se asli repo jodta hai, `git fetch upstream` aur `git merge upstream/main` se taaza hota hai, aur apne fork se PR bhejta hai. Ant mein owner release tag lagata hai: `git tag -a v1.0 -m "First release"` aur `git push origin v1.0`.

### [09:30 – 10:40] Scene 6: Recap aur Bridge
**[VISUAL: A card: "working directory → `restore` · staging → `restore --staged` · commit (not pushed) → `reset` · pushed → `revert`". Then the full graph of the team repo from `git log --oneline --graph --all`.]**

**(Voiceover):**
Recap: galti working directory mein ho to `restore`, staged ho to `restore --staged`, commit hui par push nahi to `reset`, aur push ho chuki ho to `revert`. Aur team ka tareeka: `main` par protection, har kaam ek branch par, har branch ek PR se, baahar wale fork se. Ab `git log --oneline --graph --all` chalao aur dekho: paanch logon ka poora din ek naksha mein. Atithi ka code ab surakshit hai aur sabke saamne hai. Par har naye commit ke baad koi haath se build karta hai, test karta hai, aur server tak pahunchata hai. Agle session mein ye kaam automation server karega: Jenkins. Kahaani mein agla kadam: head office ka workshop, aur uska foreman.

---

# 📎 Student handout: Session 16 (Part B) cheat sheet
*Not spoken. Shown on screen at the end, or given as a download.*

| Cheez | Yaad rakho |
|---|---|
| Remote | `git remote add origin URL`, `git remote -v`; SSH key ya token, password nahi |
| Chaar disha | `push -u`, `fetch` (dekho), `pull` (lagao), `clone` (poora) |
| PR | Taaza `main` → branch → push → PR → review → merge → sync |
| Rukawatein | Rejected: pehle `pull`; out-of-date: `git merge main`; `--force-with-lease`, kabhi `main` par force nahi |
| Protection | `main` par rule: PR zaroori, bypass band |
| Stash | `stash push -m`, `list`, `pop`, `apply`, `-u`; local only |
| Detached HEAD | Dekho, kaam mat karo; bachana ho to `git switch -c NAME` |
| Cherry-pick | Ek commit, naya hash, PR se `main` mein |
| Undo | `restore` → `restore --staged` → `reset` (push se pehle) → `revert` (push ke baad, merge par `-m 1`) |
| Fork aur tag | `remote add upstream`, `fetch upstream`; `git tag -a v1.0`, `git push origin v1.0` |

**Kahaani se asli naam (notebook ke liye):**

| Kahaani | Asli naam |
|---|---|
| Vault | GitHub (the remote) |
| Vault ka chhota naam, vault ka pass | `origin`, SSH key ya personal access token |
| Bhejna, side shelf par laana, laakar jodna, poori copy | `push`, `fetch` (`origin/main`), `pull`, `clone` |
| Chief architect ka review | Pull request |
| Master par taala | Branch protection |
| Designer ki daraaz | `git stash` |
| Archive ka reading room | Detached HEAD |
| Ek panna utha kar lagana | `git cherry-pick` |
| Apne unshared panne hatana | `git reset` |
| Sudhaar entry | `git revert` |
| Baahar ka contractor ki apni copy | Fork (asli repo = `upstream`) |
| Release ki mohar | Tag |
