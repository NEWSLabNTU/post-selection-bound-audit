"""Independently record the only PC test change. Never run the original test or read a site artifact."""
import ast,hashlib,sys,contextlib,traceback,difflib
from pathlib import Path
W=Path(__file__).resolve().parent
T=W.parents[2]
def sha(b):return hashlib.sha256(b).hexdigest()
def eq(k,v,expect):
    print(k,'observed',v,'expected',expect,flush=True)
    if v!=expect:raise ValueError(k)
def pin(p,h):
    raw=p.read_bytes()
    eq(p.name,sha(raw),h)
    return raw
def main():
    mode=sys.argv[1]
    files=['boundary_posix.py','test28_posix.py','PLAN_POSIX28.txt','CAUSE_PC_POSIX28.txt']
    eq('arg count',len(sys.argv[2:]),len(files))
    material={n:pin(W/n,h) for n,h in zip(files,sys.argv[2:])}
    refs={"C61":["cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_j01_owner_pc28/PENDING_J01.sh","b20d5c19212efd829848833de90dfac772c51b45fdc2743b42dca890d1539c80"],"C62":["cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_j01_owner_pc28/bridge28.py","e0016572f7b39ca71ec70e09b195ace3dbf436fdbc2e94a003f1669dfe6c21af"],"C63":["cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_j01_owner_pc28/join28.py","3862b48e403aa29e0d217ca038edc557f34e3beaa9a3fa8460a7bf4f4f9641d6"],"C64":["cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_j01_owner_pc28/receive28.py","6dcc33a71c09d37ca998a5c9ba52d9131de0e059a2a882688fa9831b8361c9cc"],"C65":["cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_j01_owner_pc28/build28.py","4553b52725ff661d576ba782039be3f65c25b4fff6dcea43968609f43fa63d6f"],"C66":["cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_j01_owner_pc28/test28.py","87205ab45dbe4012f9114e8c36f65e8dada68a8754f151427d07290b131fef6e"],"C67":["cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_j01_owner_pc28/PLAN_J01_PC28.txt","a9e85d4f80485856f568c523fdf852a6c6e04212f63459fecbccf2977ce5971f"],"C68":["cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_j01_owner_pc28/records/build28.txt","945dbfc1ce1f0e7ca8dd2dd21d14f32db203502051568129a6b1cfed94ec133f"],"C69":["cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_j01_owner_pc28/join28.diff","5ce87144e85bc64a8d9ca73533ad5d2070648755ad7b185269c7eb2781274c2c"],"C70":["cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_j01_owner_pc28/records/test28.txt","8d0db2155d91c7da52c48fbe866760c4fd9f57fd9307151949f4a9cef6352723"],"C71":["cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_j01_owner_pc28/records/raw_stop28.txt","cb480ed498295e4c6bdcf4f630d9c49496acafc6b256f9c203056e79ca8bda9b"],"C72":["cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_j01_owner_pc28/raw_stop28.py","26a878f1b80535e7d5b02e73d8a1fdd12c7f730b8131562d5e4d8a4f5b9c0e5a"],"C73":["cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_j01_owner_pc28/records/synthetic_clean/judgment.json","44da478c75561e3cca95c1581bf65c7abea324cc235f318c4dc4b563dc76d295"]}
    old={k:pin(T/path,h) for k,(path,h) in refs.items()}
    a=old['C66'].decode('utf8')
    b=material['test28_posix.py'].decode('utf8')
    name='windows_judgment_to_virtual_posix'
    helper,=[node for node in ast.parse(b).body if isinstance(node,ast.FunctionDef) and node.name==name]
    n={}
    exec(compile(ast.Module([helper],type_ignores=[]),'PC-boundary','exec'),n)
    convert=n[name]
    if mode=='before':
        delta=''.join(difflib.unified_diff(a.splitlines(True),b.splitlines(True),fromfile='test28.py',tofile='test28_posix.py',n=3))
        with (W/'test28_posix.diff').open('xb') as stream:stream.write(delta.encode('utf8'))
        print('diff SHA256',sha((W/'test28_posix.diff').read_bytes()))
        back=b.replace(ast.get_source_segment(b,helper)+'\n\n','')
        for new,prior in [("('synthetic_posix_'+case)","('synthetic_'+case)"),
                  (".save(windows_judgment_to_virtual_posix((base/'judgment.json').read_bytes()))",".save((base/'judgment.json').read_bytes())"),
                  ("files=['test28_posix.py'","files=['test28.py'"),("W/'records/test28_posix.txt'","W/'records/test28.txt'")]:
            eq('unique '+new,back.count(new),1)
            back=back.replace(new,prior)
        eq('all other original bytes',sha(back.encode('utf8')),sha(old['C66']))
        normal=b'one\r\ntwo\r\n'
        eq('two lines',convert(normal),b'one\ntwo\n')
        eq('original synthetic first stop round trip',convert(old['C73']).replace(b'\n',b'\r\n')==old['C73'],True)
        for title,raw,want in [
            ('isolated CR',b'one\rtwo\r\n','isolated_or_mixed'),
            ('mixed LF and CRLF',b'one\ntwo\r\n','isolated_or_mixed'),
            ('missing final',b'one\r\ntwo','missing_windows_terminator'),
            ('isolated terminal CR',b'one\r\ntwo\r','missing_windows_terminator'),
            ('only LF',b'one\ntwo\n','missing_windows_terminator')]:
            try:convert(raw)
            except ValueError as exc:got=str(exc)
            else:got='accepted'
            eq(title,got,want)
    else:
        for tag in ('clean','N1','N2','N3','N4'):
            root=W/'records'/('synthetic_posix_'+tag)
            raw=(root/'judgment.json').read_bytes()
            lf=convert(raw)
            eq(tag+' CRLF only',raw.count(b'\r')==raw.count(b'\n')==raw.count(b'\r\n')>0,True)
            eq(tag+' round trip',lf.replace(b'\n',b'\r\n')==raw,True)
            for f in ('judgment.json','stdout.txt','stderr.txt'):
                data=(root/f).read_bytes()
                print('synthetic',tag,f,'bytes',len(data),'sha256',sha(data))
    eq('self unchanged',sha(Path(__file__).read_bytes()),sys.argv[2])
    print('PC_BOUNDARY_OK',mode)
if __name__=='__main__':
    mode=sys.argv[1]
    if mode not in ('before','after'):raise SystemExit('mode')
    with (W/'records'/('boundary_'+mode+'.txt')).open('x',encoding='utf8') as out,contextlib.redirect_stdout(out),contextlib.redirect_stderr(out):
        try:main()
        except Exception:traceback.print_exc();sys.exit(1)
