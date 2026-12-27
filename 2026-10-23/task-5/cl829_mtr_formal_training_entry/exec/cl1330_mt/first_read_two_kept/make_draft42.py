"""Second draft of the release of the first read of MTR WOMD: everything that is known is filled from files, what the owner and the coordinator give stays
TO_BE_FILLED, so release41.check refuses it. Nothing here releases a read. Supersedes first_read_parent/make_draft41.py (kept).
The tolerances of the dispatch go in only if every distance, the N6 threshold turned into mm, is below a hundredth, the three receipts of the label-free pass on the real ledgers say below_a_hundredth and name these tolerances' tenth;
else the two fields stay open. Usage: make_draft42.py <release of that pass, as it was on 241> <folder with its PRELABEL_*.json> <code folder on 241> <new draft.json> <new list of open fields.txt>"""
import json
import sys
from hashlib import sha256
from pathlib import Path

R = Path(__file__).resolve().parent
sys.path.insert(0, str(R / 'code'))
import release41 as r
from store41 import need, read_json, wire

T5 = R.parents[3]
H = lambda p: sha256(Path(p).read_bytes()).hexdigest()
PAGE, SIGN = T5 / 'cl1335_mtr_womd_s7_registration/REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md', T5 / 'cl1340_signatures_womd_pages/SIGNATURE_RECORD_MTR_NDPNET_WOMD_20261223.md'
free, got, place, code = read_json(Path(sys.argv[1])), Path(sys.argv[2]), sys.argv[3], r.manifest(R / 'code')
need(free['kind'] == 'MTR_WOMD_LABEL_FREE_PASS' and free['code'] == code, 'the_pass_ran_with_other_programs')
need(place == free['code_root'], 'another_code_folder_than_the_pass')         # also a path that the shell rewrote
page, sign = PAGE.read_bytes(), SIGN.read_bytes()
need(all(code[k].encode() in page for k in r.BOUND) and H(PAGE).encode() in sign, 'registration')
told = [read_json(got / ('PRELABEL_%d.json' % s)) for s in r.SEEDS]
need(all(x['release'] == H(sys.argv[1]) and x['seed'] == s for x, s in zip(told, r.SEEDS)), 'receipts_of_another_release')
WANT = [1e-7, 1e-10]
in_mm = lambda x: [1e3 * v if k == 'threshold_N6' else v for k, v in x['apart_mm'].items()]        # that threshold is a sum of 30 frames in metres (independent.py)
good = all(x['below_a_hundredth'] is True and max(in_mm(x)) < WANT[0] / 100 and x['apart_feature'] < WANT[1] / 100 for x in told) and free['science']['tolerance'] == WANT
d = r.TEMPLATE()
d.update({k: free[k] for k in ('interpreter', 'inputs', 'ledgers', 'tables', 'code', 'poll_seconds')})
d.update(run='mtr_womd_first_read_run1', code_root=place, root='/home/thsxw/mtr_womd_first_read_run1/root', spare_root=str(Path(free['spare_root']).with_name('mtr_womd_first_read_run1_spare').as_posix()),
         registration=dict(page=dict(path='/home/thsxw/mtr_womd_first_read_run1/signed/' + PAGE.name, sha256=H(PAGE)), signature=dict(path='/home/thsxw/mtr_womd_first_read_run1/signed/' + SIGN.name, sha256=H(SIGN)), signed_by='负责人'),
         access_log=dict(path='T5\\cl250_womd_eval_ledger_forward\\WOMD_EVAL_TRUTH_ACCESS_LOG.md', instruction='执行端的会话写，程序不写：开始前一条，每颗结束后一条，带程序自己那份访问记录的摘要。只加，不改旧行。'),
         labels=dict(kind='womd-converted', converted_root=r.PLACES['converted_root'], **{k: dict(path=r.PLACES[k], sha256=v) for k, v in r.FIRST_READ.items()}),
         science=dict(r.FIXED, tolerance=WANT if good else [r.OPEN, r.OPEN]))
places = []


def walk(x, at):
    if isinstance(x, dict):
        for k, v in x.items():
            walk(v, at + [str(k)])
    elif isinstance(x, list):
        for i, v in enumerate(x):
            walk(v, at + [str(i)])
    elif x == r.OPEN:
        places.append('/'.join(at))


walk(d, [])
for p, b in ((sys.argv[4], wire(d)), (sys.argv[5], ('\n'.join(places) + '\n').encode())):
    with open(p, 'xb') as f:
        f.write(b)
print('page', H(PAGE), 'signature', H(SIGN), 'files of code', len(code), 'digest of their list', sha256(wire(code)).hexdigest())
print('all differences below a hundredth of the tolerance, each in mm:', good, '| largest in mm %.1e' % max(max(in_mm(x)) for x in told), '; tolerance', d['science']['tolerance'])
print('draft', H(sys.argv[4]), 'open fields', len(places), places)
