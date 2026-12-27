"""Finding 2, on the finished made-up run plain_06 (seed 20261006), one process.
A  what the array draws of F_pick holds; whether the donors can be had again without a label: errors of F_product, speeds and names, the registered stream; digest against F_projection
B  the whole seed stage again with a sink that refuses F_product both times: in what order the records are sealed, then finish() on a fresh sink; bytes against the stored ones
C  the header sentence changed without SHAPES42.txt: what the acceptance would say
Writes only below its own folder. Usage: v2_text_and_order.py <new folder>"""
import json
import sys
from pathlib import Path
from types import SimpleNamespace as NS

import numpy as np

B = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt')
W, DATA, RUN = B / 'first_read_two_kept', B / 'scratch_1224/w/run41/v2/varied_ppp', B / 'scratch_1224/w/run41/v2/plain_06/root'
sys.path[:0] = [str(W / 'rehearsal'), str(W / 'code')]
import check_records42 as K
import direct41 as D
import staged_r11 as staged
from fit29 import cl240_core

OUT, SEED = Path(sys.argv[1]).resolve(), 20261006
OUT.mkdir()
folder = Path(D.J(RUN / ('admin/HANDED_%d.json' % SEED))['folders'][0])
get = lambda arm: K.record((folder / arm).read_bytes())
(h, v), (_, product), (g, _) = get('F_pick'), get('F_product'), get('F_projection')
print('A  arrays of F_pick', h['arrays'], '| values of draws', sorted(set(v['draws'].tolist())))
print('   meaning speaks of the array draws:', 'draws' in h['meaning'], '|', h['meaning'])
ms = D.load(D.made(DATA))
speed = [staged.main.features.history_columns(m.history, sum(x is not None for x in m.slots) - 1 + len(m.outs), len(m.outs))[0][4] for m in ms]
pools = cl240_core.donor_pools([cl240_core.speed_tier(x) for x in speed], list(range(len(ms))), product['errors'], [m.sid for m in ms])
draws = []
for i, m in enumerate(ms):
    rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence([20261118, 12, 0, int(m.lexical)])))
    draws.append(tuple(int(k) for k in pools[i][rng.integers(0, len(pools[i]), 20)]) if len(pools[i]) else ())
mine = staged.projection39.C.donor_sequence_sha256(tuple(m.sid for m in ms), draws)
state = D.J(RUN / ('admin/HANDED_%d.json' % SEED))['handed']
print('   donors drawn again without the truth: digest equals the one handed on', mine == state['item12'], '| counts equal draws', [float(len(d)) for d in draws] == v['draws'].tolist())

log, kept = [], {}


class Sink(D.Plain):
    refuse = True

    def begin_exclusive(self, seed, arm):
        if self.refuse and staged.kept({arm: 0}, 'F_product'):
            log.append('refused ' + arm)
            raise OSError('made-up fault')
        out = super().begin_exclusive(seed, arm)
        right = out.seal_and_verify

        def seal(token):
            log.append(arm)
            return right(token)
        out.seal_and_verify = seal
        return out


right = staged.seed_stage


def seen(*a, **k):
    kept['draws'] = a[4]
    kept['out'] = right(*a, **k)
    return kept['out']


staged.seed_stage, D.Plain = seen, Sink
D.one(str(DATA), str(RUN), str(OUT), SEED, False)
out = kept['out']
print('B  order of the stage:', log)
print('   unfinished after the stage:', staged.unfinished(out), '| unrecorded', out.unrecorded, '| watch box still filled:', bool(out.held.menus))
log.clear()
Sink.refuse = False
second = Sink(OUT / 'second')
print('   finish() leaves open:', staged.finish(out, second, kept['draws']), '| written by it:', log)
same = lambda p, arm: p.read_bytes() == (folder / arm).read_bytes()
print('   F_gain and F_pick, sealed before F_product, have the bytes of the run without a fault:', [same(OUT / str(SEED) / a, a) for a in ('F_gain', 'F_pick')])
x, w = K.record(next((OUT / 'second').glob('F_product*')).read_bytes())
print('   F_product of finish(), values equal the stored ones:', all(np.array_equal(w[k], product[k]) for k in product))

print('C  as stored, unknown to the acceptance:', K.unknown('F_pick', h))
print('   sentence made longer, SHAPES42.txt left as it is:', K.unknown('F_pick', dict(h, meaning=h['meaning'] + '; draws = how many were drawn')))
