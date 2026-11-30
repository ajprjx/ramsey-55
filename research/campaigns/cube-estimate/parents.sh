#!/bin/bash
# Count distinct 23-vertex parents (one-vertex deletions, up to isomorphism)
# of the complete R(4,5,24) catalogue.  Usage: parents.sh r45_24.g6
set -euo pipefail
CAT="$1"
h=$(shasum -a 256 "$CAT" | cut -c1-16)
[ "$h" = "83ca4028f206b2fa" ] || { echo "catalogue hash mismatch: $h" >&2; exit 1; }
[ "$(wc -l < "$CAT" | tr -d ' ')" = "352366" ] || { echo "line count mismatch" >&2; exit 1; }
n=$(delptg -q "$CAT" | labelg -q | sort -u | wc -l | tr -d ' ')
echo "distinct_23_vertex_parents=$n"
# cross-check on the first 1000 graphs (compare with parents_crosscheck.py)
s1=$(head -1000 "$CAT" | delptg -q | labelg -q | sort -u | wc -l | tr -d ' ')
echo "first1000_delptg=$s1"
