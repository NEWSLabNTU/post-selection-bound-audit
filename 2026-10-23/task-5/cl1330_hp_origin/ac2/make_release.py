"""Release sheet of one held-out multi-object run, on the server (from make_release.py of the WOMD r4 launcher).
usage: /usr/bin/python3 -I -S -B make_release.py RULING_PATH RULING_SHA256 MODE CONFIG CONFIG_SHA256 RUN_ROOT SEAL_MANIFEST_SHA256 H5_SHA256 OUT
The owner's signature record has to be on disk with the given digest.  Writes OUT (never overwrites) and prints its digest."""
import hashlib
import os
import re
import sys

PURPOSE = '第二次接标签，用于多对象分析及事后单次换入场景分组分析及单次替换相对C-med和N6的正负部与逐窗事后二选一总体描述，逐窗逐臂平均误差另签留存'


def sha(p):
    with open(p, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def no(text):
    print('NOT WRITTEN: ' + text)
    sys.exit(3)


if len(sys.argv) != 10:
    no('nine arguments are needed')
ruling, ruling_sha, mode, config, config_sha, root, seal, h5, out = sys.argv[1:]
if not all(re.fullmatch('[0-9a-f]{64}', x) for x in (ruling_sha, config_sha, seal, h5)) or mode not in ('real', 'standin'):
    no('a digest is not 64 hex characters, or mode')
if not all(os.path.isabs(p) for p in (ruling, config, root, out)):
    no('a path is not absolute')
if not os.path.isfile(ruling) or sha(ruling) != ruling_sha:
    no('signature record absent or digest differs')
if not os.path.isfile(config) or sha(config) != config_sha:
    no('config absent or digest differs')
if os.path.lexists(out) or os.path.lexists(root):
    no('release file or run root exists')
os.umask(0o077)
os.makedirs(os.path.dirname(out), exist_ok=True)
with open(out, 'x', encoding='utf-8', newline='\n') as f:
    f.write('# 放行单：留出集多对象分析，标签第二次打开\n')
    for k, v in (('purpose', PURPOSE), ('mode', mode), ('run_root', root), ('config_sha256', config_sha), ('owner_ruling', ruling), ('owner_ruling_sha256', ruling_sha),
                 ('seal_manifest_sha256', seal), ('heldout_h5_sha256', h5)):
        f.write('%s: %s\n' % (k, v))
    f.flush()
    os.fsync(f.fileno())
print(out)
print(sha(out))
