"""Synthetic fault harness. Invoked as a group entry or as its isolated watchdog."""
import os
import sys
import time
from pathlib import Path

if __name__ == '__main__' and sys.flags.isolated:
    import runpy
    watchdog = runpy.run_path(os.environ['S12_ORIGINAL_WATCHDOG'])
    def fail_write(*args):
        Path(os.environ['S12_MARKER']).write_text(os.environ['S12_MODE'])
        if os.environ['S12_MODE'] == 'error':
            raise OSError('synthetic record write failure')
        time.sleep(65)
        raise OSError('end of synthetic stall')
    watchdog['main'].__globals__['write_new'] = fail_write
    try:
        rc = watchdog['main'](sys.argv)
    except OSError:
        rc = 1
    os._exit(rc)

if __name__ == '__main__':
    import signal
    sys.path.insert(0, os.getcwd())
    from cl162 import run_planted as rp
    mode, marker = sys.argv[1:3]
    if mode in ('error', 'stall'):
        os.environ.update(S12_ORIGINAL_WATCHDOG=rp.S07_WATCHDOG, S12_MODE=mode, S12_MARKER=marker)
        rp.S07_WATCHDOG = os.path.abspath(__file__)
    else:
        dump = rp.json.dump
        def interrupted(obj, fp, **kwargs):
            if Path(fp.name).name in (mode, mode + '.partial'):
                fp.write('{')
                fp.flush()
                Path(marker).write_text(mode)
                os.kill(os.getpid(), signal.SIGKILL)
            return dump(obj, fp, **kwargs)
        rp.json.dump = interrupted
    sys.exit(rp.main(sys.argv[3:]))
