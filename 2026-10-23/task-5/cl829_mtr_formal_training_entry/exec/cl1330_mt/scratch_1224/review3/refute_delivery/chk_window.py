"""Finding 1: digest of an all-true receipt, and what the program offers after one window with an invalid future frame. Made-up objects only."""
import sys, types
from hashlib import sha256
import numpy as np
print('digest of 5867 x 30 true', sha256(np.ones((5867, 30), bool).tobytes()).hexdigest())
print('digest of 5858 x 30 true', sha256(np.ones((5858, 30), bool).tobytes()).hexdigest())
R = 'D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final/code'
sys.path.insert(0, R)
import labels41, seed41, tempfile, pathlib, json
from store41 import Refused, need
class Bad(labels41.Converted):
    def __init__(self, word, at):
        self.asked = [dict(scenario_id=str(i)) for i in range(5)]
        self.used, self.wrong, self.pauses, self.fit, self.asks = [], {}, 60, dict(read_again=0, largest=0.), 0
        self.word, self.at = word, at
    def ready(self): pass
    def window(self, r):
        need(r['scenario_id'] != self.at, self.word)
        return np.ones(30, bool), np.zeros((30, 2))
    def annotations(self, ids):
        self.asks += 1
        raise Refused('file_digest')
for word, at in (('label_window', '3'), ('label_time', '3'), ('file_digest', '3'), ('file_digest', 'annotation')):
    tmp = pathlib.Path(tempfile.mkdtemp(dir=sys.argv[1]))
    src = Bad(word, at)
    labels41.rows = lambda s: src.asked
    labels41.attach = lambda *a: src
    r = types.SimpleNamespace(doc=dict(expires_ns=10 ** 20, run='x', kind='k', labels='l', access_log='a', ledgers={'20261006': dict(F=1, C=1, O=1, O_CERT=1)}), rel=types.SimpleNamespace(sha='0'),
                              path=lambda *a: tmp / ('_'.join(map(str, a)) + '.jsonl'))
    t = seed41.Truth(r, types.SimpleNamespace(files=None, ids=[str(i) for i in range(5)]), 20261006)
    try:
        t.take(); said = 'no refusal'
    except Exception as e:
        said = '%s: %s' % (type(e).__name__, e)
    print(word, 'at', at, '|', said, '| access record there', (tmp / 'ACCESS_20261006.jsonl').exists(), '| words offered', ('stage', 'end') if t.scanned is not None else ('end',), '|', src.wrong)
