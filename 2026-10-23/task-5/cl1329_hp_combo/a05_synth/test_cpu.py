import sys,os,socket
from pathlib import Path
sys.path.insert(0,str(Path(__file__).with_name('combo05.zip')))
import torch,combo05 as c
torch.set_num_threads(1)
torch.use_deterministic_algorithms(True,warn_only=False)
class Toy(torch.nn.Module):
    def __init__(self,change):
        super().__init__()
        self.change=change
    def _forward(self,feed):
        agents=feed['agents_in'][:,0,:,0]
        swapped=(agents>=20)
        n=agents.size(0)
        x=-swapped.sum(dim=1).float()
        if self.change:
            # Favour high candidate IDs to force distinct U-only keys.
            x-=((agents==28).any(dim=1).float()*.5)
        y=torch.zeros((n,6,60,5))
        y[:,:,:,0]=x[:,None,None]
        p=torch.zeros((n,6));p[:,0]=1
        return dict(predicted_trajectory=y,predicted_probability=p)
def trial(seed,change):
    ad=c.adapter.LabelFreeAutoBot(Toy(change),'cpu',{})
    pkt=c.run_seed(seed,ad)

    return pkt
if __name__=='__main__':
    packets={};exits={}
    for s in c.SEEDS:
        packets[s]=trial(s,False)
        exits[s]=0
    good=c.accept(packets,exits)
    print(good,flush=True)
    assert good['comparisons']==[24]*6
    s=c.SEEDS[0]
    packets[s]=trial(s,True)
    info=c.accept(packets,exits)
    print(info,flush=True)
    assert info['missing_O']==[True,False,False] and info['counts'][0][3]>0
    for case in ('byte','swap','exit','eof','extra'):
        pp,ee=packets.copy(),exits.copy()
        if case=='byte':pp[s]=pp[s][:-1]+bytes([pp[s][-1]^1])
        if case=='swap':pp[s]=pp[c.SEEDS[1]]
        if case=='exit':ee[s]=81
        if case=='eof':pp[s]=pp[s][:-1]
        if case=='extra':pp[s]+=b'x'
        try:c.accept(pp,ee)
        except ValueError:pass
        else:raise AssertionError(case)
    print('five rejections PASS')

