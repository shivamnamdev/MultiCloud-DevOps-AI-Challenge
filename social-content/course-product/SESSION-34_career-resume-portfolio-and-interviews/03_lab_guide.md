# Session 34 lab guide: Career: resume, portfolio and interviews

Companion to `02_script.md`. The script teaches the ideas; this guide is the hands-on sheet you keep open next to your terminal. This session builds nothing in the cloud. You turn the work of Sessions 1 to 33 into evidence other people can check.

> **What was tested, and what was not.**
> The three small tools in `lab_files/` (`claims_check.py`, `keyword_match.py`, `portfolio_scan.py`) and the sample files were run for real on macOS with Python 3.9, and `selfcheck.sh` passed all 14 of its checks. The outputs shown below are what we saw.
> **Not tested:** any real applicant tracking system (they differ from each other and from our keyword counter), LinkedIn or a job portal, a real interview, and anyone's hiring result. The advice on headlines, summaries and routines is guidance, not a measured result.

| | |
|---|---|
| **Time** | Part A 25 min, Part B 30 min, Part C 30 min, Part D 30 min |
| **Cost** | Free. Python 3 only; no cloud account and no installs. |
| **Skill check before you start** | Sessions 1 to 33, and above all the **handover notes** you wrote at the end of each guide. If you skipped a session, mark its tools `paper` in Part A. |

Starter files in `lab_files/`:

```
ledger.csv              one row per tool: where it was taught, whether you ran it, the evidence
skills_vocab.txt        the tool names the keyword counter looks for
sample_resume.md        a resume with honest and dishonest bullets (to be refused)
resume_fixed.md         the same resume after fixing the bullets
resume_full.md          a longer resume built from real handover notes
sample_jd.txt           a short job description
claims_check.py         checks every bullet against the ledger
keyword_match.py        compares a job description with a resume
portfolio_scan.py       scans a folder for things that must not be published
make_sample_portfolio.sh, selfcheck.sh
```

---

## Ticket ATITHI-034: one handover pack that a new engineer can trust

**Client asks (Mrs. Mehta):** "Ye sab kaam ek jagah chahiye, jo koi bhi naya engineer padh sake, aur jis par bharosa kar sake."

**Constraints:** claim only what you ran; nothing secret in anything public (no keys, no account or subscription numbers, no state files); no cloud account, free; no salary or job promises anywhere.

**Deliver:** an evidence ledger, a one-page resume whose bullets pass the check, a LinkedIn headline, summary and three project cards, a portfolio folder that scans clean, and a two-minute spoken walk-through of one ticket.

**Done when** (what we saw):

| Check | How | Expected |
|---|---|---|
| The ledger is honest | `claims_check.py` on `sample_resume.md` | `3 of 8 bullets pass`; EKS, Kafka and Claude API named as `paper` |
| A fixed resume passes | `claims_check.py` on `resume_fixed.md` | `6 of 6 bullets pass` |
| Keywords rise only by telling the truth | `keyword_match.py` on `resume_fixed.md`, then on `resume_full.md` | 37% then 89%; `eks` and `kafka` stay missing |
| Nothing secret is published | `portfolio_scan.py` on the bad and good sample folders | `5 finding(s)` and `0 finding(s)`; no value is printed in full |
| You can explain a ticket | a two-minute talk with six parts (D1) | recorded once, listened to once |

The handover note is at the end, before the final cleanup.

---

## The picture

![Diagram: the 33 handover notes feed an evidence ledger, which feeds a checked resume, a LinkedIn profile, a clean portfolio and a two-minute walk-through](diagrams/evidence-to-career.png)

Every career document in this session starts from the same place: what you really ran. The editable source is `diagrams/evidence-to-career.svg` (open it in a browser).

---

## Before you start

You need Python 3 (we used 3.9) and the `lab_files/` folder. Check that the tools run, and that the starter files behave as described:

```bash
cd lab_files
./selfcheck.sh
```

Expected (ours): 14 lines starting `PASS`, no `FAIL`, exit code `0`. If a line says `FAIL`, stop and fix that first (see "If something goes wrong").

