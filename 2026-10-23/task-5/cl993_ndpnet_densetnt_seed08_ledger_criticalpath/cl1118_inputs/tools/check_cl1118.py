"""CL1118 section A (DenseTNT): check the four saved 133 records and the index files on the PC, print observed and expected,
run one-field negatives, save the receipts and 08 launch files byte for byte, and write the fact table.
Usage: python -B check_cl1118.py <rec06> <rec07> <rec08> <rec inputs> <out txt (new)> <facts tsv (new)> <folder for copies>"""
import base64, copy, csv, hashlib, io, json, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent.parent; CP = H.parent; T5 = CP.parent
PREP = T5 / 'cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep'; WK = PREP / 'post_checkpoint_executor/work'
W = '/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203'; B = '/var/tmp/thsxw_dense08_root_20261211'
SEEDS = ('20261006', '20261007', '20261008')
sha = lambda b: hashlib.sha256(b).hexdigest()
txt = lambda p: Path(p).read_bytes().decode('utf-8')
jl = lambda p: [json.loads(x) for x in txt(p).splitlines()]
one = lambda rx, t: re.findall(rx, t, re.M)[0] if len(re.findall(rx, t, re.M)) == 1 else ('COUNT', len(re.findall(rx, t, re.M)), rx)
out = []; state = dict(bad=0, controls=0, control_bad=0)


def say(*a): out.append(' '.join(str(x) for x in a)); print(out[-1])


# ---------- expected values, all from files that existed before this run
TSV = {r['seed']: r for r in csv.DictReader(io.StringIO(txt(CP / 'receipts_cl1091/LEDGER_DIGESTS_CL1091.tsv')), delimiter='\t')}
PCR = {s: (CP / f'receipts_cl1091/receipts/receipt_{s}.json').read_bytes() for s in SEEDS}
TABLE_RAW = (WK / 'final_evidence_r4/native/windows.jsonl').read_bytes(); TABLE = [json.loads(x) for x in TABLE_RAW.decode().splitlines()]
KIND = dict(D=sum(len(r['roster']) - 1 for r in TABLE), O=sum(len(r['roster']) - 1 for r in TABLE),
            R=sum((len(r['roster']) - 1) * len(r['outside']) for r in TABLE), S0=len(TABLE))
STAGE = txt(PREP / 'first_seed_ledger/prep133/stage.txt'); MAN = json.loads(re.findall(r'^\{"time".*\}$', txt(PREP / 'first_seed_ledger/prep133/manifest.txt'), re.M)[0])
WRAP_PC = (CP / 'dense08_ledger/scripts_r2/run_ledger_08_root.sh').read_bytes()
TAR_PC = WK / 'native_history_stream_v1.tar'


def parse_ledger(t):
    ls = lambda k: [x for x in re.findall(rf'^{k}_LS (.*)$', t, re.M) if not x.endswith(' ..')]
    return dict(seed=one(r'^NOW \S+ HOST \S+ SEED (\d+)$', t), host=one(r'^NOW \S+ HOST (\S+) SEED', t), before=one(r'^BEFORE (\d+ .*)$', t), after=one(r'^AFTER (\d+ .*)$', t),
                ls_before=ls('BEFORE'), ls_after=ls('AFTER'), digest=one(r'^SHA (\w{64}) ', t), h0=one(r'^HASH_START (\S+)$', t), h1=one(r'^HASH_END (\S+)$', t),
                s0=one(r'^SCAN_START (\S+)$', t), s1=one(r'^SCAN_END (\S+)$', t), receipt=base64.b64decode(one(r'^RECEIPT_B64 (\S+)$', t)), receipt_sha=one(r'^RECEIPT_SHA (\w{64}) ', t),
                meta=json.loads(one(r'^METADATA (\{.*\})$', t)), rows=int(one(r'^ROWS (\d+)$', t)), windows=int(one(r'^WINDOWS (\d+)$', t)), kinds=json.loads(one(r'^KINDS (\{.*\})$', t)),
                table_sha=one(r'^TABLE_SHA (\w{64})$', t), code_sha=one(r'^ACTION_CODE_SHA (\w{64})$', t), not_in_table=int(one(r'^WINDOWS_NOT_IN_TABLE (\d+)$', t)),
                not_in_ledger=int(one(r'^TABLE_WINDOWS_NOT_IN_LEDGER (\d+)$', t)), wrong=json.loads(one(r'^WRONG (\{.*\})$', t)), exit=one(r'^PC_END \S+ EXIT (\S+)$', t))


