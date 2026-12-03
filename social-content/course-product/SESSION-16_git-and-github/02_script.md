# ✍️ 02: SCRIPT — SESSION-16 (Part A): Git on Your Own Laptop
### *DevOps with AI: Build, Ship, Fix — Original Hinglish Script (Faceless Production Edition)*
*Rules: 3s visual hook + promise + course story (Atithi Hotels) + hands-on lab in every episode + binge bridge. Topic map: `SYLLABUS_BLUEPRINT.md` (original wording). Story words: `ANALOGY_STORY.md` (version 2). Story scenes use story words only; real names come in a separate "Ab asli naam" scene; teaching and lab scenes use real names only. Teaching order and scenarios: the author's own Git cohort, days 1 to 9 (`GIT_NOTES_INTEGRATION_MAP.md`).*

## 🎯 Production Metadata
- **Script ID:** `DEVOPS-S16A`
- **Story version:** v2 (2026-12-03). Git and Jenkins module roll-out.
- **Focus:** Why version control, three zones, first-time setup (`git config`, name, email, default branch, editor), reading history (log/diff/show/blame), `.gitignore` and its tracked-file trap, `git rm` and `git mv`, branches and merges, conflicts, inside `.git`, switching branches with unfinished work
- **Builds on:** Session 03 (terminal, files, editors), Session 02 (check what the assistant tells you, here with `git help` and the docs)
- **Tested with:** every Git command in the new scenes was run on Git 2.43 (Ubuntu 24.04) in November 2026
- **Continues in:** `SESSION-16B_github-and-team-workflows` (remotes, pull requests, stash, cherry-pick, undo, team run)
- **Story position:** Zoom level 3, head office. Designers event ke stalls aur services ke blueprint banate hain, aur har badlaav ek revision book mein likha jaata hai.
- **Story words introduced:** blueprint (code), drawing table (working directory), approval tray (staging area), revision book (Git repository), revision (commit), revision number (commit hash), book mein designer ka naam (`user.name`, `user.email`), draft (branch), master (`main`), draft ka clip (branch pointer), "aap yahan ho" pin (HEAD), master mein milana (merge), do designers ne ek hi deewar khiskayi (merge conflict), book ka pichla kamra (`.git`), number wale bundle (Git objects).
- **Lab project:** `atithi-booking`, Atithi ki booking website (`index.html`, `contact.html`, `style.css`)
- **Episodes:**
  - Episode 1: Git kyun: Working Directory, Staging Area aur Repository
  - Episode 2: History Padhna: Kya Badla, Kab Badla
  - Episode 3: Branch aur Merge: Dark Mode, Bina Live Site Tode
  - Episode 4: Repository ke Andar: `.git`, HEAD aur Adhoora Kaam

---

# 📺 EPISODE 1: Git kyun?

