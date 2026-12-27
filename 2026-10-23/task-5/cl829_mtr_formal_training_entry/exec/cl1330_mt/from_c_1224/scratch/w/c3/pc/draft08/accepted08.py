"""08 C as accepted by the 08B supplement. Administrative reads only.
The original parent keeps its exit 1 and its stop mark. Exactly that one mark is known here; any other mark or digest refuses.
"""
import os,json
from pathlib import Path
from supervisor import need,read,sha,enc,HOME
import closed08 as c
P=c.NEXT
F='bd35a348bb93ea85067af664e3baeb51ffba648a74b68a91f52eaf5f972d40e9'
OUT=HOME/(c.RUN+'.CL1330_08B')
JOB=HOME/'MT_CL1330_08B'
KNOWN=sha(enc(dict(category='ValueError',parent=50724)))
FRAMES=[['caller.py',14,'<module>'],['control.py',106,'request'],['site139.py',129,'gpu_idle'],['site139.py',117,'assess30'],['pair139.py',16,'need']]
def marks():
    """Cheap part, repeated before every window: the one known mark, no new one, no common stop."""
    read(P/'HOLD',KNOWN)
    need(not os.path.lexists(P/'COMMON_STOP') and not os.path.lexists(P/'CLOSED.json'))
    for d in (OUT,JOB):
        need(not any(os.path.lexists(d/k) for k in ('HOLD','COMMON_STOP')))
def ended(pid,tick):
    try:v=(Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/c3/proc')/str(pid)/'stat').read_bytes().rsplit(b')',1)[1].split()
    except (FileNotFoundError,ProcessLookupError):return True
    return int(v[19])!=tick or v[0] in (b'Z',b'X')
def verify(g):
    marks()
    need(read(P/'EXIT')==b'1\n' and ended(50724,1141562446) and ended(75600,1142361740))
    need(read(OUT/'START',g['authority'])==read(JOB/'authority.json'))
    need(read(JOB/'EXIT')==b'0\n' and read(JOB/'receipt').splitlines()[-1]==b'SEALED 08B '+g['supplement'].encode())
    raw=read(OUT/'SUPPLEMENT',g['supplement']);z=json.loads(raw)
    need(enc(z)==raw and z['attempt']=='08B' and z['run']==c.RUN and z['authority']==g['authority'])
    need(z['start']==c.START and z['package']==c.PACKAGE and z['release_sha']==c.REL and z['issue']==c.ISSUE and z['prior07']==c.ORIG['07'][-1])
    need(z['scientific_release'] is z['release'] is False and z['production_only'] is True)
    need(z['science07']=='NOT_ACCEPTED' and z['common']=='UNRESOLVED')
    o=z['original']
    need(o['exit']==1 and o['closed'] is False and o['hold_sha']==KNOWN and o['exit_sha']==sha(b'1\n') and o['frames']==FRAMES)
    need(sha(read(P/'parent.log'))==o['log_sha'])
    m=z['summary'];n=z['census']
    need(m['windows']==n['windows']==32 and m['actions']==n['actions']==584 and n['hold_N4'] is False)
    need(z['arms']['formal']['receipt']==F and z['arms']['certificate']['exits']==[0,0])
    a=json.loads(read(P/'certificate.json',z['arms']['certificate']['receipt']))
    need(a['counts']==[32,584] and [x['rc'] for x in a['stages']]==[0,0] and a['pins']==z['arms']['certificate']['pins'])
    need(a['stages'][0]['pid']==75600 and a['runtime_end']==json.loads(read(P/'formal.json',F))['runtime_end'])
    return a
