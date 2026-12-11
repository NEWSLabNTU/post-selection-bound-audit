"""h_run_v1: after the verification of both models, write VERIFY_SUMMARY.json (registration 7; prompt step 5.4).
The formal run refuses to start unless this file says passed for the exact code version."""
import sys, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from hcommon import *


def main():
    v = {n: json.loads((OUT / 'verify' / ('verify_%s.json' % n)).read_text()) for n in MODELS}      # latest fully passing verification per model
    check(all(v[n]['passed'] for n in MODELS), 'a model has no fully passing verification')
    check(v['SF']['code_version'] == v['WF']['code_version'], 'the two models were verified with different code versions')
    cur = {k: sha_file(OUT / k) for k in v['SF']['code_sha256']}; check(cur == v['SF']['code_sha256'] == v['WF']['code_sha256'], 'code changed after verification')
    items = ['a_baseline', 'b_repeat', 'c_null', 'd_shuffle', 'e_input_integrity', 'f_structure', 'g_counts', 'h_delete_forward']
    S = dict(passed=True, written_utc=utc(), code_version=v['SF']['code_version'], code_sha256=v['SF']['code_sha256'], models={})
    for n in MODELS:
        r = v[n]; S['models'][n] = dict(started_utc=r['started_utc'], finished_utc=r['finished_utc'], items={k: (r[k] if k != 'h_delete_forward' else {x: y for x, y in r[k].items() if x != 'rows'}) for k in items},
                                        verification_forwards=r['g_counts']['verification_total'], registered=EXPECT[n]['verify'])
        check(all(r[k]['passed'] for k in items) and r['g_counts']['verification_total'] == EXPECT[n]['verify'], 'verification item ' + n)
    S['tables_sha256'] = {Path(p).name: d['sha256'] for p, d in json.loads((OUT / 'tables/TABLES_SHA256.json').read_text())['files'].items()}
    S['analysis_code_freeze'] = json.loads((OUT / 'analysis_code/FREEZE.json').read_text())
    write_json(new_output(OUT / 'VERIFY_SUMMARY.json'), S)
    print(json.dumps({k: v_ for k, v_ in S.items() if k not in ('models', 'analysis_code_freeze')}, ensure_ascii=False, indent=1)); print('VERIFY_SUMMARY written: all items passed for SF and WF')


if __name__ == '__main__':
    main()
