"""PC-only static diff producer. Never executes a target or writes in a source directory."""
from pathlib import Path
import ast
import difflib

OUT = Path(__file__).resolve().parent
H = OUT.parent/'cl1005_multi_object_autobot_dev'/'heldout_port'
EXT = '第二次接标签，用于多对象分析及事后单次换入场景分组分析，逐窗逐臂平均误差另签留存'
BASE = '第二次接标签，只用于多对象分析'
changes = []
file_rows = []


def edit(rel, why, pairs):
    p = H/rel
    old = new = p.read_text(encoding='utf8')
    for a, b in pairs:
        assert new.count(a) == 1, (rel, a, new.count(a))
        new = new.replace(a, b)
    if p.suffix == '.py':
        ast.parse(new, filename=p.name)
    file_rows.append(f'{rel}\t{p.name}\t{why}\tcomparison only')
    changes.extend(difflib.unified_diff(old.splitlines(True), new.splitlines(True),
                   fromfile='existing/'+rel, tofile='candidate/'+p.name))


edit('cl1260_main/ho_label.py', 'Identity, one registration in begin before the H5 digest, A/C/OFF routing', [
("self.reserved = self.opened = self.main_sealed = False",
 "self.reserved = self.opened = self.main_sealed = False\n        self.registration_attempted = False"),
("            U.append_line(R.server_log, rec)",
 """            U.need(not R.registration_attempted, 'one evaluation only')
            R.registration_attempted = True
            rec['binding_sha256'] = R.site.binding.fingerprint()
            U.need(R.accounting.start(R.site.identity, R.session.plan, R.session.messages) is None,
                   'evaluation registration uncertain')
            U.append_line(R.server_log, rec)"""),
("            R.opened = True",
 """            U.need(R.accounting.link_reader(rec) is None, 'reader linkage uncertain')
            R.opened = True"""),
("""        # Same evaluation across the three systems. A refusal or uncertain start is terminal.
        U.need(R.accounting.start(R.site.identity,R.session.plan,R.session.messages) is None, 'evaluation start unresolved')
""", ""),
("    binding1220=provider.prepare(R,pop,extension.PURPOSE,caller_run=R.caller_run)",
 """    U.need(m.READER.PURPOSE_HELDOUT == R.site.plan.purpose, 'release, reader and grant purpose')
    binding1220=provider.prepare(R,pop,R.site.plan.purpose,caller_run=R.caller_run)"""),
("    U.need(a.mode=='standin' and site is not None,'offline site required')",
 """    U.need(a.mode=='real' and site is not None,'trusted supervisor required')
    fields=site.binding.verify(site.identity,site.plan,caller_run)
    U.need(site.binding.pid==os.getpid() and site.accounting.binding==site.binding and
           (a.config,a.config_sha,a.root,a.release,a.release_sha,a.shared_line)==tuple(
           fields[k] for k in ('config','config_sha256','run_root','release','release_sha256',
                               'shared_log_start_line_sha256')), 'site execution differs')"""),
("        U.need(cfg['mode'] == a.mode, 'config is for another mode')",
 """        U.need(cfg['mode']==a.mode and cfg['disclosure']==site.disclosure==site.binding.disclosure,
               'configuration scope')"""),
("""        results = extension.summarize(pop,binding1220,loss,provider.stats,
                                      extension.primary_adapter(tab,m,pop),registered=reg)
        U.put_json(os.path.join(R.root,'SCENE_AGGREGATES.json'),results)""",
 """        if R.site.disclosure=='A':
            results=extension.summarize(pop,binding1220,loss,provider.stats,
                                        extension.primary_adapter(tab,m,pop),registered=reg)
        elif R.site.disclosure=='C':
            keys,g=binding1220
            U.need(tuple(pop.keys)==keys and len(g)==n, 'coverage roster')
            results={'coverage':[dict(windows=int((g==j).sum()),
                recordings=len(set(np.asarray(pop.recording)[g==j])),
                days=len(set(np.asarray(pop.vday)[g==j]))) for j in range(3)]}
        else:
            U.need(R.site.disclosure=='OFF' and binding1220 is None, 'unsigned grouping')
            results=None
        if results is not None:
            U.put_json(os.path.join(R.root,'SCENE_AGGREGATES.json'),results)"""),
("'label_openings': int(rc == 4)", "'label_openings': ('unknown' if R and R.registration_attempted and not R.opened else int(rc == 4))"),
("        out = dict(out, results=res,", "        out = dict(out, binding_sha256=R.site.binding.fingerprint(), results=res,"),
])
edit('cl1230b_offline/provider.py', 'Bind the same site and omit grouping without purpose extension', [
("need(run.a.mode=='standin')", "need(run.a.mode=='real' and run.site.disclosure in ('A','C','OFF'))"),
("binding=membership(pop,self.verified_history())",
 "binding=None if run.site.disclosure=='OFF' else membership(pop,self.verified_history())")
])
edit('code/v2/ho_common.py', 'Pin the loaded dependency closure in addition to pre-import verification', [
("LABEL_FILES = ('cl1005_core.py', 'ho_child.py', 'ho_common.py', 'ho_core.py', 'ho_label.py',",
 "LABEL_FILES = ('q6.py', 'scene.py', 'provider.py', 'audit.py', 'isolation.py', 'history.py', 'site_entry.py',\n"
 "               'cl1005_core.py', 'ho_child.py', 'ho_common.py', 'ho_core.py', 'ho_label.py',")
])
edit('code/v2/make_config.py', 'One frozen scope per reviewed configuration. No real file generated.', [
("assert len(sys.argv) == 7",
 """assert len(sys.argv) == 8 and sys.argv[7] in ('A','C','OFF')
        cfg['disclosure']=sys.argv[7]""")
])
edit('code/v2/ho_reader.py', 'A or C extended purpose. OFF preserves the original reader.', [
("PURPOSE_HELDOUT = '"+BASE+"'", "PURPOSE_HELDOUT = '"+EXT+"'")
])
edit('code/launch/make_release.py', 'A or C identical purpose. OFF preserves the original release generator.', [
("PURPOSE = '"+BASE+"'", "PURPOSE = '"+EXT+"'")
])
edit('cl1264_offline/ho_evidence.py', 'Use the out-of-band pinned parent and actual evaluation identity, not CLI claims', [
(next(x for x in (H/'cl1264_offline/ho_evidence.py').read_text(encoding='utf8').splitlines() if x.startswith('PARENT_SHA=')),
 """PARENT_SHA=globals().get('verified_parent_sha')
binding_sha=globals().get('authenticated_binding')"""),
("if (not isinstance(expected,dict) or ev!=expected_ev or",
 """if (not isinstance(binding_sha,str) or not re.fullmatch('[0-9a-f]{64}',binding_sha) or
            not isinstance(PARENT_SHA,str) or not re.fullmatch('[0-9a-f]{64}',PARENT_SHA) or
            not isinstance(expected,dict) or ev!=expected_ev or"""),
("return 'python -B ho_label.py --mode", "return 'python -I -B site_bootstrap.py reader --mode"),
("    if N is None:\n        trouble.append('run folder absent or not readable')",
 """    if (not isinstance(fin,dict) or fin.get('binding_sha256')!=binding_sha or
            any(d.get('binding_sha256')!=binding_sha for d in (lines or [])+(a_rows or []))):
        trouble.append('mismatched authenticated binding')
    if said == 'unknown':
        trouble.append('evaluation registration uncertain')
    if N is None:
        trouble.append('run folder absent or not readable')"""),
("pid=pid or None, caller_run=caller_run,", "pid=pid or None, binding_sha256=binding_sha, caller_run=caller_run,"),
("and j['run'].get('pid')==pid and j['run'].get('caller_run')==caller_run",
 "and j['run'].get('pid')==pid and j['run'].get('caller_run')==caller_run\n"
 "                and j['run'].get('binding_sha256')==binding_sha")
])
for name in ('call_formal.sh', 'ho_start_common.sh'):
    rel='cl1264_offline/'+name
    lines=(H/rel).read_text(encoding='utf8').splitlines()
    patch=[('python -B ho_label.py --mode','python -I -B site_bootstrap.py reader --mode')]
    if name=='call_formal.sh':
        # Deliberately retain the unconditional exit. The site must provide authenticated control.
        patch.extend([(lines[9],'CONFIG_SHA=UNISSUED'),(lines[13],'exit 3  # no final common-script pin')])
    else:
        patch.extend([(lines[7],'EVID_SHA=UNISSUED'),(lines[8],'PARENT_SHA=UNISSUED'),
          ('/usr/bin/python3 -I -S -B "$EVID" post','/usr/bin/python3 -I -S -B site_bootstrap.py evidence post'),
          ('/usr/bin/python3 -I -S -B "$EVID" check','/usr/bin/python3 -I -S -B site_bootstrap.py evidence check')])
    edit(rel, 'Disabled shell transition. Missing site_bootstrap.py and final pins block release.', patch)