def checks_ledger(s, r):
    q = TSV[s]; rec = json.loads(r['receipt']); size, when, path = re.match(r'(\d+) (\S+ \S+ \S+) (\S+)$', r['before']).groups()
    stamp = when.replace(' +', '+').replace(' ', 'T'); head = {k: v for k, v in rec.items() if k not in ('predictions', 'sqlite_bytes', 'prediction_sha256')}
    return [('a run finished, right seed', [r['exit'], r['seed']], ['0', s]),
            ('b whole-file digest = the one delivered in CL1091', r['digest'], q['ledger_sha256']),
            ('c whole-file digest = prediction_sha256 in the receipt', r['digest'], rec['prediction_sha256']),
            ('d path, bytes and time = CL1091 table', [path, size, stamp], [q['ledger_path'], q['ledger_bytes'], q['ledger_mtime']]),
            ('e bytes and time after = before', r['after'], r['before']),
            ('f folder listing after = before (no side file)', r['ls_after'], r['ls_before']),
            ('g bytes = sqlite_bytes in the receipt', int(size), rec['sqlite_bytes']),
            ('h rows counted = receipt = table total', [r['rows'], rec['predictions']], [sum(x['actions'] for x in TABLE)] * 2),
            ('i windows counted, not in table, missing', [r['windows'], r['not_in_table'], r['not_in_ledger']], [len(TABLE), 0, 0]),
            ('j rows by action kind', r['kinds'], KIND),
            ('k rows whose window, SDC, anchor, action, ids, outgoing, incoming, model, seed or weight digest differ', sum(r['wrong'].values()), 0),
            ('l receipt bytes = CL1091 copy', [sha(r['receipt']), r['receipt_sha']], [sha(PCR[s]), q['receipt_sha256']]),
            ('m header stored in the ledger = receipt', r['meta'], head),
            ('n window table and action code used by the pass = receipt', [r['table_sha'], r['code_sha']], [rec['action_table_sha256'], rec['action_code_sha256']])]


def parse_inputs(t):
    df = {m[2]: m for m in re.findall(r'^\S+ +(\d+) +\d+ +(\d+) +\d+% (\S+)$', t, re.M)}
    d = re.findall(r'^DESCRIPTOR (\d+) \S+ \S+ \S+ (\w{64})  (\S+)$', t, re.M); a = one(r'^ARCHIVE (\d+) (\S+ \S+ \S+) (\w{64})  (\S+)$', t)
    f = lambda k: base64.b64decode(one(rf'^{k}_B64 (\S+)$', t))
    return dict(exit=one(r'^PC_END \S+ EXIT (\S+)$', t), now=one(r'^NOW (\S+) HOST', t), df=df, launch=f('LAUNCH'), supervise=f('SUPERVISE'), wrapper=f('WRAPPER'), placement=f('PLACEMENT'),
                descriptors=d, archive=a, table=one(r'^TABLE_SHA (\w{64}) BYTES (\d+) ROWS (\d+) DISTINCT (\d+)$', t),
                payloads=[int(x) for x in one(r'^PAYLOADS_CHECKED (\d+) DIFFERENT (\d+) FILES (\d+) NOT_IN_TABLE (\d+)$', t)], payload_bytes=int(one(r'^PAYLOAD_FILE_BYTES (\d+)$', t)),
                folder=one(r'^FOLDER_FILES (\d+) FOLDER_BYTES (\d+) OTHER (\[.*\])$', t), names=re.findall(r'^FEATURE_NAME (.*)$', t, re.M), names_done=len(re.findall(r'^FEATURE_NAMES_DONE$', t, re.M)))


def input_root(b):
    """value of --inputs on the exec line of a wrapper, with W taken from the same file"""
    x = b.decode(); w, = re.findall(r'^W=(\S+)$', x, re.M); line, = re.findall(r'^exec .*$', x, re.M)
    return re.findall(r'--inputs "([^"]+)"', line)[0].replace('$W', w).replace('${W}', w)