Open the handover notes you wrote in Sessions 1 to 33. Each has a `Built:` line and a `Known gaps:` line. Those two lines are the raw material for everything below.

---

## Part A: the evidence ledger (Episode 1)

**Goal:** list every tool you can honestly claim, and how much of it you really ran.

### A1. Read the notes you already wrote

Pick any three handover notes. For each, copy the `Built:` line and the `Known gaps:` line into a notebook. The `Built:` line is what you may claim. The `Known gaps:` line is what you may **not** claim, or may only claim with a qualifier. For example, the Session 13 note says Multi-AZ failover was not seen, so "configured Multi-AZ failover" would be false even though you ran RDS.

### A2. The five statuses

Open `lab_files/ledger.csv`. Each row has a status:

| Status | Meaning | May you put it on a resume? |
|---|---|---|
| `real` | you ran it on a real cloud account or a real service | yes, with the number |
| `local` | you ran it for real on your laptop or in containers | yes, and say "on a local cluster" or "in Docker" |
| `emulator` | you ran it against a fake (for example `moto`) | yes, and say so |
| `paper` | you only read or wrote about it | no |
| `partial` | some of it ran, some did not | only the part that ran: read its guide first |

`partial` is the awkward one: when in doubt, treat it as `paper` until you have read the guide.

### A3. Fill your own ledger

Copy the file and change the statuses to match **your** run, not ours:

```bash
cp ledger.csv my_ledger.csv
```

If you did not run Session 11 for real, change `real` to `paper`. This is the only step in the session where being modest costs you nothing and being generous costs you a lot later, in an interview.

### A4. Make the checker refuse a bad resume

```bash
python3 claims_check.py ledger.csv sample_resume.md
```

Expected (ours):

```
WARN bullet 1: Managed production EKS clusters for many customers.
     - no number (time, count or size)
     - claims Amazon EKS but the ledger says paper (not run; needs your own roles)
OK   bullet 2: Built an Application Load Balancer with two EC2 instances and watched a failed instance replaced in about 90 seconds.
WARN bullet 3: Worked on Terraform and various other tools.
     - no number (time, count or size)
     - vague phrase 'worked on'
     - vague phrase 'various'
OK   bullet 4: Provisioned a 10-resource AWS network and server with Terraform in about 26 seconds, then proved a second plan showed no changes.
WARN bullet 5: Used Kafka for event streaming.
     - no number (time, count or size)
     - claims Kafka but the ledger says paper (not part of this course)
...
3 of 8 bullets pass
```

The exit code is `1`. Three bullets passed. The others are refused for three different reasons: a claim the ledger does not support (EKS, Kafka and the Claude API, which this course never ran for real), a vague phrase, or no number.

### A5. Fix them, honestly

```bash
python3 claims_check.py ledger.csv resume_fixed.md
```

Expected (ours): `6 of 6 bullets pass` and exit code `0`. Notice what we did **not** do: we did not reword "Kafka" into something vaguer. We removed the claims we could not back up and added bullets we could.

**Check yourself:**

- [ ] You can say, for each of five tools, whether it is `real`, `local`, `emulator`, `paper` or `partial` in your own ledger.
- [ ] You saw `claims_check.py` refuse a bullet for a claim, not only for style.
- [ ] You can explain why `paper` tools stay off the resume even though they appear in the syllabus.

---

## Part B: the resume and the keyword filter (Episode 2)

**Goal:** write bullets other people can verify, and see how a keyword filter reads them.

### B1. The bullet formula

A bullet is: a past-tense action verb, what you made, and **one number** that a reader could check. The numbers come from the **Done when** table of the ticket, so they are already true. Five conversions, all from this course:

