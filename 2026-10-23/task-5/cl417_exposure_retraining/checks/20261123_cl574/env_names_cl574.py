"""CL574 section 3 C, record only (not a judgement): from the saved 241 output, the variable NAMES present in one of the job (3011940) and
the query shell but not the other, and for the names in both whose values were printed only as SHA-256 whether those hashes agree.
Prints no value.

usage: python -I -B env_names_cl574.py STDOUT_FILE"""
import json, sys

sys.stdout.reconfigure(encoding='utf-8', errors='backslashreplace', newline='\n')
by = {}
with open(sys.argv[1], 'rb') as f:
    for ln in f.read().decode('utf-8', 'replace').split('\n'):
        if ln.startswith('C_VAR {'):
            v = json.loads(ln[6:])
            by.setdefault(v['label'], {})[v['name']] = v
for a, b in (('job', 'shell'), ('job', 'entry'), ('entry', 'worker')):
    A, B = by.get(a, {}), by.get(b, {})
    print('%s_only %s' % (a + '_vs_' + b, sorted(set(A) - set(B))))
    print('%s_only %s' % (b + '_vs_' + a, sorted(set(B) - set(A))))
    common = sorted(n for n in set(A) & set(B) if A[n]['kind'] == 'sha256' and B[n]['kind'] == 'sha256')
    print('%s_hashed_common equal=%s differ=%s' % (a + '_' + b, [n for n in common if A[n]['sha256'] == B[n]['sha256']],
                                                    [n for n in common if A[n]['sha256'] != B[n]['sha256']]))
