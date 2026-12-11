import json
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent
script = HERE / "CL417_AB_GPU_CPU_STATIC_STAGE_241.sh"
raw = script.read_text("utf-8")
wrapper = runpy.run_path(str(HERE.parents[3] / "cl131_post_seed2_tools/phase_b/ssh_log.py"))
for token in ("DENY", "RM"):
    for hit in wrapper[token].finditer(raw):
        first = raw.rfind("\n", 0, hit.start()) + 1
        last = raw.find("\n", hit.end())
        print(json.dumps({"pattern": token, "matched": hit.group(0),
                          "line": raw.count("\n", 0, hit.start()) + 1,
                          "line_text_prefix": raw[first:last][:200]}, sort_keys=True))