| Handover note says | Bullet |
|---|---|
| Session 11: target group unhealthy after 2 failures, failed instance replaced about 90 seconds after the stop | Built an Application Load Balancer with two EC2 instances and watched a failed instance replaced in about 90 seconds. |
| Session 27: 10 resources, apply about 26 seconds, second plan No changes | Provisioned a 10-resource AWS network and server with Terraform in about 26 seconds, then proved a second plan showed no changes. |
| Session 26: alert fired after 161 seconds on Autopilot | Wrote a Prometheus alert rule with a runbook link that fired after 161 seconds on a broken release. |
| Session 32: shuffled labels give precision 0.10 and the gate stops it | Ran a model training gate in GitHub Actions that stopped a bad model with precision 0.10. |
| Session 24: autoscaler 2 to 5 replicas in about 40 seconds on GKE | Deployed the rooms service to GKE Autopilot with an autoscaler that went from 2 to 5 replicas in about 40 seconds. |

Write three bullets of your own from three of **your** notes. Keep each under 30 words.

### B2. One page, plain text

Use a simple layout: your name, a one-line title, a short Skills line, the bullets under a heading such as "Projects", then education. Avoid tables, two columns and text inside images, because many parsers read them badly. This is a safe habit rather than a measured rule: we did not test real parsers.

### B3. See what a keyword filter would count

`sample_jd.txt` is a short job description. Compare it with the resume that passed:

```bash
python3 keyword_match.py skills_vocab.txt sample_jd.txt resume_fixed.md
```

Expected (ours):

```
JD names 19 skills from the vocabulary; your resume shows 7 (37%)
matched: aws, docker, ec2, github, jenkins, prometheus, terraform
missing: bash, ci/cd, eks, gke, grafana, iam, kafka, kubernetes, linux, python, s3, vpc
```

This is our own simple counter, **not** a real ATS. It only shows the idea: a program looks for words, so a skill you really have but did not write down is invisible.

### B4. Raise the number without lying

Ten of those twelve missing skills (`bash`, `ci/cd`, `gke`, `grafana`, `iam`, `kubernetes`, `linux`, `python`, `s3`, `vpc`) are things the course did teach and run. Run the longer resume, which adds a true bullet for each:

```bash
python3 claims_check.py ledger.csv resume_full.md | tail -1
python3 keyword_match.py skills_vocab.txt sample_jd.txt resume_full.md
```

Expected (ours): `13 of 13 bullets pass`, then:

```
JD names 19 skills from the vocabulary; your resume shows 17 (89%)
missing: eks, kafka
```

The two that stay missing, EKS and Kafka, are the two this course did not run. Do **not** add them to push the number up. The `sample_resume.md` shows why: it also scored 37%, because the made-up EKS and Kafka lines counted as matches. A higher count from a false claim is a worse resume, because an interviewer will ask about it.

If a job lists a skill you have not run, a short honest line is better than a fake bullet, for example under "Learning": "Amazon EKS (reading and one planned lab)". Only write it if it is true.

**Check yourself:**

- [ ] Each of your three bullets has a past-tense verb and one checkable number.
- [ ] You ran `claims_check.py` on your own resume and it passes, or you know why a line is refused.
- [ ] You ran `keyword_match.py` against a real job description (paste one into a text file) and listed the skills you have but had not written.

---

## Part C: LinkedIn and the portfolio (Episode 3)

**Goal:** a profile and a folder that tell the same true story, and nothing in them that can hurt you.

### C1. The headline and the summary

A headline names the role and two or three tools you have really run. A summary has three short lines: what you built, how you checked it, what you are looking for. A template (replace every part with your own truth):

```
Headline:  DevOps engineer in training | Linux, AWS, Terraform, Kubernetes, Prometheus (hands-on labs)
Summary:   I built a small hotel booking platform end to end: a VPC, a load balancer, a Jenkins and GitHub Actions pipeline,
           and a monitored Kubernetes service, each with a written handover note and a check that proves it works.
           I know where each lab stopped (for example, I have not run EKS or Kafka). Looking for a first DevOps or cloud role.
```

The last two lines of the summary are the ones other people rarely write. Saying what you have **not** done makes the rest more believable.

### C2. Three project cards

A project card is the ticket in four lines: the problem, what you built, how you checked it, what you would do next. Write three from tickets you are proud of. One worked example from this course:

