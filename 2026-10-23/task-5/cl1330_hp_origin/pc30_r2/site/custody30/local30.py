"""Deferred Q10 in the original reader domain. No file action at import, factory or attach."""
import io,json,math,sys
from pathlib import Path
from types import SimpleNamespace as NS
from .channel import H,need

# join_stats.py fce6020c672465f8592692543daaf175ab4d70bf2c1931b377fd9a768845f8f1 L12-14
def stats():
    return NS(SHOW_W=30,SHOW_D=5,
        L_BANDS=(('L=1-26',1,26),('L=27-52',27,52),('L>=53',53,10**9)),
        V_BANDS=(('v0<0.5',-math.inf,0.5),('0.5<=v0<5',0.5,5.),('v0>=5',5.,math.inf)))

def supply_q10(rows,common,groups,order):
    ids=sorted(r['window_id'] for r in rows)
    need(len(ids)==len(set(ids))==4817 and ids==list(common['keys']) and H('\n'.join(ids).encode())==order)
    t={'window key':common['keys'],'recording':common['recording'],'vehicle-day':common['day'],
       'vehicle':common['vehicle'],'date':common['date'],'H5 group':groups}
    need(all(len(v)==4817 for k,v in t.items() if k!='H5 group'))
    out={k:sorted({str(x).encode() for x in v}) for k,v in t.items()}
    need(all(v and all(v) for v in out.values()))
    return out

class Local:
    def __init__(self,t):self.t=t
    def verified_inputs(self,b):
        tokens={}
        return self._rows(b,tokens),stats(),tokens
    def _rows(self,b,tokens):
        # First iteration only in Provider.prepare after signed session.preflight,
        # load_modules, U.population and the original seal check. Same Q10 sources
        # as cl1230b_offline/check_run_2.py L23-38. Never open the label file.
        from supply import COMMON,ORDER,A1
        from config30 import ORIGINAL
        from q6 import separate
        need(self.t.plan.order==ORDER and b.pid==__import__('os').getpid())
        need(H(self.t.original_config)==ORIGINAL)
        cfg=json.loads(self.t.original_config)
        need(cfg['a1']['seal_manifest_sha256']==A1)
        cache=Path(cfg['reader']['cache_dir'])
        need(str(cache)=='/home/thsxw/cl999_ho7b_decision/cache')
        cp=Path(cfg['a1']['root'])/'common.npz'
        separate(self.t.plan.leaf,(str(cp),str(cache)))
        raw=(cache/'WINDOWS.jsonl').read_bytes()
        need(H(raw)==cfg['reader']['cache_windows_sha256']==cfg['child']['cache_index_sha256'])
        rows=[json.loads(x) for x in raw.splitlines() if x.strip()]
        need(len(rows)==4817)
        names=[]
        for row in rows[::50]:
            rel=Path(row['meta_file'])
            need(not rel.is_absolute() and '..' not in rel.parts and str(rel)==row['meta_file'])
            meta=(cache/rel).read_bytes()
            need(H(meta)==row['meta_sha256'])
            item=json.loads(meta)
            need(item['window_id']==row['window_id'])
            if item.get('h5_group'):names.append(item['h5_group'])
        blob=cp.read_bytes()
        need(H(blob)==COMMON)
        common=sys.modules['join_labels'].read_package(io.BytesIO(blob))
        tokens.update(supply_q10(rows,common,names,ORDER))
        del blob,common,raw
        yield from rows
