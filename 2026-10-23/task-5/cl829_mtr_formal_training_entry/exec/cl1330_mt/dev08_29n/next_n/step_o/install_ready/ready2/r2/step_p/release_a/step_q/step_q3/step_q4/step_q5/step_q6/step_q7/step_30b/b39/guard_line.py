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
         and code.co_firstlineno == 53 and 81 in {n for _, n in dis.findlinestarts(code)},
         'preopen entry')
    need(assemble.__globals__['gate'] is gate and api.modules['cl149_gate'] is gate,
         'preopen module')
    def observe(frame, event, value):
        if frame.f_code is not code:
            return None
        need(event == 'call' and frame.f_globals is g and g['run'] is run, 'preopen call')
        here = frame.f_locals
        req = here['req']
        need(here['mode'] == 'f3' and req['split'] == 'dev' and not req.get('rehearsal_list'),
             'preopen scope')
        ref = req['f3_inputs']
        need(ref['path'] == source_path and ref['sha256'] == S03_B, 'preopen S03')
        def check_line(current, kind, arg):
            if kind == 'line':
                need(current is frame and current.f_lineno <= 81, 'preopen boundary')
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
                    api.settrace(None)
                    return None
            return check_line
        return check_line
    api.settrace(observe)
    need(api.gettrace() is observe, 'preopen trace')
