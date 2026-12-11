"""Item 1(5): parameterised copy of the production script. ONLY three kinds of paths become parameters (defaults = original values):
input root, output root, temporary working directory. Conversion / preprocessing logic is untouched."""
import sys
sys.dont_write_bytecode = True
import difflib, hashlib, json
from pathlib import Path
P = Path('/root/autodl-tmp/autobot_prep_v1/item1'); src = (P / 'env52950/prepare_mini.py').read_text(encoding='utf-8')
EDITS = [
 ("O=Path('/root/autodl-tmp/autobot_prepare_v1');R=Path('/root/autodl-tmp/autobot_cert_v1/repos')",
  "O=Path(os.environ.get('AUTOBOT_PREP_OUTPUT_ROOT','/root/autodl-tmp/autobot_prepare_v1'));IN=Path(os.environ.get('AUTOBOT_PREP_INPUT_ROOT','/root/autodl-tmp/autobot_prepare_v1'));TMP=Path(os.environ.get('AUTOBOT_PREP_TMP_DIR','/root/autodl-tmp/autobot_prepare_v1/logs'));R=Path('/root/autodl-tmp/autobot_cert_v1/repos')",
  1, 'output root O, input root IN and temporary working directory TMP read from environment variables; defaults are the original literal paths'),
 ("def load(name):return json.loads((O/'manifests'/name).read_text())", "def load(name):return json.loads((IN/'manifests'/name).read_text())", 1, 'input path: manifests'),
 ("cfg=OmegaConf.load(O/'source/config_used.yaml')", "cfg=OmegaConf.load(IN/'source/config_used.yaml')", 1, 'input path: frozen config'),
 ("raw=(O/'raw/nuplan-v1.1/mini').resolve();maps=(O/'raw/maps').resolve()", "raw=(IN/'raw/nuplan-v1.1/mini').resolve();maps=(IN/'raw/maps').resolve()", 1, 'input paths: mini DB directory and maps directory'),
 ("json.loads((O/'source/id_lists.json').read_text())", "json.loads((IN/'source/id_lists.json').read_text())", 2, 'input path: ID lists (two occurrences on one line)'),
 ("os.chdir(O/'logs');ds=Dataset(cfg,is_validation=True)", "os.chdir(TMP);ds=Dataset(cfg,is_validation=True)", 1, 'temporary working directory (UniTraj writes tmp/*.pkl relative to the cwd)'),
]
out = src; log = []
for old, new, n, why in EDITS:
    assert out.count(old) == n, (old, out.count(old)); out = out.replace(old, new); log.append(dict(occurrences=n, original=old, replacement=new, kind=why))
(P / 'prepare_mini_param.py').write_text(out, encoding='utf-8')
d = list(difflib.unified_diff(src.splitlines(), out.splitlines(), 'prepare_mini.py (52950 production)', 'prepare_mini_param.py', lineterm='', n=0))
(P / 'prepare_mini_param.diff').write_text('\n'.join(d) + '\n', encoding='utf-8')
changed = [l for l in d if l.startswith(('+', '-')) and not l.startswith(('+++', '---'))]
res = dict(original_sha256=hashlib.sha256(src.encode()).hexdigest(), param_sha256=hashlib.sha256(out.encode()).hexdigest(), lines_removed=sum(l.startswith('-') for l in changed), lines_added=sum(l.startswith('+') for l in changed), edits=log,
           unchanged_hardcoded=['R (repository root /root/autodl-tmp/autobot_cert_v1/repos) and PY: same absolute paths on both hosts, left as is', 'main(): untouched; this copy is only invoked in child mode (train|cachetrain|validation|cachevalidation <vehicle_day>)',
                                'output locations O/sn, O/cache keep their relative layout under the output root'])
(P / 'prepare_mini_param_changes.json').write_text(json.dumps(res, indent=1, ensure_ascii=False)); print(json.dumps({k: v for k, v in res.items() if k != 'edits'})); print('\n'.join(d)[:2500])
