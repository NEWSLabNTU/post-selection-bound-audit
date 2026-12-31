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
    decide = gate.run_gate
    need(approved_entry_sha == RUN_B and run.__globals__ is g and code.co_filename == path
         and code.co_firstlineno == 53 and {81, 84} <= {n for _, n in dis.findlinestarts(code)},
         'preopen entry')
    need(assemble.__globals__['gate'] is gate and api.modules['cl149_gate'] is gate,
         'preopen module')
    # 30N03: original S03 reader and original 51-frame option A. Observe the
    # actual DictReader and its rows before the matched dictionary loses repeats.
    source_code = assemble.__globals__['load_sources'].__code__
    readers = {gate.read_matched.__code__: 'matched', gate.read_window_list.__code__: 'windows'}
    tables = {}
    active = {}
    def observe(frame, event, value):
        if frame.f_code is gate.csv.DictReader.__init__.__code__ and frame.f_back in active:
            active[frame.f_back] = frame.f_locals['self']
            return None
        if frame.f_code in readers:
            role = readers[frame.f_code]
            source = frame.f_back
            need(source.f_code is source_code and source.f_back.f_code is assemble.__code__
                 and source.f_back.f_back.f_code is code and source.f_back.f_back.f_globals is g,
                 'S03 reader caller')
            inputs = source.f_back.f_back.f_locals['inputs']
            need(source.f_locals['bindings'] is inputs and role not in tables
                 and inputs['files']['cl149'] == [gate.__file__, '3233149544f42ee7047c720ef71b353b2bee778d127dec928b7281f836de45f8']
                 and (frame.f_locals['path'],frame.f_locals['expected_sha']) == tuple(inputs['files'][role]),
                 'S03 reader source')
            active[frame] = None
            def capture(current, kind, result):
                if kind != 'return' or result is None:
                    return capture
                reader = active.pop(current)
                header = reader.fieldnames
                rows = current.f_locals['rows'] if role == 'matched' else result
                required = {'recording_id','vehicle_day'}
                if role == 'windows':
                    required.update(('actual_anchor_timestamp_us','model_timestamps_sha256'))
                need(len(header)==len(set(header)) and required <= set(header) and rows, 'table header')
                seen = set()
                for row in rows:
                    need(None not in row and None not in row.values(), 'table shape')
                    rec,day = row['recording_id'],row['vehicle_day']
                    vehicle,date = gate.split_vehicle_day(day)
                    need(all(t and t==t.strip() for t in (rec,vehicle,date)), 'identifier')
                    if role == 'matched':
                        need(rec not in seen and result[rec]==day, 'repeated recording or day mismatch')
                        seen.add(rec)
                    else:
                        anchor,d = row['actual_anchor_timestamp_us'],row['model_timestamps_sha256']
                        need(anchor.isascii() and anchor.isdecimal() and len(d)==64 and d.strip('0')
                             and not set(d)-set('0123456789abcdef'), 'window identity')
                        wid = gate.wid_of(row)
                        need(wid not in seen, 'repeated window')
                        seen.add(wid)
                need(len(seen)==len(result), 'table cardinality')
                tables[role] = result
            return capture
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
                         and api.modules['cl149_gate'] is gate and gate.run_gate is decide
                         and g['assemble'] is assemble and assemble.__globals__['gate'] is gate,
                         'preopen stability')
                    need(v['req'] is req and not v['options']['rehearsal_list']
                         and v['inputs']['a1'] == v['asm']['identities_sha256'], 'preopen identities')
                    es,asm = v['es'],v['asm']
                    need(es.E is v['eligibility'], 'eligibility binding')
                    for role, module in (('scorer',es), ('references',es.RP), ('eligibility',es.E)):
                        name, expected = v['inputs']['files'][role]
                        need(module.__file__ == os.path.realpath(name) == name and
                             gate.sha256_file(name)==expected, 'S03 scorer origin')
                    ev = asm['eval_list']
                    keys = [gate.identity(row) for row in ev]
                    wids = [gate.wid_of(row) for row in ev]
                    matched = tables['matched']
                    need(len(ev)==795 and len(set(keys))==len(ev)==len(set(wids)), 'window uniqueness/count')
                    need(keys == [gate.identity(row) for row in tables['windows']
                                  if row['recording_id'] in matched], 'matched order')
                    need(sha(gate.canonical_json([list(key) for key in keys]).encode('utf-8'))
                         == asm['identities_sha256'], 'identity order')
                    for name in ('hist','authority','model_outputs'):
                        need(set(asm[name])==set(keys), 'assembly keys')
                    # scoring_entries.F3Reader uses a text-key to MTR ledger-key map.
                    ledger = v['formal'].windows
                    by_pair = {(m['key']['recording_id'],m['key']['anchor_us']): m['window_id']
                               for m in ledger}
                    need(len(by_pair)==len(ledger) and set(v['wid_map'])==set(keys)
                         and len(set(v['wid_map'].values()))==len(ev), 'ledger mapping')
                    mapping = {gate.wid_of(row):v['wid_map'][gate.identity(row)] for row in ev}
                    for row,key,wid in zip(ev,keys,wids):
                        need(es.identity(row)==key and mapping[wid]==by_pair[key[:2]], 'scorer identity')
                        day = row['vehicle_day']
                        need(matched[key[0]]==day and gate.split_vehicle_day(day)==
                             (row['vehicle_id'],row['date']), 'day binding')
                        stamps = asm['authority'][key]['timestamps_us']
                        need(len(stamps)==51 and stamps[20]==key[1], 'option A anchor')
                    tables.clear()
                elif current.f_lineno == 84:
                    a1 = current.f_locals['a1']
                    need(len(ev)==795 and a1['identities_sha256']==req['identities_sha256']
                         == current.f_locals['asm']['identities_sha256'], 'full A1 identity')
                    for name in ('windows', 'eval_windows'):
                        if name in a1:
                            need(type(a1[name]) is int and a1[name]==len(ev), 'A1 window count')
                    api.settrace(None)
                    return None
            return check_line
        return check_line
    api.settrace(observe)
    need(api.gettrace() is observe, 'preopen trace')
