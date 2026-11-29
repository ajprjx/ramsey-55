#!/bin/bash
# Unrooted R(4,5) blow-up relaxation at orders 6,7 with exact certificates.
set -e
S=/private/tmp/claude-501/-Users-alistairjoseph/ab0fc189-f886-4d25-9124-083519cada44/scratchpad
CS=$S/csdp-src/solver/csdp
mkdir -p $S/fa/R45
cd $S/fa/R45
cp ../R36/flag .
python3 - <<'EOF'
def K(n,c): return f"{n} 0 " + " ".join([str(c)]*(n*(n-1)//2))
open("F_edges3__forbidden.txt","w").write("\n".join([K(4,1),K(5,2),"3 0 3 1 2","3 0 3 3 1","3 0 3 3 2"])+"\n")
open("F_edges3__objective.txt","w").write("1   2 0 3\n")
EOF
for n in 6 7; do
  ./flag -n $n -lb -csdp $CS > run$n.log 2>&1
  echo "== R(4,5) order $n"
  grep "Dual objective" run$n.log
  awk -v n=$n '$1==n' F_edges3__n${n}_unlabeled.txt | wc -l
  python3 ../roundcert.py SDP_n${n}_LB_F_edges3__objective.txt.dat-s SDP_n${n}_LB_F_edges3__objective.txt.dat-s.result $((n*(n-1)/2)) | tail -2
done