for name in ('site_entry.py', 'service_schema.sql', 'accounting_service.py'):
    raw=(OUT/name).read_text(encoding='utf8')
    if name.endswith('.py'):
        ast.parse(raw, filename=name)
    file_rows.append(f'-\t{name}\tNew source supplied separately\toffline only')
    changes.extend(difflib.unified_diff([],raw.splitlines(True),fromfile='/dev/null',tofile='candidate/'+name))
for name, note in [
    ('code/launch/ho_access_log.py','Imports approved reader purpose. Keep PC exclusive first-close, second-start, receipt and readback.'),
    ('cl1252_q6_offline/q6.py','Reuse two signed tickets and Session byte contract.'),
    ('cl1230b_offline/scene.py','Reuse linked suppression and in-memory serialization.'),
    ('cl1230b_offline/audit.py','Reuse memory scan before reservation.'),
    ('cl1230_interfaces/history.py','Reuse only under approved grouping.'),
    ('cl1230_interfaces/isolation.py','Namespace must be attested from outside.'),
    ('code/v2/ho_core.py','No estimator change.'),
    ('code/v2/ho_pool.py','Forward child only. CPU fallback cannot be pooled as the same environment.'),
    ('code/v2/ho_child.py','Forward child only.'),
    ('code/v2/ho_sandbox.sh','Restricted child. Need target isolation check.')]:
    file_rows.append(f'{name}\t-\t{note}\trebind unchanged')
file_rows.append('-\tsite_bootstrap.py\tSite-only root of trust and process observer. Not supplied.\tmissing')
for name,raw in [('ENTRY_CL1294.diff',''.join(changes)),
                 ('AFFECTED_CL1294.tsv','base_under_heldout_port\tproposed\tpurpose\tstatus\n'+'\n'.join(file_rows)+'\n')]:
    with (OUT/name).open('x',encoding='utf8',newline='\n') as f:
        f.write(raw)
