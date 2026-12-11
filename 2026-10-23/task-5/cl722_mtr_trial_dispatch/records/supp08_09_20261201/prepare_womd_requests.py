"""Freeze WOMD training source facts and the small set of 241 transfer requests."""

import ast
import hashlib
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
T5 = HERE.parents[2]
RUNTIME = '/home/thsxw/cl722_supp06_20261129/supp09_owner_mount'
TARGET = '/home/thsxw/labdrive_home/mtr_womd_lzf_v1'
ARGS = '/usr/bin/python3 -I -S -B womd_owner_mount_241.py'
HEAD = 'nvidia-smi -L\nset -euo pipefail\ndate -Ins\numask 077\n'


def sha(content):
    return hashlib.sha256(content).hexdigest()


def save(name, raw):
    with (HERE / name).open('xb') as path:
        path.write(raw)
    print(name, sha(raw), len(raw), flush=True)


def main():
    receipt = HERE.parent / 'supp07_20261201' / '241_stdout.txt'
    rows = [json.loads(l.partition(' ')[2]) for l in receipt.read_text(encoding='utf-8').splitlines() if l.startswith('SUPP07_PRODUCT ')]
    assert len(rows) == len({item['label'] for item in rows}) == 100
    assert all(item['status'] == 'verified' for item in rows)
    assert sum(item['records'] for item in rows) == 486991
    assert sum(f['bytes'] for item in rows for f in item['files'].values()) == 207770522588
    assert all(tuple(sorted(row['files'])) == ('0.h5', 'file_list.pkl', 'record_digests.jsonl') for row in rows)
    shards = [{'shard': item['label'], 'records': item['records'], 'files': item['files'],
               'certificate_sha256': item['certificate_sha256']} for item in rows]
    manifest = (json.dumps({'format': 1, 'source_receipt_sha256': sha(receipt.read_bytes()), 'shards': shards},
                           sort_keys=True, separators=(',', ':')) + '\n').encode()
    source = (HERE / 'womd_owner_mount_241.py').read_bytes()
    ast.parse(source)
    assert source.endswith(b'\n') and b'\r' not in source
    save('womd_source_manifest.json', manifest)
    stage = HEAD + f'''test "$(hostname)" = newslab-server-241
test "$(id -u)" = 1000090
test ! -e {RUNTIME}
mkdir -m 700 {RUNTIME}
cd {RUNTIME}
set -C
cat > womd_owner_mount_241.py <<'SUPP09_UPLOAD_SOURCE'
'''
    body = stage.encode() + source + b"SUPP09_UPLOAD_SOURCE\ncat > source_manifest.json <<'SUPP09_SOURCE_MANIFEST'\n"
    body += manifest + f'''SUPP09_SOURCE_MANIFEST
printf '%s  %s\\n' {sha(source)} womd_owner_mount_241.py {sha(manifest)} source_manifest.json | sha256sum -c -
date -Ins
'''.encode()
    save('stage_womd_241.sh', body)
    for mode in ('trial', 'full'):
        note = 'test -s trial_run01.exit\ntest "$(cat trial_run01.exit)" = 0\n' if mode == 'full' else ''
        shell = HEAD + f'''cd {RUNTIME}
set -C
test ! -e {mode}_run01.log
test ! -e {mode}_run01.pid
test ! -e {mode}_run01.exit
{note}printf '%s  %s\\n' {sha(source)} womd_owner_mount_241.py {sha(manifest)} source_manifest.json | sha256sum -c -
export CUDA_VISIBLE_DEVICES=''
nohup bash -c 'set -o noclobber
timeout 36h nice -n 19 ionice -c3 {ARGS} {mode} {sha(manifest)}
rc=$?
printf "%s\\n" "$rc" > {mode}_run01.exit
exit "$rc"' > {mode}_run01.log 2>&1 < /dev/null &
p=$!
printf '%s\\n' "$p" > {mode}_run01.pid
printf 'SUPP09_WOMD_LAUNCHED %s %s\\n' {mode} "$p"
date -Ins
'''
        save(f'launch_womd_{mode}_241.sh', shell.encode())
    status = HEAD + f'''cd {RUNTIME}
for phase in trial full; do
    for category in pid exit; do
        path="${{phase}}_run01.${{category}}"
        if test -f "$path"; then printf 'SUPP09_RUN %s %s ' "$phase" "$category"; cat "$path"; fi
    done
    path="${{phase}}_run01.log"
    if test -f "$path"; then printf 'SUPP09_LOG_TAIL %s\\n' "$phase"; tail -n 12 "$path"; fi
done
if test -f verified.jsonl; then printf 'SUPP09_FILE_RECEIPTS '; wc -l < verified.jsonl; fi
ps -u "$UID" -o pid=,ppid=,ni=,stat=,etime=,args= | awk '/womd_owner_mount_241[.]py/ && !/awk/'
findmnt -rn -M /home/thsxw/labdrive_home -o SOURCE,FSTYPE,TARGET,MAJ:MIN || true
date -Ins
'''
    save('status_womd_241.sh', status.encode())


if __name__ == '__main__':
    main()
