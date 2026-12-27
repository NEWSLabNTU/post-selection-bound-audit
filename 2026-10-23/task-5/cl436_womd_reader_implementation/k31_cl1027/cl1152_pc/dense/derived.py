"""CL1152 PC input adapter. No network, labels, scoring, file deployment or release entry.
The caller supplies independently accepted identities and a normalized source index.
Do not trust a payload to supply its own expected hashes.
"""
from dataclasses import dataclass
from pathlib import Path
import hashlib
import json
import math
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'cl1084_g/candidate'))
import reader_r2 as reader
from ledger import FIXED, digest, need, physical, roster

ROW = np.dtype([('ordinal','<u4'),('top','u1'),('xy','<f8',(6,30,2)),('scores','<f8',6)], align=False)
need(ROW.itemsize == 2933, 'layout')
DENSE = reader.MODELS['DenseTNT']
DEST = '/home/thsxw/womd_recv_v1/densetnt'
HISTORY = '74e266244df5e42b5fa10d1b4eca13f2cda39b37f23d7682f9bb2ae2a9609855'


def receive_budget(destination, available):
    """A pure predicate on an observation supplied by the later transfer job."""
    need(str(destination).rstrip('/') == DEST, 'destination')
    need(type(available) is int and available >= 460_000_000_000, 'home free')
    return available - 58_060_271_892


@dataclass(frozen=True)
class Window:
    wid: str
    first: int
    count: int
    key_sha: str
    row_sha: str


@dataclass(frozen=True)
class Binding:
    seed: int
    checkpoint: str
    adapter: str
    actions: str
    source_db: str
    source_bytes: int
    receipt: str
    payload: str
    windows: tuple


def menus(native, cache, history, expected_native, expected_cache, expected_history, *, synthetic):
    """Retain the physical file order. History may be in tar order, never zip the two."""
    for path, pin in ((native,expected_native),(cache,expected_cache),(history,expected_history)):
        need(digest(path) == pin, 'menu binding')
    menu = roster(native,cache)
    if not synthetic:
        need(expected_history == HISTORY and len(menu)==5858 and
             sum(m['actions'] for m in menu.values())==3299254, 'real coverage')
    seen = set()
    with history.open('rb') as f:
        for row in f:
            x = json.loads(row)
            w = x['id']
            need(w in menu and w not in seen, 'history join')
            seen.add(w)
            m = menu[w]
            n, l = len(m['slots'])-1, len(m['outside'])
            h = x['history']
            need(h['slot_ids']==m['slots'] and h['cand_ids']==m['outside'], 'slot order')
            need((x['N'],x['L'],x['eligible_context'])==(n+l,l,l>0), 'history counts')
            need(x['fold']==reader.common.fold_of(w), 'history fold')
            need(math.isfinite(x['speed']) and x['speed']>=0, 'history speed')
            m.update(fold=x['fold'], speed=x['speed'], context=reader.finite(x['context'],(18,)))
    need(seen==set(menu), 'history coverage')
    return menu


def verify_binding(pin, receipt, native_sha, rows, synthetic):
    need(digest(receipt)==pin.receipt, 'source receipt')
    meta=json.loads(receipt.read_bytes())
    expected = dict(FIXED, model='densetnt',seed=pin.seed,checkpoint_sha256=pin.checkpoint,
                    action_table_sha256=native_sha, adapter_sha256=pin.adapter,
                    action_code_sha256=pin.actions, predictions=rows, prediction_sha256=pin.source_db,
                    sqlite_bytes=pin.source_bytes)
    need(meta['rehearsal'] is synthetic and all(meta[k]==v for k,v in expected.items()), 'source identity')


def decode_window(block, win, m, key_digest):
    """Reconstruct CL1084 action tuples and verify ordinals before evaluating any feature."""
    need((win.wid,win.count)==(m['id'],m['actions']) and len(block)==win.count*ROW.itemsize, 'window span')
    actions=list(physical(m))
    need(len(actions)==win.count and key_digest(m,actions)==win.key_sha, 'physical keys')
    a=np.frombuffer(block,ROW)
    need(np.array_equal(a['ordinal'],np.arange(win.first,win.first+win.count)), 'ordinal')
    need(np.isfinite(a['xy']).all() and np.isfinite(a['scores']).all(), 'finite')
    # P2/P6: no sum-to-one test on the six selected full-grid log scores.
    need(np.array_equal(a['scores'].argmax(axis=1),a['top']), 'first maximum')
    need(hashlib.sha256(block).hexdigest()==win.row_sha, 'source window bytes')
    return [(action[0],z['xy'],z['scores'],int(z['top'])) for action,z in zip(actions,a)]


class Derived:
    """One seed. Full acceptance scans before indexed access. The key codec comes from the exporter."""
    def __init__(self, menu, payload, receipt, pin, native_sha, key_digest, *, synthetic):
        self.model = DENSE
        self.pin = pin
        self.key_digest = key_digest
        self.path = payload
        self.menu = menu
        rows = sum(m['actions'] for m in menu.values())
        verify_binding(pin,receipt,native_sha,rows,synthetic)
        need(payload.stat().st_size==rows*ROW.itemsize, 'payload length')
        need(len(pin.windows)==len(menu), 'window count')
        self.index = {}
        self.geometry = {}
        cursor, whole = 0, hashlib.sha256()
        with payload.open('rb') as f:
            for m,win in zip(menu.values(),pin.windows):
                need(win.wid==m['id'] and win.first==cursor and win.count==m['actions'], 'window order')
                b=f.read(ROW.itemsize*win.count)
                whole.update(b)
                a=decode_window(b,win,m,key_digest)
                prepared=reader.prepare_scene(m,a,self.model)
                if m['outside']:
                    self.geometry[win.wid]=prepared[4]
                self.index[win.wid]=win
                cursor+=win.count
            need(cursor==rows and not f.read(1) and whole.hexdigest()==pin.payload, 'payload hash')

    def window(self,wid):
        win=self.index[wid]
        with self.path.open('rb') as f:
            f.seek(ROW.itemsize*win.first)
            block=f.read(ROW.itemsize*win.count)
        return decode_window(block,win,self.menu[wid],self.key_digest)

    def prepare(self,wid):
        return reader.prepare_scene(self.menu[wid],self.window(wid),self.model)

    def replacement6(self,wid):
        _,origin,rot,_,_=self.prepare(wid)
        # Same lazy consumer layout as CL1114 swap_paths. Never flatten modes into time.
        return np.asarray([(p-origin)@rot for k,p,_,_ in self.window(wid)
                           if k[0]=='R']).reshape(-1,6,30,2)


def bind_three(menu, by_seed, native_sha, key_digest, *, synthetic):
    seeds=tuple(reader.common.SEEDS)
    need(set(by_seed)==set(seeds), 'three seeds')
    pins=[by_seed[s][2] for s in seeds]
    need(tuple(b.seed for b in pins)==seeds and len({b.checkpoint for b in pins})==3, 'seed identity')
    return {s:Derived(menu,*by_seed[s],native_sha,key_digest,synthetic=synthetic) for s in seeds}
