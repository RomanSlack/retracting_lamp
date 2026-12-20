#!/bin/bash
export OPENBLAS_NUM_THREADS=1
for i in 0 1 2 3; do
 .venv/bin/python -u design/sweep.py "$i" 4 >build/sweepF"$i".log 2>&1 &
done
wait
tail -n 2 build/sweepF*.log
