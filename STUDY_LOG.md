# Study log: studying the course as a learner

Started: **2026-12-01** (Day 1). Purpose: study the course one session at a time, as a real learner would, to build the author's own knowledge and to find out honestly whether it prepares someone for a cloud or DevOps engineer role. Gaps found here are fixed in the build chat, so the course gets better as it is used.

This file has two readers:

1. **You, every day:** tick off sessions, write short notes, and write mid-way or end feedback.
2. **The study chat:** it reads this file to answer "what should I study today?". Its instructions are in the next section.

Nothing here promises a job. The test is whether you can run the labs, explain each ticket in two minutes, and answer the Done-when rows in one sentence each.

---

## For the study chat: how to answer "what should I study today?"

Paste this to start a study chat: *"Read `courses/MultiCloud-DevOps-AI-Challenge/STUDY_LOG.md` and tell me what to study today."*

1. Read the **Progress** table below. Today's session is the **first row whose Done box is `[ ]`**, in table order. Session 31B is optional: offer it, do not insist.
2. Answer with: the session number and name, where it sits in the story (the first lines of its `02_script.md` Production Metadata), the planned time (video plus lab), the cost line, and the files to open **in this order**:
   - `social-content/course-product/SESSION-NN_*/diagrams/*.png` (the picture, 2 minutes);
   - the clip `diagrams/*-flow.mp4` or `*-flow-hi.mp4` if it exists, or the session video if you have it;
   - `02_script.md` (read the four episodes; this is what the video says);
   - `03_lab_guide.md` (do every Part by hand: the ticket box first, then Parts A to D, then the handover note);
   - `lab_files/` only when the guide says so.
3. Read the files to answer. Do not summarise a session from memory: the guides record what was really run, and the numbers in them are the expected results.
4. Remind the learner of the **three checks** for the day (below) and ask for the day's note when they finish.
5. **Cost safety:** if the cost line says anything bills, say so first, remind the learner to set a budget alert (Session 1), and give the cleanup section's name. Never ask the learner to paste keys, tokens, account numbers or subscription IDs into the chat.
6. If a lab fails, ask for the exact error text and the step. Help with the guide's own "If something goes wrong" table first. Then write the issue in the **Feedback waiting** section so the build chat can fix the course.
7. At the end of a module (rows marked M1 to M7), run the **module-end round** below.
8. Be honest: if a result differs from the guide, say so, and do not bend the learner's result to match.

---

## Daily routine

| Step | What | Time |
|---|---|---|
| 1 | Ask the study chat what to study today; open the diagram | 5 min |
| 2 | Read the script (or watch the video when it exists) | about 35 min |
| 3 | Do the lab by hand from `03_lab_guide.md`; write the handover note | the lab time in the table |
| 4 | The three checks (below) | 10 min |
| 5 | Tick the row, write a short note, add any feedback | 5 min |

**The three checks, every session:**

1. **The lab ran** without help from the chat (note the step if you needed help).
2. **The 2-minute talk:** say the ticket aloud in six parts (ticket, built, checked, broke, gap, next, as in Session 34).
3. **Done-when:** answer each row of the ticket's Done-when table in one sentence.

A realistic day is **2 to 4 hours** for one session. The planned totals are in the table: about **23 h of video and 80 h of labs**, roughly **104 hours** in all, so plan about **35 study days** at three hours a day, longer if you repeat labs.

---

## Progress

Tick a box by changing `[ ]` to `[x]`. Add the date and a short note. Plan minutes come from the scripts and each guide's Time row.

