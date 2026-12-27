"""Dormant DenseTNT T1 provider for the original isolated 241 registrar only.
No CLI, locator discovery, signing, independent reservation, output or retry.
"""
import hashlib
import json
import os
import pickle
import re
import resource
import socket
import stat
import sys
import threading
import time
from contextlib import contextmanager
from pathlib import Path

import numpy as np

SEEDS = (20261006, 20261007, 20261008)
ROOT = '/mnt/evo/thsxw/womd_eval/formal_v1/converted'
LOCATOR_FILE = '/home/thsxw/cl436_womd_reader/formal_dev35_evo20/bindings/RELEASE.json'
MENU_FILE = '/mnt/evo/thsxw/cl1137_reader_real_inputs/inputs/windows.jsonl'
CACHE_FILE = '/mnt/evo/thsxw/cl1137_reader_real_inputs/inputs/indexes/cache/WINDOWS.jsonl'
RELEASE = '6477f2e2a488012f1b903c19820f81a4f8c277b2538e10da66bfc8ec9e607588'
INDEX = '7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90'
CACHE = 'cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f'
E9 = 'cef56dcfca4b2cdb87f7f48fe9f0e114656d6c158dec2c9d07009462ed62125c'
LAYOUT = 'ea4f5f1e14291dccf41b8d206fd934777de1f31942ae75ffcda9f7577747db1d'


def need(ok):
    if not ok:
        raise RuntimeError('DenseTNT T1 source HOLD')


def sha(b):
    return hashlib.sha256(b).hexdigest()


def ident(x):
    return sha(json.dumps(x, ensure_ascii=False, sort_keys=True, allow_nan=False).encode())


def source_pin(cfg, seed):
    """Commitment for grant.sources. No locator values or outcome reads."""
    need(cfg['model'] == 'DenseTNT' and cfg['scope'] == 'T1' and seed in SEEDS)
    need(cfg['roster'] == INDEX and cfg['cache_sha'] == CACHE)
    return ident(dict(model='DenseTNT', scope='T1', seed=seed, activation=cfg['source'],
                      order=cfg['order_sha'], folds=cfg['folds'], native=INDEX, cache=CACHE,
                      release=RELEASE, root=ROOT, field='SDC state.position world xy metres',
                      anchor=20, frames=[21,51], validity='all30', population=5858))


def unique(pairs):
    x = dict(pairs)
    need(len(x) == len(pairs))
    return x


def plan(cfg, release, native, cache):
    # Parent supplies authorized original bytes. Parse the locator member only.
    need(all(type(b) is bytes and sha(b) == h for b,h in
             ((release,RELEASE),(native,INDEX),(cache,CACHE))))
    text = release.decode('utf8')
    token, = re.finditer(r'"locators"\s*:\s*\{',text)
    loc,_ = json.JSONDecoder(object_pairs_hook=unique).raw_decode(text,token.end()-1)
    need(type(loc) is dict and len(loc) == 5867)
    rows = {}
    for line in native.splitlines():
        r = json.loads(line,object_pairs_hook=unique)
        sid = r['window_id']
        need(sid == r['scenario_id'] and sid not in rows and r['anchor'] == 20)
        need(type(r['sdc_id']) is int and r['sdc_id'] == r['roster'][0])
        rows[sid] = (str(r['sdc_id']),tuple(r['pose']))
    seq, seen, indices, paths = [], set(), set(), set()
    lex = {w:i for i,w in enumerate(sorted(rows,key=lambda x:x.encode('utf8')))}
    for line in cache.splitlines():
        c = json.loads(line,object_pairs_hook=unique)
        sid,i = c['window_id'],c['superset_index']
        need(c['scenario_id'] == sid and sid not in seen and c['status'] == 'cached')
        need(type(i) is int and 0 <= i < 5867 and i not in indices)
        ego,pose = rows[sid]
        v = loc[sid]
        need(v['scenario_id'] == sid and str(v['sdc_id']) == ego)
        p,h = Path(v['path']),v['sha256']
        need(p.parent.parent == Path(ROOT) and p.suffix == '.pkl' and str(p) == v['path'])
        need(p not in paths and re.fullmatch('[0-9a-f]{64}',h) and int(h,16))
        seen.add(sid)
        paths.add(p)
        indices.add(i)
        seq.append((i,sid,ego,pose,p,h))
    need(len(rows) == len(seq) == 5858 and seen == set(rows))
    seq.sort(key=lambda v:v[0])
    need(ident([[i[1],i[0],lex[i[1]]] for i in seq]) == cfg['order_sha'])
    need(ident([[v[1],int(sha(('womd-fold-v1|'+v[1]).encode()),16)%5]
                for v in seq]) == cfg['folds'])
    return tuple(seq)


