"""Item 1(3): rebuildable dependency manifest for env autobot_v1 (reads package metadata + install records only; installs nothing)."""
import sys
sys.dont_write_bytecode = True
import csv, json, re
from pathlib import Path
E = Path('/root/miniconda3/envs/autobot_v1'); SP = E / 'lib/python3.9/site-packages'; C = Path('/root/autodl-tmp/autobot_cert_v1'); OUT = Path('/root/autodl-tmp/autobot_prep_v1/item1')
norm = lambda s: re.sub(r'[-_.]+', '-', s).lower()
curl = {}
for r in json.loads((C / 'env_lists/curl_fetched_wheels.json').read_text()):
    m = re.match(r'^(.+?)-([^-]+)-', r['file']); curl[(norm(m.group(1)), m.group(2))] = r
logurl = {}
for lf in ['logs_install_env_attempt5.txt', 'logs_install_env_attempt6.txt', 'logs_install_env_attempt2.txt', 'logs_install_env_attempt3.txt', 'logs_install_env_attempt4.txt']:
    p = C / lf
    if not p.exists(): continue
    for u in re.findall(r'Downloading (https?://\S+)', p.read_text(errors='replace')):
        fn = u.split('/')[-1].split('#')[0]; m = re.match(r'^(.+?)-(\d[^-]*)(-|\.tar|\.zip)', fn)
        if m: logurl.setdefault((norm(m.group(1)), m.group(2)), (u, lf))
official = {('torch', '2.7.1+cu118'): '27fa1fc8d1bd14d55abece300fea978bd02ec6af933779627e22d6336133e29f', ('torchvision', '0.22.1+cu118'): '11d1b97a236bd58bafcb8ce067b676de5f7793402e3869c832eeb8d30d0542fc'}
rows = []
for d in sorted(SP.glob('*.dist-info')):
    meta = (d / 'METADATA').read_text(errors='replace'); name = re.search(r'^Name: (.+)$', meta, re.M).group(1).strip(); ver = re.search(r'^Version: (.+)$', meta, re.M).group(1).strip()
    row = dict(manager='pip', name=name, version=ver, wheel_file='', source_url='', sha256='', sha256_basis='', installer=(d / 'INSTALLER').read_text().strip() if (d / 'INSTALLER').exists() else '', note='')
    du = d / 'direct_url.json'; key = (norm(name), ver)
    if du.exists():
        j = json.loads(du.read_text()); row['wheel_file'] = j['url'].split('/')[-1].replace('%2B', '+'); h = (j.get('archive_info') or {}).get('hashes', {}).get('sha256') or (j.get('archive_info') or {}).get('hash', '').replace('sha256=', '')
        row['sha256'] = h; row['sha256_basis'] = 'direct_url.json (hash of the installed local wheel)'; row['source_url'] = j['url'] + ' (local file; removed after install)'
    if key in curl:
        r = curl[key]; row['wheel_file'] = row['wheel_file'] or r['file']; row['source_url'] = r['url']
        if row['sha256'] and row['sha256'] != r['sha256']: row['note'] += 'HASH CONFLICT between direct_url and curl record; '
        row['sha256'] = row['sha256'] or r['sha256']; row['sha256_basis'] = (row['sha256_basis'] + ' + ' if row['sha256_basis'] else '') + 'curl_fetched_wheels.json (sha256 from index, verified at download)'
    elif key in official:
        row['source_url'] = 'https://mirrors.aliyun.com/pytorch-wheels/cu118/' + row['wheel_file']; row['note'] += 'sha256 equals the value published on https://download.pytorch.org/whl/cu118 (' + ('match' if row['sha256'] == official[key] else 'MISMATCH') + '); '
    elif key in logurl:
        row['source_url'], lf = logurl[key]; row['wheel_file'] = row['wheel_file'] or row['source_url'].split('/')[-1]; row['note'] += f'URL from {lf}; pip verified the index hash at install but the hash was not recorded; '
    else:
        row['note'] += 'source URL not recorded (installed by pip from https://mirrors.aliyun.com/pypi/simple with -q or as cached metadata); '
    if not row['sha256']: row['note'] += 'SHA256 NOT RECORDED; '
    rows.append(row)
for p in sorted((E / 'conda-meta').glob('*.json')):
    j = json.loads(p.read_text()); rows.append(dict(manager='conda', name=j['name'], version=j['version'] + '=' + j.get('build', ''), wheel_file=j.get('fn', ''), source_url=j.get('url', ''), sha256=j.get('sha256', ''), sha256_basis='conda-meta' if j.get('sha256') else '', installer='conda', note='' if j.get('sha256') else 'md5 only: ' + j.get('md5', '')))
with (OUT / 'dependency_manifest.csv').open('w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
pipr = [r for r in rows if r['manager'] == 'pip']; freeze = (OUT / 'env48329/pip_freeze.txt').read_text().splitlines()
fz = {norm(re.split(r'==| @ ', l)[0]) for l in freeze if l and not l.startswith('#') and not l.startswith('-e')}
summ = dict(pip_packages=len(pipr), conda_packages=len(rows) - len(pipr), pip_with_sha256=sum(bool(r['sha256']) for r in pipr), pip_with_url=sum(bool(r['source_url']) and 'not recorded' not in r['note'] for r in pipr),
            pip_without_sha256=[f"{r['name']}=={r['version']}" for r in pipr if not r['sha256']], pip_without_url=[f"{r['name']}=={r['version']}" for r in pipr if 'source URL not recorded' in r['note']],
            hash_conflicts=[r['name'] for r in rows if 'CONFLICT' in r['note'] or 'MISMATCH' in r['note']], freeze_names_not_in_manifest=sorted(fz - {norm(r['name']) for r in pipr}), manifest_names_not_in_freeze=sorted({norm(r['name']) for r in pipr} - fz),
            conda_without_sha256=[r['name'] for r in rows if r['manager'] == 'conda' and not r['sha256']], pth_file=(SP / 'autobot_cert_v1.pth').read_text().split())
(OUT / 'dependency_manifest_summary.json').write_text(json.dumps(summ, indent=1)); print(json.dumps(summ)[:3000])
