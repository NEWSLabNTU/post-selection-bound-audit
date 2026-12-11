"""Write fetch_tp_<ATTEMPT>.sh: on 142, after CHAIN_DONE, tar run_<A> and launch_<A> without the shard payloads (*.npz stay
on 142 under the task root) and print it as base32 between B32BEGIN/B32END with its sha256; tools/unpack_fetch.py
decodes the saved wrapper output on the PC.

usage: python -B tools/make_fetch_tp.py ATTEMPT [ROOT_ON_HOST]
ROOT_ON_HOST defaults to the 142 task root; a local root is used only for the stand-in rehearsal of this path.
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
DENY = re.compile(r'\b(sudo|su|kill|pkill|killall|reboot|shutdown|systemctl|nvidia-smi\s+-(r|pm|c|lgc|pl)|nvidia-cuda-mps|docker|podman)\b')
R = '/tmp3/thsxw_mtr_formal/throughput06_20261206'


def script(attempt, root, first):
    return '\n'.join([
        first,
        'set -eu',
        'R=%s' % root,
        'A=%s' % attempt,
        'cd "$R"',
        'test -f "launch_$A/CHAIN_DONE.json"',
        'test ! -e "fetch_$A.tar"',
        "tar --sort=name --mtime=@0 --owner=0 --group=0 --numeric-owner --exclude='*.npz' -cf \"fetch_$A.tar\" \"run_$A\" \"launch_$A\"",
        'sha256sum "fetch_$A.tar"',
        'ls -la "fetch_$A.tar"',
        'echo B32BEGIN',
        'base32 -w 76 "fetch_$A.tar"',
        'echo B32END',
        '',
    ])


def main(attempt, root=None):
    if not re.fullmatch(r'a[0-9]+', attempt):
        raise SystemExit('bad attempt')
    local = root is not None
    text = script(attempt, root or R, 'echo LOCAL_STAND_IN' if local else 'nvidia-smi -i 1 --query-gpu=uuid,memory.used --format=csv')
    if DENY.search(text) or '\\' in text:
        raise SystemExit('refused word or backslash in fetch script')
    name = ('fetch_local_%s.sh' if local else 'fetch_tp_%s.sh') % attempt
    path = HERE / 'derived_r2' / name
    if path.exists():
        raise SystemExit('refusing to overwrite %s' % path)
    path.write_bytes(text.encode('ascii'))
    print('wrote %s' % path)
    return 0


if __name__ == '__main__':
    sys.exit(main(*sys.argv[1:3]))
