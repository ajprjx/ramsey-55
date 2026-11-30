#!/usr/bin/env python3
"""Stratified pilot selection from R(4,5,24) (352,366 graphs): by group size
(nauty pickg -a#) and edge count (pickg -e#).  Deterministic (seed 0)."""
import subprocess, random, json, sys
CAT = sys.argv[1]
lines = open(CAT).read().split(); idx = {l: i for i, l in enumerate(lines)}
def pick(*opts):
    out = subprocess.run(["pickg", "-q", *opts, CAT], capture_output=True, text=True).stdout.split()
    return [idx[l] for l in out]
random.seed(0); sel = []
def add(tag, pool, k=1):
    for i in random.sample(pool, k): sel.append({"index": i, "stratum": tag})
add("aut=48", pick("-a48")); add("aut=36", pick("-a36"))
add("aut=1,e=116 (min)", [i for i in pick("-e116") if i in set(pick("-a1"))] or pick("-e116"))
add("e=132 (max, E(4,5,24))", pick("-e132"))
asym = set(pick("-a1"))
add("aut=1,e=120", [i for i in pick("-e120") if i in asym])
add("aut=1,e=123 (mode)", [i for i in pick("-e123") if i in asym], 2)
add("aut=1,e=127", [i for i in pick("-e127") if i in asym])
print(json.dumps(sel, indent=1))
