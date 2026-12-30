"""Eight invented projections. No dependency on the hand-computed result table."""
from dense_port import Authority, Record
from dense_join_l import Slice, Witness
from route_h import Proof

# Native menu order. Each line gives key, original index, pre-truncation N,
# anchor speed, object x at anchor and x on frame 19 for the nearest actor.
DESIGN = (
    ("F", 70, 32, 0.,    6,    -3),
    ("B", 30, 14, .05,   None, -2),
    ("E", 95, 45, 5.,    5,    -8),
    ("A", 12,  0, None,  None, None),
    ("D", 50, 31, .5,    2,    None),
    ("C", 85, 65, 1.,    10,   -7),
    ("G", 20, 44, .02,   20,   None),
    ("H", 40, 15, 6.,    8,    None),
)
PROOF = Proof(True, True, True, True, True, True, True)
BATCH = "toy:formal-B:cohort"
EMPTY = (None,)*39


def trajectory(x19, x20, ego=False, gap=False):
    sequence = [EMPTY]*21
    # Ego is absent at 18. The other centre at the fixed origin must be ignored.
    for i, x in ((18, 0 if gap else None), (19,x19), (20,x20)):
        if x is None:
            continue
        row = list(EMPTY)
        row[:2] = x, 0
        row[32] = (i-20)/10
        if ego:
            row[33:35] = 0, 1
        sequence[i] = tuple(row)
    return tuple(sequence)


def example(letter, index, n, speed, last, prev):
    k = "toy:" + letter
    slots = tuple(range(min(n,31)+1))
    outer = tuple(range(32,n+1))
    # If there is an outside pool it contains the closest actor; no reranking.
    closest = outer[-1] if outer else n
    def actor_track(i):
        if i == 0:
            return trajectory(-4,0,ego=True)
        if i == closest:
            return trajectory(prev,last,gap=letter=="G")
        return trajectory(50,None) if letter=="B" else trajectory(None,50)
    history = {"slot_ids":slots, "cand_ids":outer}
    for prefix, ids, width in (("s0",slots,32),("cand",outer,len(outer))):
        matrix = tuple(actor_track(i) for i in ids) + ((EMPTY,)*21,)*(width-len(ids))
        history[prefix+"_obj_trajs"] = matrix
        history[prefix+"_obj_trajs_mask"] = tuple(
            tuple(frame[0] is not None for frame in frames) for frames in matrix)
    past = {"id":k, "pose":(1,2,0), "N":n, "L":len(outer),
            "origin":"toy:independent-past:K31", "speed":speed, "history":history}
    witnesses = tuple((f"R:{i}:{j}",tuple(s for s in slots if s != old)+(new,),old,new)
                      for i,old in enumerate(slots[1:],1) for j,new in enumerate(outer))
    return Slice(k,k,0,20,(1,2,0),slots,outer,index,past,Witness(k,BATCH,witnesses))


def independent():
    # A second, literal prescription of the authorized native and evaluation orders.
    layout = (("F",70,31,1), ("B",30,14,0), ("E",95,31,14), ("A",12,0,0),
              ("D",50,31,0), ("C",85,31,34), ("G",20,31,13), ("H",40,15,0))
    pose = "toy:pose:0x1.0000000000000p+0,0x1.0000000000000p+1,0x0.0p+0"
    original = tuple(Record("toy:"+k,"toy:"+k,index,"toy:o0",pose,
                            tuple("toy:o"+str(i) for i in range(1,used+1)),
                            tuple("toy:o"+str(i) for i in range(32,32+extra)))
                     for k,index,used,extra in layout)
    evaluated = (("toy:A",12,0),("toy:G",20,6),("toy:B",30,1),("toy:H",40,7),
                 ("toy:D",50,3),("toy:F",70,5),("toy:C",85,2),("toy:E",95,4))
    return Authority("toy:A04:DenseTNT",("toy:B06:original","toy:B07:verified-join",
                     "toy:B08:two-volumes"),BATCH,"toy:F0-29","toy:all-evaluated",
                     original,evaluated,"toy:independent-past:K31")


def sample():
    return tuple(example(*row) for row in DESIGN)
