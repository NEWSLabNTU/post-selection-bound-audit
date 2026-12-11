"""CL807 seed 08: PC stub test of the preflight MTR line in the two derived start scripts.

Takes the one line starting "protected=control.load_control(" from records/start_s08_production_r1_142.sh (plain,
seed 07's form) and from records/start_s08_production_r1_endaware_142.sh, and executes each with:
- the staged 08 MTR module's own unless_ended and ended (records/s08_production_prep_r1/cl807_mtr_record_r4.py,
  80f5407c), imported from the PC copy, with a binding stub whose output, run_id and timing path lie in a scratch folder;
- a stub identity() that passes or raises as each case sets, and counts its calls.
No 142 access; nothing outside the scratch folder is written.
Cases (expected): E1 no end record, identity passes -> passes, identity checked; E2 no end record, identity raises ->
MUST FAIL; E3 valid end record, identity raises -> passes, identity not called, end record reported; E4 end record
naming another run -> MUST FAIL; E5 end record with a terminal state outside END_STATES -> MUST FAIL; E6 end record
written while identity runs, then identity raises -> passes with the end record; P1 plain, no end record, identity
passes -> passes; P2 plain, valid end record, identity raises -> MUST FAIL (seed 07's line refuses after the MTR end).
usage: python -I -B test_s08_start_preflight_mtr_r1.py <scratch folder that does not exist yet>
"""
from hashlib import sha256
import importlib.util
import io
import json
from pathlib import Path
import sys
from types import SimpleNamespace

TASK = Path(__file__).resolve().parents[2]
PLAIN = TASK / 'records/start_s08_production_r1_142.sh'
ENDAWARE = TASK / 'records/start_s08_production_r1_endaware_142.sh'
MODULE = TASK / 'records/s08_production_prep_r1/cl807_mtr_record_r4.py'
MODULE_SHA = '80f5407c5e240a9a023a9094f94c89a9da854fbbd203d2bee684f228bef7d6d4'
PREFIX = 'protected=control.load_control('
RUN = 'bb2dada56e5546769cbf5c08950e2de9'
ROOT_ID = 'stub-root-identity'


def one_line(path):
    lines = [l for l in path.read_text(encoding='utf-8').splitlines() if l.startswith(PREFIX)]
    if len(lines) != 1:
        raise SystemExit(f'STOP {path.name}: preflight MTR line not found exactly once')
    print('LINE', path.name, sha256(path.read_bytes()).hexdigest(), lines[0])
    return lines[0]


def main():
    sys.stdout.reconfigure(errors='backslashreplace')
    scratch = Path(sys.argv[1])
    scratch.mkdir(parents=False, exist_ok=False)
    if sha256(MODULE.read_bytes()).hexdigest() != MODULE_SHA:
        raise SystemExit('STOP staged MTR module differs')
    spec = importlib.util.spec_from_file_location('s08_mtr_stub_test', MODULE)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    plain, endaware = one_line(PLAIN), one_line(ENDAWARE)
    results = []

    def case(name, line, setup, identity_raises, expect_fail):
        folder = scratch / name
        run_dir = folder / 'out/runs' / RUN
        run_dir.mkdir(parents=True)
        doc = dict(output=str(folder / 'out'), run_id=RUN, timing_path=str(run_dir / 'timing.jsonl'),
                   run_start_identity=dict(root_id=ROOT_ID))
        end_path = run_dir / 'run_end_record.json'
        calls = []

        def write_end(run_id=RUN, state='finished'):
            end_path.write_text(json.dumps(dict(schema=mod.END_SCHEMA, run_id=run_id, terminal_state=state,
                                                run_identity=ROOT_ID, completed_epochs=30)), encoding='utf-8')

        def identity(d, full=True):
            calls.append(full)
            if setup == 'end_during_identity':
                write_end()
            if identity_raises:
                raise FileNotFoundError('/proc/<pid>/cmdline (stub: MTR process gone)')

        if setup == 'end':
            write_end()
        elif setup == 'end_other_run':
            write_end(run_id='another-run')
        elif setup == 'end_bad_state':
            write_end(state='crashed')
        control = SimpleNamespace(load_control=lambda s: doc, identity=identity, unless_ended=mod.unless_ended)
        out = io.StringIO()
        env = dict(control=control, doc=dict(training_control={}), json=json,
                   print=lambda *a, **k: out.write(' '.join(map(str, a)) + '\n'))
        try:
            exec(line, env)
            failed, detail = False, out.getvalue().strip() or '(no output)'
        except Exception as exc:
            failed, detail = True, f'{type(exc).__name__}: {exc}'
        ok = failed == expect_fail
        word = ('CAUGHT' if failed else 'NOT CAUGHT') if expect_fail else ('PASS' if not failed else 'FAILED')
        print(f'CASE {name} {word} identity_calls={len(calls)} {detail}')
        results.append((name, ok, len(calls), detail))
        return failed, len(calls), detail

    _, calls, detail = case('E1', endaware, None, False, False)
    e1 = calls == 1 and '"identity_checked": true' in detail and '"mtr_end": null' in detail
    case('E2', endaware, None, True, True)
    _, calls, detail = case('E3', endaware, 'end', True, False)
    e3 = calls == 0 and '"identity_checked": false' in detail and '"terminal_state": "finished"' in detail
    case('E4', endaware, 'end_other_run', True, True)
    case('E5', endaware, 'end_bad_state', True, True)
    _, calls, detail = case('E6', endaware, 'end_during_identity', True, False)
    e6 = calls == 1 and '"identity_checked": false' in detail
    _, calls, detail = case('P1', plain, None, False, False)
    p1 = calls == 1 and detail == '(no output)'
    case('P2', plain, 'end', True, True)
    extra = dict(E1_output=e1, E3_output=e3, E6_output=e6, P1_output=p1)
    print('OUTPUT_CHECKS', json.dumps(extra, sort_keys=True))
    passed = sum(ok for _, ok, _, _ in results) + sum(extra.values())
    total = len(results) + len(extra)
    print('PREFLIGHT_MTR_TEST', passed, 'of', total)
    print('RESULT', 'PASS' if passed == total else 'FAIL')
    sys.exit(0 if passed == total else 1)


if __name__ == '__main__':
    main()
