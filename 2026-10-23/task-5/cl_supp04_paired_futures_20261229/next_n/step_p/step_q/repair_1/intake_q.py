"""Only redirect the output directory of the byte-identical verifier."""
from pathlib import Path
from importlib.util import spec_from_file_location, module_from_spec
rec = Path(__file__).resolve().parent/'records'
spec = spec_from_file_location('intake_q_original',rec.parents[1]/'intake_q.py')
original = module_from_spec(spec)
spec.loader.exec_module(original)
sha, sources, check, t5 = original.sha, original.sources, original.check, original.t5

