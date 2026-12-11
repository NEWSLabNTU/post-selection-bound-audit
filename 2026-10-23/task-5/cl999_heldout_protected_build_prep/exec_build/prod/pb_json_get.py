"""CL999B helper: print one top-level value of a JSON file, or of the last line of a file that parses as a JSON object
(mode 'lastjson'), or write the readers_done command file (mode 'cmdfile').
usage: pb_json_get.py get FILE KEY | pb_json_get.py lastjson FILE KEY | pb_json_get.py cmdfile OUT ARG... -- ARG...
  cmdfile: OUT (new) gets {"enumerate_recordings": [first argv], "convert_scenarios": [second argv]}
Exit 0 on success, 3 otherwise.
"""
import json, sys

try:
    mode = sys.argv[1]
    if mode == 'get':
        print(json.load(open(sys.argv[2], encoding='utf-8'))[sys.argv[3]])
    elif mode == 'lastjson':
        last = None
        for line in open(sys.argv[2], encoding='utf-8', errors='replace'):
            line = line.strip()
            if line.startswith('{'):
                try:
                    obj = json.loads(line)
                except ValueError:
                    continue
                if sys.argv[3] in obj:
                    last = obj[sys.argv[3]]
        if last is None:
            sys.exit(3)
        print(last)
    elif mode == 'cmdfile':
        rest = sys.argv[3:]
        i = rest.index('--')
        with open(sys.argv[2], 'x', encoding='utf-8') as f:
            json.dump({'enumerate_recordings': rest[:i], 'convert_scenarios': rest[i + 1:]}, f, indent=1)
    else:
        sys.exit(3)
except Exception as e:
    print('pb_json_get error %s' % type(e).__name__, file=sys.stderr)
    sys.exit(3)
