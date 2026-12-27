"""Original custodian only, after a real terminal handoff. No polling or CLI."""
from pathlib import Path
from datetime import datetime
import json,os
import capture08 as cap

TAG='closed08_admin30'
CMD='/usr/bin/python3 -IBS -'
TRANSPORT='7a9307045cef25467733b7dd8b07f3741735ff408766d916fde02290aa2c5b33'
CAPTURE='6921b4dcac72d779e58fb6e668a6a9f611384e241d45cfd69b3c6d86733f704d'
SUFFIX=('cmd','input.sha256','out','err','status')
need=cap.need

def receipt(parts,output_sha):
    """Verify original saved PC bundle on the authenticated channel, never by its name alone."""
    need(set(parts)==set(SUFFIX) and parts['cmd']==CMD.encode())
    need(parts['input.sha256']==CAPTURE.encode() and parts['err']==b'')
    begin,end,rc=json.loads(parts['status'])
    a,b=map(datetime.fromisoformat,(begin,end))
    need(a.utcoffset() is not None and b.utcoffset() is not None and a<=b and type(rc) is int and rc==0)
    raw=parts['out']
    need(cap.sha(raw)==output_sha)
    t=json.loads(raw)
    need(cap.enc(t)==raw and t['run']==cap.RUN and t['state']=='ADMIN_CLOSED' and t['exit']==0)
    need(t['production_only'] is True and t['release'] is False and t['science07']=='NOT_ACCEPTED')
    need(t['common']=='UNRESOLVED' and t['prior07']==cap.ORIG['07'][-1] and t['prior07_C_exit']==1 and t['prior07_C_end']=='UNKNOWN')
    need((t['start'],t['issue'],t['release_sha'],t['package'])==(cap.START,cap.ISSUE,cap.REL,cap.PACKAGE))
    need(all(cap.digest(t[k]) for k in ('closed','census_sha','ordered')))
    need(set(t['arms'])=={'formal','certificate'})
    for arm in t['arms'].values():
        need(arm['exits']==[0,0] and cap.digest(arm['receipt']) and cap.digest(arm['runtime']))
        need(set(arm['pins'])=={'HEADER.json','RUN_IDENTITY.json','LEDGER.jsonl','READBACK.json'})
        need(all(cap.digest(v) for v in arm['pins'].values()))
    need(t['arms']['formal']['receipt']=='0689f095f00dae8e26cccc1d725d282bb67158d1ec4a6bc6e29ea8621d16c439')
    need(t['arms']['formal']['runtime']==t['arms']['certificate']['runtime'])
    cap.validate_summary(t['summary'],t['union'])
    need(t['masks'] is None and t['columns']==cap.COLUMNS and t['census']['hold_N4'] is False)
    need(t['gap_count']==t['summary']['winner_changes'] and t['gap_bound_checked'] is True)
    return dict(begin=begin,end=end,rc=rc,sha256={k:cap.sha(v) for k,v in parts.items()},
                closed=t['closed'],census=t['census_sha'],release=False)

def take_once(contact08,custody):
    """Never call to check for completion. Supplied original custody owns and consumes
    the real administrative receipt right. No other desktop terminal path is enabled.
    """
    here=Path(__file__).resolve().parent
    root=here.parent/'link08prod'
    need(Path(contact08.__file__).resolve()==root/'contact08.py' and contact08.w==root)
    need(cap.sha((root/'contact08.py').read_bytes())==TRANSPORT)
    body=(here/'capture08.py').read_bytes()
    need(cap.sha(body)==CAPTURE)
    paths={k:root/(TAG+'.'+k) for k in SUFFIX}
    need(not any(os.path.lexists(p) for p in paths.values()))
    need(custody.claim_terminal_once(cap.RUN,cap.START,cap.ISSUE,TRANSPORT,CAPTURE,TAG,CMD) is True)
    live=contact08.deliver(TAG,CMD,body)
    return receipt({k:p.read_bytes() for k,p in paths.items()},cap.sha(live))
