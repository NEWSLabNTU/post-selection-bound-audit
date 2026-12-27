"""PC. Prints every path the W5 pattern refused, from the saved side_opens outputs. usage: w5_list.py FILE..."""
import collections, json, sys
for f in sys.argv[1:]:
    line = [x for x in open(f, encoding='utf-8', errors='replace') if x.startswith('JSON ')][0]
    v = json.loads(line[5:])
    seen, h5 = collections.Counter(), {}
    for k, x in v['records'].items():
        h5[k] = x['h5py']
        seen.update(x['refused'])
    print(f, v['host'], 'h5py loaded', h5)
    for p, n in sorted(seen.items()):
        print('  ', n, p)
