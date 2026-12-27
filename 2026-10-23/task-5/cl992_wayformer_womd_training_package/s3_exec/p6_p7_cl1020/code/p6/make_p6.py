"""P6 on the PC: build the manifest and the 142 script; after the 142 call, check the tar and build the 241 scripts.
  manifest SEED CONFIG CONFIG_SHA APP_SHA CKPT_NAME CKPT_SHA CKPT_BYTES OUT_DIR
  chunks   OUT_DIR TAR_FILE LABEL [CHUNK_BYTES]   (the 241 root is fixed: Git Bash rewrites path arguments)
Every digest of a code file comes from the seed's own formal config (bound_source_sha256, entry_code_sha256)."""
import hashlib
import io
import json
import sys
import tarfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
WOMD = '/tmp3/thsxw_wf/womd_v1'
UNITRAJ = '/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch'
ENTRY = '/home/thsxw/wf_train/entry'
ROOT_241 = '/mnt/evo/thsxw/womd_eval/wf_p6_cl1020'
PY241 = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'


def sha(data):
    return hashlib.sha256(data).hexdigest()


def new(path, data):
    with Path(path).open('xb') as handle:
        handle.write(data)
    print('%s  %d  %s' % (sha(data), len(data), path))


def manifest(seed, config, config_sha, app_sha, ckpt, ckpt_sha, ckpt_bytes, out):
    raw = Path(config).read_bytes()
    if sha(raw) != config_sha:
        raise SystemExit('REFUSED config digest differs')
    doc = json.loads(raw)
    doc = doc['fields']
    run = 'womd-s%s-v1' % seed
    if doc['run_identity']['value'] != run or doc['seed']['value'] != int(seed) or doc['max_epochs']['value'] != 150:
        raise SystemExit('REFUSED config is not the formal config of this seed')
    if not ckpt.startswith('epoch=150-'):
        raise SystemExit('REFUSED only the terminal checkpoint is moved')
    rows = [dict(name='checkpoint/' + ckpt, source='%s/train/%s/checkpoints/%s' % (WOMD, run, ckpt),
                 sha256=ckpt_sha, bytes=int(ckpt_bytes)),
            dict(name='configs/%s-application-corrected.json' % run, sha256=config_sha,
                 source='%s/configs/%s-application-corrected.json' % (WOMD, run)),
            dict(name='configs/application_%s.json' % run, sha256=app_sha,
                 source='%s/configs/application_%s.json' % (WOMD, run))]
    rows += [dict(name='source/' + k, source=UNITRAJ + '/' + k, sha256=v)
             for k, v in sorted(doc['bound_source_sha256']['value'].items())]
    rows += [dict(name='entry/' + k, source=ENTRY + '/' + k, sha256=v)
             for k, v in sorted(doc['entry_code_sha256']['value'].items())]
    out = Path(out)
    out.mkdir(parents=True)
    raw = json.dumps(dict(seed=int(seed), files=rows), indent=1, sort_keys=True).encode()
    new(out / 'MANIFEST.json', raw)
    body = ('MANIFEST_JSON = %r\n' % raw.decode()).encode() + (HERE / 'emit.py').read_bytes()
    script = ("# P6 step 1 on 142: read-only; the tar goes to stdout, messages to stderr\nset -u\nnvidia-smi >&2\n"
              "date '+%F %T %z' >&2\nnice -n 19 /usr/bin/python3 -I -S -B -c \"import sys; "
              "exec(compile(bytes.fromhex('" + body.hex() + "'), 'emit.py', 'exec'))\"\necho \"EMIT_RC $?\" >&2\n")
    new(out / 'emit_142.sh', script.encode())


def check_tar(raw, doc):
    want = [(row['name'], row['sha256']) for row in doc['files']]
    with tarfile.open(fileobj=io.BytesIO(raw)) as tar:
        got = [(m.name, sha(tar.extractfile(m).read())) for m in tar.getmembers()]
    if got != want:
        raise SystemExit('REFUSED tar received on the PC differs from the manifest')


def chunks(out, tar_file, label, size='33554432'):
    out, size, root = Path(out), int(size), ROOT_241
    man = (out / 'MANIFEST.json').read_bytes()
    raw = Path(tar_file).read_bytes()
    check_tar(raw, json.loads(man))
    print('PC_CHECK_PASS files=%d tar_bytes=%d tar_sha256=%s' % (len(json.loads(man)['files']), len(raw), sha(raw)))
    code = (HERE / 'land.py').read_bytes().hex()
    head = "set -u\nnvidia-smi\ndate '+%F %T %z'\n"
    run = PY241 + " -I -B -c \"import sys; exec(compile(bytes.fromhex('" + code + "'), 'land.py', 'exec'))\" "
    folder = out / 'to_241'
    folder.mkdir()
    for n, offset in enumerate(range(0, len(raw), size)):
        part = raw[offset:offset + size]
        text = head + run + 'append %s %s %d %s %d %d %s <<HEX\n' % (
            root, label, len(raw), sha(raw), offset, len(part), sha(part)) + part.hex() + '\nHEX\necho "LAND_RC $?"\n'
        new(folder / ('append_%02d.sh' % n), text.encode())
    text = head + ("%s -I -B -c \"import sys; sys.stdout.buffer.write(bytes.fromhex('%s'))\" | " % (PY241, man.hex())
                   + run + 'finish %s %s %d %s %s\n' % (root, label, len(raw), sha(raw), sha(man))
                   + 'echo "LAND_RC ${PIPESTATUS[1]}"\n')
    new(folder / 'finish.sh', text.encode())


if __name__ == '__main__':
    {'manifest': manifest, 'chunks': chunks}[sys.argv[1]](*sys.argv[2:])
