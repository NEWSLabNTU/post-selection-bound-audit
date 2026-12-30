"""Static scope and applicability, no network or production imports."""
from pathlib import Path
from hashlib import sha256
import json
import ast
import re
import contextlib
import traceback

D=Path(__file__).resolve().parent
T5=D.parents[6]
R=D/'records'
G=D.parent.parent/'29n2'
W=T5/'cl_mainline_coord_resume_20261226/takeover'
P=T5/'cl131_post_seed2_tools/phase_b'
O=P/'ssh_log/12824_10.4.42.241'
ORD='PRIMARY_ORIGIN_AND_SETUP_29N'
RAW='5c0b5059eebc3cde9448552bd5b493702048acfcf12f25f79123e98270f2aeaf'

def eq(k,a,b):
    print(k,'observed',a,'expected',b,flush=True)
    if type(a)!=type(b) or a!=b:
        raise AssertionError(k)

def h(b):
    return sha256(b).hexdigest()

def pair(d,name,pin,cpin):
    claims=(d/('CLAIMS_'+name+'.txt')).read_bytes()
    eq('claims '+name,h(claims),cpin)
    lines=claims.decode('utf-8-sig').splitlines()
    eq('result '+name,lines[-1],'RESULT: PASS')
    eq('fill '+name,lines[1],'draft sha256 after fill: '+pin)
    doc=(d/(name+'.md')).read_bytes()
    eq('doc '+name,h(doc),pin)
    return doc.decode('utf-8-sig').splitlines()

def main():
    before=h(Path(__file__).read_bytes())
    lines=pair(W,ORD,'30b139d4419c2861a5fd13bf643df97b6cfa9d068f26e6f551ea1aa8abd222be',
          'f0aa76257eb8bf753407d312086dabe4c581456c5014986f7032cf4d635e91df')
    prev=pair(G,'HANDOFF_P09_WRITER_HOST_29N2',
         'a94981628f0e3afe5c4e70ac0234fb50ea5ef0cc9b7bbea2a5c600237973005e',
         'b701a8218a00714276e872387701bab6d67f5226effa10c576688b49bd9726fb')
    same='C13 C27 C1800 C4038 C5800 C5806 C5878 C5933 C5937 C5944 C5987 C5988 C5996 C6010'.split()
    old='C1749 C1760 C1762'.split()
    found={}
    for row in lines+prev:
        if row.split(' | ')[0] not in same+old or ' | sha | ' not in row:
            continue
        tag,kind,path,want=row.split(' | ')
        if tag in same and row not in lines or tag in old and row not in prev:
            continue
        file=T5/Path(path).relative_to('T5')
        raw=file.read_bytes()
        eq(tag,h(raw),want)
        found[tag]=raw
    eq('role and common + observation supplements',sorted(found),sorted(same+old))
    for line in found['C27'].decode('utf-8-sig').splitlines():
        name,pin=line.split()
        eq(name,h((Path.home()/'.codex/skills'/name/'SKILL.md').read_bytes()),pin)
    meta=json.loads(found['C5987'])
    eq('observation source', (meta['n'],meta['host'],meta['rc'],meta['request_sha256'],
        meta['stdout_sha256'],meta['stderr_sha256']),
       (12824,'10.4.42.241',0,h(found['C5933']),RAW,h(b'')))
    eq('windows request record',found['C1760'].replace(b'\r\n',b'\n')==found['C5933'],True)
    eq('LF',h(found['C5988']),RAW)
    eq('CR added',h(found['C5988'].replace(b'\n',b'\r\n'))==RAW,False)
    ss=found['C1749'].decode('utf-8-sig')
    for s in ["(d / 'request.txt').write_text(text","'thsxw@' + a.host",
            "'StrictHostKeyChecking=yes'","'BatchMode=yes'","input=data",
            "remote = 'bash --noprofile --norc -s'","(d / 'stdout.txt').write_bytes(so)",
            "(d / 'stderr.txt').write_bytes(se)","(d / 'meta.json').write_text("]:
        eq('wrapper '+s,s in ss,True)
    patterns={node.targets[0].id:re.compile(ast.literal_eval(node.value.args[0]))
              for node in ast.parse(ss).body if isinstance(node,ast.Assign) and
              getattr(node.targets[0],'id',None) in ('DENY','RM')}
    eq('guards',sorted(patterns),['DENY','RM'])
    tags={'private-marker':r'-----BEGIN .{0,20}PRIVATE KEY|(?i:password|secret|access_key)\s*=\s*["\x27][^"\x27]+["\x27]',
          'host-literal':r'/home/|/mnt/|/tmp3/|[A-Za-z]:\\|10\.4\.',
          'long-hex':r'[0-9a-f]{64}'}
    rows=json.loads(found['C5937'])['entries']
    eq('ordinary extensions',sorted({Path(e['source']).suffix for e in rows}),['.json','.py'])
    eq('source count',(len(rows),len(set(e['key'] for e in rows))),(56,56))
    total=0
    counts={}
    for i,e in enumerate(rows):
        p=T5/e['source']
        eq('fixed ordinary file '+str(i),p.is_relative_to(T5) and p.resolve()==p and p.is_file(),True)
        body=p.read_bytes()
        eq('member '+str(i),h(body),e['sha256'])
        total+=len(body)
        text=body.decode('utf-8')
        flags={k:[j for j,line in enumerate(text.splitlines(),1)
                     if re.search(pat,line)] for k,pat in dict(tags,**patterns).items()}
        for k,v in flags.items():
            counts[k]=counts.get(k,0)+len(v)
        if any(flags.values()):
            print('locations only',i,e['key'],{k:v for k,v in flags.items() if v})
    print('INVENTORY_BYTES',total,'INDICATORS',counts)
    eq('self after',h(Path(__file__).read_bytes()),before)
    print('PASS PC version/observation and static inventory only')

if __name__=='__main__':
    with (R/'scope_output.txt').open('x',encoding='utf-8') as out:
        with contextlib.redirect_stdout(out),contextlib.redirect_stderr(out):
            try:
                main()
            except BaseException:
                traceback.print_exc()
                raise
