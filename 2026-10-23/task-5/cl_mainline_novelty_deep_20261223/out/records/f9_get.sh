# usage: set -- key id key id ... ; . f9_get.sh  (helper of f9_adapt; opens originals by arXiv id, 4 at a time)
n=0
while [ $# -gt 1 ]; do timeout 100 python -I tools/lit.py get --who f9_adapt --key $1 --arxiv $2 2>&1 | tail -3 | cut -c1-300 & n=$((n+1)); [ $((n%4)) = 0 ] && wait; shift 2; done; wait
