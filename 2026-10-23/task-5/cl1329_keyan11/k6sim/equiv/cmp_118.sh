# 118, own folder, read-only on my own run logs: compare the group digests written so far.
# Reference is tree A (the slim tree before any distance vectorisation).
set +e
cd /home/thsxw/k11_k6sim
date +%Y-%m-%dT%H:%M:%S%z
pgrep -u "$(id -u)" -af 'k6groups_0|k6synth_01' | cut -c1-130
F=""
for f in runs/eq_E_01.jsonl runs/eq2_E_01.jsonl runs/eq_B_01.jsonl; do test -e $f && F="$F $f"; done
/home/thsxw/cl820/venv/bin/python -I -B eqcmp_01.py runs/eq_A_01.jsonl $F
for t in eq_A_01 eq_E_01 eq2_E_01 eq_B_01; do test -e runs/$t.term && echo "$t term: $(tail -c 200 runs/$t.term | tr '\n' ' ')"; done
echo "B_full_02 stages $(grep -c '"event": "stage"' runs/B_full_02.jsonl) $(tail -n 1 runs/B_full_02.term | cut -c1-80)"
cat /proc/loadavg
exit 0
