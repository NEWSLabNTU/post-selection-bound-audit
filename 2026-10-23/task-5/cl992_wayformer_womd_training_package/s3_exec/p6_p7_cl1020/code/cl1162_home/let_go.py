"""241, in tmux: seed 06's chain goes on after seed SS's main segments FAILED (release CL1058 section 3 item 3, property F-1).
usage: let_go.py CONFIG_JSON CONFIG_SHA256        one attempt per work folder
It is the released resume step of card_step.py (its code is called, not copied) behind another condition: the start step has ended "stopped", and no
program of seed SS can still take the card.  While the start step runs, or after it completed, it stops at once and renames nothing."""
import sys
from pathlib import Path

import card_step as S


def at_work(folder, program, release):
    """A program of seed SS that can still start something: it runs, has not ended, and (a waiter) its release file is in place."""
    rows = S.events(folder)
    if not rows or S.status(folder) is not None or rows[-1]['kind'] in ('stopped', 'done', 'test_end'):
        return False
    try:
        there = program.encode() in Path('/proc/%d/cmdline' % rows[0]['pid']).read_bytes()
    except (FileNotFoundError, ProcessLookupError):
        there = False
    return there and (release is None or Path(release).exists())


class LetGo(S.Step):
    def before(self):
        s = S.status(self.c['before'])
        S.need(s is not None, 'the start step has not ended; nothing was moved')
        S.need(s == 'stopped', 'the start step ended with status %s, not stopped; nothing was moved' % s)
        left = [folder for folder, program, release in self.c['programs'] if at_work(folder, program, release)]
        S.need(not left, 'a program of the seed is still at work; nothing was moved: ' + ' '.join(left))
        self.event('start_step_failed', let_go_sha256=S.sha(Path(__file__).read_bytes()), reason=S.json.loads((Path(self.c['before']) / 'EXIT.json').read_bytes())['reason'])

    let_go = S.Step.resume


S.FIELDS['let_go'] = S.COMMON | {'before', 'programs'}
S.Step = LetGo
if __name__ == '__main__':
    sys.exit(S.main())
