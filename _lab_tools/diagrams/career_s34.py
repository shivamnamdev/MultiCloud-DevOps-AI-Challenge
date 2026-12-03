import sys; sys.path.insert(0, "_lab_tools/diagrams")
from kit import Diagram
from captions_hi import HI
B = "social-content/course-product/"
OUT = B + "SESSION-34_career-resume-portfolio-and-interviews/diagrams/"
d = Diagram(1100, 700, "From evidence to a career pack (Session 34)",
            "Everything starts from what you really ran. The checks refuse a claim the ledger cannot back up.")
d.step(0, "Your handover notes are your evidence. Everything in a career pack starts from what you really ran.")
d.step(1, "Thirty-three handover notes. Each one says what you built, and what you did not.")
d.card(24, 110, 240, 80, "33 handover notes", "Built and Known gaps", "blue")
d.step(2, "The ledger marks each tool: real, local, emulator, paper or partial. A paper tool stays off the resume.")
d.card(310, 110, 260, 80, "Evidence ledger", "real, local, emulator, paper, partial", "orange")
d.arrow([(264, 150), (310, 150)], "")
d.card(24, 250, 546, 80, "The ledger is the gate", "a tool marked paper stays off the resume, even if a job asks for it", "red")
d.arrow([(440, 190), (440, 250)], "")
d.step(3, "Resume bullets: a past-tense verb, what you made, and one number. The checker refuses a claim the ledger cannot back up.")
d.zone(616, 90, 460, 330, "What you make from it", "green")
d.card(636, 130, 420, 56, "Resume bullets", "verb + what + one number; claims_check.py", "green")
d.arrow([(570, 150), (616, 158)], "")
d.step(4, "The keyword view shows honest coverage: 37%, then 89% with true bullets. EKS and Kafka stay missing.")
d.card(636, 206, 420, 56, "Keyword view", "keyword_match.py: honest coverage only", "green")
d.step(5, "LinkedIn cards come from tickets. The portfolio scan must print zero findings.")
d.card(636, 282, 420, 56, "LinkedIn and project cards", "headline, summary, three cards", "green")
d.card(636, 358, 420, 50, "Clean portfolio", "portfolio_scan.py: 0 findings", "green")
d.step(6, "Then explain one ticket in two minutes: ticket, built, checked, broke, gap, next.")
d.card(310, 370, 260, 70, "Two-minute walk-through", "ticket, built, checked, broke, gap, next", "purple")
d.arrow([(440, 330), (440, 370)], "")
d.step(7, "We ran the three tools for real. We did not test a real ATS, LinkedIn or interviews.")
d.zone(24, 470, 1052, 110, "What we ran, and what we did not", "gray")
d.note(44, 516, "Ran for real: the three small tools, 14 self-checks passed.  Not tested: a real ATS, LinkedIn, a real interview, any hiring result.", keep=True)
d.note(44, 542, "Real secrets never go into a sample or a public repo: keys, account numbers, state files, kubeconfigs.", keep=True)
# Story key (version 2 story, 2026-12-03): below the clip's crop line, so the clips are unchanged.
d.zone(24, 600, 1052, 78, "In the story (Atithi Hotels, version 2): story word -> real name", "orange", dashed=True)
d.note(44, 642, "handover pack -> career pack   ·   shelf of handover cards -> the 33 handover notes   ·   five stamps -> real, local, emulator, paper, partial   ·   dummy landlord -> emulator (moto)", keep=True)
d.note(44, 666, "first page -> resume   ·   word-list clerk -> ATS   ·   shop window -> LinkedIn and portfolio repo   ·   locked back room -> secrets   ·   torch walk -> portfolio_scan.py", keep=True)
d.save(OUT + "evidence-to-career.svg")
if "--movie" in sys.argv:
    print("s34", d.movie(OUT + "clip-career", step_dur=3.8, crop_h=600))
    print("s34 hi", d.movie(OUT + "clip-career-hi", step_dur=4.2, crop_h=600, captions=HI["s34"]))
