#!/bin/bash
set -eu
export OPENBLAS_NUM_THREADS=1
for p in 80 100 40; do
 .venv/bin/python -u design/variant.py "$p" > "build/vF$p.log" 2>&1 &
done
wait
for p in 80 100 40; do tail -n 4 "build/vF$p.log";tail -n 10 "variants/${p}pct/cad/verification.txt"; done