def stamp(a):
    return a.st_dev,a.st_ino,a.st_size,a.st_ctime_ns,a.st_mtime_ns


def bound_bytes(p,h):
    need(p.resolve(strict=True) == p)
    flags = os.O_RDONLY | os.O_CLOEXEC | os.O_NOFOLLOW | os.O_NONBLOCK
    with os.fdopen(os.open(p,flags),'rb') as f:
        a = os.fstat(f.fileno())
        need(stat.S_ISREG(a.st_mode) and a.st_size > 0)
        data = f.read()
        need(len(data) == a.st_size and stamp(a) == stamp(os.fstat(f.fileno())) == stamp(p.lstat()))
    # Only the individually authenticated original converted scene is deserialized.
    need(sha(data) == h)
    return data


def read_world(rec):
    _,sid,ego,pose,p,h = rec
    scene = pickle.loads(bound_bytes(p,h))
    need(scene['id'] == sid and str(scene['metadata']['sdc_id']) == ego)
    track = scene['tracks'][ego]
    need(str(track['metadata']['object_id']) == ego)
    state = track['state']
    bits = np.asarray(state['valid'])
    if bits.ndim == 2 and bits.shape[1] == 1:
        bits = bits[:,0]
    need(bits.ndim == 1 and len(bits) >= 51 and bits.dtype.kind in 'biuf')
    need(bits[20] == 1 and np.isin(bits[21:51],(0,1)).all())
    valid = bits[21:51].astype(np.bool_,copy=True)
    xy = state['position']
    xy0 = np.asarray(xy[20])[:2]
    angle = np.asarray(state['heading'][20]).reshape(-1)
    need(xy0.dtype.kind == angle.dtype.kind == 'f' and angle.size == 1)
    # Identity check in converter storage precision only. No fitted frame,
    # tolerance, coordinate replacement or fallback to a different source.
    need(np.isfinite(pose).all() and np.array_equal(xy0,np.asarray(pose[:2],dtype=xy0.dtype)))
    need(angle[0] == np.asarray(pose[2],dtype=angle.dtype))
    y = None
    if valid.all():
        y = np.array(xy[21:51,:2],dtype=np.float64,copy=True)
        need(y.shape == (30,2) and np.isfinite(y).all())
    return valid,y


