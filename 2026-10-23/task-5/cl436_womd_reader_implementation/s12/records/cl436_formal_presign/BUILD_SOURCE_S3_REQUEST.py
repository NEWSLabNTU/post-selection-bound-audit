"""Prepare a foreground request carrying pinned code and a metadata-only S2 plan."""

import base64
import gzip
import hashlib
import json
from pathlib import Path, PurePosixPath


HERE = Path(__file__).resolve().parent
S1_SHA = 'b09125ae8f819b6aea0601c2107fd39fb5fbe83161399d90f77dd55e72815d53'
S2_SHA = 'c4dae83fa071ec0c95185662388f0ae9057d624f720c5a28ef18e4a563e34078'
SCRIPT_SHA = '7a2ea553a686f67c41452ba3ff40c02a5765a2bcb3573d5558259792f574184d'
ROOT = PurePosixPath('/mnt/evo/thsxw/womd_eval/formal_v1/converted')


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def bound(path, digest):
    raw = path.read_bytes()
    if sha(raw) != digest:
        raise ValueError(f'{path.name} SHA-256 differs')
    return raw


def put(name, raw):
    with (HERE/name).open('xb') as f:
        f.write(raw)
    return sha(raw)


def main():
    source = bound(HERE/'SOURCE_S3_HASH_R2.py', SCRIPT_SHA)
    s1 = json.loads(bound(HERE/'SOURCE_S1_METADATA_241.json', S1_SHA))
    s2 = json.loads(bound(HERE/'SOURCE_S2_STAT_241.json', S2_SHA))
    locators, stats = s1['locators_without_sha256'], s2['source_stats']
    if not (s2['s1_sha256'] == S1_SHA and s1['root'] == str(ROOT) and len(stats) == len(locators) == 5867
            and locators.keys() == stats.keys()):
        raise ValueError('S1/S2 exact coverage or binding differs')
    files = {sid: {'path':row['path'],'stat':stats[sid]} for sid,row in locators.items()}
    if len({row['path'] for row in files.values()}) != 5867 or any(
            PurePosixPath(v['path']).parent.parent != ROOT or PurePosixPath(v['path']).suffix != '.pkl'
            for v in files.values()):
        raise ValueError('path scope differs')
    plan = {'root':str(ROOT),'fields':s2['fields'],'s1_sha256':S1_SHA,'s2_sha256':S2_SHA,'files':files}
    raw = (json.dumps(plan,sort_keys=True,separators=(',',':'))+'\n').encode()
    plan_sha = put('S3_READ_SET_241.json',raw)
    payload = base64.b64encode(gzip.compress(raw,mtime=0)).decode()
    bootstrap = '\n'.join([
        'import base64, gzip, hashlib, io, sys',
        f'source = {source.decode("utf-8")!r}.encode("utf-8")',
        f'plan = gzip.decompress(base64.b64decode({payload!r}, validate=True))',
        f'assert hashlib.sha256(source).hexdigest() == {SCRIPT_SHA!r}',
        f'assert hashlib.sha256(plan).hexdigest() == {plan_sha!r}',
        f'sys.argv = ["SOURCE_S3_HASH_R2.py", {plan_sha!r}]',
        'sys.stdin = io.TextIOWrapper(io.BytesIO(plan),encoding="utf-8")',
        'exec(compile(source,sys.argv[0],"exec"),{"__name__":"__main__","__file__":sys.argv[0]})',
    ])
    compile(bootstrap,'S3_REQUEST_241.sh','exec')
    request = ('set -eu\n/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python '
               "-I -B - <<'PY'\n" + bootstrap + '\nPY\n').encode()
    request_sha = put('S3_REQUEST_241.sh',request)
    print(json.dumps({'plan_sha256':plan_sha,'request_sha256':request_sha,'script_sha256':SCRIPT_SHA,
                      'files':len(files)},sort_keys=True))


if __name__ == '__main__':
    main()
