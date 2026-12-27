
import os, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE)]
if not hasattr(os, 'sched_getaffinity'):
    os.sched_getaffinity = lambda pid: {0}
LANES = {'A': (1, 4, 5, 6, 7, 8, 9), 'B': (2, 10, 11, 12, 13, 14, 15), 'C': (3, 16, 17, 18, 19, 0)}
class Bundle5:
    def __init__(self):
        self.opened = False
    def isolate_exactly(self, paths):
        self.opened = True
        return True
    def peak_bytes(self):
        return 1
def run(root, grant, package, lane, dry=False):
    import rec5
    rec = rec5.Recorder(root, lane, LANES, 'ctx')
    try:
        rec.prepare()
    except BaseException:
        return 2
    b = Bundle5()
    need = b.isolate_exactly(('x',))
    rec.log('after_isolate_reached')
    return 0
