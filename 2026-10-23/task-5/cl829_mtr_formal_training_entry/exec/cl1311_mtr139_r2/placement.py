"""Per seed placement. No movement, deletion, fallback or implicit quota assumption."""
from pathlib import Path
import os,shutil
from evidence import check

ARRAY_BYTES=3150786*17113+5858*60
AREAS=('hot','cold','audit')

class Layout:
    def __init__(self,paths):
        check(set(paths)==set(AREAS))
        self.dirs={k:Path(paths[k]) for k in AREAS}
        for p in self.dirs.values():
            check(p.is_absolute() and p.resolve()==p)
        check(len(set(self.dirs.values()))==3)
        for x in self.dirs.values():
            for y in self.dirs.values():check(x not in y.parents)
    def __truediv__(self,key):
        if key=='formal':return self.dirs['hot']/key
        if key=='certificate':return self.dirs['cold']/key
        if key in ('cuda','torch','mpl','cache','tmp'):return self.dirs['hot']/key
        check(key in ('diagnostics','comparison.json'))
        return self.dirs['audit']/key
    def paths(self):return {k:str(v) for k,v in self.dirs.items()}

def capacity(plan,inputs,old):
    layout=Layout(plan['paths'])
    check(plan['placement_approved'] is True)
    usage={}
    for area,p in layout.dirs.items():
        check(not os.path.lexists(p) and p.parent.resolve(strict=True)==p.parent)
        check(all(p!=q and q not in p.parents and p not in q.parents for q in old))
        dev=p.parent.stat().st_dev
        check(dev==plan['devices'][area])
        if area=='hot':
            check(plan['input_nvme_verified'] is True)
            check(dev==(inputs.stat().st_dev if plan['nvme'] else layout.dirs['cold'].parent.stat().st_dev))
        # Extras include JSON/ZIP overhead, journals, diagnostics, caches, scratch and peak space.
        extra=plan['extra_peak_bytes'][area]
        check(type(extra) is int and extra>0)
        usage[dev]=usage.get(dev,0)+extra+(ARRAY_BYTES if area!='audit' else 0)
    for p in layout.dirs.values():
        dev=p.parent.stat().st_dev
        check(min(shutil.disk_usage(p.parent).free,plan['quota_remaining_by_device'][str(dev)])>=usage[dev])
    return layout
