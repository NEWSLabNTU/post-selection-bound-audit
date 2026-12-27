"""P6 rehearsal on stand-ins (PC part).  build OUT: write the probe manifests/scripts.  Nothing here reads a checkpoint.
 src_241.sh     make stand-in source files on 241 below wf_p6_cl1020/rehearsal_01_src (40 MB random + two small files)
 emit_ok.sh     emit.py on 241 over the stand-ins; emit_bad.sh: one digest changed, must send nothing
 probe_142_ok.sh / probe_142_bad.sh   emit.py on 142 with its own python3 over one permitted 843-byte config"""
import hashlib
import json
import random
import sys
from pathlib import Path

import make_p6 as m

ROOT = '/mnt/evo/thsxw/womd_eval/wf_p6_cl1020'
SRC = ROOT + '/rehearsal_01_src'


def script(manifest_raw, python):
    body = ('MANIFEST_JSON = %r\n' % manifest_raw.decode()).encode() + (m.HERE / 'emit.py').read_bytes()
    return ("set -u\nnvidia-smi >&2\ndate '+%F %T %z' >&2\nnice -n 19 " + python + " -I -S -B -c \"import sys; "
            "exec(compile(bytes.fromhex('" + body.hex() + "'), 'emit.py', 'exec'))\"\necho \"EMIT_RC $?\" >&2\n").encode()


def main(out, app_sha):
    out = Path(out)
    out.mkdir(parents=True)
    made = {'checkpoint/big.bin': random.Random(1020).getrandbits(8 * 40 * 10 ** 6).to_bytes(40 * 10 ** 6, 'little'),
            'configs/a.json': b'{"stand_in": 1}\n', 'source/unitraj/__init__.py': b''}
    maker = ("import os,random\nfrom pathlib import Path\nS=Path(%r)\n"
             "S.parent.mkdir(mode=0o700,exist_ok=True)\nS.mkdir()\n"
             "d={'big.bin':random.Random(1020).getrandbits(8*40*10**6).to_bytes(40*10**6,'little'),"
             "'a.json':b'{\"stand_in\": 1}\\n','init.py':b''}\n"
             "for k,v in d.items():\n    (S/k).open('xb').write(v)\nprint('STAND_INS', sorted(p.name for p in S.iterdir()))\n") % SRC
    m.new(out / 'src_241.sh', ("set -u\nnvidia-smi\ndf -B1 /mnt/evo\n" + m.PY241 + " -I -B - <<'PY'\n" + maker + "PY\necho \"SRC_RC $?\"\n").encode())
    names = dict(zip(made, ('big.bin', 'a.json', 'init.py')))
    rows = [dict(name=k, source=SRC + '/' + names[k], sha256=hashlib.sha256(v).hexdigest(), bytes=len(v)) for k, v in made.items()]
    good = json.dumps(dict(seed=0, files=rows), indent=1, sort_keys=True).encode()
    m.new(out / 'MANIFEST.json', good)
    m.new(out / 'emit_ok.sh', script(good, m.PY241))
    wrong = json.loads(good)
    wrong['files'][1]['sha256'] = '0' * 64
    m.new(out / 'emit_bad.sh', script(json.dumps(wrong).encode(), m.PY241))
    app = dict(name='configs/application.json', source=m.WOMD + '/configs/application_womd-s20261006-v1.json', sha256=app_sha, bytes=843)
    m.new(out / 'probe_142_ok.sh', script(json.dumps(dict(seed=0, files=[app])).encode(), '/usr/bin/python3'))
    m.new(out / 'probe_142_bad.sh', script(json.dumps(dict(seed=0, files=[dict(app, sha256='0' * 64)])).encode(), '/usr/bin/python3'))


if __name__ == '__main__':
    main(*sys.argv[1:])
