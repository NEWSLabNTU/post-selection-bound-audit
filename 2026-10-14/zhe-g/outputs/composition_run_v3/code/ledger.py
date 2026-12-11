"""Two forward-count books for composition_run_v3 (counts only; reads no J value).

Final book: accepted verification + formal forwards per model x role, must equal the registered counts.
Cumulative book: every attempt in this run's ledger_attempts (dry runs with 0 forwards, verification, formal,
diagnostic, failed, interrupted). r3: the attempts of the stopped composition_run_v2 are read (never written) and
listed separately with their forward counts; they are explained by registration v12, not by this run's books.
"""
import json, time
from pathlib import Path

R = Path('/root/autodl-tmp/composition_run_v3')
V2 = Path('/root/autodl-tmp/composition_run_v2')
REG = {('SF', 'main'): (395, 57111), ('SF', 'swap'): (404, 56148),
       ('WF', 'main'): (392, 57800), ('WF', 'swap'): (396, 54308)}


def check(c, m):
    if not c:
        raise SystemExit('CHECK FAILED: ' + m)


def attempts_in(root):
    out = []
    for p in sorted((root / 'ledger_attempts').glob('*.json')):
        a = json.loads(p.read_text())
        out.append(dict(file=p.name, model=a.get('model'), role=a.get('role'), phase=a.get('phase'), status=a.get('status'),
                        forwards=a.get('forwards'), diagnostic_forwards=a.get('diagnostic_forwards'), counts=a.get('counts'),
                        error=(a.get('error') or '')[:300]))
    return out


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
    attempts = attempts_in(R)
    cumulative = sum(int(a['forwards'] or 0) for a in attempts)
    diag = sum(r['diagnostic_forwards'] for r in runs.values())
    check(final == 226954, 'final book differs from registered 226,954')
    explained = cumulative == final + diag and all(a['status'] == 'passed' for a in attempts)
    try:  # information only: the stopped v2 run (registration v12)
        v2 = attempts_in(V2)
        v2_info = dict(available=True, attempts=v2, forwards=sum(int(a['forwards'] or 0) for a in v2))
    except Exception as e:  # noqa: BLE001
        v2_info = dict(available=False, reason=repr(e), forwards=0)
    out = dict(utc=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), runs=runs, final_book=final,
               registered=226954, cumulative_book=cumulative, diagnostic_forwards=diag,
               difference_fully_explained=explained, attempts=attempts,
               composition_run_v2_stopped=v2_info, cumulative_including_v2=cumulative + v2_info['forwards'])
    target.write_text(json.dumps(out, indent=1), encoding='utf-8')
    print('LEDGER final', final, 'cumulative', cumulative, 'diagnostic', diag, 'explained', explained,
          'v2 forwards', v2_info['forwards'], 'cumulative incl v2', out['cumulative_including_v2'])
    check(explained, 'cumulative book not explained by final + diagnostic forwards; see LEDGER.json')


if __name__ == '__main__':
    main()
