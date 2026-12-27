from pathlib import Path
def emit(p,s):
    compile(s,p,'exec')
    with open(p,'x',encoding='utf8',newline='\n') as f:f.write(s)
for name in ('check_run.py','check_run_2.py'):
    s=(Path('../cl1220_offline/reh')/name).read_text(encoding='utf8')
    s=s.replace('code, cfg_path = sys.argv[1:3]',"""from isolation import guard
namespace=globals().get('ordinary_namespace')
code, cfg_path = sys.argv[1:3]
guard(namespace,code,cfg_path,*(sys.argv[4:] if sys.argv[3]=='--names' else sys.argv[3:]))""")
    s=s.replace("W = '/home/thsxw/cl999_ho7b_decision'", """W = '/home/thsxw/cl999_ho7b_decision'
guard(namespace,W+'/cache',cfg['a1']['root'],cfg['code_r3'])""")
    s=s.replace('    for p in paths:', '    for p in paths:\n        guard(namespace,p)')
    emit(name,s)
s=Path('../code/launch_gen2/ho_evidence.py').read_text(encoding='utf8')
s=s.replace('def now():',"""from isolation import guard
namespace=globals().get('ordinary_namespace')

def now():""")
for signature,args in [('files(run_dir)','run_dir'),('post(ev, run_dir, rc, out_dir=None)','ev,run_dir,out_dir or ev'),
                       ('again(ev, run_dir)','ev,run_dir'),('check(ev)','ev'),
                       ('notstarted(run_dir, mode, line_sha, out)','run_dir,out'),('close_line(launch, line_sha)','launch')]:
    a='def '+signature+':'
    assert s.count(a)==1
    s=s.replace(a,a+'\n    guard(namespace,'+args+')')
emit('ho_evidence.py',s)