```
ATITHI-020 Deploy without a stored key
Problem:    a pipeline that deploys to AWS usually holds a secret key, which can leak.
Built:      a GitHub Actions workflow with a required check, an environment with a reviewer, and an AWS OIDC role.
Checked:    the deploy ran with no key stored; the role refused a branch it was not meant for.
Next:       restrict the role to an environment instead of a branch (not tested yet).
```

Notice that "Next" lists a known gap from the real handover note. That is allowed, and it reads as honest.

### C3. The portfolio folder

Put your work in one repository with a README that has: the eight steps of a user's request (DNS to the database and back) in one line each, the architecture diagram (use the pictures from the guides as a model, drawn by you), one recorded rollback (a bad release going back), and links to the handover notes. Do not copy the course files wholesale: link to them and add your own results.

### C4. Scan it before anyone sees it

Make two sample folders, one with planted fake secrets and one clean, then scan both:

```bash
mkdir -p /tmp/s34 && bash make_sample_portfolio.sh /tmp/s34
python3 portfolio_scan.py /tmp/s34/bad
python3 portfolio_scan.py /tmp/s34/good
```

Expected (ours), for the bad folder:

```
FOUND .env: an .env file
FOUND .env:1: a password or token assignment (hunt***)
FOUND infra/terraform.tfstate: a Terraform state file
FOUND infra/notes.txt:1: an AWS access key id (AKIA***)
FOUND infra/policy.md:1: an AWS account number in an ARN (1234***)

5 finding(s)
```

Exit code `1`. The good folder prints `0 finding(s)` and exits `0`. The scanner masks every value, so its own output is safe to paste into a chat. The "secrets" in the samples are fake or from public documentation; never put a real one in a sample.

### C5. What always stays out

State files, `.env` files, private keys, kubeconfigs, access keys, AWS account numbers, Azure subscription and tenant IDs, and any screenshot that shows them (Session 20 warns about printing the account number). If something real was ever committed, treat it as leaked: rotate the key, then clean the history. Removing the file is not enough, as Session 16 showed. For a repo you will keep, also use the pre-commit hook from Session 20 so it cannot happen again.

**Check yourself:**

- [ ] Your headline names only tools that are `real` or `local` in your ledger.
- [ ] You wrote three project cards, and each "Next" line is a real known gap.
- [ ] `portfolio_scan.py` prints `0 finding(s)` on your own portfolio folder.

---

## Part D: interviews and the job-search routine (Episode 4)

**Goal:** explain your own work out loud, and keep a small routine going.

### D1. The two-minute walk-through

Pick one ticket. Say, in this order: **the ticket** (what was asked), **what you built**, **how you checked it** (the Done-when row), **what broke** (a deliberate or real failure), **a known gap**, **what you would do next**. A worked example from Session 11, with real numbers:

> The ticket asked for traffic to survive one instance failing. I built an Application Load Balancer, a target group that checks health every 30 seconds, and an Auto Scaling group behind it. I checked it with ten requests, which split five and five. Then I stopped nginx on one instance: for about 40 seconds some requests got a 502, then the target turned unhealthy and every request was a 200 from the other instance, and about 90 seconds after the stop the group replaced the instance. I did not test TLS or listener rules. Next I would add HTTPS.

Record yourself once on your phone and listen once. Cut anything that is not one of the six parts.

### D2. Failure stories you already have

Interviewers ask what went wrong. The course gave you real ones, with a cause and a fix:

| Story | Session | The lesson |
|---|---|---|
| The ServiceMonitor without the `release: monitoring` label gave no target and no error | 26 | silent failures; read the selector rules |
| The OIDC role failed every retry because the `sub` has owner and repo IDs | 20 | copy the real claim, do not guess |
| An old snapshot stayed and kept billing after the image was removed | 10 | clean up in order, then check |
| A secret in a Docker layer stayed in the image history | 22 | what is committed or layered is public |
| `argocd app rollback` was refused while auto-sync was on | 31B | the way back is a Git revert |
| A key set to Inactive worked for about 5 more seconds | 9 | changes take time to spread |

