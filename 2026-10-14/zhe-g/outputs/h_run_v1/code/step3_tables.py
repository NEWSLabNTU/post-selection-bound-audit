"""h_run_v1 step 3: generate and freeze the shift sampling table and the slot shuffle table
(registration section 3.5). Run once; refuses to run if the tables exist. No other code draws random numbers
for verification or the formal run."""
import sys, json
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
from hcommon import *


def main():
    (OUT / 'tables').mkdir(exist_ok=False); rec = dict(generated_utc=utc(), numpy=np.__version__, seed_sequence_entropy=SEED, bit_generator='PCG64',
                                                       construction='children = numpy.random.SeedSequence(20261013).spawn(3); stream j = numpy.random.Generator(numpy.random.PCG64(children[j-1])); a fresh SeedSequence per model',
                                                       stream1='per window in ascending scene_id order: integers(0, k_w, size=M_w) then uniform(0, 2*pi, size=M_w)',
                                                       stream2='per window in the same order: permutation(K)', stream3='not used here; bootstrap table at the start of the analysis',
                                                       window_order='ascending string order of the directory name under data/{SF,WF}/ (scene_id)', files={})
    for name in MODELS:
        am = load_action_map(name); sids = [str(s) for s in am['scene_ids']]; K = int(am['K'])
        check(sids == sorted(sids) and len(sids) == EXPECT[name]['windows'], 'window order ' + name)
        ch = np.random.SeedSequence(SEED).spawn(3)
        g1 = np.random.Generator(np.random.PCG64(ch[0])); g2 = np.random.Generator(np.random.PCG64(ch[1]))
        obj = []; th = []; off = [0]; perm = []
        for w in range(len(sids)):
            k_w = int(am['k_w'][w]); M = int(am['M_w'][w]); check(M == min(M_CAP, int(am['n_w'][w])), 'M_w')
            x = g1.integers(0, k_w, size=M); t = g1.uniform(0, 2 * np.pi, size=M)
            check(x.dtype == np.int64 and x.min() >= 0 and x.max() < k_w and t.min() >= 0 and t.max() < 2 * np.pi, 'table values')
            obj.append(x); th.append(t); off.append(off[-1] + M)
        for w in range(len(sids)):
            p = g2.permutation(K); check(sorted(p.tolist()) == list(range(K)), 'permutation'); perm.append(p)
        check(off[-1] == EXPECT[name]['M_sum'], 'table length ' + name)
        f1 = new_output(OUT / 'tables' / ('shift_table_%s.npz' % name)); f2 = new_output(OUT / 'tables' / ('shuffle_table_%s.npz' % name))
        np.savez(f1, model=np.array(name), scene_ids=np.array(sids), offsets=np.array(off, np.int64), obj_index=np.concatenate(obj), theta=np.concatenate(th))
        np.savez(f2, model=np.array(name), scene_ids=np.array(sids), perm=np.stack(perm).astype(np.int64))
        rec['files'][str(f1)] = dict(sha256=sha_file(f1), rows=int(off[-1]), windows=len(sids), spawn_key=list(ch[0].spawn_key))
        rec['files'][str(f2)] = dict(sha256=sha_file(f2), windows=len(sids), K=K, spawn_key=list(ch[1].spawn_key))
    write_json(new_output(OUT / 'tables' / 'TABLES_SHA256.json'), rec)
    print(json.dumps(rec, ensure_ascii=False, indent=1)); print('STEP3 OK - tables frozen')


if __name__ == '__main__':
    main()
