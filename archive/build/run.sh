#!/bin/bash
set -eu
export OPENBLAS_NUM_THREADS=1
rev=$1
function run_check(){
    .venv/bin/python -u design/$1.py >build/$1$rev.log 2>&1
}
run_check check &
pid1=$!
run_check core &
pid2=$!
run_check bench &
pid3=$!
run_check model
run_check shop
wait "$pid1"; wait "$pid2"; wait "$pid3"
cat build/{model,shop,core,check,bench,loads}$rev.log >cad/verification.txt
tail -n 17 cad/verification.txt