| Mod | # | Session | Video min | Lab min | Cost | Done | Date | Lab ran | 2-min talk | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| M1 | 00 | the story of atithi hotels | 29 | 0 | free | [ ] |  | [ ] | [ ] |  |
| M1 | 01 | cloud and devops foundations | 36 | 85 | free | [ ] |  | [ ] | [ ] |  |
| M1 | 02 | ai co programmer for devops | 34 | 115 | free | [ ] |  | [ ] | [ ] |  |
| M2 | 03 | linux foundations | 34 | 90 | free (a cloud VM would bill) | [ ] |  | [ ] | [ ] |  |
| M2 | 04 | linux users permissions ssh | 37 | 110 | free | [ ] |  | [ ] | [ ] |  |
| M2 | 05 | linux sysadmin and troubleshooting | 34 | 130 | free (a cloud VM would bill) | [ ] |  | [ ] | [ ] |  |
| M2 | 05B | linux storage web server and security | 49 | 160 | free (a cloud VM with disks would bill) | [ ] |  | [ ] | [ ] |  |
| M2 | 06 | bash scripting | 38 | 135 | free | [ ] |  | [ ] | [ ] |  |
| M2 | 07 | python for devops | 37 | 150 | free | [ ] |  | [ ] | [ ] |  |
| M3 | 08 | aws ec2 basics | 37 | 120 | emulator free; real AWS bills | [ ] |  | [ ] | [ ] |  |
| M3 | 09 | aws iam | 34 | 120 | emulator free; IAM is free | [ ] |  | [ ] | [ ] |  |
| M3 | 10 | aws ec2 storage and scaling | 34 | 100 | emulator free; real AWS bills | [ ] |  | [ ] | [ ] |  |
| M3 | 11 | aws load balancing | 35 | 100 | emulator free; a real ALB bills | [ ] |  | [ ] | [ ] |  |
| M3 | 12 | aws s3 | 43 | 125 | emulator free; real S3 bills | [ ] |  | [ ] | [ ] |  |
| M3 | 13 | aws rds | 37 | 115 | emulator free; a real RDS bills | [ ] |  | [ ] | [ ] |  |
| M3 | 14 | aws vpc networking | 35 | 125 | emulator free; a real NAT bills | [ ] |  | [ ] | [ ] |  |
| M3 | 15 | aws monitoring and serverless | 37 | 120 | emulator free; small real charges | [ ] |  | [ ] | [ ] |  |
| M4 | 16 | git and github | 36 | 100 | free | [ ] |  | [ ] | [ ] |  |
| M4 | 16B | github and team workflows | 34 | 145 | free (public repo) | [ ] |  | [ ] | [ ] |  |
| M4 | 17 | jenkins foundations | 37 | 125 | free (Docker) | [ ] |  | [ ] | [ ] |  |
| M4 | 18 | jenkins pipelines and plugins | 35 | 145 | free (Docker) | [ ] |  | [ ] | [ ] |  |
| M4 | 19 | jenkins advanced and distributed | 37 | 150 | free (Docker) | [ ] |  | [ ] | [ ] |  |
| M4 | 20 | github actions and devsecops | 39 | 125 | free (public repo); OIDC part needs an AWS account | [ ] |  | [ ] | [ ] |  |
| M5 | 21 | docker fundamentals | 38 | 110 | free | [ ] |  | [ ] | [ ] |  |
| M5 | 22 | dockerfile and registries | 39 | 120 | free | [ ] |  | [ ] | [ ] |  |
| M5 | 23 | kubernetes architecture | 40 | 100 | free | [ ] |  | [ ] | [ ] |  |
| M5 | 24 | kubernetes workloads on gke | 41 | 178 | A to C free; Part D bills (real GKE) | [ ] |  | [ ] | [ ] |  |
| M5 | 25 | microservices on kubernetes | 39 | 175 | free | [ ] |  | [ ] | [ ] |  |
| M5 | 26 | prometheus and grafana | 39 | 145 | free (needs 6 GB for Docker) | [ ] |  | [ ] | [ ] |  |
| M6 | 27 | terraform foundations | 35 | 95 | emulator free; real AWS bills | [ ] |  | [ ] | [ ] |  |
| M6 | 28 | terraform on aws | 35 | 115 | emulator free; real AWS bills | [ ] |  | [ ] | [ ] |  |
| M6 | 29 | ansible | 39 | 130 | free (Docker); cloud VMs bill | [ ] |  | [ ] | [ ] |  |
| M7 | 30 | azure and azure devops | 37 | 175 | pennies in B; C bills while the cluster lives | [ ] |  | [ ] | [ ] |  |
| M7 | 31 | capstone cicd pipeline | 39 | 190 | free (Docker) | [ ] |  | [ ] | [ ] |  |
| M7 | 31B | gitops with argo cd (optional) | 38 | 130 | free | [ ] |  | [ ] | [ ] |  |
| M7 | 32 | ai apps and mlops on cloud | 37 | 195 | free | [ ] |  | [ ] | [ ] |  |
| M7 | 33 | aiops and mcp servers | 41 | 165 | free | [ ] |  | [ ] | [ ] |  |
| M7 | 34 | career resume portfolio and interviews | 29 | 115 | free | [ ] |  | [ ] | [ ] |  |

---

## Module-end round (after the last session of M1 to M7)

