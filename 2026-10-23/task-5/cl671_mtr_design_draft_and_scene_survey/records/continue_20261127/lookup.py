"""Search for conversion receipts and manifests by exact metadata names inside the authorized local records."""
import os,re
from pathlib import Path
here=Path(__file__).resolve().parent
base=here.parents[2]/"cl447_wayformer_train_h5_build"
exclude=re.compile(r"truth|sealed|confirmation|confirm|holdout|held.out|封存|留出|确认集|^h5$|^product$|^scenarios$|^recordings$|^ssh142_log$",re.I)
for area in ("records","raw","remote","evidence"):
    found=[]
    for parent,dirs,files in os.walk(base/area):
        dirs[:]=[d for d in dirs if not exclude.search(d)]
        for name in files:
            if not exclude.search(name) and re.fullmatch(r"(?:conversion_(?:binding|receipt|report)|(?:dev_|batch\d+_)?scene_manifest|INDEX_RECOVERY_SOURCE)\.json",name,re.I):
                found.append(str((Path(parent)/name).relative_to(base)))
    print(area,"metadata filename matches",len(found),*found,sep="\n")
