"""The two trial windows on this card against the approved trial: the digest over all rows of each of the four databases must be the same. Usage: same_as_trial.py <record of this card> <TRIAL.json: {"rows_sha256": {arm: digest}, ...}>   Exit 0 same, 6 not."""
import json, sys
a = {k: v['rows_sha256'] for k, v in json.load(open(sys.argv[1]))['stored'].items()}; b = json.load(open(sys.argv[2]))['rows_sha256']; d = [k for k in sorted(set(a) | set(b)) if a.get(k) != b.get(k)]
print('SAME_AS_TRIAL' if not d and len(b) == 4 else 'NOT_THE_TRIAL', d, a); sys.exit(0 if not d and len(b) == 4 else 6)
