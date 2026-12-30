"""Fresh synthetic 29Q aggregate inputs. No past run or fixture is loaded."""
import json
import history_d1 as h
import summary_d1 as d
import counts_e as e

# n, anchor m/s, witnessed physical replacement, only observed time / position.
ROWS = ((14,.01,False,-2,-2), (15,.05,False,-1,6), (31,.5,False,-3,-4),
        (32,5.,True,-1,2), (44,None,False,-1,10), (45,.01,True,-2,-2),
        (64,.5,False,-1,6), (65,5.,True,-1,20), (32,.5,False,-1,2))


def make(s, unknown=False):
    refs,windows,menus = [],[],[]
    clock = tuple((j-20)/10 for j in range(21))
    for j,(n,v,yes,t,x) in enumerate(ROWS):
        key='paper-'+str(j)
        actors=tuple('toy'+str(i) for i in range(n))
        extra=('rec'+str(j),'day'+str(j//2)) if s.domain=='nuPlan_dev' else ()
        refs.append(h.Ref(key,'ego',actors,*extra))
        pose=[None]*21
        if j!=2:
            pose[-3]=(-5. if j==3 else -6.,0.,0.)
        pose[-2:]=[(-3.,0.,0.),(0.,0.,0.)]
        point=[None]*21
        point[t]=(x,0.)
        tracks=tuple((person,tuple(point)) for person in actors)
        windows.append(h.Window(key,'ego',clock,tuple(pose),v,tracks))
        # A different action witness at the same pool size, independent of n.
        pairs=((actors[0],actors[-1]),) if yes else ()
        if unknown and j==8:
            pairs=None
        menus.append(h.Menu(key,s.domain,s.model,n,actors[:31],actors[31:],pairs))
    contract=h.Contract(s.domain,s.model,.1,21,tuple(refs))
    args=contract,tuple(windows),tuple(menus)
    base=d.report(*args)
    return base,e.increment(*args,base)


def w29(s,base,inc):
    """Build wire-format examples independently from named legacy components."""
    doc=json.loads(inc)
    fields={}
    def take(prefix,row,coarse=False):
        for k,v in row.items():
            if k!='metrics':
                fields[prefix+'.'+k]=v
                continue
            for metric,obj in v.items():
                path=prefix+'.metrics.'+metric
                if coarse and metric=='speed':
                    suffix=prefix.split('.',1)[1]
                    fields['count.'+suffix]=obj['speed_bins_n']+[obj['missing']]
                    fields[path+'.valid+q+speed_bins_share']={x:obj[x] for x in ('valid','q','speed_bins_share')}
                else:
                    fields[path]=obj
    for name in ('all','all_eligible','near','near_eligible'):
        take(name,base[name])
    for axis,block in zip(('le14','15-31','gt31'),base['by_womd_count']):
        for k in ('all','eligible'):
            take('by_womd_count.'+axis+'.'+k,block[k],True)
    for section in ('coarse_no_unknown','inside_gt31'):
        for tag,items in doc['counts'][section]:
            tag={'0-14':'le14','32+':'gt31'}.get(tag,tag)
            for k,v in zip(['all','eligible','no','unknown'][-len(items):],items):
                fields['count.'+tag+'.'+k]=v
    meta={k:v for k,v in base.items() if k not in ('all','all_eligible','near','near_eligible','by_womd_count')}
    if s.model=='MTR':
        meta.update(count_unit=doc['unit'],pool=doc['pool'],count_columns=doc['anchor_mps'])
        return dict(definitions=meta,fields=fields)
    meta.update({k:doc[k] for k in ('unit','pool','anchor_mps','supports')})
    return dict(axes=meta,new=fields,state='aggregate',pending={},reuse=[],gaps=[],
                absent_windows={'qualification':0,'anchor_mps':1})
