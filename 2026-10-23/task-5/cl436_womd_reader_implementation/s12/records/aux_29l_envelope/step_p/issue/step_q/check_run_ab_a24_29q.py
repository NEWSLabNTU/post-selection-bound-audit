"""New complete holder call with synthetic read-only members and admissions."""
import io
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[6]
for path in (
    'cl1329_keyan11/aux_29m_a24', 'cl1329_keyan11/aux_28i', 'cl1329_keyan11/aux_28i_key',
    'cl1329_keyan11/aux_nd_28j', 'cl1329_keyan11/aux_nd_28k', 'cl1329_keyan11/aux_nd_28k_pass',
    'cl1329_keyan11/aux_29l', 'cl1329_keyan11/aux_29l_site', 'cl1329_keyan11/b2_1226',
):
    sys.path.insert(0, str(T5 / path))
sys.path[:0] = [str(HERE), str(HERE.parent), str(HERE.parent.parent)]

import numpy as np
import run_ab_a24_29q as job


def _compact(x):
    return json.dumps(x, ensure_ascii=False, separators=(',', ':')).encode()


def _archive(**cols):
    raw = io.BytesIO()
    np.savez(raw, **cols)
    return raw.getvalue()


class Site:
    def __init__(self, *, refuse_store=False, wrong_shared_order=False):
        self.members, self.allowed, self.reads = {}, [], []
        self.deny = refuse_store
        final = ('new-holder-active', 'new-holder-idle')
        ordered = job._ordered(final)
        common_pin = job.a24.axis_nd.ordered_sha(final)
        self.matrix = np.tile(np.array([[0, 1]], dtype='<i8'), (job.DRAWS, 1))
        draw_pin = job._sha(memoryview(self.matrix).cast('B'))
        self.include('/fixture/common/receipt.json',
                     {'axis': {'scheme': 'nd-key-rank-v1', 'rank': [0, 1], 'ordered_sha': common_pin}})
        self.include('/fixture/run/shared/INDEX_RECEIPT.json',
                     {'n': 2, 'shape': [job.DRAWS, 2], 'ordered_ids_sha256': '0'*64 if wrong_shared_order else ordered,
                      'matrix_sha256_int64_le_c': draw_pin, 'draw_ids': [0, job.DRAWS-1],
                      'fold_sha256': 'a'*64})
        cache = [{
            'scenario_id': k, 'window_id': k, 'superset_index': i, 'status': 'cached',
            'native': 1, 'deletion': n, 'replacement': 14*l, 'order': n,
        } for k, i, n, l in zip(final, (20, 33), (14, 1), (1, 0))]
        cache_path = '/fixture/cache/WINDOWS.jsonl'
        cache_pin = self.include(cache_path, b'\n'.join(_compact(r) for r in reversed(cache)) + b'\n')
        csv = ['scenario_id,superset_index,fold']
        csv += [f'{r["scenario_id"]},{r["superset_index"]},{job.a24.cell_k.fold_of(r["scenario_id"])}'
                for r in cache]
        folds_path = '/fixture/csv/FOLDS_WOMD.csv'
        folds_pin = self.include(folds_path, ('\n'.join(csv) + '\n').encode())

        layout = np.array([(0, -1, -1)] + [(1, j, -1) for j in range(1, 15)]
                          + [(2, j, 0) for j in range(1, 15)])
        coords = np.zeros((29, 6, 30, 2), dtype=np.float32)
        coords[:, 3, :, 0] = np.arange(29)[:, None]
        prob = np.zeros((29, 6), dtype=np.float32)
        prob[:, 3] = 1.
        forward = _archive(traj=coords, probs=prob, top1=np.full(29, 3), a_type=layout[:, 0],
                           o_slot=layout[:, 1], i_index=layout[:, 2])
        status, ledgers = {}, []
        for seed, gate in zip(job.SEEDS, (True, False, True)):
            prefix = '/fixture/ledger_' + seed
            leafsha = self.include(prefix + '/w/active.npz', forward)
            idx = self.include(prefix + '/INDEX.json', [
                {'scenario_id': final[1], 'superset_index': 33, 'file': 'w/idle.npz', 'sha256': '0'*64, 'actions': 3},
                {'scenario_id': final[0], 'superset_index': 20, 'file': 'w/active.npz', 'sha256': leafsha, 'actions': 43},
            ])
            head = self.include(prefix + '/HEADER.json',
                                {'seed': int(seed), 'store': 'xy30', 'cache_index_sha256': cache_pin})
            ledgers.append(job.Ledger(seed, prefix, head, idx))
            base = 'seed/' + seed + '/'
            self.include('/fixture/run/' + base + 'INPUT_STATUS.json',
                         {'seed': int(seed), 'state': 'complete', 'n': 2, 'gate_pass': gate,
                          'ordered_ids_sha256': ordered})
            self.include('/fixture/run/' + base + 'FINAL_IDS.json',
                         {'ids': final, 'n': 2, 'ordered_ids_sha256': ordered, 'fold_sha256': 'a'*64})
            scored = _archive(window_ids_json=np.frombuffer(_compact(final), dtype=np.uint8),
                              offsets=np.array([0, 29, 31]),
                              top1_ade=np.array([12] + [10] * 14 + ([8] if gate else [11]) * 14 + [12, 13]))
            store_name = 'store_' + seed + '.npz'
            self.include('/fixture/run/' + base + store_name, scored)
            listing = [f'{job._sha(self.members["/fixture/run/" + base + leaf])}  {base + leaf}'
                       for leaf in ('FINAL_IDS.json', 'INPUT_STATUS.json', store_name)]
            status[seed] = {'state': 'complete', 'products_sha256': self.include(
                '/fixture/run/' + base + 'SHA256SUMS.txt', ('\n'.join(listing) + '\n').encode())}
        self.include('/fixture/run/run/STATUS.json', {'seeds': status})
        self.plan = job.Plan('d'*64, job.Member('cache-index', cache_path, cache_pin),
                             job.Member('folds', folds_path, folds_pin), tuple(ledgers), '/fixture/run',
                             '/fixture/common/receipt.json', draw_pin, 2)

    def include(self, path, raw):
        obj = raw if type(raw) is bytes else _compact(raw)
        self.members[path] = obj
        return job._sha(obj)

    def authorize(self, member):
        self.allowed.append(member)
        if self.deny and member.role == 'mixed-error-store' and member.seed == job.SEEDS[-1]:
            return None
        return job._sha(self.members[member.path])

    def read(self, path):
        if path in self.reads:
            raise AssertionError('repeat read')
        self.reads.append(path)
        return self.members[path]

    def execute(self):
        return job._run(self.plan, self.authorize, self.read, lambda n: self.matrix)

    def counts(self, prefix):
        return sum('/w/' in p or '/store_' in p for p in self.reads if p.startswith(prefix))