Do this once per module, before moving on. It is the honest test of whether the module stuck.

1. Pick **five Done-when rows from five different sessions** of the module (the study chat may choose them at random).
2. Answer each aloud, in one sentence, using the Expected column as the check. Do not look first.
3. Pick **one ticket** from the module and give the 2-minute talk. Record it on your phone and listen once.
4. Write the result here: how many of five you could answer, and which ones you could not. Each one you could not answer is a lab to repeat, or a place where the course explained it badly (put those in Feedback waiting).

| Module | Round done | Date | Rows answered (of five) | Talk recorded | Weak spots |
|---|---|---|---|---|---|
| M1 Foundation and AI helper | [ ] |  |  | [ ] |  |
| M2 Linux, Bash and Python | [ ] |  |  | [ ] |  |
| M3 AWS | [ ] |  |  | [ ] |  |
| M4 Git, Jenkins and GitHub Actions | [ ] |  |  | [ ] |  |
| M5 Containers, Kubernetes and monitoring | [ ] |  |  | [ ] |  |
| M6 Infrastructure as code | [ ] |  |  | [ ] |  |
| M7 Azure, capstone, AI and career | [ ] |  |  | [ ] |  |

---

## Feedback

### How to give feedback

Give **mid-way feedback** at the end of any module, and **end feedback** after Session 34. You can also write a quick entry any day something blocks you. Copy this block into **Feedback waiting** below, one per issue:

```
Session:          (for example 14)
Where:            (Part and step, for example Part B, B3)
What happened:    (the exact error text, or what was unclear or missing)
What I expected:  (what the guide said)
Kind:             blocks the lab / wrong fact / confusing / missing insight / idea for a tip or video
How bad:          high (could not continue) / medium (lost time) / low (nice to have)
```

Then bring this file to the **build chat** and say "apply the feedback". The build chat fixes the guide, script, diagram or lab files, tests what it can, and moves the entry to **Feedback handled** with what changed.

### Feedback waiting

- **2026-12-11, all sessions:** the analogy is over-used in every episode, even around commands. **Approved:** the technical-first style; Sessions 03 and 05 done (see Feedback handled). The other sessions are still to be rewritten.

### Feedback handled

- **2026-12-11, Sessions 03 and 05 (scripts):** all four episodes rewritten technical-first with captured terminal output (S05 Episode 1 incident output is illustrative); teleprompter text re-extracted; command map added per session. Videos: only Episode 1 rendered.
- **2026-12-07, Session 00 Episode 2 (script):** "Doesn't sound realistic; reads like pick-and-put; not like teaching a friend." **Changed:** Episode 2 rewritten around two real situations instead of a list of labels: a 2 AM "site down" call solved inside one hall (back door, desk, running work, master key with register, "jagah nahi bachi", full storeroom, logbook folder, three-ring lock, archiving), and the Diwali-sale morning that needs the whole campus (each AWS piece arrives as an answer to one question). A desi opener (nobody builds a banquet hall for one wedding; the hall's team and its panel of companies) introduces cloud and the operating system. Story first, real names in a separate scene, Content-Creation checklist applied (open loop before 1:00, "Imagine karo", micro-loops, binge bridge). Length grew from about 9 to about 15 minutes (909 to about 1,500 spoken words). Teleprompter text re-extracted; videos not rebuilt.

---

## Insight and tip ideas (for new lessons or videos)

Write anything you wish the course had told you, even half-formed: a shortcut, a mistake you made, an interview question that surprised you, a "why" that finally made sense. The build chat turns the good ones into short insight lessons, following the course rules: only what was really run, say what was not tested, original wording, a diagram where it helps.

| Date | Session | Idea | Status |
|---|---|---|---|
|  |  |  |  |

---

## Final readiness review (after Session 34)

A self-check, not a promise. Mark each honestly:

- [ ] I can run every lab in M2 to M5 without the chat, from a clean laptop.
- [ ] I recorded a 2-minute talk for at least five tickets and listened to all of them.
- [ ] My resume passes `claims_check.py` and my portfolio folder scans clean (Session 34).
- [ ] I passed seven module-end rounds with at least four of five rows each (or I know which sessions to redo).
- [ ] I can say "I have not done that" for EKS and Kafka and then say what I would check first.
- [ ] I would be willing to hand this course to a friend, and I know the three weakest sessions to warn them about.

Write here what you think, in your own words: did this prepare you, partly prepare you, or not? And what would make the biggest difference?

(not written yet)
