#!/usr/bin/env python3
"""Check a resume against your evidence ledger. Deterministic, no network.
Usage: claims_check.py LEDGER.csv RESUME.md
Exit 0 = every tool the resume names was run (real or local) and every bullet passes the style checks.
Exit 1 = at least one claim names a tool marked paper or partial, or a bullet fails a style check."""
import csv, re, sys

IRREGULAR = {"built", "ran", "wrote", "set", "cut", "made", "gave", "led", "found", "drove", "sent", "kept", "took", "put"}
VAGUE = ["responsible for", "worked on", "helped", "various", "etc", "expert", "familiar with", "exposure to"]

def load_ledger(path):
    rows = []
    with open(path, newline="") as f:
        for r in csv.DictReader(f):
            rows.append(r)
    return rows

def aliases(tool):
    t = tool.lower()
    out = {t}
    for w in re.split(r"[ /]+", t):
        if len(w) >= 4 and w not in {"amazon", "google", "kubernetes", "engine", "and", "with"}:
            out.add(w)
    out.add({"google kubernetes engine": "gke", "amazon eks": "eks", "application load balancer": "load balancer",
             "aws vpc": "vpc", "aws iam": "iam", "aws ec2": "ec2", "amazon s3 and cloudfront": "s3",
             "amazon rds postgresql": "rds", "kubernetes on kind": "kubernetes"}.get(t, t))
    return out

def main(ledger_path, resume_path):
    ledger = load_ledger(ledger_path)
    bullets = [l.strip()[2:] for l in open(resume_path) if l.strip().startswith("- ")]
    bad = 0
    for i, b in enumerate(bullets, 1):
        low = b.lower()
        issues = []
        first = re.sub(r"[^a-z]", "", low.split()[0]) if low.split() else ""
        if not (first.endswith("ed") or first in IRREGULAR):
            issues.append(f"starts with '{b.split()[0]}', not a past-tense action verb")
        if not re.search(r"\d", b):
            issues.append("no number (time, count or size)")
        if len(b.split()) > 30:
            issues.append("longer than 30 words")
        for v in VAGUE:
            if v in low:
                issues.append(f"vague phrase '{v}'")
        for row in ledger:
            if any(re.search(r"(?<![a-z])" + re.escape(a) + r"(?![a-z])", low) for a in aliases(row["tool"])):
                if row["status"] in ("paper", "partial"):
                    issues.append(f"claims {row['tool']} but the ledger says {row['status']} ({row['evidence']})")
        if issues:
            bad += 1
            print(f"WARN bullet {i}: {b}")
            for x in issues:
                print(f"     - {x}")
        else:
            print(f"OK   bullet {i}: {b}")
    print(f"\n{len(bullets) - bad} of {len(bullets)} bullets pass")
    return 1 if bad else 0

if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1], sys.argv[2]))
