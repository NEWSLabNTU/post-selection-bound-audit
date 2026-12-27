from c14 import *
import base64
d=T/'cl1314_wf9_parent'
ss=ssh/'9654_10.4.42.241'
rec=d/'RECEIPT_WF9_9654.json'
assert h(rec)=='7f8a85ef180ac5dd356d5bfae7390af2846a62f826a46cef043c407d4196ada5'
r=j(rec)
assert all(h(Path(i))==s for i,s in r['records'].items())
grant=j(d/'ACTIVE.json')
for k,p in {'owner':Y/'OWNER_WF9.txt','review':U/'rvWF9.txt','release':Y/'RELEASE_WF9a.txt','request':Y/'REQUEST_WF9_CL1314_r2.md','claims':Y/'CLAIMS_REQUEST_WF9_CL1314_r2.txt','files':d/'FILES.json','zip':d/'ENTRY.zip','chain':d/'CHAIN.json'}.items():assert grant[k]==h(p)
assert all(r[k]==grant[k] for k in ('chain','review','release','run'))
c=j(d/'CHAIN.json')
for group,root in [('files',d),('site',T),('approvals',Y)]:
 assert all(h(root/q)==pin for q,pin in c[group].items())
raw=(d/'dispatch.sh').read_bytes().replace(b'@ZIP@',base64.b64encode((d/'ENTRY.zip').read_bytes())).replace(b'@GRANT@',base64.b64encode((d/'ACTIVE.json').read_bytes())).replace(b'@GH@',h(d/'ACTIVE.json').encode())
assert raw==(d/'SEND_ONCE.sh').read_bytes()==(ss/'request.txt').read_bytes().replace(b'\r\n',b'\n')
m=j(ss/'meta.json')
assert m==r['ssh'] and m['n']==9654 and m['host']=='10.4.42.241'
assert m['request_sha256']==h(d/'SEND_ONCE.sh') and m['stdout_sha256']==h(ss/'stdout.txt')
assert m['stderr_sha256']==h(ss/'stderr.txt') and not (ss/'stderr.txt').stat().st_size
outer,raw,complete=t(ss/'stdout.txt').splitlines()
assert outer=='OUTER 0' and raw.startswith('raw.json ') and complete.startswith('complete.json ')
x=json.loads(raw.split(' ',1)[1])
z=json.loads(complete.split(' ',1)[1])
assert x==r['child_wait'] and z==r['complete'] and z['pid']==x['pid']==2774857
assert z['run']==x['run']==grant['run']=='WF9-CL1314-a01'
assert x['rc']==r['outer_wait']==m['rc']==0 and r['downstream_release'] is False
assert z['count']==z['exceptions']==9 and z['scoring_reads']==0
print('WF9 original receipt',h(rec),len(r['records']),'pins, 15 entry, 3 authority, 2 site. PASS')
print(m['start'],m['end'],'one original issue, three returns 0, empty stderr, child',z['pid'])
print('9 inputs 9 specified exceptions 0 scoring reads. No denominator decision, no downstream release.')
print('Raw dispatch exact. Windows request copy matches after CRLF to LF only. No source file or exception record opened here.')
