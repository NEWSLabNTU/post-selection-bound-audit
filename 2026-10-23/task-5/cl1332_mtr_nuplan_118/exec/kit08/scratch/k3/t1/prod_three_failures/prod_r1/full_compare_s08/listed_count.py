"""Prints how many actions of a full_compare_r2.py result are above 1 mm over the 64 trajectories, and how many change Top-1."""
import json
import sys
d = json.load(open(sys.argv[1], encoding='utf-8'))
print(d['all64_above_1mm'], d['top1_changes'])
