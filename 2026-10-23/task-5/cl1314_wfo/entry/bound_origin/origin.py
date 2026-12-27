"""CL1307 source draft. Import from a reviewed supervisor with the CL1306
wayformer package on the pinned path. No CLI, grant, device selection or fallback.
The supervisor owns admission, immutable inputs, actual process evidence,
durable counts, stderr isolation and custody. It must bind code before import.
"""
from contextlib import contextmanager
from pathlib import Path
import json
import os
import stat
import sys

from wayformer import site, order, sources
from wayformer.binding import need, PINS, SEEDS
from wayformer.facts import ORIGINS
from wayformer.order_origin import SOURCE

T = Path('/tmp3/thsxw_wf/womd_v1')
DEST = T / 'wft_cl1306_a01'
O = Path('/home/thsxw/WF_O_CL1306')
T_PY = '/home/thsxw/cl464/venv310/bin/python'
O_PY = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
MIG = 'MIG-1f985427-c4d5-5325-8248-9d6294931ce8'
V2 = '7ae5385b62eda772748e4eb21315edbbf546c1d257528d4b4f779187fbe2c350'
BASIS = 'a240c5bc3144407f9cf1191be371ec1e6b180c1252549a70a2ee2315f58f6bb1'
P10 = 'af3329b4cd46d9c7c28f085c148038bd02afc9784a3d61314d9884af06530cb8'
ROOT_RECORD = T / 'receipts/root_record/ROOT_RECORD_WOMD_LZF_v2.json'
ACCEPTANCE = ROOT_RECORD.with_name('ACCEPTANCE_BASIS_v2.txt')
CODE = {
    'cl254_core': 'e1457b229ba90e058362e79421c04207270e4c36fcec9d8fe7c874f270171ec0',
    'cl240_core': '00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40',
    'cl243_core': '5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8',
    'cl244_core': '97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c',
    'cl247_core': '4234d407a9d2a1a5632e5a5c21efb92f440e7ce5d563216a3a700adf1b65a4db',
    'cl131.cache_build': 'b3d4303c8f57c7b467283f7b3149245a39c7f2c73a8e4b090ee4c789e5475aa3',
    'ref_xy30': 'e5e30cf44a05cec987a11a800134f5578d23ff79d4e648e344c68ca64d3b7393',
    'wfledger.adapter': '21667517778d004a03a2e67f6e2786f31e92441c798369b063903fa6b03b5e6a',
    'wfledger.history': '14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f',
    'wfledger.ledger': '8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a',
    'wfledger.storage': '3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65',
    'wfledger': '1f9523a29713d72c57c91355d1159d03ef577a22f7d5c60e8f1768f27ad50782',
}


def loaded(module, name):
    # Additional check on the actual import. Never authorizes loading unverified code.
    need(sys.modules[name] is module and module.__name__ == name)
    need(sources.digest(Path(module.__file__).read_bytes()) == CODE[name])


def model_code(owner, stage):
    R, A = owner.verified_p6_code(stage)
    loaded(R, 'ref_xy30')
    loaded(A, 'wfledger.adapter')
    for name in ('wfledger', 'wfledger.history', 'wfledger.storage'):
        loaded(sys.modules[name], name)
    return R, A


def runtime(python):
    need(sys.executable == python and sys.dont_write_bytecode)
    need(os.environ.get('CUBLAS_WORKSPACE_CONFIG') == ':4096:8')
    need(not any(n == 'unitraj' or n.startswith('unitraj.') for n in sys.modules))


