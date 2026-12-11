"""Render one seed-07/08 recovery attempt (r2, 2026-12-07 21:2x; supersedes make_s0708_recovery.py r1, whose prepare held
FACTS as JSON text, so null/true raised NameError on 241 at rehearsal call #6333) from a facts JSON into a new folder.
r2 writes FACTS = json.loads(<repr of the JSON text>) and checks at render time that the line evaluates to the facts.

usage: python -B make_s0708_recovery_r2.py FACTS_JSON
Writes (exclusive create) into <here>/<tag>/:
  prepare_<tag>.py      prepare_template.py with FACTS filled (runs on 241)
  run_seeds_<tag>.py    copy of recovery16/run_three_seeds_nas.py (sha 1945c760) with only PACKAGE, WORK and the
                        seed list changed: it runs [seed] + later_seeds, one after another, as the original does
  stage_<tag>.sh        uploads both, checks health and that no process of this task runs (skipped when rehearsing),
                        runs the prepare, returns the documents
  launch_verify_<tag>.sh (not for rehearsals) submits the driver and reads back the first steps of the new attempt
and prints the SHA-256 of each file. Reads only the templates and the facts; sends nothing.
Facts keys: tag, seed, later_seeds, failed_attempt, new_attempt, failed_run_id, old_package, old_config_sha256,
old_receipt_sha256, old_work, old_control, old_driver, package, control, work, disposition, expect, rehearse.
"""
import base64
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DRIVER = HERE.parent / 'recovery16' / 'run_three_seeds_nas.py'
DRIVER_SHA = '1945c7608a6a2b7e20352d1c0d3d3ecf4efad6b9f8f52a46f7074ba038b7138c'
TEMPLATE = HERE / 'prepare_template.py'


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def replace_once(text, old, new):
    assert text.count(old) == 1, old
    return text.replace(old, new)


def main():
    facts = json.loads(Path(sys.argv[1]).read_bytes())
    tag = facts['tag']
    out = HERE / tag
    out.mkdir()
    seeds = [facts['seed']] + facts['later_seeds']
    rehearse = facts.get('rehearse', False)

    facts_line = 'FACTS = json.loads(%r)' % json.dumps(facts, sort_keys=True, ensure_ascii=False)
    space = {'json': json}
    exec(facts_line, space)
    assert space['FACTS'] == facts
    prepare = replace_once(TEMPLATE.read_text(encoding='utf-8'), 'FACTS = __FACTS__', facts_line)
    raw_driver = DRIVER.read_bytes()
    assert sha(raw_driver) == DRIVER_SHA
    driver = raw_driver.decode('utf-8')
    driver = replace_once(driver, "PACKAGE = ROOT / 'evo_nas_cuda_recovery16'", "PACKAGE = ROOT / %r" % facts['package'])
    driver = replace_once(driver, "WORK = ROOT / 'fr16'", "WORK = ROOT / %r" % facts['work'])
    driver = replace_once(driver, "if [job['seed'] for job in jobs] != [20261006, 20261007, 20261008]:",
                          "if [job['seed'] for job in jobs] != %r:" % seeds)
    driver = replace_once(driver, "'completed_seeds': [20261006, 20261007, 20261008]", "'completed_seeds': %r" % seeds)
    names = {'prepare': 'prepare_%s.py' % tag, 'driver': 'run_seeds_%s.py' % tag}
    files = {names['prepare']: prepare.encode('utf-8'), names['driver']: driver.encode('utf-8')}

    root = '/home/thsxw/mtr_formal_241'
    returned = ['TARGET_NAS_PARSE_RECEIPT.json', 'application_nas.json', 'registration_s%d_nas.json' % facts['seed']] + \
        ['MTR_WOMD_S%d_NAS.json' % s for s in seeds]
    watched = ['%s/entry_evo/train_entry.py' % facts['old_package'], '%s/entry_evo/train_entry.py' % facts['package'],
               '%s/%s' % (facts['old_control'], facts['old_driver']), '%s/%s' % (facts['control'], names['driver'])]
    embed = {n: {'sha256': sha(b), 'base64': base64.b64encode(b).decode()} for n, b in files.items()}
    stage = '''set -euo pipefail
umask 077
date -Iseconds
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
vmstat 1 2
uptime
df -B1 %(root)s
/usr/bin/python3 -I -S -B - <<'CL829_S0708_STAGE'
import base64,hashlib,json,os,shutil,subprocess
from datetime import datetime,timezone
from pathlib import Path
root=Path(%(root)r);control=root/%(control)r;package=root/%(package)r
REHEARSE=%(rehearse)r
assert shutil.disk_usage(root).free>50*2**30
if not REHEARSE:
    assert json.loads((root/%(old_work)r/%(seeddir)r/'exit.json').read_bytes())['exit_code']!=0
    watched=[str(root/n) for n in %(watched)r]
    found=[]
    for p in Path('/proc').iterdir():
        if not p.name.isdecimal():continue
        try:
            if p.stat().st_uid!=os.getuid():continue
            args=[v.decode('utf8','replace') for v in (p/'cmdline').read_bytes().split(b'\\0') if v]
            if any(a in watched for a in args):found.append(int(p.name))
        except (FileNotFoundError,ProcessLookupError):continue
    assert not found,found
print('CL829_S0708_HEALTH',json.dumps({'observed_utc':datetime.now(timezone.utc).isoformat(),'rehearse':REHEARSE,'source_disk_free_bytes':shutil.disk_usage(root).free},sort_keys=True))
control.mkdir(mode=0o700)
files=%(embed)s
for name,item in files.items():
    raw=base64.b64decode(item['base64'],validate=True);assert hashlib.sha256(raw).hexdigest()==item['sha256']
    with (control/name).open('xb') as f:f.write(raw)
subprocess.run(['/usr/bin/python3','-I','-S','-B',str(control/%(prepare)r)],check=True,timeout=300)
returned=[]
for name in %(returned)r:
    p=package/name;raw=p.read_bytes();returned.append({'name':name,'path':str(p),'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest(),'base64':base64.b64encode(raw).decode()})
for name in ('restart_s%(seed)d_nas.json',):
    p=package/name
    if p.is_file():
        raw=p.read_bytes();returned.append({'name':name,'path':str(p),'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest(),'base64':base64.b64encode(raw).decode()})
print('CL829_S0708_FILES',json.dumps(returned,sort_keys=True))
CL829_S0708_STAGE
echo CL829_S0708_STAGE_END
''' % {'root': root, 'control': facts['control'], 'package': facts['package'], 'rehearse': rehearse,
       'old_work': facts['old_work'], 'seeddir': 's%d' % facts['seed'], 'watched': watched,
       'embed': json.dumps(embed, sort_keys=True), 'prepare': names['prepare'], 'returned': returned, 'seed': facts['seed']}
    files['stage_%s.sh' % tag] = stage.encode('utf-8')
    for name, raw in files.items():
        with (out / name).open('xb') as handle:
            handle.write(raw)
        print(sha(raw), name)


if __name__ == '__main__':
    main()
