"""Extract command and file-scope evidence without exposing journal contents."""
from pathlib import Path
import json,re,sys
D=Path(__file__).resolve().parent
sources=['prepare_cl822.py','cl822_fault.py','cl822_scope.py','check_case.py','case_driver_addition.py','p14_small_native_cl562.py','p14_lock_small_cl562.py']
patterns={'shell_recursive_delete':r'(?<!\w)(?:rm\s+-[rRfF]{2,}|rmdir\s+/s|Remove-Item\b.*-Recurse)','destructive_git':r'git\s+(?:reset\s+--hard|clean\s+-[xfd]+)','system_change':r'(?:sudo\s+|systemctl\s+(?:stop|restart)|killall\s|pkill\s)','library_recursive_delete':r'\bshutil\.rmtree\s*\('}
out={}
for n in sources:
 lines=(D/n).read_text(encoding='utf8').splitlines()
 out[n]={k:[i for i,x in enumerate(lines,1) if re.search(pattern,x,re.I)] for k,pattern in patterns.items()}
for path in sorted((D/'p14_small_payload_cl562').glob('*.py')):
 lines=path.read_text(encoding='utf8').splitlines()
 out[str(path.relative_to(D))]={k:[i for i,x in enumerate(lines,1) if re.search(pattern,x,re.I)] for k,pattern in patterns.items()}
upload=(D/'p14_upload_small_cl562.py').read_text(encoding='utf8').splitlines()
out['p14_upload_small_cl562.py executable lines (embedded data audited via manifest)']={k:[i for i,x in enumerate(upload,1) if not x.startswith('MEMBERS=') and re.search(pattern,x,re.I)] for k,pattern in patterns.items()}
with (D/'records/REMOTE_WRAPPER_DESTRUCTIVE_SCAN.json').open('x') as f:json.dump(dict(method='lexical executable scan; cannot prove indirect effects',matches=out),f,indent=2)
print({k:v for k,v in out.items() if any(v.values())})
