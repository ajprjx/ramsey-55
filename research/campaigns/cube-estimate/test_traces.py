#!/usr/bin/env python3
"""Check traces.c against an independent Python predicate on 10,000 random subsets
(plus 2,000 random members of the output) of a fixed A.  Usage: test_traces.py A.g6 traces.txt"""
import sys, random, itertools, pathlib, json
sys.path.insert(0, str(pathlib.Path(__file__).parents[1] / "extreme-degree"))
import rooted_sat as r
n, adj = r.decode_g6(open(sys.argv[1]).read().split()[0])
out = set(int(x) for x in open(sys.argv[2]).read().split())
def admissible(T):
    if bin(T).count("1") < 7: return False
    rest = [a for a in range(n) if not T >> a & 1]
    return not any(all(b not in adj[a] for a, b in itertools.combinations(S, 2)) for S in itertools.combinations(rest, 4))
random.seed(0); agree = 0; pos = 0
for _ in range(10000):
    T = random.getrandbits(24) | random.getrandbits(24)   # bias towards larger sets so positives occur
    a = admissible(T); pos += a; agree += (a == (T in out))
members = random.sample(sorted(out), 2000); mem_ok = sum(admissible(T) for T in members)
print(json.dumps({"random_subsets": 10000, "agree": agree, "admissible_among_random": pos, "output_members_checked": 2000, "members_admissible": mem_ok}))