### [00:00 – 02:00] Scene 1: "Pichhle Hafte Jaisa Kar Do" (sirf kahaani)
**[VISUAL: Atithi Hotels head office, the design studio. The owner points at the booking website: "Offer banner lagao." A week later, same owner: "Hata do, pichhle hafte jaisa kar do." The designer opens a drawer of copies: `booking_final.zip`, `booking_final_v2.zip`, `booking_final_v2_REAL.zip`. Then the new way: a drawing table with loose sheets, an approval tray holding three chosen sheets, and a bound revision book with dated, signed pages. The first page of the book carries the designer's name. A sign on the book: "koi panna phaada nahi jaata".]**

**(Voiceover):**
Atithi ke halls, passages, warehouse aur records office ab chal rahe hain. Ab hum head office chalte hain, jahan designers event ke stalls aur services ke blueprint banate hain. Owner kehta hai: booking page par offer banner lagao. Team laga deti hai. Ek hafte baad wahi owner: hata do, pichhle hafte jaisa kar do. Pichhle hafte kaisa tha? Kisne kya badla tha? Designer ke paas sirf copies ka dher hai, `final`, `final_v2`, `final_v2_REAL`. Isliye head office ek naya tareeka apnata hai. Har blueprint teen jagah se guzarta hai. Pehli, drawing table, jahan kaat-peet hoti hai. Doosri, approval tray, jahan designer sirf wahi sheets rakhta hai jo agle revision mein jaani hain. Teesri, revision book, jahan har revision tareekh, naam aur ek chhote message ke saath likha jaata hai, aur koi panna kabhi phaada nahi jaata. Har revision us pal ke saare blueprints ki poori tasveer hai. Tray kyun? Designer ne paanch sheets badli: teen ek kaam ki, do sirf experiment. Tray se wo chunta hai ki is revision mein kya jaayega. Aur book shuru karne se pehle designer uske pehle panne par apna naam likhta hai, kyunki har revision par likhne wale ka naam jaata hai. Ab asli naam.

### [02:00 – 03:15] Scene 2: Ab Asli Naam: Git, Working Directory, Staging Area, Repository
**[VISUAL: A decoder card: blueprint → code; revision book → Git repository; drawing table → working directory (your project folder); approval tray → staging area (the index); a revision → a commit, a snapshot of all tracked files; revision number → commit hash; the designer's name in the book → `git config user.name` and `user.email`; sheet into the tray → `git add`; tray into the book → `git commit`; no page torn out → history you add to. Below it, three boxes in a row with arrows: Working Directory → `git add` → Staging Area → `git commit` → Repository.]**

**(Voiceover):**
Blueprint hai code, aur revision book hai Git, ek version control system. Git har badlaav ka hisaab rakhta hai: kisne kiya, kab kiya, kyun kiya, aur zaroorat par purane version par wapas jaana. Teen jagah yaad rakho. Working directory: aapka project folder, jahan aap files badalte ho. Staging area: wo files jo agle commit mein jaayengi, aur `git add` file ko yahan rakhta hai. Repository: saari history, aur `git commit` staging area ko ek naye commit ke roop mein yahan likh deta hai. Ek commit us pal ka poora snapshot hai, aur har commit ka ek unique ID hota hai, commit hash. Staging area ka fayda: paanch files badli hon, to aap sirf teen ko agle commit mein le ja sakte ho.

### [03:15 – 04:35] Scene 3: Pehle Setup: Naam, Email aur Pehla Branch
**[VISUAL: A terminal: `git --version`, then `git config --global user.name "Asha"`, `git config --global user.email`, `git config --global init.defaultBranch main`, `git config --global core.editor nano`, and `git config --list`. A red message "Author identity unknown" on a commit without a name, and a yellow hint about the branch called master.]**

**(Voiceover):**
Repository banane se pehle ek chhota setup. `git --version` se dekho ki Git hai ya nahi. Phir apni pehchaan: `git config --global user.name "Asha"` aur `git config --global user.email "asha@example.com"`. Ye zaroori hai, kyunki har commit par author ka naam aur email jaata hai. Na ho to pehle commit par Git rok deta hai: `Author identity unknown`, `Please tell me who you are`. Email wahi rakho jo aapke GitHub account mein hai, jo Session 16B mein kaam aayega. Ek aur setting: `git config --global init.defaultBranch main`. Iske bina Ubuntu par naye repo ka pehla branch `master` hota hai, aur Git ek hint bhi deta hai. Editor ke liye `git config --global core.editor nano`, taaki commit message ke liye vim mein na phanso. `git config --list` mein sab setting dikhti hai.

### [04:35 – 08:40] Scene 4: Lab: Pehli Repository
**[VISUAL: Terminal: `git config --global user.name`, `user.email`, `mkdir atithi-booking`, `git init -b main`, create `index.html`, `git status`, `git add index.html`, `git status`, `git commit -m "Add booking homepage"`, then `contact.html`, `git log`. A `.gitignore` file with `.env` and `node_modules/`.]**

**(Voiceover):**
Lab. Pehle pehchaan: `git config --global user.name "Aapka Naam"` aur `user.email`. Phir `mkdir atithi-booking`, andar jao, aur `git init -b main`. Isse ek chhupa hua `.git` folder banta hai, wahi repository hai. `echo "<h1>Atithi Hotels: Book Now</h1>" > index.html`. Ab `git status`: file untracked hai, yaani working directory mein padi hai aur Git ne abhi use track karna shuru nahi kiya. `git add index.html`, phir `git status`: ab wo staging area mein hai. `git commit -m "Add booking homepage"`: pehla commit ban gaya. Isi tarah `contact.html` banao aur commit karo. `git add .` working directory ki saari badli hui files ek saath stage karta hai. Aur ek file abhi bana lo, `.gitignore`: isme wo naam likho jo repository mein kabhi nahi jaane chahiye, jaise `.env`, passwords wali files aur `node_modules/`.

Is session ka ticket, ATITHI-016. Mrs. Mehta kehti hain: "Naya feature jaldi aaye, par agar kuch bigde to mujhe pata ho kisne, kab aur kya badla, aur hum purane din par wapas ja sakein." Done when: do commits ka log newest first dikhe, typo wala commit log, diff, show aur blame se pakda jaaye, conflict ko tum padh kar suljha sako, aur adhoora kaam branch badalte waqt kho na jaaye. Ant mein handover note likhna: abhi repository sirf laptop par hai.

### [08:40 – 11:50] Scene 5: Lab: Galti, aur Status ki Aadat
**[VISUAL: `echo "BROKEN" > index.html`, `git status` shows "modified". `git restore index.html` brings the page back. Then `git add experiment.html`, `git restore --staged experiment.html`. Two commit messages side by side: "update" (crossed out) and "Fix wrong phone number on contact page" (ticked).]**

**(Voiceover):**
Ab jaan-boojh kar todo. `echo "BROKEN" > index.html`. Homepage gaya. `git status` kehta hai modified. Par aakhri commit bilkul surakshit hai, kyunki aapne ye gadbad na stage ki, na commit ki. `git restore index.html` file ko aakhri commit jaisa kar deta hai. Dhyan rahe, ye wapas nahi aata: jo commit nahi hua, wo gaya. Doosra case: galat file stage kar di. `git restore --staged experiment.html` use staging area se hata deta hai, aur file ka kaam working directory mein bacha rehta hai. Do aadatein yahin se pakdo. Ek: har command ke baad `git status`, jab tak teen jagahein aankh band karke na dikhne lagein. Do: commit message batata hai kyun badla. "update" nahi, "Fix wrong phone number on contact page".

### [11:50 – 13:20] Scene 6: `.gitignore` aur File Hatana, Naam Badalna
**[VISUAL: A project folder with `.env`, `app.log` and `index.html`. A `.gitignore` file with `*.log` and `.env`. A trap: `.env` already tracked, still showing ` M .env` after being ignored; then `git rm --cached .env` and a clean status with the file still on disk. Then `git mv a.txt b.txt` showing `R  a.txt -> b.txt`.]**

**(Voiceover):**
Har file repository mein nahi jaani chahiye: password ki file `.env`, log files, `node_modules` jaise bhaari folders. Inke liye ek file `.gitignore`, jisme pattern likho, jaise `*.log` aur `.env`, aur Git unhe stage nahi karega. Ek jaal, jo hamare test mein dikha: agar file pehle hi commit ho chuki hai, to `.gitignore` mein naam likhne se wo hat nahi jaati, aur Git uske badlaav dikhata rehta hai. Tab `git rm --cached .env`: Git ki tracking se hatao, par disk par file rehne do. Aur yaad rakho, purani history mein wo file ab bhi hai, to agar usme secret tha, use leak maano aur badlo, jaise Session 20 mein. File ka naam badalna ho to `git mv a.txt b.txt`, jo rename ko ek hi badlaav ki tarah likhta hai, aur `git log --follow b.txt` purana itihaas bhi dikhata hai. `git rm` file ko hatata hai aur hatane ko stage kar deta hai.

### [13:20 – 14:00] Scene 7: Recap aur Bridge
**[VISUAL: A card: "working directory → `git add` → staging area → `git commit` → repository · status after every step".]**

**(Voiceover):**
Recap: working directory, staging area aur repository, aur har commit ek snapshot. `restore` working directory ki galti hatata hai, `restore --staged` staging se wapas laata hai. Ab commits jama ho rahe hain. Par jis din kuch toot-ta hai, us din sawaal hota hai: kya badla tha, aur kab? Agle episode mein hum history padhna seekhenge. Kahaani mein agla kadam: ek phone call, aur revision book ke panne ulte kholna.

---

# 📺 EPISODE 2: History Padhna

### [00:00 – 01:20] Scene 1: "Chaar Din Pehle Theek Tha" (sirf kahaani)
**[VISUAL: A phone rings in the studio. Hotel manager on the line: "Contact page par email galat hai. Chaar din pehle theek tha." The designer stares at eight revisions and cannot remember which one changed it. Then four calm moves with the revision book: turning the pages back from the newest; two revisions laid side by side with the changed line circled; a finger on one line, with the revision number, name and date beside it; and one old page held up to see the sheet exactly as it was that day.]**

**(Voiceover):**
Do hafte ho gaye, revision book mein aath revisions hain. Tabhi hotel manager ka phone aata hai: contact page par email galat hai, guests ki mail kahin aur ja rahi hai, aur chaar din pehle sab theek tha. Designer ko yaad nahi ki chaar din pehle page kaisa tha, na ye ki kis revision ne use badla. Andaza lagane ki zaroorat nahi, book sab jaanti hai. Chaar tareeke se padho. Panne ulte kholo, sabse naya upar, aur har revision ka number, naam, tareekh aur message dekho. Do revisions aamne-saamne rakho aur sirf badli hui line dekho. Kisi ek line par ungli rakho aur poochho: ise aakhri baar kisne, kab badla? Aur ek purana panna uthao aur us din ki sheet bilkul waisi hi dekho, bina kuch badle. Ab asli naam.

### [01:20 – 01:50] Scene 2: Ab Asli Naam: log, diff, blame aur show
**[VISUAL: A decoder card: turning the pages back → `git log`; two revisions side by side → `git diff A B`; a finger on one line → `git blame`; an old page held up → `git show HASH` and `git show HASH:file`; revision number → commit hash.]**

**(Voiceover):**
Panne ulte kholna hai `git log`. Do commits aamne-saamne rakhna hai `git diff`. Ek line ka hisaab hai `git blame`. Aur ek commit, ya us din ki ek file, dekhna hai `git show`. In chaaron ko ek kram mein chalana seekhoge, to galti dhoondhna andaze ka kaam nahi rahega.

### [01:50 – 02:55] Scene 3: `git log`: History ke Panne
**[VISUAL: Terminal: `git log` with full entries (hash, author, date, message). Then `git log --oneline` as a compact list. Then `git log --name-only` listing files under each commit. A label on the hash: "commit hash".]**

**(Voiceover):**
`git log` history ulte kram mein dikhata hai, sabse naya commit upar. Har entry mein chaar cheezein: commit hash, author, date, aur message. Hash ek lamba unique ID hai, par kaam ke liye uske pehle saat akshar kaafi hote hain. Poori detail zyada lage to `git log --oneline`: har commit ek line mein. Aur `git log --name-only` ye bhi dikhata hai ki kis commit mein kaun si files badli. Hamare case mein yahi kaam ka hai: contact page kis kis commit mein chhua gaya, turant dikh jaata hai. Yahan samajh aata hai ki achha commit message kyun zaroori tha. "Update contact email" padh kar aap seedha sahi commit par pahunch jaate ho.

### [02:55 – 04:10] Scene 4: `git diff`: Do Commits Aamne-Saamne
**[VISUAL: Terminal: `git diff b2c3d4a d4e5f6a`. Output annotated line by line: `diff --git a/contact.html b/contact.html` ("a = before, b = after"), `index ..100644` ("file version IDs, mode"), `@@ -1 +1 @@` ("where in the file"), a red `-` line with the right email and a green `+` line with the wrong one.]**

**(Voiceover):**
`git diff` do commits ko aamne-saamne rakhta hai. `git diff purana-hash naya-hash`. Output darawna dikhta hai, par ise chaar hisson mein padho. Pehli line: `a/contact.html` pehle wali file hai, `b/contact.html` baad wali. Doosri line `index` se shuru hoti hai: dono versions ke ID, aur ant mein `100644`, yaani normal file. Agar wahan `100755` ho to file executable hai, wahi permission jo Linux session mein dekhi thi. Teesra hissa `@@` wali line: badlaav file mein kahan hai. Aur phir asli cheez: minus wali line pehle thi aur hat gayi, plus wali line nayi aayi. Bina sign wali lines sirf context hain. Akela `git diff` working directory aur staging area ka fark dikhata hai, aur `git diff --staged` staging area aur aakhri commit ka.

### [04:10 – 05:00] Scene 5: `git blame`: Ye Line Kisne Likhi
**[VISUAL: A file with two lines. Beside each line a short commit id, an author name and a date. One line is highlighted; its id is passed to `git show` and the commit message appears.]**

**(Voiceover):**
Kabhi kabhi sawaal ye hota hai: is line ko kisne badla, aur kab? `git blame f.txt` har line ke aage dikhata hai ki use aakhri baar kis commit ne, kis ne, aur kab badla. Naam blame hai, par maksad doshi dhoondhna nahi, wajah samajhna hai: us line ke commit ka hash lekar `git show` chalao aur commit message padho. Isi liye achhe commit message ki keemat yahin pata chalti hai. `git blame -L 10,20 f.txt` sirf kuch lines dikhata hai.

### [05:00 – 08:05] Scene 6: Lab: Galat Email ki Jaanch
**[VISUAL: Terminal builds four commits in `atithi-booking`: homepage, contact page with `stay@atithi.example`, heading update, contact email changed to `stya@atithi.example`. Then `git log --oneline`, `git diff <day2> <day4>`, `git show <day4>`, `git show <day2>:contact.html`.]**

**(Voiceover):**
Lab: `atithi-booking` mein chaar commits banao. Homepage, phir contact page jisme email `stay@atithi.example` ho, phir homepage ki heading badlo, aur chauthe mein contact email mein jaan-boojh kar typo daalo. Ab jaanch, isi kram mein. Ek: `git log --oneline`, shaq wale commits dhoondho. Do: `git diff` doosre aur chauthe hash ke beech: minus mein sahi email, plus mein galat. Mil gaya. Teen: `git show chautha-hash` us ek commit ka poora badlaav aur message dikhata hai. Chaar: `git show doosra-hash:contact.html` aapko wo file bilkul waisi dikhata hai jaisi us din thi, bina kahin gaye. Ab sahi email wapas likho aur ek naya commit banao. Aapne kuch yaad nahi kiya, sirf history padhi.

### [08:05 – 09:00] Scene 7: Recap aur Bridge
**[VISUAL: A card: "`log --oneline` → `diff A B` → `show A` → `show A:file`". Under it: "minus = pehle tha · plus = ab hai".]**

**(Voiceover):**
Recap: `git log` batata hai kya kya hua, `git diff` batata hai kya badla, aur `git show` batata hai us din file kaisi thi. Ye jaanch ka kram interview mein bhi kaam aata hai aur production mein bhi. Ab agla sawaal owner ki taraf se aa raha hai: poori website ka naya roop chahiye, par chalti hui site tootni nahi chahiye. Ek hi repository mein do kaam saath saath kaise? Agle episode mein: branch. Kahaani mein agla kadam: ek alag draft, aur us din ka jhagda jab do designers ne ek hi deewar khiskayi.

---

# 📺 EPISODE 3: Branch aur Merge

### [00:00 – 01:40] Scene 1: "Dark Mode Banao, Live Site Mat Todna" (sirf kahaani)
**[VISUAL: The owner at the studio door: "Poori booking site dark mode mein chahiye." Pause. "Aur jo abhi chal raha hai use mat todna, guests abhi booking kar rahe hain." The revision book with its pages C1-C2-C3. A clip labelled "master" sits on C3. A second clip "dark-mode draft" is put on the same page. A small pin "aap yahan ho" moves from the master clip to the draft clip. A new page C4 is added and only the draft clip moves. Later the draft is approved into the master. Then two designers, one on each line, have both moved the same wall on the same sheet; the book stops and asks which wall is right.]**

**(Voiceover):**
Owner ka naya hukm: poori booking site dark mode mein chahiye. Aur saath mein shart: jo abhi chal raha hai use mat todna, guests abhi booking kar rahe hain. Designer seedha master blueprint par kaam kare, aur dark mode ne kuch toda, to sab toota. Isliye wo ek alag draft banata hai. Draft poori book ki photocopy nahi hai. Wo bas ek clip hai jo ek panne par lagaya jaata hai: "ye draft abhi yahan hai". Master ka bhi ek clip hai. Aur ek chhota pin batata hai ki designer abhi kis clip par khada hai. Naya revision likha jaata hai to sirf wahi clip aage badhta hai jis par pin hai. Master ka clip wahin rehta hai. Draft taiyaar ho to use master mein milaya jaata hai. Par ek din do designers, alag alag lines par, ek hi sheet ki ek hi deewar khiska dete hain. Book andaza nahi lagati: wo ruk kar poochhti hai, kaun si deewar sahi hai? Ab asli naam.

### [01:40 – 02:20] Scene 2: Ab Asli Naam: Branch, main, HEAD, Merge aur Conflict
**[VISUAL: A decoder card: draft → branch; master → the `main` branch; the clip on a page → a branch is a pointer to one commit; "aap yahan ho" pin → `HEAD`; approving the draft into the master → `git merge`; two designers moved the same wall → a merge conflict.]**

**(Voiceover):**
Draft hai branch, aur master hai `main`. Branch ek pointer hai jo ek commit par rakha hota hai. `HEAD` batata hai ki aap abhi kis branch par ho. Branch ko `main` mein milana hai merge. Aur jab do branches ne ek hi file ki ek hi line alag tarah badli ho, to Git khud faisla nahi karta. Ise merge conflict kehte hain, aur faisla aapko karna hota hai.

### [02:20 – 03:20] Scene 3: Branch Sirf ek Pointer Hai
**[VISUAL: A chain of commits C1-C2-C3. A label `main` sits on C3. A second label `dark-mode` is placed on the same C3. `HEAD` moves from `main` to `dark-mode`. A new commit C4 appears and only the `dark-mode` label moves. Terminal: `git branch`, `git switch -c dark-mode`, `git log --oneline --graph --all`.]**

**(Voiceover):**
Sabse pehle ek galatfehmi hatao: branch poore project ki copy nahi hai. Branch ek pointer hai jo ek commit par rakha hai. Isliye branch banana pal bhar ka kaam hai. `git switch -c dark-mode` naya branch banata hai aur aapko us par le jaata hai. Shuru mein `main` aur `dark-mode` dono ek hi commit par hote hain. `HEAD` batata hai aap abhi kahan khade ho. Ab aap jo naya commit banaoge, sirf wahi branch aage badhega jis par aap khade ho. `main` wahin rahega. `git branch` saare branches dikhata hai, aur `git log --oneline --graph --all` poora naksha.

### [03:20 – 04:45] Scene 4: Merge: Fast-forward ya Merge Commit
**[VISUAL: Diagram 1, fast-forward: the `main` label slides forward to where `dark-mode` is. Diagram 2, three-way: both lines have moved; a merge commit joins them with two parent arrows. Terminal: `git switch main`, `git merge dark-mode`, graph view, `git branch -d dark-mode`.]**

**(Voiceover):**
Dark mode tayaar hai. `git switch main`, phir `git merge dark-mode`. Do tarah se mil sakta hai. Agar is beech `main` par koi naya commit nahi aaya, to Git bas `main` ka pointer aage khiska deta hai. Ise fast-forward kehte hain. Agar `main` bhi aage badh chuka hai, to Git ek naya commit banata hai jiske do parents hote hain. Ye merge commit hai. Ab ek sawaal jo sabko uljhata hai: merge ke baad `dark-mode` ke commits `main` ke log mein kyun dikhte hain? Kyunki merge ke baad wo commits `main` ki history ka pakka hissa ban jaate hain; merge commit ka ek parent `dark-mode` ki line par hai. Kaam ho gaya to `git branch -d dark-mode`. Rebase ek alag tareeka hai jo history seedhi rakhta hai; rule bas itna: jo commits share ho chuke, unhe rebase mat karo.

### [04:45 – 08:00] Scene 5: Lab: Ek hi Line, Do Branches
**[VISUAL: `style.css` with `background: white;`. On `dark-mode` it becomes `background: black;`, on `main` it becomes `background: #f5f0e6;`. `git merge dark-mode` prints CONFLICT. The file shows `<<<<<<< HEAD`, `=======`, `>>>>>>> dark-mode`. Three resolutions shown, then `git add`, `git commit`. A side note: "`--ours` = jahan aap khade ho".]**

**(Voiceover):**
Lab. `style.css` mein ek line likho, `background: white;`, aur commit karo. `git switch -c dark-mode`, use `black` karo, commit. Wapas `main` par, wahi line cream rang karo, commit. Ab `git merge dark-mode`: CONFLICT. Dono branches ne ek hi line badli, aur Git andaza nahi lagata, wo poochhta hai. File kholo. `<<<<<<< HEAD` ke neeche aapka version hai, `=======` ke neeche aane wala. Teen raaste hain. `main` wala rakho: `git checkout --ours style.css`. `dark-mode` wala rakho: `git checkout --theirs style.css`. Ya dono ko haath se milao aur markers hata do. `ours` hamesha wo branch hai jis par aap khade ho. Phir `git add style.css` aur `git commit`. Aur agar beech mein ghabrahat ho, `git merge --abort` sab kuch merge se pehle jaisa kar deta hai.

### [08:00 – 08:40] Scene 6: Recap aur Bridge
**[VISUAL: A card: "branch = pointer · `switch -c` · fast-forward ya merge commit · conflict = sawaal · `merge --abort`".]**

**(Voiceover):**
Recap: branch ek pointer hai, copy nahi. Merge ya to pointer khiskata hai ya do parents wala commit banata hai. Conflict galti nahi, ek sawaal hai, aur uske teen jawab hain. Ab tak hum Git ko upar se chala rahe the. Agle episode mein hum `.git` folder ke andar jaayenge aur dekhenge ki branch aur `HEAD` asal mein kahan rakhe hain. Kahaani mein agla kadam: revision book ka pichla kamra.

---

# 📺 EPISODE 4: Repository ke Andar

### [00:00 – 01:25] Scene 1: Pichla Kamra (sirf kahaani)
**[VISUAL: The designer opens a small door behind the revision book's shelf. Inside: a pin board with the "aap yahan ho" pin; a rack of clips, one per draft, each clip only holding a revision number on a card; a list of what is in the approval tray; shelves of numbered bundles, where the number of each bundle is worked out from what is inside it. Each revision bundle points to the revision before it, making a chain. Outside, the drawing table, with a sign: "yahan sirf kaam hota hai, hisaab andar hai".]**

**(Voiceover):**
Designer hafton se sheets tray mein rakh raha hai aur revisions likh raha hai. Par ye sab jaata kahan hai? Revision book ke peeche ek chhota darwaza hai. Andar ek pin board hai, jis par "aap yahan ho" wala pin laga hai. Ek rack mein har draft ka clip hai, aur har clip mein sirf ek card, jis par ek revision number likha hai. Bas. Ek soochi hai jo batati hai ki abhi approval tray mein kya hai. Aur shelves par number wale bundle, jinka number unke andar ki cheez se banta hai: andar kuch badla, to number badla. Har revision wala bundle apne pichhle revision ki taraf ishaara karta hai, aur isi se chain banti hai. Drawing table par sirf kaam hota hai; poora hisaab is pichle kamre mein hai. Ye kamra gaya, to poori history gayi. Ab asli naam.

### [01:25 – 01:55] Scene 2: Ab Asli Naam: `.git`, HEAD, refs, index aur objects
**[VISUAL: A decoder card: the back room → the `.git` folder; the pin board → `.git/HEAD`; the rack of clips → `.git/refs/heads/` (one file per branch); the card in a clip → a commit hash; the tray list → `.git/index`; numbered bundles → Git objects in `.git/objects` (blob, tree, commit); number worked out from the contents → the object's hash; each revision pointing back → a commit's parent.]**

**(Voiceover):**
Pichla kamra hai `.git` folder. Pin board hai `.git/HEAD`. Clips ka rack hai `.git/refs/heads`, jahan har branch ek file hai. Tray ki soochi hai `.git/index`. Aur number wale bundle hain Git objects, `.git/objects` mein, jinka naam unke content ka hash hai. Ab inhe terminal mein khol kar dekhte hain.

### [01:55 – 03:20] Scene 3: HEAD, Refs aur Index
**[VISUAL: Terminal: `ls -la`, `ls .git`, `cat .git/HEAD` prints `ref: refs/heads/main`. `git switch dark-mode`, `cat .git/HEAD` prints `ref: refs/heads/dark-mode`. `ls .git/refs/heads`, `cat .git/refs/heads/main` prints a 40-character hash. `ls -la .git/index`. `cat .git/config`.]**

**(Voiceover):**
`ls -la` chalao: ek chhupa hua folder dikhega, `.git`. Aapka project folder sirf working directory hai; history, branches aur settings sab `.git` mein hain. Is folder ko hatana yaani poori history hatana. `cat .git/HEAD`. Andar ek line: `ref: refs/heads/main`. Ye `HEAD` hai: aap abhi `main` par ho. `git switch dark-mode` karo aur dobara dekho: ab wahan `dark-mode` likha hai. Ab `ls .git/refs/heads`: har branch ke naam ki ek chhoti file. `cat .git/refs/heads/main`: andar sirf ek commit hash. Branch ek file hai jisme ek commit hash likha hai. Naya commit banta hai to isi file ka hash badal jaata hai. Isiliye branch sasti hai. Teesri cheez: `.git/index`. Ye staging area ki soochi hai, aur `git add` isi file ko badalta hai. `.git/config` is repository ki settings hain. Naam aur email wali global settings aapke home folder ki `~/.gitconfig` mein rehti hain.

### [03:20 – 04:45] Scene 4: Objects: Blob, Tree, Commit, aur Hooks
**[VISUAL: `ls .git/objects`. A diagram: COMMIT (author, date, message, parent) points to a TREE (file names) which points to BLOBs (file contents). A chain of commits linked by parent arrows. Then `ls .git/hooks` showing `pre-commit.sample`, `pre-push.sample`, `commit-msg.sample`.]**

**(Voiceover):**
`ls .git/objects`: yahan Git ka saara data rakha hai, teen tarah ke objects mein. Blob: ek file ka content. Tree: ek folder ki soochi, kaun sa naam kis blob ka hai. Commit: ek tree ki taraf ishaara, saath mein author, date, message, aur parent commit. Har object ka naam uske content ka hash hai, isliye content badla to naam badla. Aur har commit apne parent ko point karta hai, isi se chain banti hai. Isi wajah se history ko chupke se badalna mushkil hai. Ek aur folder: `.git/hooks`. Ye wo scripts hain jo Git ke kisi kaam se pehle ya baad apne aap chalti hain. `pre-commit` commit se pehle jaanch chala sakta hai, `pre-push` push rok sakta hai. Ise yaad rakho: Session 18 ka webhook isi soch ka bada roop hai, aur Session 20 mein `pre-commit` hook secrets rokega.

### [04:45 – 08:10] Scene 5: Lab: Adhoora Kaam aur Branch Badalna
**[VISUAL: Two experiments. A: on `main`, edit `notes.txt` (same content on both branches), `git switch branch-a` succeeds and the change travels along. B: `contact.html` differs between `main` and `branch-b`; edit it on `main`, `git switch branch-b` is refused: "Your local changes would be overwritten". Three options card: commit · stash · restore.]**

**(Voiceover):**
Lab, do prayog. Pehla: ek file jo dono branches mein ek jaisi hai, use `main` par badlo, commit mat karo, aur `git switch branch-a`. Git jaane deta hai, aur aapka badlaav saath chala aata hai. Doosra: ek file jo dono branches mein alag alag commit hui hai, use `main` par badlo aur switch karo. Git mana kar deta hai: "your local changes would be overwritten". Kyun? Kyunki branch badalte waqt Git working directory ki files ko us branch ke commit jaisa karta hai. Jahan aapka adhoora kaam us badlaav ke raaste mein aata hai, wahan wo rukta hai taaki kuch khoye nahi. Asli rule: adhoora kaam kisi branch ka nahi hota jab tak commit na ho. Aur aapke paas teen raaste hain: commit kar do, `git restore` se hata do, ya `git stash` se alag rakh do, jo hum agle session mein seekhenge.

### [08:10 – 09:10] Scene 6: Recap aur Bridge
**[VISUAL: A card: "`.git` = repository · HEAD = current branch · branch = ek file, ek hash · index = staging area · blob → tree → commit". Then the laptop alone on a desk, with a question mark above it.]**

**(Voiceover):**
Recap: `.git` hi repository hai. `HEAD` batata hai aap kahan ho, branch ek file hai jisme ek hash hai, `index` staging area ki soochi hai, aur blob, tree, commit teen objects. Adhoora kaam kisi branch ka nahi jab tak commit na ho. Ab ek darr wali baat: ye poori repository sirf ek laptop ke ek folder mein hai. Laptop gaya to sab gaya, aur team ke baaki log ise dekh bhi nahi sakte. Agle session mein GitHub, jahan poori team ek central copy se judti hai. Kahaani mein agla kadam: head office ka vault, aur chief architect ka review.


---

# 📎 Student handout: Session 16 (Part A) cheat sheet
*Not spoken. Shown on screen at the end, or given as a download.*

| Cheez | Yaad rakho |
|---|---|
| Setup | `git config --global user.name`, `user.email`, `init.defaultBranch main`, `core.editor nano`; na ho to "Author identity unknown" |
| Teen jagah | Working directory (folder), staging area (`git add`), repository (`git commit`) |
| Roz ka chakkar | `git status` har kadam par; `add`; `commit -m`; `log --oneline` |
| Padhna | `git log`, `git diff` (teen roop), `git show`, `git blame -L a,b FILE` |
| Galti sudharna | `git restore FILE`, `git restore --staged FILE` |
| `.gitignore` | Patterns; pehle se tracked file par asar nahi; `git rm --cached FILE`; history mein purani file rehti hai |
| Hatana aur naam | `git rm FILE`, `git mv OLD NEW`, `git log --follow NEW` |
| Branch | Ek pointer, copy nahi; `git switch -c NAME`; `git branch -d` |
| Merge | Fast-forward ya merge commit; conflict markers; `git merge --abort` |
| `.git` ke andar | `HEAD`, `refs`, objects: blob, tree, commit; hooks |

**Kahaani se asli naam (notebook ke liye):**

| Kahaani | Asli naam |
|---|---|
| Blueprint | Code |
| Revision book | Git repository |
| Drawing table, approval tray | Working directory, staging area |
| Revision, revision number | Commit, commit hash |
| Book mein designer ka naam | `user.name`, `user.email` |
| Panne ulte kholna, do revisions aamne-saamne | `git log`, `git diff` |
| Ek line par ungli, purana panna uthana | `git blame`, `git show` |
| Draft, master | Branch, `main` |
| Draft ka clip, "aap yahan ho" pin | Branch pointer, `HEAD` |
| Draft ko master mein milana | `git merge` |
| Do designers ne ek hi deewar khiskayi | Merge conflict |
| Book ka pichla kamra | `.git` folder |
| Number wale bundle | Git objects (blob, tree, commit) |
