"""CL999B helper on 241: print the row count and the field names of the safe projection (never a value).
usage: python -I -B pb_projection_fields.py SAFE_KEYS_JSON
"""
import json, sys

o = json.load(open(sys.argv[1], encoding='utf-8'))
print('projection rows %d; fields %s' % (len(o), sorted({k for r in o for k in r})))
