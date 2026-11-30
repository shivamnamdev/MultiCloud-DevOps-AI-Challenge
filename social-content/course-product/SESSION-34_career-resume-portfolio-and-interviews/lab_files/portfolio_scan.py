#!/usr/bin/env python3
"""Scan a folder (your portfolio repo) for things that must not be published. Values are masked in the output.
Usage: portfolio_scan.py FOLDER     Exit 0 = nothing found, 1 = findings."""
import os, re, sys

SKIP_DIRS = {".git", "node_modules", ".venv", "__pycache__"}
BAD_NAMES = [(r"(^|/)\.env(\.|$)", "an .env file"), (r"\.tfstate(\.backup)?$", "a Terraform state file"),
             (r"(^|/)(id_rsa|id_ed25519)$", "a private SSH key"), (r"\.pem$", "a .pem key file"),
             (r"(^|/)kubeconfig", "a kubeconfig"), (r"(^|/)\.aws/credentials$", "AWS credentials")]
PATTERNS = [
    (re.compile(r"\b((?:AKIA|ASIA)[A-Z0-9]{16})\b"), "an AWS access key id"),
    (re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"), "a private key block"),
    (re.compile(r"arn:aws:[a-z0-9-]*:[a-z0-9-]*:(\d{12}):"), "an AWS account number in an ARN"),
    (re.compile(r"(?i)aws[_ -]?account[_ -]?id\W{0,3}(\d{12})\b"), "an AWS account number"),
    (re.compile(r"(?i)(password|passwd|secret|token)\s*[:=]\s*['\"]?([^\s'\"#]{6,})"), "a password or token assignment"),
    (re.compile(r"(?i)subscription[_ -]?id\W{0,3}([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})"), "an Azure subscription id"),
]
PLACEHOLDER = re.compile(r"(?i)(changeme|example|placeholder|your[_-]|<.*>|\$\{|\$\(|xxxx|\*{3,})")

def mask(s):
    return (s[:4] + "***") if len(s) > 4 else "***"

def main(folder):
    findings = 0
    for root, dirs, files in os.walk(folder):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in files:
            path = os.path.join(root, name); rel = os.path.relpath(path, folder)
            for rx, why in BAD_NAMES:
                if re.search(rx, rel):
                    print(f"FOUND {rel}: {why}"); findings += 1
            try:
                text = open(path, errors="ignore").read()
            except OSError:
                continue
            for n, line in enumerate(text.splitlines(), 1):
                for rx, why in PATTERNS:
                    m = rx.search(line)
                    if m:
                        val = m.group(m.lastindex or 0)
                        if PLACEHOLDER.search(val):
                            continue
                        print(f"FOUND {rel}:{n}: {why} ({mask(val)})"); findings += 1
    print(f"\n{findings} finding(s)")
    return 1 if findings else 0

if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1]))
