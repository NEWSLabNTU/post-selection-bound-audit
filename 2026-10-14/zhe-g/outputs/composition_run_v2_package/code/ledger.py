"""Two forward-count books for composition_run_v2 (counts only; reads no J value).

Final book: accepted verification + formal forwards per model x role, must equal the registered counts.
Cumulative book: every attempt in ledger_attempts (verification, formal, diagnostic, failed, interrupted).
"""
import json, time
from pathlib import Path

R = Path('/root/autodl-tmp/composition_run_v2')
REG = {('SF', 'main'): (395, 57111), ('SF', 'swap'): (404, 56148),
       ('WF', 'main'): (392, 57800), ('WF', 'swap'): (396, 54308)}


def check(c, m):
    if not c:
        raise SystemExit('CHECK FAILED: ' + m)


def main():
    target = R / 'LEDGER.json'
    check(not target.exists(), 'LEDGER.json exists')
    final, runs = 0, {}
    for (m, role), (v_reg, f_reg) in REG.items():
        v = json.loads((R / 'verify' / f'verify_{m}_{role}.json').read_text())
        c = json.loads((R / 'formal' / f'COMPLETE_{m}_{role}.json').read_text())
        check(v['passed'] and v['forwards'] == v_reg, f'verification count {m} {role}')
        check(c['complete'] and c['formal_forwards'] == f_reg and c['all_finite'], f'formal count {m} {role}')
        runs[f'{m}_{role}'] = dict(verify=v['forwards'], formal=c['formal_forwards'],
                                   diagnostic_forwards=c['diagnostic_forwards'], diagnostic_actions=c['diagnostic_actions'],
                                   predict_calls_formal=c['predict_calls'])
        final += v['forwards'] + c['formal_forwards']
    attempts = []
    for p in sorted((R / 'ledger_attempts').glob('*.json')):
        a = json.loads(p.read_text())
        attempts.append(dict(file=p.name, model=a.get('model'), role=a.get('role'), phase=a.get('phase'),
                             status=a.get('status'), forwards=a.get('forwards'), diagnostic_forwards=a.get('diagnostic_forwards')))
    cumulative = sum(int(a['forwards'] or 0) for a in attempts)
    diag = sum(r['diagnostic_forwards'] for r in runs.values())
    check(final == 226954, 'final book differs from registered 226,954')
    explained = cumulative == final + diag and all(a['status'] == 'passed' for a in attempts)
    out = dict(utc=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), runs=runs, final_book=final,
               registered=226954, cumulative_book=cumulative, diagnostic_forwards=diag,
               difference_fully_explained=explained, attempts=attempts)
    target.write_text(json.dumps(out, indent=1), encoding='utf-8')
    print('LEDGER final', final, 'cumulative', cumulative, 'diagnostic', diag, 'explained', explained)
    check(explained, 'cumulative book not explained by final + diagnostic forwards; see LEDGER.json')


if __name__ == '__main__':
    main()
