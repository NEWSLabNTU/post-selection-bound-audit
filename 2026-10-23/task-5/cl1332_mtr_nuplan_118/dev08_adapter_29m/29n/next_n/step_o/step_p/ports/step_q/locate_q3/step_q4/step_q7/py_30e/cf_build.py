from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[11]
O=W.parents[6]
R=O/'ready2_link_r2'
A=O/'ready2'
H=T/'cl_mainline_coord_resume_20261226/takeover'
Z=W/'records'
Z.mkdir(exist_ok=True)
def sha(b): return hashlib.sha256(b).hexdigest()
def log(*a): print(*a,file=out,flush=True)
def eq(k,x,y):
    log(k,'observed=',x,'expected=',y)
    if x!=y: raise ValueError(k)
def pin(p,h):
    eq(str(p)+' exists',p.is_file(),True)
    b=p.read_bytes()
    eq(str(p),sha(b),h)
    return b
def pair(p,h,c):
    b=pin(p.with_name('CLAIMS_'+p.stem+'.txt'),c).decode('utf-8-sig').splitlines()
    eq(p.name+' last',b[-1],'RESULT: PASS')
    row=[x for x in b if h in x]
    log('receipt line',row)
    eq(p.name+' recorded SHA',any(h in x for x in row),True)
    return pin(p,h).decode('utf-8-sig')
def put(p,b):
    with p.open('xb') as f: f.write(b)
    eq(str(p),sha(p.read_bytes()),sha(b))