def checks_inputs(r):
    launch = json.loads(r['launch']); rec08 = json.loads(PCR['20261008']); desc = {k: v for k, v in MAN['files'].items() if k.endswith('.pb')}
    arch_stage = re.findall(r'^ARCHIVE (\w{64})$', STAGE, re.M)[0]; placed = json.loads(re.findall(r'^\{"time".*\}$', STAGE, re.M)[0])
    return [('a run finished', r['exit'], '0'),
            ('b 08 launch record names this wrapper and its digest', [launch['wrapper'], launch['wrapper_sha256']], [B + '/run_ledger_08_root.sh', sha(r['wrapper'])]),
            ('c 08 start command runs that wrapper', launch['wrapper'] in r['supervise'].decode(), True),
            ('d wrapper on 133 = copy on the PC', sha(r['wrapper']), sha(WRAP_PC)),
            ('e 08 input root', input_root(r['wrapper']), W + '/native_v1'),
            ('f window table in that root = digest in the 08 receipt = PC copy', [r['table'][0], r['table'][1]], [rec08['action_table_sha256'], str(len(TABLE_RAW))]),
            ('g PC copy of the window table = receipt', sha(TABLE_RAW), rec08['action_table_sha256']),
            ('h window table rows and distinct windows', [int(r['table'][2]), int(r['table'][3])], [len(TABLE), len({x['window_id'] for x in TABLE})]),
            ('i history payloads: checked, different from the table, files, files not in the table', r['payloads'], [len(TABLE), 0, len(TABLE), 0]),
            ('j archive bytes, digest, path = the one unpacked on 12-05', [r['archive'][0], r['archive'][2], r['archive'][3]], ['2661324800', arch_stage, W + '/native_history_complete_v1.tar']),
            ('k archive copy on the PC', [TAR_PC.stat().st_size, TAR_SHA], [int(r['archive'][0]), r['archive'][2]]),
            ('l folder bytes = the number recorded when it was unpacked', int(r['folder'][1]), placed['extracted_bytes']),
            ('m descriptor copies (entry, entry_s08) = preparation manifest', sorted({d[1] for d in r['descriptors']}) + [len(r['descriptors'])], [desc['entry/scenario_descriptor_set.pb'], 2]),
            ('n name search ended', r['names_done'], 1)]


def lists():
    p = WK / 'indexes'
    return dict(stage0=jl(p / 'stage0/windows.jsonl'), cache=jl(p / 'cache/WINDOWS.jsonl'), excluded=jl(p / 'EXCLUDED_INPUT_WINDOWS.jsonl'))


def checks_lists(d):
    s, c, e = d['stage0'], d['cache'], d['excluded']; ids = lambda x: [r['scenario_id'] for r in x]; pos = {r['scenario_id']: r for r in s}
    reason = sorted({(r['exception_type'], r['message'], r['file'].split('/unitraj/')[-1], r['line']) for r in e})
    return [('a rows and distinct scenes: first list, cached, excluded', [len(s), len(set(ids(s))), len(c), len(set(ids(c))), len(e), len(set(ids(e)))], [5867, 5867, 5858, 5858, 9, 9]),
            ('b scenes both cached and excluded', len(set(ids(c)) & set(ids(e))), 0),
            ('c cached plus excluded = first list, as sets of scenes', set(ids(c)) | set(ids(e)) == set(ids(s)), True),
            ('d position number in the first list = line order from 0', sum(r['superset_index'] != i for i, r in enumerate(s)), 0),
            ('e position numbers of cached and excluded rows that differ from the first list', sum(r['superset_index'] != pos[r['scenario_id']]['superset_index'] for r in c + e if r['scenario_id'] in pos), 0),
            ('f cached rows in the order of the first list', [r['superset_index'] for r in c] == sorted(r['superset_index'] for r in c), True),
            ('g window table order = cached order', [r['window_id'] for r in TABLE], [r['window_id'] for r in c]),
            ('h window table SDC differs from the first list', sum(str(r['sdc_id']) != pos[r['scenario_id']]['sdc_id'] for r in TABLE if r['scenario_id'] in pos), 0),
            ('i roster and outside ids in the window table differ from the first list', sum([str(x) for x in r['roster'] + r['outside']] != [pos[r['scenario_id']]['sdc_id']] + [t['track_id'] for t in pos[r['scenario_id']]['context'] + pos[r['scenario_id']]['outside']] for r in TABLE if r['scenario_id'] in pos), 0),
            ('j reasons recorded for the excluded rows', [list(x) for x in reason], [['IndexError', 'index 0 is out of bounds for axis 0 with size 0', 'datasets/common_utils.py', 197]])]