class TrainParent:
    """Only the real outer owner can attest current read-only identity or reserve a run."""
    def __init__(self, owner):
        self.owner = owner
        self.pos = 0
        self.claimed = self.written = False

    def __getattr__(self, name):
        return getattr(self.owner, name)

    def claim_one_training_session(self, seeds, shards, repeat200):
        need(not self.claimed and seeds == SEEDS and repeat200 is True)
        runtime(T_PY)
        need(os.environ.get('CUDA_VISIBLE_DEVICES') == MIG)
        need(self.owner.claim_one_training_session(seeds, shards, repeat200=True) is True)
        self.claimed = True
        # Administrative copies may be supplied by the signed package.
        self.root_tsv = self.owner.root_tsv
        self.config_bytes = {s: Path(ORIGINS[s]['config']).read_bytes() for s in seeds}
        for s, raw in self.config_bytes.items():
            f = sources.fixed(raw, PINS[s]['config'])['fields']
            need(f['interpreter_path']['value'] == T_PY and f['seed']['value'] == s)
            need(f['unitraj_root']['value'] == ORIGINS[s]['source'])
            need(f['frozen_root_record']['value'] == dict(path=str(ROOT_RECORD), sha256=V2))
        doc = sources.fixed(self.owner.root_record_bytes, V2)
        need(sources.digest(self.owner.acceptance_basis_bytes) == BASIS)
        need(doc['sources']['p10_receipt_sha256'] == P10 and doc['total_h_count'] == 486484)
        self.roots = doc['roots']
        need(len(self.roots) == 100)
        return True

    def pinned_cl254_modules(self):
        need(self.claimed)
        K, CB, P, C = self.owner.pinned_cl254_modules()
        need(K.P is P and K.C is C)
        for m, key in ((K, 'cl254_core'), (CB, 'cl131.cache_build'), (P, 'cl243_core'),
                       (C, 'cl240_core'), (K.Q, 'cl244_core'), (K.Z, 'cl247_core')):
            loaded(m, key)
        return K, CB, P, C

    def verified_p6_code(self, stage):
        need(self.claimed and stage == 'TRAIN')
        return model_code(self.owner, stage)

    def manifest(self, seed):
        need(self.claimed and seed in SEEDS)
        raw = self.owner.manifest(seed)
        spec = ORIGINS[seed]
        m = sources.fixed(raw, spec['sha'])
        files = {r['source']: r['sha256'] for r in m['files']}
        need(files[spec['model']] == PINS[seed]['checkpoint'])
        need(files[spec['config']] == PINS[seed]['config'])
        return raw

    def accepted_lzf(self, i, row):
        need(self.claimed and i == self.pos and i < 100)
        r = self.roots[i]
        need(r['acceptance'] == dict(state='ACCEPTED', basis=dict(path=str(ACCEPTANCE), sha256=BASIS)))
        need(r['h5_name'] == '0.h5' and r['h_count'] == int(row['h_count']))
        need(all(r[k] == row[k] for k in ('root_id', 'artifact_sha256', 'h5_dir')))
        h5 = Path(r['h5_dir']) / r['h5_name']
        ids = T / 'converted' / r['root_id'].removeprefix('training-') / 'raw_identity.jsonl'
        need(str(ids) == row['identity_path'])
        # The historical P8/P9 multiset proof applies only to the immutable P10 artifact.
        # Require the owner's current binding for the duration of use, not a copied TSV value.
        need(self.owner.attest_readonly_pair(i, str(h5), r['artifact_sha256'],
                                             str(ids), row['identity_original_sha256']) is True)
        self.pos += 1
        return dict(root_id=r['root_id'], h5=r['artifact_sha256'],
                    records=r['h_count'], multiplicity_checked=True)

    @contextmanager
    def single_private_output(self):
        need(self.pos == 100 and not self.written)
        self.written = True
        # Parent creates the approved fresh directory exclusively and retains custody.
        with self.owner.single_private_output() as fd:
            st = os.fstat(fd)
            need(stat.S_ISDIR(st.st_mode) and stat.S_IMODE(st.st_mode) == 0o700)
            need(st.st_uid == os.geteuid() and DEST.resolve(strict=True) == DEST)
            need(os.path.samestat(st, DEST.lstat()) and not os.listdir(fd))
            yield fd
            names = {'RECORDS.npz', 'GATE_VALUES.json', 'SEALED_SHA256SUMS.txt'}
            need(set(os.listdir(fd)) == names)
            for name in names:
                f = os.stat(name, dir_fd=fd, follow_symlinks=False)
                need(stat.S_ISREG(f.st_mode) and f.st_nlink == 1 and f.st_uid == st.st_uid)
                need(stat.S_IMODE(f.st_mode) == 0o600)


