"""Original holder: prospective Q05 page citation assembly.
No I/O. No old file, booking, admission, reviewer or transport call.
The next verified dispatch must independently authenticate the actual new port,
its module location, claims, program pins, grant, and the generated draft.
"""
import re
from pathlib import Path

PAGE='DT_CONTROL_ACCESS_Q5_r3.md'
ACK='CLAIMS_DT_CONTROL_ACCESS_Q5_r3.txt'
ROLE=('DenseTNT','control-supervise','P12_DT_29Q05','P12_DT_29Q_AUDIT05',2)
FENCE=chr(96)*3

def require(ok,field):
    if not ok:raise ValueError(field)

def layout(port):
    require((port.PAGE,port.ACK)==(PAGE,ACK),'assigned pair')
    require(ACK=='CLAIMS_'+Path(PAGE).stem+'.txt','adjacency')
    require(port.EXPECTED==ROLE and port.TIMEOUT==172800 and port.WALL==86400,'account role')
    require((port.MAX_BYTES,port.MAX_INODES)==(64<<20,64),'ceilings')

def cited(*,draft,source,plan_row,port):
    """Work on a newly assembled, unissued draft for the signed new program.
    Source is the independently authenticated public dispatch, never a private page.
    The plan row is copied literally from its claims block. Leave each access path,
    the declared roles and the original command binding untouched.
    """
    layout(port)
    require(type(draft) is bytes and type(source) is bytes and type(plan_row) is str,'sources')
    require(b'\r' not in draft and draft.endswith(b'\n'),'serialization')
    public=source.decode('utf-8-sig').split(FENCE+'claims\n',1)[1].split(FENCE,1)[0].splitlines()
    require(public.count(plan_row)==1 and re.fullmatch(r'C[0-9]+ \| plan \| [A-Za-z0-9._-]+',plan_row),'dispatch plan')
    tag=plan_row.split()[0]
    mark='['+tag+']'
    lines=draft.decode('utf-8').splitlines(keepends=True)
    require(lines[-1]==FENCE+'\n' and lines.count(FENCE+'claims\n')==1,'claims')
    boundary=lines.index(FENCE+'claims\n')
    require(all(not line.startswith(tag+' | ') for line in lines[boundary+1:]),'fresh plan')
    access=lines[lines.index(FENCE+'access\n')+1:boundary-1]
    for name in (PAGE,ACK):
        for act in ('READ','WRITE'):
            require(sum(row.startswith(act+' | pc | ') and row.split('#',1)[0].rstrip().endswith('\\'+name)
                        for row in access)==1,'private pair')
    for old in ('DT_CONTROL_ACCESS_Q5.md','CLAIMS_DT_CONTROL_ACCESS_Q5.txt'):
        require(all(not s.split('#',1)[0].rstrip().endswith('\\'+old) for s in access),'retired page')
    # Match the actual affected descriptions, independent of line offsets in the new order.
    fragments=(('A failed supervisor may check only the fixed failed marker',1),
               ('First occupancy name only',1),('Exclusive scopes only',1),
               ('Public administrative state only',8),('Only the frozen supervisor resource checks',1))
    updated=lines.copy()
    changed=[]
    for fragment,count in fragments:
        group=[i for i,line in enumerate(lines[:boundary]) if fragment in line]
        require(len(group)==count,'cited role count')
        for i in group:
            row=lines[i]
            start=row.index(fragment)
            pos=row.index('[C',start)
            require(mark not in row and i not in changed and
                    (i<lines.index(FENCE+'access\n') or row.index('#')<start),'citation position')
            updated[i]=row[:pos]+mark+row[pos:]
            require(updated[i].replace(mark,'',1)==row,'reversible')
            changed.append(i)
    require(len(changed)==12,'twelve citations')
    updated.insert(-1,plan_row+'\n')
    return ''.join(updated).encode('utf-8'),tuple(i+1 for i in sorted(changed))