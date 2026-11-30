#!/usr/bin/env python3
"""Compare a job description with your resume using a skills vocabulary. This is a simple stand-in,
NOT a real ATS: real systems differ. Usage: keyword_match.py VOCAB.txt JD.txt RESUME.md"""
import re, sys

def terms_in(text, vocab):
    low = text.lower().replace("ci/cd", "ci/cd ")
    found = set()
    for v in vocab:
        if re.search(r"(?<![a-z0-9])" + re.escape(v) + r"(?![a-z0-9])", low):
            found.add(v)
    return found

def main(vocab_path, jd_path, resume_path):
    vocab = [l.strip().lower() for l in open(vocab_path) if l.strip()]
    jd = terms_in(open(jd_path).read(), vocab)
    cv = terms_in(open(resume_path).read(), vocab)
    matched = sorted(jd & cv); missing = sorted(jd - cv); extra = sorted(cv - jd)
    pct = round(100 * len(matched) / len(jd)) if jd else 0
    print(f"JD names {len(jd)} skills from the vocabulary; your resume shows {len(matched)} ({pct}%)")
    print("matched:", ", ".join(matched) or "-")
    print("missing:", ", ".join(missing) or "-")
    print("on your resume but not asked for:", ", ".join(extra) or "-")
    print("Add a missing skill only if you really ran it (check claims_check.py first).")

if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(*sys.argv[1:])