Pick two and rehearse each in three sentences: what you expected, what happened, what you changed.

### D3. A mock round with your own tickets

Take any five rows from five **Done when** tables. Ask yourself "how do you know it works?" and answer in one sentence using the Expected column. For example, from Session 14: "I deleted the NAT route and `curl` from the private instance timed out; with the route back it returned 200." If you cannot answer in one sentence, you have found a lab to repeat.

### D4. The honest "I have not done that"

When asked about a tool you did not run (EKS, Kafka), do not bluff. Say: "I have not used it in a project. I have run the same idea on GKE, and here is what I would check first." Then name two things you would look at. This answer is true, and it shows how you think.

### D5. A small weekly routine

This is a suggestion, not something we tested:

| Day | Do |
|---|---|
| 1 | pick one job description; run `keyword_match.py` and `claims_check.py`; add one true bullet if you have one |
| 2 | record one two-minute walk-through and listen back |
| 3 | run `portfolio_scan.py`; fix one README gap |
| 4 | send a few well-matched applications, each with the one resume version that passes the check |
| 5 | repeat one lab that you could not explain in one sentence |

**Check yourself:**

- [ ] You recorded one two-minute walk-through with all six parts.
- [ ] You can tell two failure stories in three sentences each.
- [ ] You can say "I have not done that" and follow it with two specific next steps.

---

### Handover note for ATITHI-034

```
Ticket:        ATITHI-034 Handover pack
Built:         an evidence ledger (ledger.csv), a resume whose bullets pass claims_check.py, a keyword comparison (keyword_match.py), a portfolio folder that scans clean (portfolio_scan.py), a LinkedIn headline, summary and three project cards, and a two-minute walk-through
Reach it:      the files in lab_files/ and your own portfolio repository
Behaviour:     the checks only know what the ledger says, so an untrue ledger gives a wrong pass; the keyword count is our own counter, not an applicant tracking system; the scanner finds common patterns, not every possible secret
Cost running:  free, nothing running
Undo:          rm -rf /tmp/s34; delete my_ledger.csv if it names anything you want private
Known gaps:    no real applicant tracking system, LinkedIn page, job portal or interview was tested, and no hiring result is claimed; the scanner is a small pattern list, so keep the Session 20 pre-commit hook as well
Next ticket:   none: this is the last ticket of the course
```

## Clean up

```bash
rm -rf /tmp/s34
rm -f my_ledger.csv        # only if it holds anything you want private
```

Nothing runs in the background and nothing was created in a cloud account.

## If something goes wrong

| You see | Cause | Fix |
|---|---|---|
| `selfcheck.sh: Permission denied` | the file is not executable | `chmod +x selfcheck.sh` or run `bash selfcheck.sh` |
| `python3: command not found` | Python is not installed | install Python 3 |
| `claims_check.py` marks a good bullet `no number` | the number is written as a word | write a digit, for example 5 not five |
| `claims_check.py` says a tool is `paper` | the ledger row says you did not run it | change the row only if it is untrue, never to get a pass |
| `portfolio_scan.py` flags a placeholder | the value looks real | use clearly fake values such as `<ACCOUNT_ID>` or `changeme` |
| `portfolio_scan.py` finds nothing but you know a secret is there | it is not in a pattern the scanner knows | search for it by hand, then add the pattern or use the Session 20 hook |
| `keyword_match.py` shows a low number for a skill you have | you did not write the word the job uses | use the word on the job description if it is true |

## What we did not test

- **Real applicant tracking systems.** They differ from each other. Our counter only shows the idea.
- **LinkedIn, Naukri or any job portal,** and what a recruiter sees on them.
- **A real interview.** The walk-through and the mock round are practice, run by you.
- **Hiring outcomes.** Nothing here promises a job, a salary or a timeline.
- **Windows.** The scripts are plain Python and Bash; the `.sh` files were run on macOS only.
- **Scanning for every kind of secret.** The scanner knows six patterns, not all of them.
