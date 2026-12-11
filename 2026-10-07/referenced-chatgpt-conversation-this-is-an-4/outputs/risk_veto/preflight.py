from common import *
import zipfile
from calibrate import threshold,accepted
def main():
    if not (ROOT/'ASSETS_MANIFEST.json').exists():
        with zipfile.ZipFile(ROOT/'assets.zip') as z:
            manifest=json.loads(z.read('ASSETS_MANIFEST.json'))
            for n,h in manifest.items():
                assert not Path(n).is_absolute() and '..' not in Path(n).parts and ':' not in n
                data=z.read(n);assert hashlib.sha256(data).hexdigest()==h
                q=ROOT/n;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(data)
            write(ROOT/'ASSETS_MANIFEST.json',manifest)
    else:
        for n,h in read(ROOT/'ASSETS_MANIFEST.json').items():assert sha(ROOT/n)==h
    assert torch.__version__=='2.7.1+cpu';setup('cpu');assert not torch.cuda.is_available()
    for kind in ['risk','score']:
        for a in [[1.,2.,3.,4.],[1.,1.,2.,2.],[]]:
            for n in range(len(a)+1):
                r=threshold(a,kind,n);assert sum(accepted(v,r,kind) for v in a)==r['count']<=n
    # Stable old B decisions are checked now using features/checkpoint only, never test labels.
    count=0
    for model in PLAN['models']:
        for f in range(5):
            for seed in PLAN['seeds']:
                root=BASE/'results/refit/B'/model/str(f)/'all'/str(seed)
                meta=e.verify(root/'complete.json');step=meta['continuous_updates'];state=torch.load(root/str(step)/'ranker.pt',weights_only=True,map_location='cpu')
                m=ranker();m.load_state_dict(state['state_dict']);m.eval()
                paths=[(sid,INPUT/'outer_features'/model/str(f)/'test'/(sid+'.npz')) for sid in PANEL['splits'][str(f)]['outer_test']]
                b=SceneBatch(paths,model,'cpu');scores=b.arrays(m)
                for sid,score in scores.items():
                    old=npz(root/str(step)/'scores'/(sid+'.npz'))['scores'];assert np.allclose(score,old,atol=1e-6,rtol=1e-6)
                    ix,ss=subset(score,PANEL['native_N'][model][sid],OLD['K'][model]);jx,_=subset(old,PANEL['native_N'][model][sid],OLD['K'][model]);assert ix==jx
                    count+=1
    write(RESULT/'preflight.json',dict(passed=True,old_B_decisions_replayed=count,CPU=True,GPU=False,all_scene_tokens_unchanged=True,threshold_tie_tests=True,contract=contract(),baseline_source_hash=sha(BASE/'results/tables/per_scene.csv')))
    print('PREFLIGHT_PASS',count,flush=True)
if __name__=='__main__':main()
