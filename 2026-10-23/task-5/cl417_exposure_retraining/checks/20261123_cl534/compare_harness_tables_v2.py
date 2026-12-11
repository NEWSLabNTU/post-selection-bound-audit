"""v2 of compare_harness_tables.py: v1's echoed closing line (REHEARSAL ... failed=0, no run behind it) is kept out of the output; every compared item is the same.

Static comparison of the two harnesses' case tables: no expectation of v1 removed or loosened.  No case, namespace or package code is run.

v1's table is taken from its own source by replacing only its case/record functions with recorders; v2 prints its table with --table.
Also compared: the bodies of the comparisons both versions share, and the job states.

usage: python -I -B compare_harness_tables.py FIXTURE_DIR V1_DRIVER V2_DRIVER V2_TABLE_JSON"""
import ast, io, json, sys

fx, v1, v2, table = sys.argv[1:]
sys.stdout.reconfigure(encoding='utf-8', newline='\n')
src1 = open(v1, encoding='utf-8').read()
src2 = open(v2, encoding='utf-8').read()
tree = ast.parse(src1)
recorders = ast.parse('''
def case(name, spec, want, extra=None):
    CASES.append({'name': name, 'spec': spec, 'want': want, 'extra': extra is not None})
    count['n'] += 1
    seen_obs[name] = {'case_error': 'table only'}
def record(name, bad, note=''):
    OTHERS.append(name)
    count['n'] += 1
''')
new = {f.name: f for f in recorders.body}
replaced = 0
for k, node in enumerate(tree.body):
    if isinstance(node, ast.FunctionDef) and node.name in new:
        tree.body[k] = new[node.name]
        replaced += 1
if replaced != 2:
    sys.exit('STOP: v1 recorders')
env = {'__name__': 'v1_table', '__file__': v1.replace('\\', '/'), 'CASES': [], 'OTHERS': []}
keep = sys.argv
sys.argv = [v1, fx]
try:
    real = sys.stdout
    sys.stdout = io.StringIO()
    exec(compile(tree, v1, 'exec'), env)
except SystemExit:
    pass
finally:
    sys.argv = keep
    sys.stdout = real
a = env['CASES']
doc = json.load(open(table, encoding='utf-8'))
b = doc['table']
same = lambda x, y: json.dumps(x, sort_keys=True) == json.dumps(y, sort_keys=True)
bad, n_fields = [], 0
if [c['name'] for c in a] != [c['name'] for c in b]:
    bad.append('case names or order differ')
for x, y in zip(a, b):
    if not same(x['spec'], y['spec']):
        bad.append('%s: specification differs' % x['name'])
    for k, v in x['want'].items():
        n_fields += 1
        if k not in y['want'] or not same(v, y['want'][k]):
            bad.append('%s: expectation %s differs' % (x['name'], k))
    if set(y['want']) != set(x['want']):
        bad.append('%s: expectation keys differ' % x['name'])
    if x['extra'] and not y['extra']:
        bad.append('%s: an extra check was dropped' % x['name'])
body = lambda src: {f.name: ast.dump(f) for f in ast.parse(src).body if isinstance(f, ast.FunctionDef)}
f1, f2 = body(src1), body(src2)
shared = ('values_of', 'w', 's', 'i', 'stop', 'by_prog', 'good_record', 'install_bytes', 'refused')
for name in shared:
    if f1[name] != f2[name]:
        bad.append('function %s differs' % name)
print('v1 cases=%d other_checks=%d' % (len(a), len(env['OTHERS'])))
print('v2 cases=%d total_with_static=%d citations=%d citation_problems=%d' % (len(b), doc['cases'], doc['citations'], len(doc['citation_problems'])))
print('v1 expectation fields compared=%d shared functions compared=%d' % (n_fields, len(shared)))
print('v2 cases with a reason=%d, reason fields=%d, cases that need a reason=%d' % (sum(1 for c in b if c['reason']), sum(len(c['reason']) for c in b), sum(1 for c in b if c['needs_reason'])))
for x in bad + doc['citation_problems']:
    print('MISMATCH', x)
print('RESULT', 'FAIL' if bad or doc['citation_problems'] else 'PASS')
sys.exit(10 if bad or doc['citation_problems'] else 0)