def check(label, actual, expected):
    print(f'{label}: observed={actual!r} expected={expected!r}', flush=True)
    if actual != expected:
        raise AssertionError(label)


def main():
    config = (HERE.parents[3] / 'cl436_formal_presign/issued_20261206/config.json').read_bytes()
    bound = job.bind_issued_config(config)
    check('issued AutoBot roster pinned', (bound.n, tuple(x.index_pin for x in bound.ledgers)),
          (5858, ('a540ac6f084f4ca96a01b39f148b343a2d430fea234e9d567174e7492bb9dba9',
                  'e312c05e1b2de6e4a1e1592887542d2357003989f69e6018c898ab6938b682eb',
                  '377c0ffb857496769b7cd9d25ab4eb2c0deb10ac4451ff3859ffc6a93bdfa616')))
    site = Site()
    out = site.execute()
    check('original gates and holder-to-statistics result', (out['n'], out['greedy']['point']), (1, 4.))
    check('each authorized member read once', (len(site.reads), site.counts('/fixture/')), (26, 6))
    grant_roles = tuple(m.role for m in site.allowed if m.role in ('mixed-error-store', 'label-free-forward'))
    check('independent mixed and forward scopes', grant_roles,
          ('mixed-error-store',)*3 + ('label-free-forward',)*3)

    for site, fault in (
        (Site(refuse_store=True), 'member-admission-mixed-error-store'),
        (Site(wrong_shared_order=True), 'original-draw-alignment'),
    ):
        try:
            site.execute()
        except ValueError as exc:
            check(fault + ' stops before payload', (str(exc), site.counts('/fixture/')), (fault, 0))
        else:
            raise AssertionError(fault)


if __name__ == '__main__':
    main()
