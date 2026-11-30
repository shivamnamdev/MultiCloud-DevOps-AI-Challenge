#!/usr/bin/env bash
# Builds two sample folders under the folder you give: bad/ (planted fake secrets) and good/ (clean).
# Every "secret" below is fake or a public documentation example.
set -euo pipefail
base="${1:?usage: make_sample_portfolio.sh FOLDER}"
rm -rf "$base/bad" "$base/good"; mkdir -p "$base/bad/infra" "$base/good/infra"
for d in bad good; do
  printf '# Atithi booking\nA small Flask service, built in the course.\n' > "$base/$d/README.md"
  printf 'FROM python:3.12-slim\nUSER 10001\n' > "$base/$d/Dockerfile"
done
printf 'DB_PASSWORD=hunter2hunter2\n' > "$base/bad/.env"
printf '{"version": 4}\n' > "$base/bad/infra/terraform.tfstate"
printf 'aws_access_key_id = AKIAIOSFODNN7ABCDEFG\n' > "$base/bad/infra/notes.txt"
printf 'role: arn:aws:iam::123456789012:role/atithi-s3-read\n' > "$base/bad/infra/policy.md"
printf 'role: arn:aws:iam::<ACCOUNT_ID>:role/atithi-s3-read\nDB_PASSWORD=changeme\n' > "$base/good/infra/policy.md"
echo "made $base/bad and $base/good"
