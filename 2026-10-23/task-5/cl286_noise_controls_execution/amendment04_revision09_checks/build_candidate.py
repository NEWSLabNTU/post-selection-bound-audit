"""Create a separate revision 09 tree; exact source replacements, no predecessor writes."""
from pathlib import Path
import hashlib, json, time

C = Path(__file__).resolve().parent
BASE = C.parent
OLD = BASE / 'amendment04_revision08_candidate'
NEW = BASE / 'amendment04_revision09_candidate'
R = C / 'records'
def sha(body): return hashlib.sha256(body).hexdigest()
def save(name, value):
    with (R/name).open('x', encoding='utf-8') as stream: json.dump(value, stream, indent=2)
scripts = [Path(__file__), C/'persist_raw_gains.txt']
before = {str(p): sha(p.read_bytes()) for p in scripts}
save('build.before.json', dict(at=time.time(), scripts=before))
expected = {'cl286_roles.py':'98ee34d9e04f3b5273b7f35fbf4c6a69f88e158ec99fc0a3aeec8ec79225106d', 'cl286_truth.py':'c3f83f217b4a0f490f94a15076addcdc7e0ee661f60dceef8f2349a5a97084f3', 'cl286_controller.py':'b9c95f822a0aff00e7731a76083affd74e0c7f66ecbeaa43fafa8120b5e3cf2f'}
sources = {p.relative_to(OLD):p.read_bytes() for p in OLD.rglob('*') if p.is_file()}
assert not NEW.exists(), 'candidate already exists'
for name, want in expected.items(): assert sha(sources[Path('amendment04')/name]) == want, name
def change(name, pairs):
    key = Path('amendment04')/name
    body = sources[key]
    eol = '\r\n' if b'\r\n' in body else '\n'
    for old,new in pairs:
        old,new = (s.replace('\n',eol).encode('utf-8') for s in (old,new))
        assert body.count(old)==1, (name,old)
        body=body.replace(old,new)
    compile(body, name, 'exec')
    sources[key]=body
change('cl286_roles.py', [
 ("        order = sorted(windows, key=AN.utf8)\n", "        order = sorted(windows, key=AN.utf8)\n        self.raw_gains = {'windows': [wid for wid in order if wid in positive], 'shares': {}}\n"),
 ("                results[method, ai] = []\n", "                results[method, ai] = []\n                self.raw_gains['shares'][method, ai] = {'chunks': [], 'offsets': [0], 'amplitude': amp}\n"),
 ("                    gains = score[1]\n", "                    gains = score[1]\n                    raw = self.raw_gains['shares'][method, ai]\n                    raw['chunks'].append(gains)\n                    raw['offsets'].append(raw['offsets'][-1] + len(gains))\n")])
writer=(C/'persist_raw_gains.txt').read_text(encoding='utf-8').rstrip()+'\n\n\n'
change('cl286_truth.py', [
 ('def run_role(send, auth_args, create_roles, role, seed, epsilon, run_dir, synthetic_root=None):', writer+'def run_role(send, auth_args, create_roles, role, seed, epsilon, run_dir, synthetic_root=None):'),
 ("                receipt['resume_result_sha256'] = persist_role_result(run_dir, role, result, cfg, auth_args, synthetic_root=synthetic_root)\n", "                receipt['resume_result_sha256'] = persist_role_result(run_dir, role, result, cfg, auth_args, synthetic_root=synthetic_root)\n                if role.startswith('A') and receipt['status'] == 'completed':\n                    receipt['raw_gains'] = persist_raw_gains(run_dir, role, seed, roles, cfg, auth_args, synthetic_root=synthetic_root)\n")])
old="'约简标量接续文件保存在绑定 DATA/continuation；WORK 只含路径与摘要元数据。'"
new="('约简标量接续文件保存在绑定 DATA/continuation；WORK 只含路径与摘要元数据。逐次收益文件：' + (str(r['raw_gains']['path']) + '；字节数：' + str(r['raw_gains']['bytes']) + '；SHA-256：' + str(r['raw_gains']['sha256']) if r.get('raw_gains', {}).get('status') == 'written' else '未写成；原因：' + str(r.get('raw_gains', {}).get('reason', '未记录'))))"
change('cl286_controller.py', [(old,new)])
for relative, body in sources.items():
    target=NEW/relative
    target.parent.mkdir(parents=True,exist_ok=True)
    with target.open('xb') as stream: stream.write(body)
after={str(p):sha(p.read_bytes()) for p in scripts}
save('build.after.json',dict(at=time.time(),scripts=after,unchanged=before==after,files={p.as_posix():sha(b) for p,b in sources.items()}))
assert before==after
print(json.dumps(dict(created=str(NEW),files=len(sources),scripts_unchanged=True)))
