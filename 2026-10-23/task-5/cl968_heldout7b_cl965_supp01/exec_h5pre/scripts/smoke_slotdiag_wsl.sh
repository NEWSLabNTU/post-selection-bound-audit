#!/bin/bash
# Smoke test of s07_slotdiag.py on the rehearsal f1 R2 output (stand-in data; one unclassified obj_trajs change, slots unchanged).
B=/tmp/cl968_s07_s2JyPL/b
python3 -I -B /mnt/d/Codex/2026-10-23/task-5/cl968_heldout7b_cl965_supp01/exec_h5pre/scripts/s07_slotdiag.py --compare-json $B/T/run/compare.json --new-h5 $B/T/h5/0.h5 --new-prov $B/T/h5/provenance.jsonl --dev-h5 $B/dev_bad/0.h5 --dev-prov $B/dev_bad/provenance.jsonl --out-json $B/slotdiag.json
echo "rc $?"
