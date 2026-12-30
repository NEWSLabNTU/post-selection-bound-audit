"""Two invented fixtures only. No registration or training claims."""
import common_link as h
import numpy as np

# Number of scenes, empty menu, artificial column count, direct and movement flags.
CASES={'AutoBot':(5,1,20,(0,1,2),(2,3)), 'Wayformer':(6,4,36,(1,3,4),(0,1,5))}
def test_view(name):
    n,empty,width,d,m=CASES[name]
    names=tuple(('mock_'+name+str(i),'flag') for i in range(width))
    return h.View(name,'F0',names,tuple(name+'-key'+str(i) for i in range(n)),
                  tuple(name+'-anchor'+str(i) for i in range(n)))

def xy(x,y):
    return np.broadcast_to(np.array([x,y],float),(30,2)).copy()

def raw(name):
    view=test_view(name)
    n,empty,width,d,m=CASES[name]
    roster=tuple(range(2 if name=='AutoBot' else 32))
    seeds=[]
    for j,tag in enumerate(h.TAGS):
        rows=[]
        for i,key in enumerate(view.axis):
            out=(90,) if i!=empty else ()
            acts=(('S0',None,None),)+tuple(('D',k,None) for k in roster[1:])
            acts+=tuple(('R',k,z) for k in roster[1:] for z in out)
            p=np.zeros((len(acts),30,2))
            p[0]=xy(1.,.5)
            p[1:]=p[0]
            if out:
                p[len(roster)]+=xy(.375,.5)*(j+1)
                p[len(roster)+1:]+=xy(3.,0.)
            features=np.zeros(width)
            features[0]=i in d
            features[1]=i in m
            rows.append(dict(key=key,fold=i%5,slots=roster,outside=out,actions=acts,top_m=p,x=features))
        seeds.append((tag,tuple(rows)))
    return dict(cell=name,columns=view.columns,axis=view.axis,seeds=tuple(seeds))

def toy_generate(cell,view,world):
    # Explicit mock vectors, not the method for converting a real F0 into a target.
    rows=[]
    for r,pin in zip(cell.records[0],view.pins):
        y=xy(1000.,500.)
        if world in ('both','direct') and r.x[0]:y+=xy(500.,-375.)
        if world in ('both','move') and r.x[1]:y+=xy(375.,500.)
        rows.append((r.key,pin,y))
    return cell.name,view.name,world,tuple(rows)

def mock_fit(cell,bank):
    # Fixed artificial response to non-collinear offsets. No solver and no fitting.
    for j,tag in enumerate(h.TAGS):
        for a in range(5):
            rows=[]
            for i,(r,(key,pin,target)) in enumerate(zip(cell.records[j],bank)):
                cal=xy(1000.,500.)
                u=target[0]-cal[0]
                direct=bool(u@np.array([4.,-3.])>0)
                move=bool(u@np.array([3.,4.])>0)
                arms=None
                if r.positions:
                    z=xy(0.,0.)
                    s=r.delta[0] if move else z
                    arms=dict(rg=0,rs=0,cg10=10,s10=10,pg=xy(500.,-375.) if direct else z,
                              ps=s,cg=direct,nh=False,n6=z,score=float((1 if move else -1)*625*(j+1)),
                              pick=0,s_on=move,s=s)
                train=dict(full=r.fold!=a,sparse=r.fold!=a and bool(r.x[0]))
                utility=dict(all_rows=r.fold!=a,menu=r.fold!=a and bool(r.positions))
                rows.append(dict(key=key,fold=r.fold,anchor=pin,target=target,cal=cal,speed=i,
                                 train=train,utility=utility,arms=arms))
            yield tag,a,tuple(rows)

def toy_weights(cell,b):
    t=1./(b.seed+1)
    w=h.Weights((1,1,0),(1,1,0,t),(1,1,0,0),(1,1,0,2*t))
    return {'low':w,'high':w},{i:h.Extra(xy(0,0),xy(0,0),b.arms[i]['s']*(b.seed/2)) for i in b.held}
