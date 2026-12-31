"""Candidate verification callback in the ORIGINAL ENTRY interpreter only.
Does not load an application or run any command. The original authorized runner
must already have verified deployment, import safety, credentials and isolation.
The only callback that may supply original arguments belongs to that runner.
"""
import hashlib
import json
import os
import socket
import sys
from pathlib import Path, PurePosixPath


def need(ok,msg):
    if not ok:raise ValueError(msg)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def encode(x):
    return (json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False)+'\n').encode()


class LocalSoftware:
    interpreter=sys
    @staticmethod
    def identity():
        return (os.getpid(),os.getppid(),socket.gethostname(),sys.executable,sys.version.split()[0])

    @staticmethod
    def real(path):
        return str(Path(path).resolve(strict=True))

    @staticmethod
    def source(path):
        return Path(path).read_bytes()


def preflight(checked,platform,issued):
    """Entry runs this once before imports. 'issued' is a previously authenticated
    scope/worker/request binding, never a permission issued by this module.
    """
    api=platform.interpreter
    rt=checked['environment']['runtime']
    mod=rt['modules']
    files={**mod,**checked['native'],'python':rt['python']}
    entry=mod['scoring_entries']['path']
    need(set(issued)==set('reference scope parent request_path request worker start issue_pin'.split())
         and checked['authorization'] is False and checked['history']=='UNVERIFIED'
         and checked['environment']['origin']=='INDEPENDENT_CURRENT_29O'
         and sha(encode(checked['environment']))==checked['env_pin'],'approved projection')
    pid,parent,host,exe,ver=platform.identity()
    need(host==rt['host'] and exe==rt['python']['path'] and ver==rt['versions']['python']
         and platform.real(checked['alias'])==exe,'interpreter')
    need(issued['reference']==checked['reference'] and issued['scope']==checked['environment']['scope']
         and issued['request_path']==str(PurePosixPath(entry).parents[3]/'dev0607_control'/'01_s06_f3'/'request.json')
         and issued['parent']==parent and type(parent) is int and parent>0
         and all(type(issued[k]) is str and len(issued[k])==64 and issued[k].strip('0')
                 and not set(issued[k])-set('0123456789abcdef') for k in ('request','worker','start','issue_pin')),
         'attempt')
    need(api.argv==[entry] and api.path[0]==str(PurePosixPath(entry).parent)
         and api.gettrace() is None and not set(files).intersection(api.modules),'clean entry')
    compiled={}
    for k,item in files.items():
        name=item['path']
        need(platform.real(name)==name==item['real'],'location')
        buf=platform.source(name)
        need(sha(buf)==item['sha256'],'preload bytes')
        if name.endswith('.py'):
            compiled[name]=(k,compile(buf,name,'exec',dont_inherit=True))
    return compiled,files


def arm(checked,issued,*,admin,write_once,original_args,platform=LocalSoftware):
    """Install before the approved runner executes the returned unchanged code.
    Only the file name is on argv until the current process has durable proof.
    No execution, signature or permission path is defined in this file.
    """
    api=platform.interpreter
    identity=platform.identity()
    compiled,files=preflight(checked,platform,issued)
    stamp=encode([checked,issued])
    env=checked['environment']
    rt=env['runtime']
    path=files['scoring_entries']['path']
    code=compiled[path][1]
    observed={}
    state={'sealed':False}
    table=api.modules
    paths=tuple(api.path)
    def on_exec(event,args):
        if event!='exec' or state['sealed']:return
        item=args[0]
        if item.co_filename in compiled:
            k,expect=compiled[item.co_filename]
            need(k not in observed and item==expect,'executed code')
            observed[k]=table.get('__main__' if k=='scoring_entries' else k)
    def finish(frame):
        need(encode([checked,issued])==stamp and platform.identity()==identity
             and table is api.modules and tuple(api.path)==paths and api.argv==[path],'context')
        g=frame.f_globals
        need(g is vars(table['__main__']) and g['__name__']=='__main__' and g['__file__']==path
             and g['gate'] is table.get('cl149_gate') and callable(g['run']),'main binding')
        direct={'scoring_entries','wfledger','wfledger.scoring','wfledger.storage','cl149_gate',
                'f3_inputs','access_io','preconditions','registered_scores','mtr_binding',
                'cl131','cl131.common','cl131.scoring','numpy','h5py',*checked['native']}
        loaded=[]
        located=[]
        records={}
        versions={'python':identity[-1]}
        for k,item in files.items():
            filename=item['path']
            need(platform.real(filename)==filename and sha(platform.source(filename))==item['sha256'],'startup bytes')
            if k=='python':continue
            obj=table.get('__main__' if k=='scoring_entries' else k)
            if obj is None:
                need(k not in direct and k not in observed,'not loaded')
                located.append(k)
            else:
                need(obj.__file__==filename,'loaded file')
                if k!='scoring_entries':
                    need(obj.__name__==obj.__spec__.name==k and obj.__spec__.origin==filename,'loaded spec')
                if filename in compiled:need(observed.get(k) is obj,'executed object')
                if k in ('numpy','h5py'):versions[k]=obj.__version__
                loaded.append(k)
            if k in rt['modules']:records[k]=dict(item)
        need(versions==rt['versions'],'actual versions')
        actual=dict(host=identity[2],python=dict(rt['python']),versions=versions,modules=records)
        admin.runtime_reference(env,dict(scope=issued['scope'],env_pin=checked['env_pin'],
            host=identity[2],python=identity[3]),dict(origin='ENTRY_BEFORE_CLI_29O',runtime=actual))
        record=encode(dict(kind='ENTRY_BEFORE_CLI_29O',pid=identity[0],parent=identity[1],
            attempt=issued,env_pin=checked['env_pin'],loaded=sorted(loaded),located_only=sorted(located),
            versions=versions,host=identity[2],comparison=checked['comparison'],
            history=checked['history'],authorization=False))
        need(write_once(record)==record,'readback')
        args=original_args()
        need(platform.identity()==identity and api.argv==[path] and isinstance(args,tuple)
             and len(args)==3 and args[0]=='f3' and args[1]==issued['request_path']
             and args[2]==issued['request'] and encode([checked,issued])==stamp,'arguments')
        state['sealed']=True
        arm_before_open(api, g, files['scoring_entries']['sha256'])
        api.argv[:]=[path,*args]

    def watch(frame,event,arg):
        if frame.f_code is not code or state['sealed']:return None
        if event=='line':
            if frame.f_lineno==149:
                finish(frame)
                return None
            need(frame.f_lineno<149,'entry boundary missed')
        return watch
    api.addaudithook(on_exec)
    api.settrace(watch)
    need(api.gettrace() is watch,'trace')
    return code


