#!/usr/bin/env python3
"""Greedy set cover of R(4,5,24) by 23-vertex parents (one-vertex generalizations).
The greedy size is an upper bound on the minimum cover; the lower bound is
ceil(352366 / max children).  Ratio 352366 / cover = best one-vertex grouping gain."""
import subprocess, sys, collections, heapq, json, math
cat = sys.argv[1]
p = subprocess.Popen(f"delptg -q {cat} | labelg -q", shell=True, stdout=subprocess.PIPE, text=True)
kids = collections.defaultdict(set)
for k, line in enumerate(p.stdout):
    kids[line.strip()].add(k // 24)
N = 352366; assert max(max(s) for s in kids.values()) == N - 1
uncovered = set(range(N)); heap = [(-len(s), c) for c, s in kids.items()]; heapq.heapify(heap); cover = 0
while uncovered:
    negsz, c = heapq.heappop(heap); s = kids[c] & uncovered
    if len(s) < -negsz: heapq.heappush(heap, (-len(s), c)); continue
    uncovered -= s; cover += 1
mx = max(len(s) for s in kids.values())
out = {"graphs": N, "distinct_parents": len(kids), "max_children": mx, "lower_bound_cover": math.ceil(N / mx),
       "greedy_cover": cover, "best_grouping_gain_upper": round(N / math.ceil(N / mx), 1), "greedy_gain": round(N / cover, 2)}
print(json.dumps(out)); open("parents_cover.json", "w").write(json.dumps(out, indent=1) + "\n")
