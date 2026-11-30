#!/bin/bash
# For each distinct 23-vertex parent: how many distinct R(4,5,24) graphs have it
# as a one-vertex deletion.  Prints the histogram "count_of_parents children".
set -euo pipefail
CAT="$1"; T=$(mktemp -d)
# delptg emits the 24 deletions of each graph consecutively, so tag by line block
delptg -q "$CAT" | labelg -q | awk '{print int((NR-1)/24), $0}' > "$T/tagged"
sort -k2,2 -k1,1n -u "$T/tagged" | awk '{print $2}' | uniq -c | awk '{print $1}' | sort -n | uniq -c
rm -rf "$T"
