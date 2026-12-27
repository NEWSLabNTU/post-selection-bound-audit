"""Offline design only. No filesystem, authority, execution or acceptance.
Caller supplies the authenticated original full placement (regenerated with the
a01 ticket and original index), and two raw a01 journal byte strings in lane order.
Output is a proposed per-window route, never evidence of content verification.
"""
import hashlib
import json
import re

CARDS = ('GPU-24d17003-cd42-7adc-fa80-2da689e6f151',
         'GPU-911e7491-9515-5b40-860a-2a3e24c60be8')
PREFIX_SHA = ('108cf7ead80024fddef63128ca9ba75273238c4bad438e7422e348606dcc3702',
              '47999da9b9f1df89a0c1b030a12ec43a8df2740b41917f8ecd2d50247216d03b')
WAVE = (20261006, 20261007, 20261008)
WIDTH = 5845

def need(ok):
    if not ok:
        raise ValueError('Hold recovery')

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

def propose(original, journals):
    need(len(original) == 5858 and len(journals) == 2)
    items = tuple(tuple(p) for p in original)
    old = sha(json.dumps([WAVE, items], separators=(',', ':')).encode('ascii'))
    cursor = 0
    for ordinal, (i,k,n,card,d) in enumerate(items):
        need(all(type(x) is int for x in (i,k,n,d)))
        need((ordinal,cursor) == (i,k) and n > 0 and d in (0,1) and card in CARDS)
        cursor += n
    need(cursor == 3299254)
    route = [None] * len(items)
    todo = []
    for lane, card in enumerate(CARDS):
        raw = journals[lane]
        need(type(raw) is bytes and sha(raw) == PREFIX_SHA[lane] and raw.endswith(b'\n'))
        lines = raw[:-1].split(b'\n')
        seq = tuple(p for p in items if p[3] == card)
        need(len(seq) == 2929 and len(lines) == (1580,1469)[lane])
        for p,line in zip(seq[:len(lines)], lines, strict=True):
            digest = json.loads(line)['sha256']
            need(re.fullmatch('[0-9a-f]{64}',digest))
            rec = dict(assignment=old,placement=p,seed=WAVE[1],sha256=digest)
            need(json.dumps(rec, sort_keys=True, separators=(',', ':')).encode('ascii') == line)
            route[p[0]] = ('a01',p,digest)
        missing = seq[len(lines):]
        need(missing[0][0] == (3151,2933)[lane] and missing[0][2] == (1334,2636)[lane])
        need(sum(p[2] for p in missing) == (748811,772240)[lane])
        # The new D1 root is distinct even for an originally D1-bound window.
        suffix = tuple(p[:4]+(1,) for p in missing)
        for p in suffix:
            route[p[0]] = ('new',p,None)
        todo.append(suffix)
    need(all(route) and sum(len(x) for x in todo) == 2809)
    rounded = sum(((p[2]*WIDTH+4095)//4096)*4096 for lane in todo for p in lane)
    need(rounded == 8896417792)
    return tuple(todo), tuple(route)