def private(owner):
    # Same site.Bound and guarded path as site.private, with the revised select().
    # Cover early failures and native diagnostic suppression at the outer supervisor too.
    try:
        from . import train_private_r2
        bound = site.Bound(TrainParent(owner), 'TRAIN')
    except BaseException:
        try:
            owner.lock_incomplete()
        finally:
            raise SystemExit(41) from None
    return train_private_r2.guarded(bound)


class OrderBound(site.Bound):
    """One fresh interpreter per seed. Never call R.landing on unrelated P6 files."""
    def pinned_adapter_factory(self, stage, seed):
        need(stage == self.job == 'ORDER' and seed in SEEDS and not self.used)
        self.used.add(seed)
        R, A = model_code(self.parent, stage)
        spec, pin = SOURCE[seed], PINS[seed]
        landing = Path(spec['landing'])
        manifest = sources.fixed((landing / 'MANIFEST.json').read_bytes(), ORIGINS[seed]['sha'])
        need(manifest['seed'] == seed)
        rows = {r['name']: r['sha256'] for r in manifest['files']}
        src = {k: v for k, v in rows.items() if k.startswith('source/')}
        need(sources.digest(json.dumps(src, sort_keys=True).encode()) == pin['source'])
        files = landing / 'files'
        for key in ('config', 'checkpoint'):
            need(rows[spec[key]] == pin[key])
        for name in (*src, spec['config']):
            need(R.sha_file(files / name) == rows[name])
        # binding.bound delegates the checkpoint digest check before deserialization to A.
        return A, R.model_factory(files, src), files / spec['checkpoint'], 'cuda:0'

    def _open(self, job, seed, seal):
        need(job == self.job == 'ORDER' and seed in SEEDS and seal == PINS[seed]['F_seal'])
        # The parent checks durable seed order before opening the originals.
        need(self.parent.check_seed_order(job, seed) is True)
        spec = SOURCE[seed]
        header = sources.fixed((Path(ORIGINS[seed]['F']) / 'HEADER.json').read_bytes(), spec['header'])
        need(header['seed'] == seed and header['params_sha256'] == spec['params'])
        H, A, L, path, h = self.parent.accepted_cache_and_code(job, seed)
        loaded(H, 'wfledger.history')
        loaded(A, 'wfledger.adapter')
        loaded(L, 'wfledger.ledger')
        H, A, ledger, windows = sources.order_sources(H, A, L, seed, Path(path), h)
        need(header['ledger_index_sha256'] == ledger.sha256 and header['model'] == ledger.header['model'])
        need(header['action_cache_index_sha256'] == h)
        return H, A, ledger, windows

    def order_destination_checked(self, seed):
        path, header = self.parent.order_destination(seed)
        need(Path(path) == O / str(seed) and O.resolve(strict=True) == O)
        need(header['seed'] == seed and header['pins'] == PINS[seed])
        return path, header

    def fresh_order_output(self, seed):
        from contextlib import nullcontext
        need(self.job == 'ORDER' and seed in self.used)
        return nullcontext(site.archive.Writer(*self.order_destination_checked(seed)))


def produce_one(owner, seed):
    """Outer launcher serializes 06, 07, 08. Require previous commit AND clean exit.
    No automatic retry. Independent reread stays in separately authorized site.verify.
    """
    bound = OrderBound(owner, 'ORDER')
    need(seed in SEEDS)
    runtime(O_PY)
    result = order.order(bound, seed)
    need(owner.commit_order(seed, result) is True)
    return owner.exit_receipt()
