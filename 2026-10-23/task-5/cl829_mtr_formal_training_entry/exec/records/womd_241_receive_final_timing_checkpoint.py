import base64
import hashlib
import json
import sys
from pathlib import Path
sys.path.insert(0, str(Path('cl829_mtr_formal_training_entry/exec').resolve()))
import pc_archive_one_241 as archive

REQUEST = '/home/thsxw/mtr_formal_241/womd_accept_20261202_01/archive_requests/epoch=002-b69a0694ce3304f6b.ckpt.archive_request.json'
EXPECTED = 'be2c43c10bc499d8962420e5768608da08ccdbb58a1bc8a9940b0e81be38bd70'
SOURCE = Path('cl131_post_seed2_tools/phase_b/ssh_log/5451_10.4.42.241')
original_rpc = archive.rpc

def existing_request_rpc(wrapper, records, name, body, timeout):
    if name == 'read_request':
        marker = 'CL829_ARCHIVE_REQUEST_BASE64 '
        line, = [row for row in (SOURCE/'stdout.txt').read_text(encoding='utf-8').splitlines() if row.startswith(marker)]
        encoded = line[len(marker):]
        assert hashlib.sha256(base64.b64decode(encoded, validate=True)).hexdigest() == EXPECTED
        meta = json.loads((SOURCE/'meta.json').read_bytes())
        assert meta['rc'] == 0 and meta['stdout_sha256'] == hashlib.sha256((SOURCE/'stdout.txt').read_bytes()).hexdigest()
        observed = records / 'request_from_5451'
        observed.mkdir()
        (observed/'stdout.txt').write_bytes((encoded+'\n').encode())
        (observed/'source_receipt.json').write_bytes((SOURCE/'meta.json').read_bytes())
        return observed, meta
    if name == 'checkpoint_binary':
        timeout = 12600
    if name == 'acknowledge':
        old = '/womd_accept_20261202_01/acks/'
        assert body.count(old) == 1
        body = body.replace(old, '/womd_accept_20261202_01/archive_acks/')
        timeout = 240
    return original_rpc(wrapper, records, name, body, timeout)

archive.rpc = existing_request_rpc
sys.argv = [archive.__file__, REQUEST, EXPECTED]
archive.main()
