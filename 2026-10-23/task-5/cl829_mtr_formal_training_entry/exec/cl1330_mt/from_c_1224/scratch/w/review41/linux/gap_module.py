"""Review only, named in a made-up release as rehearsal module. In step seed_20261006 a signal reaches the process while the access
record is on its way: args['how'] = 'TERM' (default action: the process is gone) or 'INT' (KeyboardInterrupt) just after put() is over,
one statement before `self.opened = True` and four before the handlers are set (seed41.py 47-55)."""
import signal, sys
from pathlib import Path
import ledger41, labels41


def files(doc, step):
    a = doc['rehearsal']['args']
    if step == 'seed_20261006':
        main = sys.modules['__main__']
        put, scan = main.put, labels41.MadeUp.scan

        def struck(path, data):
            pin = put(path, data)
            if Path(path).name.startswith('ACCESS'):
                signal.raise_signal(getattr(signal, 'SIG' + a['how']))
            return pin
        main.put = struck

        def seen(self, rows):
            Path(a['note']).write_text('label source opened')
            return scan(self, rows)
        labels41.MadeUp.scan = seen
    return ledger41.Files()
