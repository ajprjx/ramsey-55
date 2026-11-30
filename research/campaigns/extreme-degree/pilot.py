#!/usr/bin/env python3
"""Bounded pilot: build E0/E1 CNFs for the stratified sample and run Kissat
(--time=LIMIT) on all instances of one encoding in parallel, recording wall,
user+sys CPU and max RSS via /usr/bin/time -l.  Usage:
  pilot.py CATALOGUE SELECTION.json MODE LIMIT OUT.jsonl"""
import sys, json, subprocess, pathlib, re, time
HERE = pathlib.Path(__file__).parent
SP = pathlib.Path("/private/tmp/claude-501/-Users-alistairjoseph/ab0fc189-f886-4d25-9124-083519cada44/scratchpad/ed")
cat, selp, mode, limit, outp = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), sys.argv[5]
sel = json.load(open(selp)); SP.mkdir(exist_ok=True); procs = []
for s in sel:
    cnf = SP / f"{mode}_{s['index']}.cnf"
    info = subprocess.run([sys.executable, "-I", str(HERE / "encode.py"), cat, str(s["index"]), mode, str(cnf)],
                          capture_output=True, text=True, check=True).stdout.split()
    s = dict(s, mode=mode, edges=int(info[3]), clauses=int(info[5]))
    log = SP / f"{mode}_{s['index']}.log"
    p = subprocess.Popen(["/usr/bin/time", "-l", "kissat", f"--time={limit}", "-q", str(cnf)],
                         stdout=subprocess.PIPE, stderr=open(log, "w"), text=True)
    procs.append((s, p, log, time.time()))
with open(outp, "a") as f:
    for s, p, log, t0 in procs:
        out = p.communicate()[0]; L = log.read_text()
        m = re.search(r"^s (\S+)", out, re.M)
        real = float(re.search(r"([\d.]+) real", L).group(1)); user = float(re.search(r"([\d.]+) user", L).group(1))
        sysc = float(re.search(r"([\d.]+) sys", L).group(1)); rss = int(re.search(r"(\d+)\s+maximum resident set size", L).group(1))
        s.update(result=m.group(1) if m else "UNKNOWN", wall_s=real, cpu_s=round(user + sysc, 1),
                 max_rss_MB=round(rss / 2**20), limit_s=limit, solver="kissat 4.0.4", hardware="Apple M5, 10 cores, 16 GB; 8 runs in parallel")
        f.write(json.dumps(s) + "\n"); print(json.dumps(s), flush=True)