# Appended to each separately pinned control adapter. No additional source reads.
import dis
S03_B = '56e7527fdb2db98f58fb2b1314dccbd59bfa53d8f5ec675986c7ba85ef1a9af9'
RUN_B = 'c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3'


def arm_before_open(api, g, approved_entry_sha):
    """Continue the original CPython observation until the pinned F3 assembly is complete."""
    run, assemble, gate = g['run'], g['assemble'], g['gate']
    path = g['__file__']
    source_path = str(PurePosixPath(path).parent / 'S03_INPUTS.json')
    code = run.__code__
    compare = gate._check_assembly
    need(approved_entry_sha == RUN_B and run.__globals__ is g and code.co_filename == path
         and code.co_firstlineno == 53 and {81, 84} <= {n for _, n in dis.findlinestarts(code)},
         'preopen entry')
    need(assemble.__globals__['gate'] is gate and api.modules['cl149_gate'] is gate,
         'preopen module')
    # 30N02, 06 dev F3 only. The original CL149 _table authenticates the
    # full CSV bytes, header and row widths before returning its fresh list.
    # Project that list in the control reader, before the unchanged
    # read_matched validates exact keys, recording uniqueness and day values.
    table_code = gate._table.__code__
    matched_code = gate.read_matched.__code__
    source_code = assemble.__globals__['load_sources'].__code__
    def project_matched(current, kind, rows):
        if kind == 'return' and rows is not None:
            rows[:] = [{'recording_id': r['recording_id'], 'vehicle_day': r['vehicle_day']}
                       for r in rows]
        return project_matched

    def observe(frame, event, value):
        if frame.f_code is table_code and frame.f_back.f_code is matched_code:
            source = frame.f_back.f_back
            if source.f_code is source_code and source.f_back.f_code is assemble.__code__:
                run_frame = source.f_back.f_back
                if run_frame.f_code is code and run_frame.f_globals is g:
                    inputs = run_frame.f_locals['inputs']
                    pair = inputs['files']['matched']
                    if (source.f_locals['bindings'] is inputs and
                            (frame.f_locals['path'], frame.f_locals['expected']) == tuple(pair)):
                        return project_matched
        if frame.f_code is not code:
            return None
        need(event == 'call' and frame.f_globals is g and g['run'] is run, 'preopen call')
        here = frame.f_locals
        req = here['req']
        need(here['mode'] == 'f3' and req['split'] == 'dev' and not req.get('rehearsal_list'),
             'preopen scope')
        ref = req['f3_inputs']
        need(ref['path'] == source_path and ref['sha256'] == S03_B, 'preopen S03')
        ev = None
        def check_line(current, kind, arg):
            nonlocal ev
            if kind == 'line':
                need(current is frame and current.f_lineno <= (81 if ev is None else 84), 'preopen boundary')
                if current.f_lineno == 81:
                    v = current.f_locals
                    need(api.gettrace() is observe and g['gate'] is gate
                         and api.modules['cl149_gate'] is gate and gate._check_assembly is compare
                         and g['assemble'] is assemble and assemble.__globals__['gate'] is gate,
                         'preopen stability')
                    need(v['req'] is req and not v['options']['rehearsal_list']
                         and v['inputs']['a1'] == v['asm']['identities_sha256'], 'preopen identities')
                    # Reuse the original check on the same in-memory fields. Do not remove
                    # the later A1, group, open_access, or gate.run_gate checks.
                    compare(v['es'], v['asm'])
                    ev = v['asm']['eval_list']
                elif current.f_lineno == 84:
                    # The original entry has now pinned A1 and compared its identity.
                    if 'windows' not in current.f_locals['a1']:
                        need(len(ev) == 795, 'A1 matched window count differs')
                    api.settrace(None)
                    return None
            return check_line
        return check_line
    api.settrace(observe)
    need(api.gettrace() is observe, 'preopen trace')
