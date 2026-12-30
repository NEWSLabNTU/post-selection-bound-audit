"""30I Q08, local change to pre-authorized ordinary source bytes only.
Apply at build time after the two bill/parent locks, before sealing dependent
hashes. Never import this helper in the worker or modify the live environment.
"""
from hashlib import sha256

PAIR = (b'OPENBLAS_MAIN_FREE', b'GOTOBLAS_MAIN_FREE')
THREADS = (b'OMP_NUM_THREADS', b'OPENBLAS_NUM_THREADS', b'MKL_NUM_THREADS',
           b'NUMEXPR_NUM_THREADS', b'BLIS_NUM_THREADS', b'VECLIB_MAXIMUM_THREADS')
SERVICE_IN = '6ce7abc262e9c66b5b2883931a6d3bf862ad30be4dc1351ae7e659710f9170d6'
GUARD = b"os.environ.get('OPENBLAS_MAIN_FREE')=='1' and os.environ.get('GOTOBLAS_MAIN_FREE')=='1'"


def _only(source, before, after):
    if type(source) is not bytes or source.count(before) != 1:
        raise ValueError('layout')
    return source.replace(before, after, 1)


def launcher(source):
    head = [l for l in source.splitlines() if l.startswith(b'/usr/bin/env -i ')]
    if len(head) != 1 or any(k in head[0] for k in PAIR):
        raise ValueError('launcher')
    words = head[0].split(b' /usr/bin/taskset ', 1)[0].split()
    if any([v for v in words if v.startswith(k+b'=')] != [k+b'=1'] for k in THREADS):
        raise ValueError('threads')
    par = b' /usr/bin/taskset '
    return _only(source, par, b' OPENBLAS_MAIN_FREE=1 GOTOBLAS_MAIN_FREE=1'+par)


def foreground(source):
    if any(k in source for k in PAIR):
        raise ValueError('foreground')
    p = b"    need(not set(os.environ)-S.ALLOWED_ENV and not os.environ['CUDA_VISIBLE_DEVICES'],'env')"
    return _only(source, p, p+b"\n    need("+GUARD+b",'env')")


def service(source):
    if type(source) is not bytes or sha256(source).hexdigest() != SERVICE_IN:
        raise ValueError('service-origin')
    lead = b"ALLOWED_ENV=frozenset(("
    source = _only(source, lead, lead+b"'OPENBLAS_MAIN_FREE','GOTOBLAS_MAIN_FREE',")
    at = b'                     and not set(os.environ)-ALLOWED_ENV)'
    source = _only(source, at, b'                     and '+GUARD+b'\n'+at)
    spawn = b'                    and set(env)==set(os.environ)|extra and'
    again = GUARD.replace(b'os.environ.', b'env.')
    return _only(source, spawn, b'                    and '+again+b'\n'+spawn)


def issue(source, service_input):
    """Only refresh one embedded commitment in a pinned side or issuer module."""
    if sha256(source).hexdigest() not in {
        '255aaa877884be43b78ae7358b7badf0e73c457530c7b2779528953de9fe4b4a',
        'bfffc52654281577b1bddfb1673b0acb6d84e9a781c99df15394bda465dd5c78',
    }:
        raise ValueError('issuer-origin')
    return _only(source, SERVICE_IN.encode(), sha256(service(service_input)).hexdigest().encode())
