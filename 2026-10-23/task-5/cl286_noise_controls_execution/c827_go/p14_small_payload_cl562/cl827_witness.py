"""Read evidence from this synthetic F3 case, before and after native continuation."""
from pathlib import Path
import hashlib
import json
import sys
import time

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'amendment04'))
from p14_common import approval, install_io_guard
from cl822_scope import install_scope


def main(phase):
    approval()
    install_scope(ROOT)
    install_io_guard(ROOT)
    import cl286_truth as truth
    run = ROOT / 'truth_run_01'
    launch = truth.load(run / 'launches/0001.json')
    terminal = truth.load(run / 'terminals/0001.json')
    assert terminal['generation'] == 1 and terminal['status'] == 'ack_timeout'
    assert launch['run_id'] == terminal['run_id'] == 'truth_run_01'
    assert '002_A2' in terminal['error']
    measurements = dict(launch=launch, terminal=terminal, phase=phase)
    if phase == 'before':
        assert not (run / 'launches/0002.json').exists()
        samples = []
        for _ in range(16):
            row = dict(at=time.time(), same=truth.same_process(launch),
                       group=truth.group_present(launch), starter=truth.starter_present(run, launch))
            samples.append(row)
            if not any((row['same'], row['group'], row['starter'])):
                break
            time.sleep(1)
        measurements['quiescence'] = samples
        print('F3_EXIT '+json.dumps(measurements),flush=True)
        assert not any((row['same'], row['group'], row['starter']))
        assert not (run/'journal/002_A2.ack.json').exists()
    else:
        assert phase == 'after'
        measurements.update(launch2=truth.load(run/'launches/0002.json'),
                            terminal2=truth.load(run/'terminals/0002.json'),
                            replay=truth.load(run/'F3_A1_recovered.json'))
    sequence = truth.FileJournal.sequence('A1')
    envelope = truth.load(run/'journal'/('%03d_A1.receipt.json'%sequence))
    actual = (run/'A1.actual.json').read_bytes()
    measurements.update(receipt=envelope, actual=json.loads(actual),
                        actual_sha256=hashlib.sha256(actual).hexdigest(),
                        spawn=[json.loads(line) for line in (ROOT/'ROLE_SPAWNS.jsonl').read_text().splitlines()],
                        first=truth.load(run/'F3_G1_A1_exchange.json'))
    if phase=='after':
        measurements['second']=truth.load(run/'F3_G2_A1_exchange.json')
    print('F3_WITNESS '+json.dumps(measurements),flush=True)


if __name__ == '__main__':
    main(sys.argv[1])
