#!/usr/bin/env bash
# Runs the three tools on the samples and checks each answer. Prints PASS or FAIL per check.
set -u
cd "$(dirname "$0")"
fail=0
check() { if eval "$2"; then echo "PASS  $1"; else echo "FAIL  $1"; fail=1; fi; }
tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT
python3 claims_check.py ledger.csv sample_resume.md > "$tmp/bad.txt"; rc_bad=$?
python3 claims_check.py ledger.csv resume_fixed.md > "$tmp/good.txt"; rc_good=$?
check "bad resume is refused (exit 1)" "[ $rc_bad -eq 1 ]"
check "EKS claim is named as paper" "grep -q 'claims Amazon EKS but the ledger says paper' $tmp/bad.txt"
check "Kafka claim is named as paper" "grep -q 'claims Kafka but the ledger says paper' $tmp/bad.txt"
check "Claude API claim is named as paper" "grep -q 'claims Claude API but the ledger says paper' $tmp/bad.txt"
check "vague bullet is flagged" "grep -q \"vague phrase 'worked on'\" $tmp/bad.txt"
check "fixed resume passes (exit 0)" "[ $rc_good -eq 0 ]"
python3 keyword_match.py skills_vocab.txt sample_jd.txt resume_fixed.md > "$tmp/kw.txt"
check "keyword report lists Kafka as missing" "grep -q '^missing:.*kafka' $tmp/kw.txt"
bash make_sample_portfolio.sh "$tmp" > /dev/null
python3 portfolio_scan.py "$tmp/bad" > "$tmp/scan_bad.txt"; rc1=$?
python3 portfolio_scan.py "$tmp/good" > "$tmp/scan_good.txt"; rc2=$?
check "bad portfolio has findings (exit 1)" "[ $rc1 -eq 1 ]"
check "finds the .env file" "grep -q 'an .env file' $tmp/scan_bad.txt"
check "finds the state file" "grep -q 'Terraform state file' $tmp/scan_bad.txt"
check "finds the access key and masks it" "grep -q 'AWS access key id (AKIA\\*\\*\\*)' $tmp/scan_bad.txt"
check "finds the account number and masks it" "grep -q 'account number in an ARN (1234\\*\\*\\*)' $tmp/scan_bad.txt"
check "never prints a full secret" "! grep -q 'hunter2hunter2' $tmp/scan_bad.txt"
check "good portfolio is clean (exit 0)" "[ $rc2 -eq 0 ]"
exit $fail
