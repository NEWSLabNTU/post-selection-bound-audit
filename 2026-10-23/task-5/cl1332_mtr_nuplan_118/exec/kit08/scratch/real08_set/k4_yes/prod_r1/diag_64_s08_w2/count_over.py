"""Prints the number of actions above 0.1 mm of a gap_profile.py record; refuses if its list has another length."""
import json
import sys
d = json.load(open(sys.argv[1], encoding='utf-8'))
if d['above_0.1mm'] != len(d['over']):
    sys.exit('REFUSED: list length')
print(d['above_0.1mm'])