def run():
    import ast, io, os, posixpath, shutil, subprocess, tarfile, zipfile
    refs={
  "C4018": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30e/records/conda_forge_3_10_22.json",
    "699896580b60655309e18760fd48032cc0f8c049d8cee8f8adee7fdcf6eb154f"
  ],
  "C4019": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30e/records/get_archive.txt",
    "c4b8d42b4dfec46284c7926774eaa1dae4b78fda78f5107b7839ee96ca04c412"
  ],
  "C4021": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30e/records/python-3.10.22-h267e890_0_cpython.conda",
    "819fa140a71ab005c448bf164eb182f91610b50f0bffca5b0b94cb6773c5e2f4"
  ],
  "C4022": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30e/unz_cf.cjs",
    "fd4da0e9b333134241749f851e4155afaa32afa6b01cda8a48b48d3532d9c578"
  ],
  "C4810": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/receive_id7.py",
    "55ab4c60251d022b31980b96de473054c8e594be6064c0ac90f892ee494bdca1"
  ],
  "C4811": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/build_contact7.py",
    "185f6f4e2927cd287fbc87d30f406e602e3dc3250aa5ce9bf6632d84a30610b3"
  ],
  "C9813": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/release_q4.py",
    "ff43bf2180f1e689eb9a9492c06eae867554f38f6da75c49998e8ee948c0124c"
  ],
  "C8928": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/records/CURRENT_O_NUMPY.in.json",
    "a7769c00362de0d42d187fe7d82cf11276918a9b5eee156e34c0b1452293c9cf"
  ],
  "C610": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/review5/code/deps241.py",
    "9ea67514df1de7e1a78cb1fb770ecc7be6912567f5163dbae5ad2d474a4e3e60"
  ],
  "C4416": [
    "cl1328_wf_origin/nuplan_service241_import_pc01/short01/request_r2.sh",
    "e64a68a69e00119fca0cfe46620e0842865d651006976410e08e574fcb9678b5"
  ],
  "C8223": [
    "cl131_post_seed2_tools/phase_b/ssh_log/12875_10.4.42.241/stdout.txt",
    "f31eed2f374de2b444ee1cb38eebba91124f2827a05862fbfc83031d412fd65e"
  ],
  "C8224": [
    "cl131_post_seed2_tools/phase_b/ssh_log/12875_10.4.42.241/meta.json",
    "0d110cf698b69dade61cc1084e63124988b8a01ac09c333aabf4a12467fb3fe0"
  ]
}
    def take(k):
        path,digest=refs['C'+str(k)]
        return pin(T/path,digest)
    pair(H/'DIRECT_30E.md','a415a6b12185db8654400037a41f81ffb4ffa8f4156789db13d2a52539c837e7','40ed21ff83331029930239dc0fcc46350023296ca5c917cc0f22347200a2850d')
    pair(W/'PLAN_CF_BUILD.md',sys.argv[2],sys.argv[3])
    eq('archive reception',take(4019).decode().splitlines()[-1],'RESULT: PASS')
    helper=W/'unz_cf.cjs'
    before=take(4022)
    node=shutil.which('node.exe')
    eq('node available',bool(node),True)
    log('local decode executable',node)
    def zstd(b,section):
        p=subprocess.run([node,str(helper)],input=b,stdout=subprocess.PIPE,stderr=subprocess.PIPE,
                         timeout=55,env={k:v for k,v in os.environ.items() if not k.upper().startswith('NODE_')})
        log('decoder',section,'exit',p.returncode,'expect 0','stderr',repr(p.stderr[:1200]),'expect empty')
        eq(section+' decoder status',(p.returncode,p.stderr),(0,b''))
        return p.stdout
    def obj(b):
        def unique(pairs):
            r=dict(pairs)
            if len(r)!=len(pairs):raise ValueError('duplicate key')
            return r
        return json.loads(b.decode('utf-8-sig'),object_pairs_hook=unique)
    def literal(b,name):
        nodes=[n for n in ast.parse(b.decode('utf-8-sig')).body if isinstance(n,ast.Assign) and
               len(n.targets)==1 and getattr(n.targets[0],'id',None)==name]
        eq('unique constant '+name,len(nodes),1)
        return ast.literal_eval(nodes[0].value)
    def check(k,actual,expected):
        log(k,'observed=',actual,'expected=',expected)
        if actual!=expected:raise ValueError(k)
    def rawz(b):
        return b'\x28\xb5\x2f\xfd\xa0'+len(b).to_bytes(4,'little')+((len(b)<<3)|1).to_bytes(3,'little')+b
    def package(index,release):
        attrs=release['attrs']
        for field,exp in [('name','python'),('version',release['version']),('build',attrs['build']),
                          ('build_number',attrs['build_number']),('subdir',attrs['subdir'])]:
            check('manifest '+field,index.get(field),exp)
    def binary(row,exe):
        check('binary type',row.get('path_type'),'hardlink')
        check('binary size',len(exe),row.get('size_in_bytes'))
        check('binary digest',sha(exe),row.get('sha256'))
        check('ELF x86_64',(exe[:6],exe[18:20]),(b'\x7fELF\x02\x01',b'\x3e\x00'))
    alias='bin/python'
    middle='bin/python3'
    target='bin/python3.10'
    def chain(mapping):
        seq=[alias]
        for _ in range(2):
            if seq[-1]==target:break
            link=mapping.get(seq[-1],'')
            dest=posixpath.normpath(posixpath.join('bin',link))
            log('alias edge',seq[-1],repr(link),dest)
            check('alias bound',dest in (middle,target) and dest not in seq,True)
            seq.append(dest)
        check('alias endpoint',seq[-1],target)
        return seq
    def material(row,exe,root):
        # The presence of a package-wide flag does not select relocation.
        # Only the exact executable row may supply binary placeholder metadata.
        token=row.get('prefix_placeholder')
        if token is None:
            check('without prefix',row.get('file_mode'),None)
            return 'UNMODIFIED',sha(exe)
        check('prefix mode',row.get('file_mode'),'binary')
        old=token.encode('utf-8')
        new=root.encode('utf-8')
        check('prefix capacity',len(old)>=len(new)>0 and old.startswith(b'/') and b'\0' not in old,True)
        count=exe.count(old)
        check('prefix present',count>0,True)
        def field(m):
            data=m.group(0)
            return data.replace(old,new).ljust(len(data),b'\0')
        image=re.sub(re.escape(old)+b'[^\0]*\0',field,exe)
        check('size preserved',len(image),len(exe))
        check('residual placeholders',image.count(old),0)
        log('binary prefix fields occurrences',count,'bytes',len(old),len(new))
        return 'BINARY_PREFIX_MODEL_ONLY',sha(image)
    def match(item,host,seen):
        check('observed host',seen['host'],host)
        check('observed version',seen['reported'],item['version'])
        check('observed path',seen['python'],item['file']['path'])
        check('observed digest',seen['exe_sha256'],item['file']['sha256'])
    def reject(name,fn,reason):
        got=None
        try:fn()
        except ValueError as err:got=str(err)
        eq('negative '+name,got,reason)
    fake=b'\x7fELF\x02\x01'+b'_'*12+b'\x3e\0/test/prefix/lib\0extra'
    idx=dict(name='python',build='fixture',build_number=0,version='3.10.0',subdir='linux-64')
    rec=dict(attrs=idx,version='3.10.0')
    binaryrow=dict(path_type='hardlink',size_in_bytes=len(fake),sha256=sha(fake))
    mix={alias:'python3',middle:'python3.10'}
    changed=dict(binaryrow,prefix_placeholder='/test/prefix',file_mode='binary')
    pretend=dict(version='3.10.0',file=dict(path='/x/'+target,sha256=sha(fake)))
    seen=dict(host='test',reported='3.10.0',python='/x/'+target,exe_sha256=sha(fake))
    eq('codec stdout byte boundary',zstd(rawz(bytes(range(256))),'fixture')==bytes(range(256)),True)
    package(idx,rec)
    reject('build',lambda:package(dict(idx,build='other'),rec),'manifest build')
    binary(binaryrow,fake)
    reject('digest',lambda:binary(dict(binaryrow,sha256=sha(b'other')),fake),'binary digest')
    eq('aliases positive',chain(mix),[alias,middle,target])
    reject('alias',lambda:chain({**mix,alias:'../elsewhere'}),'alias bound')
    eq('unmodified',material(binaryrow,fake,'/x'),('UNMODIFIED',sha(fake)))
    eq('binary-prefix-only fixture',material(changed,fake,'/x'),('BINARY_PREFIX_MODEL_ONLY',sha(fake[:20]+b'/x/lib'+b'\x00'*11+b'extra')))
    reject('prefix field',lambda:material(dict(changed,file_mode='text'),fake,'/x'),'prefix mode')
    match(pretend,'test',seen)
    reject('identity',lambda:match(pretend,'test',dict(seen,exe_sha256=sha(b'unrelated'))),'observed digest')
    log('SUMMARY hand cases: decoder, build, member, alias, unchanged, placeholder, observation. 7 positives and 5 one-field negatives.')
    release=obj(take(4018))
    rows=[r for r in release['distributions'] if r['basename'].startswith('linux-64/') and r['attrs'].get('arch')=='x86_64' and 'main' in r['labels']]
    eq('single release',len(rows),1)
    row=rows[0]
    stem='python-3.10.22-h267e890_0_cpython'
    eq('channel and member',(row['owner'],row['basename'],row['version'],row['attrs']['platform'],row['attrs']['subdir'],row['attrs']['build'],row['attrs']['build_number']),
                             ('conda-forge','linux-64/'+stem+'.conda','3.10.22','linux','linux-64','h267e890_0_cpython',0))
    archive=take(4021)
    eq('bound archive',(sha(archive),len(archive)),(row['sha256'],row['size']))
    with zipfile.ZipFile(io.BytesIO(archive)) as z:
        inf='info-'+stem+'.tar.zst'
        pkg='pkg-'+stem+'.tar.zst'
        eq('outer members',sorted(z.namelist()),sorted([inf,pkg,'metadata.json']))
        eq('format',obj(z.read('metadata.json'))['conda_pkg_format_version'],2)
        def read_component(label,names):
            eq('compressed limit '+label,z.getinfo(label).file_size<=100*1024*1024,True)
            data=zstd(z.read(label),label)
            found={}
            with tarfile.open(fileobj=io.BytesIO(data),mode='r:') as t:
                for m in t:
                    path=m.name.removeprefix('./')
                    if path not in names:continue
                    log('raw member',path,m.type,m.size,repr(m.linkname))
                    eq('unique '+path,path in found,False)
                    if m.isreg():
                        eq('bounded regular '+path,0<m.size<=96*1024*1024,True)
                        found[path]=t.extractfile(m).read()
                    elif m.issym():
                        found[path]=m.linkname
                    else:raise ValueError('unsupported member type')
            return found
        meta=read_component(inf,('info/index.json','info/paths.json'))
        for n in ('index','paths'):
            put(Z/('cf_'+n+'.json'),meta['info/'+n+'.json'])
        index=obj(meta['info/index.json'])
        paths=obj(meta['info/paths.json'])
        package(index,row)
        eq('paths version',paths.get('paths_version'),1)
        entries={}
        for p in paths['paths']:
            k=p['_path']
            if k in (target,alias,middle):
                log('raw paths entry',json.dumps(p,sort_keys=True))
                eq('one declaration '+k,k in entries,False)
                entries[k]=p
        members=read_component(pkg,entries)
    eq('decoder after',sha(helper.read_bytes()),sha(before))
    links=chain({k:v for k,v in members.items() if type(v) is str})
    for k in links[:-1]:eq('declared alias '+k,entries[k]['path_type'],'softlink')
    exe=members[target]
    eq('regular binary',type(exe) is bytes,True)
    entry=entries[target]
    binary(entry,exe)
    lock=take(4810)
    host=literal(lock,'HOST')
    root=literal(lock,'ROOT')
    chosen,digest=material(entry,exe,root)
    log('REFERENCE mode',chosen,'raw member SHA',sha(exe),'join SHA',digest)
    ref=dict(version=index['version'],file=dict(path=root+'/'+target,real=root+'/'+target,sha256=digest),alias=root+'/'+links[0])
    candidate=dict(host=host,origin='INDEPENDENT_RELEASE',role='python',document=sha(archive),value=ref)
    projected=(json.dumps(candidate,ensure_ascii=True,sort_keys=True,separators=(',',':'))+'\n').encode()
    log('candidate before observation',sha(projected),'external review pending, no authority')
    prior=obj(take(8928))
    contract=take(9813)
    take(4811)
    eq('host contract',host,literal(contract,'HOST'))
    eq('prior file',ref['file'],prior['runtime']['python'])
    eq('prior alias',ref['alias'],prior['alias'])
    eq('binary lock',digest,literal(lock,'EXE'))
    eq('second lock',digest,literal(take(610),'BINARY'))
    alt=take(4416).decode('utf-8-sig').splitlines()
    eq('alias source',ref['alias'],ast.literal_eval(alt[17].split('=',1)[1]))
    eq('third lock',digest,ast.literal_eval(alt[18].split('=',1)[1]))
    observation=take(8223)
    envelope=obj(take(8224))
    eq('observation number exit and identity',(envelope['n'],envelope['rc'],envelope['stdout_sha256']),(12875,0,sha(observation)))
    frame=obj(observation)
    eq('role and boundaries',[frame[k] for k in ('kind','authorization','loaded','release')],['P06_ID_Q7_OBSERVATION',False,False,False])
    match(ref,host,frame)
    put(Z/'PYTHON_CANDIDATE.json',projected)
    log('SUMMARY',chosen,'python reference matches prior and 12875. No issuer grant. External verification pending.')
    log('SCOPE public release, index, paths, alias chain and Python member in memory. No installation, imports, software loading, grants or external access.')

with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
