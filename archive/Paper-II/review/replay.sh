#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"/../..
o=$(mktemp -d .local/paper-review.XXXXXX)
.local/vqc/.venv/bin/python -B Paper-II/review/check.py "$o"
for f in inventory closing; do cmp "$o/$f.csv" Paper-II/review/$f.csv;done
bash OND-018/replay.sh
