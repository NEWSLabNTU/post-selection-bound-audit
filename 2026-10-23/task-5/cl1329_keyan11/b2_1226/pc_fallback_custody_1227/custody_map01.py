from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[2]
A=T/'cl_mainline_coord_resume_20261226/takeover'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.relative_to(T)),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c,suffix=''):
    r=read(p.with_name('CLAIMS_'+p.stem+suffix+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
doc=pair(A/'PREP_241_FALLBACK_CUSTODY_20261227.md','58c1621be1a502e485c1021456d150067092c60b4fbea13d2d40192070068e6a','0052dab1010d56a708ab6e7f4444584bab5ea96919f18cf95ee5a91a083d1110')
pins={k:(T/p[3:],h) for k,_,p,h in (s.split(' | ') for s in doc if ' | sha | ' in s)}
import json,re
from pathlib import PurePosixPath
keys='C01 C02 C04 C06 C08 C107 C117 C118 C119 C120 C130 C131 C137 C138 C152 C201 C202 C206 C207 C216 C218 C219 C225 C226 C337 C338 C350 C351 C43 C44 C48 C49 C53 C58 C87 C88 C96 C97 C98 C99'.split()
files={k:read(*pins[k]) for k in keys}
print("dispatch selections",len(files))
for k,q in [('C01','C02'),('C119','C120'),('C130','C131'),('C137','C138'),('C201','C202'),('C206','C207'),('C225','C226'),('C337','C338'),('C350','C351'),('C87','C88')]:
    ck(q+' tail',files[q][-1],'RESULT: PASS')
    ck(q+' binding',files[q][1],'draft sha256 after fill: '+pins[k][1])
def origin(tag):
    citations=[t for t in files['C48'] if t.startswith(tag+' | sha | ')]
    ck('single pointer '+tag,len(citations),1)
    _,_,name,h=citations[0].split(' | ')
    return T/name[3:],h
s4path='T5/cl1329_keyan11/deep_1225/sec4/deep_sec4_01.py'
s4sha=files['C04'][67].split("'")[1]
extras={'C370':origin('C07'),'C371':origin('C08'),'C372':origin('C09'),'C373':(T/s4path[3:],s4sha)}
for k,(p,h) in extras.items():
    files[k]=read(p,h)
    print('PIN',k,'| sha | T5'+chr(92)+str(p.relative_to(T)),'|',h)
ck('S4 fold',files['C373'][96].strip(),"return int(hashlib.sha256(('womd-fold-v1|' + wid).encode('utf-8')).hexdigest(), 16) % 5")
inv=json.loads('\n'.join(files['C117']))
ck('S4 inventory',s4sha,inv['fold_program_from_C04'])
ck('S4 old software',s4sha,files['C04'][67].split("'")[1])
ck('paper ref digest',pins['C58'][1],inv['g_ref'])
ck('matrix',files['C44'][11].split("'")[1],inv['matrix'])
ck('matrix prior paper',inv['matrix'] in files['C49'][369],True)
ck('main prior citation',pins['C98'][1] in files['C06'][321],True)
ck('AB cl298 citation',pins['C97'][1] in files['C06'][312],True)
for item in ('C216','C152','C44'):
    ck('approved assembly '+item,any(pins[item][1] in t for t in files['C225'] if not t.startswith('C')),True)
pack={pins[k][0].name:dict(source=str(pins[k][0].relative_to(T)),sha256=pins[k][1]) for k in ['C44','C152','C216']}
ck('software names',sorted(pack),['columns.py','fallback.py','run_fb.py'])
def as_fields(line,keys):
    item=json.loads(line[line.index('{'):])
    return {k:item[k] for k in keys}
def hexref(k,h):
    ck(k+' full hexadecimal digest',bool(re.fullmatch('[a-f0-9]{64}',h)),True)
    return h
seeds=['20261006','20261007','20261008']
abroot='/home/thsxw/cl436_womd_reader/formal_dev35_evo20'
ab=json.loads('\n'.join(files['C372'][119:138]).split('== AB STATUS ',1)[1])['seeds']
ck('AB admin seeds',sorted(ab),seeds)
ndp,auto,wf={},{},{}
for i,seed in enumerate(seeds):
    old={r['model']:r for r in inv['rows'] if str(r['seed'])==seed and r['model'] in ['NDPNet','AutoBot','Wayformer']}
    # Do not identify a previous digest mention with a signed input.
    hints=old['NDPNet']['public_hint']
    for file,line in [('seed.json',328+2*i)]+([('actions.jsonl',334)] if i==0 else []):
        cited=files['C49'][line-1]
        ck(seed+' '+file+' quote',hints[file][0],'C49/'+cited.split(' | ')[0])
        ck(seed+' '+file+' cited SHA',hints[file][1],re.search('sha256 ([0-9a-f]{64}) ',cited).group(1))
    ndp[seed]={'C49_public_hints_only':hints,'source_order':'C53:205-212','unverified':'named signed seed, binding, receipt-to-rows'}
    line=files['C372'][111+2*i]
    ck(seed+' capture seed',line.split()[3],seed)
    fields=as_fields(line,('entry','entry_sha256','environment','environment_sha256'))
    for part in ['entry','environment']:
        ck(seed+' '+part,fields[part],abroot+'/deploy/dev35/womdr/'+part+'.py')
        hexref(part,fields[part+'_sha256'])
    ck(seed+' AB seed parent',sorted({str(PurePosixPath(f).parent) for f in old['AutoBot']['files_for_review']}),[abroot+'/run-root/seed/'+seed])
    ck(seed+' AB product state',ab[seed]['state'],'complete')
    auto[seed]=dict(fields,products_sha256=hexref('product',ab[seed]['products_sha256']),cited_at=[112+2*i,122+5*i,123+5*i,124+5*i],
                    missing='formal product receipt location, encoding and member binding, writer and count semantics')
    j=190+7*i
    line=files['C372'][j-1]
    ck(seed+' WF exit seed',line.split()[1],seed[-2:])
    rec=json.loads(line.split(' exit ',1)[1].split(' wait ',1)[0])
    wait=json.loads(line.split(' wait ',1)[1])
    ck(seed+' WF exit/wait pid',rec['pid'],wait['pid'])
    ck(seed+' WF recorded exits',[rec['rc'],wait['rc']],[0,0])
    ck(seed+' WF file list key','"files":' in files['C372'][j+1],True)
    path=files['C372'][j+5].strip().split('PATHS ',1)[1]
    ck(seed+' WF qualification key','"qualification":' in files['C372'][j+1],True)
    ck(seed+' WF direct sibling',path,str(PurePosixPath(old['Wayformer']['files_for_review'][0]).parents[1]/'commit.json'))
    wf[seed]={'admin_path':path,'exit_commit':hexref('exit commitment',rec['commit']),
              'cited_at':[j,j+2,j+6],'unverified':'digest convention, member schema, coverage of private/REDUCED.bin, qualification semantics'}
ck('AB manifest station label',files['C372'][187].split()[:3],['==','AB','manifest'])
manifest=hexref('AB manifest',files['C372'][187].split()[3])
program=hexref('WF program inventory',files['C371'][0].split()[-1])
# DT: administrative identity references only. No result source or receipt contents.
protected_base='/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1/'
admin={}
for j,name,fields in [(99,'returned',['receipt']),(102,'start',['session']),(104,'handoff',['event','headers'])]:
    line=files['C372'][j-1]
    ck('T1 admin path '+name,line.startswith('== DT SMALL '+protected_base+name+' '),True)
    subset=as_fields(line,fields)
    admin[name]={k:hexref(name+' '+k,v) for k,v in subset.items()}
ck('T1 handoff same event',admin['handoff']['event'],admin['start']['session'])
raw=files['C372'][100]
for k in ['configuration','reader']:
    admin[k]=hexref('prepared '+k,re.search('"'+k+'": "([a-f0-9]{64})"',raw).group(1))
for k,idx in [('NDP sources',2),('NDP launch',3)]:
    print(k,'partial citation only',files['C370'][idx-1].split()[-1])
report={'kind':'PC review evidence only. No authorization. Not review.json. No software run.',
    'base_column_checklist_sha256':pins['C117'][1],'software_assembly':pack,
    'original_controls':dict(reference=pins['C58'][1],matrix=inv['matrix'],fold_function=s4sha),
    'NDPNet':ndp,'AutoBot':auto,'AB_manifest_reference':manifest,'Wayformer':wf,'WF_program_inventory':program,
    'DenseTNT_admin_only':admin,'source_C372':extras['C372'][1]}
for k,(p,h) in extras.items():
    ck('post '+k,hashlib.sha256(p.read_bytes()).hexdigest(),h)
for k in keys:
    ck('post '+k,hashlib.sha256(pins[k][0].read_bytes()).hexdigest(),pins[k][1])
out=D/'records'/'assembly_and_admin01.json'
b=(json.dumps(report,sort_keys=True,indent=2,ensure_ascii=True)+'\n').encode('ascii')
with out.open('xb') as file:file.write(b)
ck('manifest SHA256',hashlib.sha256(out.read_bytes()).hexdigest(),hashlib.sha256(b).hexdigest())
print('Only named administrative pointers. No station observations, no proof of current file content. No approved request.')
