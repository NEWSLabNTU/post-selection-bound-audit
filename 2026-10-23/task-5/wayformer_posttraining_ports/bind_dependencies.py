"""Record the local implementation and its actual Python dependency closure."""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
paths = list(HERE.glob('*.py'))
paths += list((ROOT / 'cl471_wayformer_training/cl787_stage_a/wfledger').glob('*.py'))
paths += list((ROOT / 'cl162_policy_pipeline_code/code/inputs/scorer').glob('*.py'))
paths += [ROOT / 'cl162_policy_pipeline_code/code/inputs/stat_inference.py', HERE / 'SOURCE_MANIFEST.json']
manifest = {str(path.relative_to(ROOT)).replace('\\', '/'): hashlib.sha256(path.read_bytes()).hexdigest()
            for path in sorted(paths)}
(HERE / 'DEPENDENCIES.json').write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8')