def short(v): v = json.dumps(v, ensure_ascii=False); return v if len(v) < 420 else v[:200] + f' ... ({len(v)} characters, sha256 {sha(v.encode())[:16]})'
def run(group, res):
    for n, o, x in res:
        good = o == x; state['bad'] += not good; say('PASS' if good else 'FAIL', group, n, '| observed', short(o), '| expected', short(x))


def control(group, what, res, letters):
    """one changed field; exactly the checks whose letters are given must fail"""
    got = ''.join(n.split()[0] for n, o, x in res if o != x); state['controls'] += 1; good = got == letters; state['control_bad'] += not good
    say('CONTROL', group, what, '| failed checks', got or '-', '| required', letters, '| as required' if good else '| NOT AS REQUIRED')


def mut(r, **k): d = copy.copy(r); d.update(k); return d


recs = [txt(p) for p in sys.argv[1:5]]; facts = []; TAR_SHA = sha(TAR_PC.read_bytes()); copies = Path(sys.argv[7])
for p, t in zip(sys.argv[1:5], recs): say('RECORD', Path(p).name, sha(Path(p).read_bytes()))
for s, t in zip(SEEDS, recs[:3]):
    r = parse_ledger(t); run(s, checks_ledger(s, r)); flip = lambda h: ('0' if h[0] != '0' else '1') + h[1:]
    control(s, 'one digit of the digest changed', checks_ledger(s, mut(r, digest=flip(r['digest']))), 'bc')
    control(s, 'one row fewer', checks_ledger(s, mut(r, rows=r['rows'] - 1)), 'h')
    control(s, 'time after later', checks_ledger(s, mut(r, after=r['after'].replace(':', ';', 1))), 'e')
    control(s, 'a side file in the folder', checks_ledger(s, mut(r, ls_after=r['ls_after'] + ['-rw------- predictions.sqlite-shm'])), 'f')
    control(s, 'one row with another actor', checks_ledger(s, mut(r, wrong=dict(r['wrong'], x=1))), 'k')
    control(s, 'one byte of the receipt changed', checks_ledger(s, mut(r, receipt=r['receipt'].replace(b'densetnt"', b'densetnT"', 1))), 'lm')
    control(s, 'one deletion counted as a swap', checks_ledger(s, mut(r, kinds=dict(r['kinds'], D=r['kinds']['D'] - 1, R=r['kinds']['R'] + 1))), 'j')
    dst = copies / f'receipt_{s}.json'; dst.open('xb').write(r['receipt']); say('SAVED', dst.name, len(r['receipt']), sha(dst.read_bytes()), 'equal to 133', sha(dst.read_bytes()) == r['receipt_sha'])
    size, when, path = re.match(r'(\d+) (\S+ \S+ \S+) (\S+)$', r['before']).groups()
    for k, v in (('ledger path', path), ('ledger bytes', size), ('ledger time', when), ('ledger sha256', r['digest']), ('digest start', r['h0']), ('digest end', r['h1']), ('rows', r['rows']), ('windows', r['windows']),
                 ('rows by kind', json.dumps(r['kinds'])), ('row pass start', r['s0']), ('row pass end', r['s1']), ('rows with an identity difference', sum(r['wrong'].values())), ('receipt path', path.replace('predictions.sqlite', 'receipt.json')),
                 ('receipt sha256', r['receipt_sha']), ('receipt bytes', len(r['receipt'])), ('weight sha256', r['meta']['checkpoint_sha256']), ('adapter sha256', r['meta']['adapter_sha256'])): facts.append(('D-1', s, k, v, Path(sys.argv[1 + SEEDS.index(s)]).name))
r = parse_inputs(recs[3]); run('inputs', checks_inputs(r)); src = Path(sys.argv[4]).name
control('inputs', 'wrapper with another input root', checks_inputs(mut(r, wrapper=r['wrapper'].replace(b'/native_v1"', b'/native_v2"'))), 'bde')
control('inputs', 'one payload different', checks_inputs(mut(r, payloads=[r['payloads'][0], 1] + r['payloads'][2:])), 'i')
control('inputs', 'window table digest changed', checks_inputs(mut(r, table=('0' * 64,) + tuple(r['table'][1:]))), 'f')
control('inputs', 'archive digest changed', checks_inputs(mut(r, archive=(r['archive'][0], r['archive'][1], '0' * 64, r['archive'][3]))), 'jk')
control('inputs', 'one descriptor copy missing', checks_inputs(mut(r, descriptors=r['descriptors'][:1])), 'm')
for n, k in (('launch_08.json', 'launch'), ('supervise_08.sh', 'supervise'), ('run_ledger_08_root.sh', 'wrapper'), ('input_placement_133.json', 'placement')):
    dst = copies / n; dst.open('xb').write(r[k]); say('SAVED', n, len(r[k]), sha(r[k]))
