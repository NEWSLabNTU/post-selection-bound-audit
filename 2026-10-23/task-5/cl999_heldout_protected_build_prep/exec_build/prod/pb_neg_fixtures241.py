"""CL999B supplement 02: single-field must-fail fixtures for the 241 rehearsal controls.
usage: pb_neg_fixtures241.py manifest_rec MANIFEST OUT      copy with the first scene's recording_id replaced
       pb_neg_fixtures241.py manifest_sha MANIFEST OUT      copy with the first scene's sha256 last hex digit changed
       pb_neg_fixtures241.py receipt_drop RECEIPT FIELD OUT copy of the build receipt without FIELD
       pb_neg_fixtures241.py hexflip HEX                    prints HEX with its last hex digit changed
Outputs must not exist. Prints nothing else (except hexflip). Exit 0 on success, 3 otherwise.
"""
import json, sys


def flip(h):
    return h[:-1] + ('0' if h[-1] != '0' else '1')


try:
    mode = sys.argv[1]
    if mode in ('manifest_rec', 'manifest_sha'):
        o = json.load(open(sys.argv[2], encoding='utf-8'))
        if mode == 'manifest_rec':
            o['scenes'][0]['recording_id'] = 'not-a-listed-recording'
        else:
            o['scenes'][0]['sha256'] = flip(o['scenes'][0]['sha256'])
        with open(sys.argv[3], 'x', encoding='utf-8') as f:
            json.dump(o, f)
    elif mode == 'receipt_drop':
        o = json.load(open(sys.argv[2], encoding='utf-8'))
        del o[sys.argv[3]]
        with open(sys.argv[4], 'x', encoding='utf-8') as f:
            json.dump(o, f)
    elif mode == 'hexflip':
        print(flip(sys.argv[2]))
    else:
        sys.exit(3)
except Exception as e:
    print('pb_neg_fixtures241 error %s' % type(e).__name__, file=sys.stderr)
    sys.exit(3)
