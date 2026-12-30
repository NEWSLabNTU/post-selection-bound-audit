"""Display raw self-test observations only. No Bash command or code changes."""
from pathlib import Path
D=Path(__file__).resolve().parent
t=(D/'test_deploy.py').read_text()
env={'__file__':str(D/'test_deploy.py')}
exec(t[:t.index('bash=subprocess.run')]+t[t.index('src=data.split'):t.index('check(\'positive\'')],env)
fs=env['fs']
print('raw',env['record'])
print('reads',fs.nread,'file count', len(fs.files))
print('file lengths of first two',[(k,len(v.getvalue())) for k,v in list(fs.files.items())[:2]])
print('intended first two',[(k,len(env['pins'][k])) for k in list(env['pins'])[:2]])
print('expected raw sizes',[(k,(D.parents[2]/'cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29j'/k).stat().st_size) for k in ('launch_ab_29j.sh','AB_29J_STAGE.tsv')])
print(t[t.index('            class W'):t.index('        self.nread+=1')])
