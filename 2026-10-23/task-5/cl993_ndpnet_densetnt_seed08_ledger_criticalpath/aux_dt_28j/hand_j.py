"""Tiny artificial data in memory. Only existing record classes are imported. No old run."""
from pathlib import Path
import sys
root=Path(__file__).resolve().parent
sys.path[:0]=[str(root)]+[str(root.parent/f) for f in ('aux_ad2_pc28','aux_w10_index28','aux_W10_28h')]
import route10 as r
from shared_j import Base, Window, Consumed, T3, T4
import numpy as np
from dataclasses import replace
from copy import deepcopy

a,x=r.ad,r.ix
seeds=a.SEEDS
slots=tuple('toy:slot'+str(i) for i in range(31))
outside=('toy:z','toy:b','toy:a')+tuple('toy:q'+str(i) for i in range(30))


def hand(arms,seed=seeds[0],*,glitch=False,barren=False):
    phase='T3' if arms==T3 else 'T4'
    src=('toy:formal-B','toy:anchor:'+seed,'toy:weight:'+seed)
    access='toy:'+phase+':access:'+seed
    products=tuple(a.Product(a.MODEL,seed,k,idx,'toy:seal:'+k+idx,
                             ('toy:piece:'+k+idx,),src,'toy:menu:'+k) for k,idx in arms)
    basis=[]; main=[]; full=[]; heads=[]; refs=[]; pairs=[[],[]]
    cols=[[] for p in products]
    for row in range(6):
        # Source position 0 filtered before entry, five matched scenes and one no-replacement scene.
        pos=row+1
        key='toy:scene'+str(pos)
        can=(row!=5 and not barren)
        out=outside if can else ()
        loc=x.U32(key,'toy:row'+str(pos),'toy:band'+str(pos))
        org=r.Original(loc,('toy:u32',str(pos)),'toy:original-interval') if can else None
        h=pos if can else 0
        basis.append(Window(pos,key,slots,out,20,h,('R',slots[0],outside[0]) if can else None,org))
        main.append(a.Common(key,'toy:roster',(),org.row if can else (),org.interval if can else 'toy:na'))
        groups=[]
        for j,p in enumerate(products):
            tag=p.members[0]
            if p.method=='N2':
                e=int(p.index)
                keys=[('S0',)]+[('D',s) for s in slots]+[('R',s,k) for s in slots for k in out]
                moved=slots+out
                syms=tuple((tag,key,k,moved) for k in keys)
                native=(22 if e else 24) if can else 26
                ade=[native]*len(keys)
                if can:
                    # z is worse on epsilon 0, two best ties b and a. Original choice z.
                    ade[32:35]=[16,22,22] if e else [27,21,21]
                target=(6 if e else 3) if can else 0
                pair=dict(scenario_id=key,L_w=len(out),J0_s=20,J0_t=native,
                          H_s=h,H_t=target,g_ss=h,g_tt=target,absdJ0=native-20,
                          g_st=(6 if e else -3) if can else 0,same_a=int(can and e==1),
                          a_s='1|toy:z' if can else None,
                          a_t=('1|toy:z' if e else '1|toy:a') if can else None,
                          both_abstain=0,rho_D=(None if (not can or (not e and pos==5)) else 0.5))
                pairs[e].append(pair)
            else:
                if p.method=='N1':
                    syms=tuple((tag,key,('N1',s,q),(s,)) for s in slots for q in range(len(out)))
                else:
                    syms=tuple((tag,key,('N1b',q),slots) for q in range(31*len(out)))
                ade=[20]*len(syms)
                if can:
                    ade[0],ade[1],ade[32],ade[33],ade[-1]=18,22,14,17,13
            groups.append((p,syms))
            cols[j].append((pos,key,tuple(zip(syms,ade))))
        full.append((pos,key,tuple(groups)))
        if can:
            refs.append(org)
            if phase=='T3':
                local=tuple(q for q in range(1023) if q%33!=32)
                joint=tuple(range(992))
                m=x.Match(pos,key,x.Head('N1',local),x.Head('N1b',joint),row,loc)
                heads.append((m,org,tuple(groups[0][1][k] for k in local),groups[1][1][:992]))
    M=np.tile(np.arange(6,dtype=np.int32),(20000,1))
    if glitch:
        M[0]=5
    b=Base(a.MODEL,seed,src,tuple(basis),M)
    result=tuple(Consumed(access,p,tuple(c)) for p,c in zip(products,cols))
    if phase=='T4':
        return (b,access,products,result),tuple(refs)
    route=r.Routed(seed,access,a.Main(seed,src,True,True,tuple(main)),tuple(full),tuple(heads))
    return (b,route,result,tuple((products[j+2],tuple(pairs[j])) for j in range(2))),tuple(refs)


def check(name,value,expect):
    print(name,'observed='+repr(value),'expected='+repr(expect),flush=True)
    if value!=expect: raise AssertionError(name)


def reject(name,fn,reason):
    try:
        fn()
    except ValueError as exc:
        check(name,str(exc),reason)
    else:
        check(name,'accepted',reason)


def edit(rows,i,new):
    seq=list(rows)
    seq[i]=new
    return tuple(seq)


def change(g,j,fn):
    rec=g.rows[j]
    return replace(g,rows=edit(g.rows,j,fn(rec)))
