"""Offline and embedded check of observed software records. No I/O."""
import hashlib
import json


def need(ok, name):
    if not ok:
        raise ValueError(name)


def canon(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True, allow_nan=False,
                       separators=(',', ':'))+'\n').encode('ascii')


def hx(data):
    return hashlib.sha256(data).hexdigest()


def selected(contract, names):
    need(type(names) is list and all(type(n) is str for n in names), 'names')
    need(names == sorted(set(names)), 'ordering')
    need(set(contract['required']) <= set(names), 'required')
    need(set(names) <= set(contract['available']), 'unlisted')
    return {n: contract['available'][n] for n in names}


def attest(c, observed):
    names = sorted(observed['native'])
    rows = selected(c, names)
    need(observed['entry'] == c['entry'], 'entry')
    need(observed['native'] == rows, 'extension')
    need(observed['version'] == c['version'], 'version')
    need(observed['api'] == c['api'], 'api')
    need(observed['exe'] == c['exe'] and observed['host'] == c['host'], 'host/exe')
    need(set(observed) == {'entry','native','version','api','exe','host'}, 'unexpected')
    return canon(dict(kind='P06_H5PY_LOAD_30F', contract=hx(canon(c)),
                      observed=hx(canon(observed)), loaded=names, authorization=False))


def expected(c, names):
    return attest(c, {**{k:c[k] for k in ('entry','version','api','exe','host')},
                      'native':selected(c,names)})
