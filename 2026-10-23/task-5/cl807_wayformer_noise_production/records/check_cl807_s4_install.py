"""Verify the 32 members of the restarted run against the original local archive."""

import json
from pathlib import Path
import sys
import tarfile

from check_sftp_install_cl807 import ARCHIVE_SHA, PACK, TASK, compare, sha


record = int(sys.argv[1])
log = TASK.parent/'cl471_wayformer_training/remote/ssh142_log'/f'{record:04d}_10.2.15.142'
script = Path(__file__).resolve().parent/'install_cl807_s4_142.sh'
meta = json.loads((log/'meta.json').read_bytes())
compare('request, host and exit', (meta['request_sha256'], meta['host'], meta['rc']),
        (sha(script.read_bytes()), '10.2.15.142', 0))
raw = (log/'stdout.txt').read_bytes()
compare('install raw stdout SHA', sha(raw), meta['stdout_sha256'])
archive_path = PACK/'cl807.tar.gz'
compare('original archive SHA', sha(archive_path.read_bytes()), ARCHIVE_SHA)
members = {}
install = []
for line in raw.decode('utf-8').splitlines():
    name, sep, body = line.partition(' ')
    if name == 'CL807_MEMBER':
        value = json.loads(body)
        if value['path'] in members:
            raise ValueError('remote install repeated a member path')
        members[value['path']] = (value['sha256'],value['bytes'])
    elif name == 'CL807_INSTALL':
        install.append(json.loads(body))
with tarfile.open(archive_path, 'r:gz') as archive:
    expected_members = archive.getmembers()
    compare('member count', len(members), 32)
    compare('all paths', sorted(members), sorted(x.name for x in expected_members))
    for entry in expected_members:
        local = archive.extractfile(entry).read()
        compare(entry.name, members[entry.name], (sha(local),len(local)))
receipt, = install
compare('archive, run and volume identity',
        (receipt['archive_sha256'],receipt['root'],receipt['files'],receipt['available']>=10**12),
        (ARCHIVE_SHA,'/tmp3/thsxw_wf/cl807/r4_s04_a02',32,True))
print('CL807_S4_INSTALL_VERIFIED members=32 root=/tmp3/thsxw_wf/cl807/r4_s04_a02', flush=True)
