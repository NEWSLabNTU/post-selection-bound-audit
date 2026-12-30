"""PC. Four named administrative operation headers and explicitly cited formal program text."""
import io,zipfile,base64,json,re,sys
from pathlib import Path
from origin import root,old,dst,sha,clean,ordr,parse
import origin
def cited(num,basename,text):
    r=re.search(r'(?i)'+str(num)+r'_10\.4\.42\.241[\\/]+?'+re.escape(basename)+r'[^a-zA-Z0-9]*([a-f0-9]{64})',text)
    return r[1] if r else None
def scope():
    ref=parse(ordr.read_text(encoding='utf-8-sig'))
    pre=origin.read(ref,'C2912')
    bound=parse(origin.read(ref,'C2836'))
    entries=origin.read(bound,'C9')
    for row in entries.splitlines():
        if row.split('\t')[0] in ('14166','14182','14196','14262'):
            for name in re.findall(r'[^ \t]{0,55}\.(?:sh|zip|py|json)\b',row):
                print(row.split('\t')[0],clean(name),file=origin.rec)
    hand={}
    with Path(sys.argv[1]).open('rb') as f:
        for i,b in enumerate(f,1):
            if i>10546: break
            if i in (10138,10461,10546):
                hand[i]=json.loads(b)['payload']['content'][0]['text']
    for n,i in [(9763,10138),(9767,10461),(9771,10546),(9772,10546)]:
        text=hand[i]
        origin.emit(n,'original handoff administrative wording only',clean(re.sub(r'(?s)'+chr(96)+'{3}.*?'+chr(96)+'{3}','',text))[:700].replace('\n',' '))
        d=root/'cl131_post_seed2_tools/phase_b/ssh_log'/(str(n)+'_10.4.42.241')
        b=(d/'meta.json').read_bytes()
        pin=cited(n,'meta.json',text)
        origin.emit(n,'prior meta reference recorded',bool(pin),'stdout reference recorded',bool(cited(n,'stdout.txt',text)))
        if pin:
            origin.need('original meta digest agreement',True,sha(b)==pin)
        m=json.loads(b)
        origin.emit(n,'admin fields/types only',{k:type(v).__name__ for k,v in m.items()})
        origin.emit(n,'prior SHA is one of full handoff tokens',sha(b) in text)
    pkg=base64.b64decode(pre.split("<<'STAGE24'")[1].splitlines()[1],validate=True)
    with zipfile.ZipFile(io.BytesIO(pkg)) as z:
        mani=json.loads(z.read('MANIFEST.json'))
        origin.emit('installer code manifest names',list(mani))
        for name in ('wf24/site24.py','wf24/control24.py','wf24/cpu23.py','wf24/bootstrap.py','wf24/server23.py','wf24/issuer24.py'):
            source=z.read(name)
            origin.need(name+' self-map',True,sha(source)==mani[name])
            for j,line in enumerate(source.decode().splitlines(),1):
                if re.search(r'^def |^class |\.entry27|WF21|MANIFEST|verify_tree|prepared|[a-z_]*\.code\b|\bCODE\b|scope\[|receiver|handler|callback|accept|registration|reference|snapshot\(|result\[|order\[|held=\b',line,re.I):
                    origin.emit(name.rsplit('/',1)[1],j,clean(line.strip())[:300])
        with zipfile.ZipFile(io.BytesIO(z.read('wf24/WF21_tree.zip'))) as w:
            origin.emit('code only role paths', [n for n in w.namelist() if n.endswith(('item7.py','output.py','operator_main.py','supervisor.py','reduced.py','parent.py','native.py','main.py','joint.py','core.py','bootstrap.py','common.py','intake.py'))])
if __name__=='__main__':
    with (dst/'admin_source.txt').open('x',encoding='utf-8',newline='\n') as origin.rec:
        scope()
