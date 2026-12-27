"""Build the NDPNet T1 entry modules for the p01 reader (research 11, PC, 2026-12-22).  Version r2, in ndp_t1/r2:
the reader pin is the compact identity bda06337... that entry30.version and training30.bind hash (v1 used the
package code.json file digest a7f7d951..., which lacks the final newline).

Copies four named originals into this folder, changing only the reader pins, each replacement asserted to occur
exactly once; accept30.py is copied byte for byte.  bind_pc.py here is written by hand (see its docstring).
Refuses to overwrite an existing output that differs.  Prints every output digest.
  training30.py   <- cl993.../cl1330_ndp_origin/training30.py            READER
  env_link_pc.py  <- cl1330_keyan10/ndp/env_link_pc.py                    READER, reader size 63 -> 65
  entry30/accept30.py <- cl436.../cl1330_ndp_t1_pc/entry30/accept30.py    unchanged
  entry30/entry30.py  <- cl436.../cl1330_ndp_t1_pc/entry30/entry30.py     READER, MODULES digests, size 63 -> 65
"""
import hashlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[2]
OLD_READER = '710656ec98e4f919e961687d5b7f179099fa06933a0c17a1ec05d8943b70014e'
NEW_READER = 'bda06337ac494eb15a91ac16c0151ddd5f5974cc058bdc8e159d6d2bc6ef1dd2'
SRC = dict(
    training30=(T5 / 'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_ndp_origin/training30.py',
                'ab61cbb4df730703bfafe55e75ff4fec27a690ca4aaf3c39f729b5d141e4fccf'),
    env_link_pc=(T5 / 'cl1330_keyan10/ndp/env_link_pc.py',
                 '52560579a22cfe547a935b0b9bf5afa6d2a695318b182f16c57173724e9918ec'),
    accept30=(T5 / 'cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp_t1_pc/entry30/accept30.py',
              'dceb60852eff04090313f82cbc21ce4b03e1e8c0246a77d2e8f2f115f630f65d'),
    entry30=(T5 / 'cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp_t1_pc/entry30/entry30.py',
             '258a333ad537359e865aad5479aa8c2e9dda16bac4ffa21bd7c6065523f13b4d'),
)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def source(name):
    p, h = SRC[name]
    raw = p.read_bytes()
    assert sha(raw) == h, name
    return raw.decode('utf-8')


def swap(text, pairs, name):
    for old, new in pairs:
        assert text.count(old) == 1, (name, old[:40])
        text = text.replace(old, new)
    return text


def write(rel, text):
    dest = HERE / rel
    raw = text.encode('utf-8')
    if dest.exists():
        assert dest.read_bytes() == raw, 'existing output differs: ' + rel
    else:
        dest.parent.mkdir(exist_ok=True)
        with dest.open('xb') as f:
            f.write(raw)
    print(rel, sha(raw))
    return sha(raw)


t30 = write('training30.py', swap(source('training30'), [(OLD_READER, NEW_READER)], 'training30'))
env = write('env_link_pc.py', swap(source('env_link_pc'), [
    (OLD_READER, NEW_READER),
    ("len(json.loads(reader_bytes)) == 63", "len(json.loads(reader_bytes)) == 65")], 'env_link_pc'))
write('entry30/accept30.py', source('accept30'))
bind = sha((HERE / 'bind_pc.py').read_bytes())
write('entry30/entry30.py', swap(source('entry30'), [
    (OLD_READER, NEW_READER),
    ("'training30':'ab61cbb4df730703bfafe55e75ff4fec27a690ca4aaf3c39f729b5d141e4fccf'", "'training30':'%s'" % t30),
    ("'env_link_pc':'52560579a22cfe547a935b0b9bf5afa6d2a695318b182f16c57173724e9918ec'", "'env_link_pc':'%s'" % env),
    ("'bind_pc':'0d7dcbbfd086e5dc56a801b0dfc6f43484869e75e109a92a2bc7530161381d4f'", "'bind_pc':'%s'" % bind),
    ("need(len(code)==63 and", "need(len(code)==65 and")], 'entry30'))
print('bind_pc.py', bind)
