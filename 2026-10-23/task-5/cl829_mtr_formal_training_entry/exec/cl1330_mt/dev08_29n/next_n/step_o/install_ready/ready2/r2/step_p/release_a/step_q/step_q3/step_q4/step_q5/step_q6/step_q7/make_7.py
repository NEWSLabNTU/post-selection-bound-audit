"""Local editor only. Takes already pinned source bytes, produces an unissued review set."""
import ast, base64, difflib, hashlib, json, re, textwrap

SITE='/home/thsxw/cl829_mtr_scoring/site_20261225'
OLD_GATE='/home/thsxw/cl131/cl149_gate'
ROOT='/home/thsxw/cl829_mtr_scoring/p06_cl149_29q7_01'
NEW=ROOT+'/cl149_gate.py'
A_ROOT='/home/thsxw/cl829_mtr_scoring/p06_cl131_a_29q4_01'
MODS='scoring_entries access_io f3_inputs mtr_binding preconditions order_gate packing_gate registered_scores wfledger wfledger.scoring wfledger.storage wfledger.history wfledger.ledger wfledger.radii wfledger.packing'.split()


def h(buf):
    return hashlib.sha256(buf).hexdigest()


def canon(obj):
    return (json.dumps(obj,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()


def path_for(name):
    return 'wfledger/__init__.py' if name=='wfledger' else name.replace('.','/')+'.py'


def text(raw):
    return raw.decode('utf-8-sig').replace('\r\n','\n')


def install(template,src,pub):
    # Only one new leaf under the original software parent, no archives or preexisting targets.
    head=template[:template.index('NAMES = ')]
    head=head.replace('"p06_cl131_a_29q4_01","cl131"','"p06_cl149_29q7_01"')
    head=head.replace('hashlib, io, json, os, pwd, resource, socket, stat, sys, zipfile','hashlib, os, pwd, resource, socket, stat, sys')
    head+='NAMES = ("cl149_gate.py",)\nSPEC = {"cl149_gate.py": ['+str(len(src))+', "'+h(src)+'"]}\nRELEASE = "'+h(pub)+'"\n'
    head+=template[template.index('D = os.O_RDONLY'):template.index('def checked(')]
    head+='''def checked(buf):
    b=base64.b64decode(buf,validate=True)
    need([len(b),h(b)]==SPEC[NAMES[0]])
    return {NAMES[0]: b}

'''
    tail=template[template.index('def same('):].replace('dirs[-3:]','dirs[-2:]')
    tail=tail.replace('MT241-Q4','MT241-Q7').replace('STATIC8 "+RELEASE+" "+BUNDLE','STATIC1 "+RELEASE')
    tail=tail.replace('set(os.listdir(dirs[-2]))=={"cl131"} and ','')
    body='\n'.join('"'+chunk+'"' for chunk in textwrap.wrap(base64.b64encode(src).decode('ascii'),100))
    return (head+tail.replace('@@BODY@@',body)).encode('ascii')


def emit(data):
    original={k:text(v) for k,v in data.items()}
    gen={}
    diffs=[]
    def keep(name,content,base=None):
        if name in gen:
            raise ValueError('duplicate output')
        raw=content.encode('utf-8') if isinstance(content,str) else content
        gen[name]=raw
        if base is not None:
            diffs.extend(difflib.unified_diff(original[base].splitlines(True),text(raw).splitlines(True),
                                              fromfile='C'+str(base),tofile=name,n=2))
        return h(raw)
    src,pub=data[7936],data[7937]
    wire=install(original[688],src,pub)
    request=keep('INSTALL_CL149_7.sh',wire)
    out=('MT241-Q7 STATIC1 '+h(pub)+'\n'+ROOT+'\ncl149_gate.py '+str(len(src))+' '+h(src)+'\nEND MT241-Q7\n').encode('ascii')
    keep('EXPECTED_7.txt',out)
    old=json.loads(data[4063])
    roster={}
    for match in re.finditer(r'^([a-f0-9]{64})  bundle_s(06|07)/candidate_01/(\S+)\s*$',original[235],re.M):
        digest,tag,rel=match.groups()
        if rel in ['candidate_manifest.json']+[path_for(k) for k in MODS]:
            if rel in roster.setdefault(tag,{}):
                raise ValueError('duplicate path in release')
            roster[tag][rel]=digest
    edition=dict(status='PC_UNISSUED',source=h(src),publication=h(pub),request=request,
                 output=h(out),installed=None,import_root=ROOT,release8=h(data[7696]),
                 static8=h(data[7814]),receipt7=None,identity='software only',
                 authorization=False,history='UNVERIFIED',slots={})
    for tag in ('06','07'):
        seven=tag=='07'
        seed=int('202610'+tag)
        step='03_s07_f3' if seven else '01_s06_f3'
        bundle=SITE+'/r3/bundle_s'+tag+'/candidate_01'
        members=roster[tag]
        inner={}
        for k in MODS:
            rel=path_for(k)
            p=bundle+'/'+rel
            inner[k]=dict(path=p,real=p,sha256=members[rel])
        prefix='7'+tag
        if seven:
            newinner=dict(state='PC_REFERENCE_ONLY_NOT_ISSUED',step=step,bundle=bundle,
                          python_path=old['python_path'],inner=inner,
                          source_template=h(data[917]),source_deployment=h(data[235]),authority=None)
            inner_pin=keep('INNER_707.json',canon(newinner))
        else:
            inner_pin=h(data[4063])
        prior=json.loads(data[8928])
        prior['scope']=dict(step=step,seed=seed,purpose='minimum_usability_gate')
        prior['runtime']['modules'].update(inner)
        prior['runtime']['modules']['cl149_gate']=dict(path=NEW,real=NEW,sha256=h(src))
        prior['documents']['gate_source']=h(src)
        prior_name='BASE_'+prefix+'.in.json'
        prior_pin=keep(prior_name,canon(prior))
        mapped=json.loads(canon(prior))
        mapped['runtime']['modules'].update(json.loads(data[7696])['core'])
        proposal='IMPORT_'+prefix+'.in.json'
        proposal_pin=keep(proposal,canon(mapped))
        def profile(k):
            s=original[k].replace(OLD_GATE,ROOT)
            if seven:
                s=s.replace('01_s06_f3',step).replace('20261006','20261007').replace('bundle_s06','bundle_s07')
                s=s.replace('keeper06.py','keeper07.py').replace('06 only','07 only')
                s=s.replace('06 first step only','07 gate only').replace('06 current_o.review','07 current review')
                s=s.replace('First 06 F3 only','07 F3 only').replace('P06 dev / F3 only','P07 dev / F3 only')
            return s
        files={}
        base=profile(9812).replace(h(data[4063]),inner_pin)
        files['current_'+prefix+'.py']=keep('current_'+prefix+'.py',base,9812)
        if seven:
            files['entry_707.py']=keep('entry_707.py',profile(8517),8517)
        else:
            files['entry_current_o.py']=h(data[8517])
        files['witness.py']=h(data[3201])
        # A common table retains the two independent gate and two score identifiers.
        origin=profile(9813).replace(h(data[8928]),prior_pin)
        left=original[9813].index('STEPS = ')
        right=original[9813].index('PINS = ')
        origin=origin[:origin.index('STEPS = ')]+original[9813][left:right]+origin[origin.index('PINS = '):]
        origin=origin.replace('    p=load(publication,pin,', '    need(pin=='+repr(h(pub))+' and sha(source)=='+repr(h(src))+', "reviewed Q6 edition")\n    p=load(publication,pin,')
        origin=origin.replace('first only','this F3 step only')
        name='release_'+prefix+'.py'
        files[name]=keep(name,origin,9813)
        sw=profile(7818)
        sw=sw.replace('    publication = pinned(', '    require(release_pin=='+repr(h(pub))+' and h(source)=='+repr(h(src))+', "reviewed Q6 edition")\n    publication = pinned(')
        sw=sw.replace('and LEGACY not in normalized','and LEGACY not in normalized and '+repr(OLD_GATE)+' not in normalized and normalized.count('+repr(ROOT)+')==1')
        sw=sw.replace('and gate.NR is self.seen[\'cl131.native_rows\']', 'and gate.NR is self.seen[\'cl131.native_rows\'] and gate.scoring is self.seen[\'cl131.scoring\']')
        name='software_'+prefix+'.py'
        files[name]=keep(name,sw,7818)
        runtime=profile(6618).replace('first only','this F3 step only')
        runtime=runtime.replace('Only the original 06 F3 entry has an adapter. No generalization of Entry4 to 07.',
                                'The two F3 adapters are separately bound. No score entry here.')
        name='runtime_'+prefix+'.py'
        files[name]=keep(name,runtime,6618)
        files['route_7.py']=h(data[870])
        link=profile(6619)
        link=link[:link.index('LOCKS = {')]+'LOCKS = '+json.dumps(files,indent=4)+'\n'+link[link.index('MANIFEST = '):]
        link=link.replace(roster['06']['candidate_manifest.json'],members['candidate_manifest.json'])
        link=link.replace('CURRENT_O_NUMPY.in.json',prior_name).replace('origin, software, monitor = support','origin, software, monitor, route = support')
        extension="""    site=software.pinned(proof['site'],proof['site_pin'],'independent site')
    route.check_site(site,STEP,token)
"""
        if seven:
            extension+="""    claim=keeper.lineage07(dict(t), token)
    need(route.lineage07(grant,t,proof['site_pin'],claim)==token,'07 handoff')
"""
        link=link.replace('    admin, checked, approved = monitor.prepare(',extension+'    admin, checked, approved = monitor.prepare(')
        launcher='link'+tag+'_q7.py'
        link=link.replace('link06_q6.py',launcher)
        lp=keep(launcher,link,6619)
        worker=json.loads(data[6622])
        program=worker['worker_template'].replace(OLD_GATE,ROOT)
        program=program.replace('link06_q6.py',launcher).replace(h(data[6619]),lp)
        if seven:
            program=program.replace('01_s06_f3',step).replace('bundle_s06','bundle_s07')
            worker['base_sha256']=h(data[917])
        worker.update(step=step,worker_template=program)
        name='WORKER_'+prefix+'.in.json'
        wp=keep(name,canon(worker),6622)
        edition['slots'][step]=dict(seed=seed,manifest=members['candidate_manifest.json'],
            control=SITE+'/dev0607_control/'+step,bundle=bundle,inner=inner_pin,inputs_template=prior_name,
            base=prior_pin,import_projection=proposal,projection_pin=proposal_pin,entry=launcher,entry_pin=lp,worker_template=name,template_pin=wp,
            pins=files,gate=NEW,required_previous='02_s06_score' if seven else 'initial reconciliation',
            attempt=None,permissions=None,actual_site=None,owner='review only')
    keep('CONTACT_7.json',canon(edition))
    keep('records/profiles7.diff',''.join(diffs))
    return gen
