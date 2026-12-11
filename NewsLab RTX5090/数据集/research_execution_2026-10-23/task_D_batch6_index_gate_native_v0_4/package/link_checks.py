"""Two authorized Linux link fixtures, entirely inside the new synthetic directory."""
import json,os,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'package/E'))
from run_dynamic_autobot_sample import no_link_realpath
root=ROOT/'synthetic';root.mkdir()
source=root/'source.txt';source.write_bytes(b'isolated synthetic input\n')
assert no_link_realpath(source)==source.resolve()
results=[]
for kind in ('symlink','hardlink'):
    dst=root/(kind+'.txt')
    if kind=='symlink':os.symlink(source,dst)
    else:os.link(source,dst)
    try:
        no_link_realpath(dst)
    except ValueError as exc:
        assert ('symlink/reparse' in str(exc) if kind=='symlink' else 'hard links forbidden' in str(exc))
        results.append({'case':kind,'fixture_created':True,'actual_function':'E.no_link_realpath','result':'REJECTED_AS_REQUIRED','error':str(exc)})
    else:raise RuntimeError(kind+' accepted unexpectedly')
print(json.dumps({'status':'PASS','cases':results,'windows_junction':'NOT_APPLICABLE_ON_LINUX','fixtures_retained':True}),flush=True)