class Source:
    scope = 'T1'

    def __init__(self,grant,authenticated_pin,cfg,fd):
        # Trusted parent verifies the separate T1 ruling, code and exact grant
        # before construction. The metadata capability is retained unopened.
        self.g,self.pin,self.cfg,self.fd = grant,authenticated_pin,cfg,fd
        self.pid,self.thread = os.getpid(),threading.get_ident()
        self.rows = None
        self.phase,self.index = 'idle',0
        self.guard = threading.Lock()
        self.check()
        need(grant['ruling'] == cfg['clearance'] != E9 and grant['layout'] == LAYOUT)
        need(grant['K6_decision'] == 'accepted' and grant['K6_groups'] == 107)
        need(grant['accepted_K6'] == cfg['positive_control'] and grant['private_scope'] == 'T1')
        need(grant['scope'] == 'T1' and grant['model'] == 'DenseTNT' and grant['seeds'] == list(SEEDS))
        need(grant['sources'] == {str(s):source_pin(cfg,s) for s in SEEDS})
        need(cfg['native'] == MENU_FILE and cfg['cache'] == CACHE_FILE)

    def check(self):
        need(os.getpid() == self.pid and threading.get_ident() == self.thread)
        need(socket.gethostname() == 'newslab-server-241' and os.getuid() == os.geteuid() == 1000090)
        need(sys.flags.isolated and sys.dont_write_bytecode and __debug__)
        need(resource.getrlimit(resource.RLIMIT_CORE)[0] == 0)
        need(ident(self.g) == self.pin and ident(self.cfg) == self.g['configuration'])
        need(self.g['not_before_ns'] <= time.time_ns() < self.g['expires_ns'])
        a = os.fstat(self.fd)
        need(stat.S_ISDIR(a.st_mode) and a.st_uid == os.getuid() and stat.S_IMODE(a.st_mode) == 0o700)
        need([a.st_dev,a.st_ino] == self.g['journal'])

    def committed(self,name):
        # Same administrative journal as Registrar.commit. No other attempt.
        flags = os.O_RDONLY | os.O_NOFOLLOW | os.O_CLOEXEC | os.O_NONBLOCK
        with os.fdopen(os.open(name,flags,dir_fd=self.fd),'rb') as f:
            a = os.fstat(f.fileno())
            need(stat.S_ISREG(a.st_mode) and a.st_nlink == 1 and 0 < a.st_size <= 65536)
            need(a.st_uid == os.getuid() and stat.S_IMODE(a.st_mode) == 0o600)
            raw = f.read()
            need(stamp(os.fstat(f.fileno())) == stamp(a) and len(raw) == a.st_size)
        done = os.stat(name+'.done',dir_fd=self.fd,follow_symlinks=False)
        need(stat.S_ISDIR(done.st_mode) and done.st_uid == os.getuid() and stat.S_IMODE(done.st_mode) == 0o700)
        v = json.loads(raw,object_pairs_hook=unique)
        need(ident(v) == sha(raw) and v['stage'] == name and v['attempt'] == self.g['attempt'])
        need(v['grant'] == self.pin and v['config'] == self.g['configuration'])
        return v,sha(raw)

    @contextmanager
    def reserve(self,pin,seed,scope):
        need(self.guard.acquire(blocking=False))
        try:
            self.check()
            need(self.phase == 'idle' and self.index < 3 and seed == SEEDS[self.index])
            need(scope == self.scope and pin == self.g['configuration'])
            self.phase = 'locked'
            prev = 'reader' if self.index == 0 else 'closed-'+str(SEEDS[self.index-1])
            reserve,rh = self.committed('reserve-'+str(seed))
            h = self.g['sources'][str(seed)]
            need(reserve['previous'] == self.committed(prev)[1] and reserve['body'] == h)
            if self.index == 0:
                try:
                    self.rows = plan(self.cfg, bound_bytes(Path(LOCATOR_FILE),RELEASE),
                                     bound_bytes(Path(MENU_FILE),INDEX),bound_bytes(Path(CACHE_FILE),CACHE))
                except Exception:
                    raise RuntimeError('DenseTNT T1 metadata HOLD') from None
            owner = self
            offset = 0
            class Stream:
                source_sha256 = h
                def read(self,s,w):
                    nonlocal offset
                    need(owner.phase == 'reading')
                    owner.phase = 'locked'
                    need(owner.pid == os.getpid() and owner.thread == threading.get_ident())
                    need(time.time_ns() < owner.g['expires_ns'] and s == seed and offset < 5858)
                    rec = owner.rows[offset]
                    need(rec[1] == w)
                    try:
                        valid,y = read_world(rec)
                    except Exception:
                        raise RuntimeError('DenseTNT T1 source HOLD') from None
                    need(time.time_ns() < owner.g['expires_ns'])
                    offset += 1
                    owner.phase = 'reading'
                    return s,w,valid,y
            self.phase = 'reading'
            yield Stream()
            need(self.phase == 'reading' and offset == 5858)
            self.phase = 'locked'
            self.check()
            accepted,_ = self.committed('accepted-'+str(seed))
            need(accepted['previous'] == rh)
            self.index += 1
            self.phase = 'idle' if self.index < 3 else 'complete'
            if self.phase == 'complete':
                self.rows = None
        except BaseException:
            self.phase,self.rows = 'locked',None
            raise
        finally:
            self.guard.release()
