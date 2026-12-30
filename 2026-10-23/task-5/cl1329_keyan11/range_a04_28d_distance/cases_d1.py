"""New 28D-01 hand cases only. All positions in metres; ticks end at the anchor."""
POSE=(None,)*17+((-12.,0.,0.),None,(-6.,0.,0.),(0.,0.,0.))
LEFT=((-9.,0.),(0.,0.),(-5.,0.),None)
CASES=(
    ('A',1.,(LEFT,)),
    ('B',2.,(LEFT,(None,None,None,(12.,0.)))),
    ('C',0.,((None,(0.,0.),None,None),)),
    ('D',3.,(((-6.,0.),None,(-6.,8.),(3.,4.)),)),
    ('E',0.,()),
    ('F',7.,(((-6.,8.),None,None,(0.,20.)),)),
)
def sample(h,domain,model):
    refs=[]; windows=[]; menus=[]
    for k,speed,tails in CASES:
        keys=tuple('object-'+str(j) for j in range(len(tails)))
        r=h.Ref('art-'+k,'art-ego',keys,*(() if domain=='WOMD' else ('rec-'+k,'day-'+k)))
        refs.append(r)
        poses=tuple((key,(None,)*17+t) for key,t in zip(keys,tails))
        windows.append(h.Window(r.key,r.ego,tuple((t-20)*.1 for t in range(21)),POSE,speed,poses))
        menu=((keys[0],keys[1]),) if len(keys)==2 else ()
        menus.append(h.Menu(r.key,domain,model,len(keys),keys[:1],keys[1:],menu))
    return h.Contract(domain,model,.1,21,tuple(refs)),tuple(windows),tuple(menus)