d = lists(); run('lists', checks_lists(d))
alt = lambda k, f: dict(d, **{k: f([dict(x) for x in d[k]])})
control('lists', 'one excluded row dropped', checks_lists(alt('excluded', lambda x: x[1:])), 'ac')
control('lists', 'one excluded row with another reason', checks_lists(alt('excluded', lambda x: [dict(x[0], line=349)] + x[1:])), 'j')
control('lists', 'two cached rows swapped', checks_lists(alt('cache', lambda x: [x[1], x[0]] + x[2:])), 'fg')
control('lists', 'one excluded row with another position number', checks_lists(alt('excluded', lambda x: [dict(x[0], superset_index=1)] + x[1:])), 'e')
control('lists', 'an excluded scene also cached', checks_lists(alt('cache', lambda x: x[:-1] + [dict(x[-1], scenario_id=d['excluded'][0]['scenario_id'], superset_index=d['excluded'][0]['superset_index'])])), 'bcf')
say('FEATURE_NAMES', len(r['names'])); [say('  ', x) for x in r['names']]
for k, v in (('08 input root', input_root(r['wrapper'])), ('window table', input_root(r['wrapper']) + '/windows.jsonl'), ('window table sha256', r['table'][0]), ('window table bytes', r['table'][1]), ('window table rows', r['table'][2]),
             ('launch record', B + '/runtime/full_densetnt_20261008/launch.json'), ('launch record sha256', sha(r['launch'])), ('wrapper sha256', sha(r['wrapper']))): facts.append(('D-2', '20261008', k, v, src))
for k, v in (('history folder', W + '/native_v1'), ('folder files', r['folder'][0]), ('folder bytes', r['folder'][1]), ('other files in the folder', r['folder'][2]), ('payload files', r['payloads'][2]), ('payload bytes', r['payload_bytes']), ('payloads different from the table', r['payloads'][1]),
             ('archive', r['archive'][3]), ('archive bytes', r['archive'][0]), ('archive time', r['archive'][1]), ('archive sha256', r['archive'][2])): facts.append(('D-3', 'all', k, v, src))
facts.append(('D-3', 'all', 'archive copy on the PC', str(TAR_PC.relative_to(T5)).replace('\\', '/'), 'sha256 ' + TAR_SHA))
for x in r['descriptors']: facts.append(('D-3', 'all', 'descriptor ' + x[2], f'{x[0]} bytes {x[1]}', src))
facts.append(('D-3', 'all', 'names with "feature" under the two roots (venv and sources left out)', len(r['names']), src))
for k, f in (('first list', 'stage0/windows.jsonl'), ('cached list', 'cache/WINDOWS.jsonl'), ('exclusion table', 'EXCLUDED_INPUT_WINDOWS.jsonl')):
    b = (WK / 'indexes' / f).read_bytes(); facts.append(('D-4', 'all', k, f'/mnt/evo/thsxw/womd_eval/formal_v1/{f} on 241 (read 2026-12-03)', f'{len(b)} bytes sha256 {sha(b)}'))
for x in d['excluded']: facts.append(('D-4', 'all', 'excluded scene', x['scenario_id'], f"position {x['superset_index']}; {x['exception_type']} at {x['file'].split('/')[-1]}:{x['line']}"))
for m in ('/mnt/p5plus', '/'):
    total, avail, _ = r['df'][m]; facts.append(('D-5', 'all', f'free bytes on {m}', avail, f'total {total}; {r["now"]}; {src}'))
with open(sys.argv[6], 'x', encoding='utf-8', newline='\n') as f:
    f.write('item\tseed\twhat\tvalue\tsource\n'); [f.write('\t'.join(map(str, x)) + '\n') for x in facts]
say('FACTS', len(facts)); say('CONTROLS', state['controls'], 'not as required', state['control_bad'])
say('RESULT', 'PASS' if not state['bad'] and not state['control_bad'] else 'FAIL', 'checks failed', state['bad'])
Path(sys.argv[5]).open('xb').write(('\n'.join(out) + '\n').encode())
raise SystemExit(0 if not state['bad'] and not state['control_bad'] else 1)
