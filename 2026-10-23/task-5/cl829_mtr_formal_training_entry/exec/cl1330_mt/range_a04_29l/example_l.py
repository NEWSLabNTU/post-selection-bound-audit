"""Artificial histories for the sole 29L composition check. No file readers."""
import mtr_projection_h as mt
from route_h import Scope, Proof, Offer
from connect_l import Batch

TARGET = Scope('WOMD','MTR','@toy','@main','@sequence','@full')
PROOF = Proof(True,True,True,True,True,True,True)
SIGNED = Offer(TARGET,'28D01','by_womd_count.15-31.all.metrics.speed.speed_bins_n+missing',
               'windows|non_ego_pre|anchor_mps|[0,.5),[.5,5),[5,inf),missing|15-31|all',
               '@first',True,PROOF)
CHILD = Offer(TARGET,'28E','counts.inside_gt31.65+.eligible',
              'windows|non_ego_pre|anchor_mps|[0,.5),[.5,5),[5,inf),missing|65+|eligible',
              '@second',True,PROOF)
OPEN = Offer(TARGET,'28D01','near_eligible.metrics.brake',
             'coarse|near_eligible|brake|anchor_mps<.05|own_valid+missing',
             '@unsigned',False,PROOF)
OFFERS = SIGNED, SIGNED, CHILD, OPEN

# Artificial geometry in metres. A closer point at slot 17 has no valid ego.
N = (0,14,15,31,32,32,44,45,64,65)
V = ((0,0),(.05,0),(.5,0),None,(0,0),(0,.5),(3,4),(.04,0),(0,5),None)
PRE = (None,-2,-3,None,-3,-2,1,1,6,-3)
END = (None,10,None,None,5,10,None,2,20,None)


def track(member, points):
    xy = tuple((points[t],0) if t in points and points[t] is not None else None
               for t in range(21))
    return mt.Track(member,tuple(p is not None for p in xy),xy)


def fixture():
    order, fields = [], []
    for i,n in enumerate(N):
        lex = 9-i
        key, scene, ego = 'toy_key_'+str(lex), 'toy_scene_'+str(i), 'toy_ego'
        pos = 100+3*i
        roster = tuple('toy_member_'+str(k) for k in range(n))
        kept, rest = roster[:31], roster[31:]
        pads = (None,)*(31-len(kept))
        names = (ego,) + kept + pads
        signed = None if i==5 else tuple((a,b) for a in kept for b in rest)
        order.append(mt.Original(key,scene,pos,lex,ego,roster,names,rest,signed))
        actions = [(0,None,None)]
        actions.extend((1,k,None) for k in range(1,len(kept)+1))
        actions.extend((2,k,j) for k in range(1,len(kept)+1) for j in range(len(rest)))
        xyz = {20:0} if i==3 else {18:-12 if i==6 else -8,19:-4,20:0}
        origin = track(ego,xyz)
        others = []
        for k,name in enumerate(roster):
            if k == (31 if rest else 0):
                others.append(track(name,{17:0,19:PRE[i],20:END[i]}))
            else:
                last = None if i in (2,3,9) else (20 if i==6 else 30)
                others.append(track(name,{17:0,20:last}))
        slots = (origin,) + tuple(others[:31]) + pads
        fields.append(mt.Fields('@toy',key,scene,pos,lex,roster,slots,tuple(others[31:]),
                                tuple(range(-2000,1,100)),((0,1),)*21,V[i],
                                None if i==8 else tuple(actions)))
    return Batch(TARGET, mt.Receipt('WOMD','MTR','@toy',True,True,True,True,tuple(order)),
                 tuple(fields))


def example():
    """Minimal offline call. Keep the result in memory."""
    from connect_l import connect
    return connect(TARGET, PROOF, OFFERS, fixture())
