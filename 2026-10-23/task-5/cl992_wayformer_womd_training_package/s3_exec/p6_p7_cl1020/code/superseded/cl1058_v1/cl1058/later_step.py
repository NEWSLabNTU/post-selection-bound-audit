"""241, in tmux: zero gates and positive sets of seed SS from its sealed full action ledger (release CL1058 section 4 item 1, Z-1 to Z-3).
usage: later_step.py CONFIG_JSON CONFIG_SHA256        one attempt per work folder
Waits until the step that sealed seed SS's main ledger has completed, the chain before this one has completed, and no other program of ours in the P7 folder
can start a segment.  Then once: checks the seals, forms the threshold with the released rule (handover.threshold), calls make_later_release.py with the
digests, and runs the script that tool wrote, which places the release and starts the released waiter code_p7g/waiter.py.  It stops if anything differs.
It sends no signal, deletes nothing and does not look at the card; the waiter judges the card before every segment."""
import json
import subprocess
import sys
from pathlib import Path

import card_step as S
import handover as H

OURS = (b'waiter.py', b'handover.py', b'card_step.py', b'let_go.py')


def at_work(c):
    """Folders of programs of ours that run and can still start a segment.  Not counted: a waiter without its release file, a later step of another
    seed (it waits as this one does), and steps that are to hold the very chain this step will start (they wait for it)."""
    found = []
    for d in sorted(Path(c['p7']).iterdir()):
        if not (d / 'events.jsonl').is_file() or str(d) == c['work']:
            continue
        rows = S.events(d)
        if not rows or 'pid' not in rows[0] or S.status(d) is not None or rows[-1]['kind'] in ('stopped', 'done', 'test_end', 'end'):
            continue
        try:
            line = Path('/proc/%d/cmdline' % rows[0]['pid']).read_bytes()
        except (FileNotFoundError, ProcessLookupError):
            continue
        if not any(n in line for n in OURS):
            continue
        if b'waiter.py' in line and not Path(json.loads(Path(str(d) + '.json').read_bytes())['release']).exists():
            continue
        if b'card_step.py' in line and json.loads(Path(str(d) + '_package/STEP.json').read_bytes())['chain'] == c['later_waiter']:
            continue
        found.append(d.name)
    return found


def sealed(folder, digest, what):
    """(seal digest, HEADER.json as sealed); the seal is the one the main step recorded."""
    S.need(H.is_sealed(folder), what + ' is not sealed')
    seal, head = H.receipt(folder)
    S.need(digest is None or seal == digest, what + ': the seal is not the one the main step recorded')
    return seal, head


class Later(S.Step):
    def later(self):
        c = self.c

        def ready():
            main, chain = S.status(c['main_step']), S.status(c['chain'])
            S.need(main in (None, 'completed'), 'the step that seals the main ledger did not complete')
            S.need(chain in (None, 'completed'), 'the chain before this one ended with status %s' % chain)
            others = at_work(c) if main and chain else None
            return ('go' if others == [] else None), dict(main_step=main, chain_before=chain, others_at_work=others)
        self.until(ready)
        seals = json.loads((Path(c['main_step']) / 'EXIT.json').read_bytes())['seals']
        ref_seal, ref = sealed(c['reference'], seals[c['reference']], 'segment 1')
        led_seal, led = sealed(c['ledger'], seals[c['ledger']], 'the ledger')
        gates_seal, gates = sealed(c['input_gates'], None, 'the input gates')
        S.need(ref['seed'] == led['seed'] == c['seed'], 'segment 1 or the ledger is of another seed')
        S.need(led['kind'] == 'formal full-action ledger' and led['reference_seal_sha256'] == ref_seal, 'the ledger was not made from this segment 1')
        S.need(gates['segment'] == 'input_gates' and gates['code_sha256'] == c['input_gates_code_sha256'], 'the input gates were run on other code')
        S.need(S.sha(Path(c['tool']).read_bytes()) == c['tool_sha256'], 'the release tool differs')
        S.need(S.sha(Path(c['p6_manifest']).read_bytes()) == c['p6_manifest_sha256'], 'the P6 manifest differs')
        peak = ref['peak_reserved_bytes']
        S.need(type(peak) is int and peak > 0, 'segment 1 reports no peak of reserved memory')
        free = H.threshold(peak, c['context_mib'], c['margin_mib'])
        self.event('threshold', peak_reserved_bytes=peak, context_mib=c['context_mib'], margin_mib=c['margin_mib'], min_free_mib=free,
                   reference_seal_sha256=ref_seal, ledger_seal_sha256=led_seal, input_gates_seal_sha256=gates_seal, later_step_sha256=S.sha(Path(__file__).read_bytes()))
        make = [sys.executable, '-I', '-B', c['tool'], c['release_out'], c['ss'], c['p6_manifest'], ref_seal, gates_seal, led_seal, str(free), c['fit_exit'], c['site']]
        for name, run in (('make', make), ('arm', ['bash', c['release_out'] + '/arm_and_place_241.sh'])):
            with (self.work / (name + '_console.txt')).open('xb') as console:
                rc = subprocess.run(run, stdout=console, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL).returncode
            self.event(name, rc=rc)
            S.need(rc == 0, name + ' ended with rc %d' % rc)
        S.need((Path(c['later_waiter']) / 'events.jsonl').is_file(), 'the waiter did not start')
        return dict(result='later segments armed', ledger_seal_sha256=led_seal, min_free_mib=free,
                    release_sha256=S.sha((Path(c['release_out']) / ('RELEASE_P7_S%s_LATER.json' % c['ss'])).read_bytes()))


S.FIELDS['later'] = {'step', 'work', 'poll_seconds', 'max_polls', 'chain', 'release', 'p7', 'ss', 'seed', 'main_step', 'reference', 'ledger', 'input_gates', 'input_gates_code_sha256',
                     'tool', 'tool_sha256', 'p6_manifest', 'p6_manifest_sha256', 'fit_exit', 'context_mib', 'margin_mib', 'site', 'release_out', 'later_waiter'}
S.Step = Later
if __name__ == '__main__':
    sys.exit(S.main())
