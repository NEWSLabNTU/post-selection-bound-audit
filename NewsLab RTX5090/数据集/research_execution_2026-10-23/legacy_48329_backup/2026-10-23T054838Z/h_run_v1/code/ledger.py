"""h_run_v1: forward-count ledger (registration 13.4; prompt 3.12). Builds ledger.json from ledger_attempts/*.json.
final book      = the last fully passing verification of each model + the complete formal run of each model
cumulative book = every attempt; the difference must be explained entirely by failed / interrupted / redone attempts."""
import os, sys, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from hcommon import *


def main():
    att = []
    for p in sorted((OUT / 'ledger_attempts').glob('*.json')):
        a = json.loads(p.read_text()); a['file'] = p.name
        if a['result'] == 'running' and not Path('/proc/%d' % a['pid']).exists(): a['result'] = 'interrupted'; a['reason'] = 'no end record; process is gone (forward count is the last saved value)'
        att.append(a)
    vs = json.loads((OUT / 'VERIFY_SUMMARY.json').read_text()) if (OUT / 'VERIFY_SUMMARY.json').exists() else None
    final = []; used = set()
    for n in MODELS:
        ver = [a for a in att if a['model'] == n and a['phase'] == 'verify' and a['result'] == 'passed' and vs and a['code_version'] == vs['code_version']]
        if ver: final.append(ver[-1]); used.add(ver[-1]['file'])
        frm = [a for a in att if a['model'] == n and a['phase'] == 'formal' and a['result'] == 'passed' and (OUT / 'formal' / ('COMPLETE_%s.json' % n)).exists()]
        if frm: final.append(frm[-1]); used.add(frm[-1]['file'])
    row = lambda a: dict(file=a['file'], model=a['model'], phase=a['phase'], code_version=a['code_version'], start_utc=a['start_utc'], end_utc=a['end_utc'], result=a['result'], reason=a.get('reason', ''), forwards=a['forwards'], forwards_by_type=a['forwards_by_type'], pid=a['pid'])
    reg = {n: dict(verify=EXPECT[n]['verify'], formal=EXPECT[n]['formal']) for n in MODELS}; reg_total = sum(v for d in reg.values() for v in d.values())
    fin_total = sum(a['forwards'] for a in final); cum_total = sum(a['forwards'] for a in att); other = [a for a in att if a['file'] not in used]
    L = dict(written_utc=utc(), registered=reg, registered_total=reg_total,
             final_book=dict(entries=[row(a) for a in final], total=fin_total, by_model_phase={'%s_%s' % (a['model'], a['phase']): a['forwards'] for a in final},
                             equals_registered=(fin_total == reg_total and all(a['forwards'] == reg[a['model']][a['phase']] for a in final) and len(final) == 4)),
             cumulative_book=dict(entries=[row(a) for a in att], attempts=len(att), total=cum_total),
             difference=dict(cumulative_minus_final=cum_total - fin_total, explained_by=[row(a) for a in other], explained_total=sum(a['forwards'] for a in other),
                             fully_explained=(cum_total - fin_total == sum(a['forwards'] for a in other))),
             forwards_before_analysis_code_freeze=0)
    write_json(OUT / 'ledger.json', L)
    print(json.dumps({k: v for k, v in L.items() if k != 'cumulative_book'}, ensure_ascii=False, indent=1))
    print('cumulative attempts', len(att), 'total', cum_total)


if __name__ == '__main__':
    main()
