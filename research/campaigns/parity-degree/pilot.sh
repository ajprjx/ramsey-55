#!/bin/bash
# Pilot: Kissat on degree-24 rooted instances (with sound W-row ordering), 900 s each, 4 in parallel.
SP=/private/tmp/claude-501/-Users-alistairjoseph/ab0fc189-f886-4d25-9124-083519cada44/scratchpad
PY=$SP/venv/bin/python
cd "$(dirname "$0")"
for i in 1 88091 176183 264274; do
  $PY -I -c "
import sys; sys.path.insert(0,'.')
import rooted_sat as r, sb
l=open('$SP/r45data/r45_24.g6').read().split()
n,a=r.decode_g6(l[$i]); v,c=r.build(a); c=sb.add_sb(v,c,24)
from pysat.formula import CNF; CNF(from_clauses=c).to_file('$SP/d24_$i.cnf')"
done
for i in 1 88091 176183 264274; do
  ( s=$(date +%s); res=$(kissat --time=900 -q $SP/d24_$i.cnf | grep '^s' ); echo "index $i: ${res:-s UNKNOWN (time limit)} after $(( $(date +%s)-s )) s" ) &
done
wait
