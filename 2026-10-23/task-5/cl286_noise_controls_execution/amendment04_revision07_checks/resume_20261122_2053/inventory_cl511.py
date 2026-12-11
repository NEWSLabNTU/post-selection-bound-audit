"""CL511 fixed process query; original Name-and-command predicate is retained."""
from ops import *
import ctypes,ntpath,os,re
query='Get-CimInstance Win32_Process | Select-Object ProcessId,ParentProcessId,CreationDate,CommandLine | ConvertTo-Json'
argv=[r'C:\Windows\System32\WindowsPowerShell\v1.0\powershell.exe','-NoProfile','-Command',query]
save(R/'inventory_cl511.argv.json',argv)
result=subprocess.run(argv,capture_output=True,timeout=60)
with (R/'inventory_cl511.raw.stdout').open('xb') as f:f.write(result.stdout)
with (R/'inventory_cl511.raw.stderr').open('xb') as f:f.write(result.stderr)
save(R/'inventory_cl511.exit.json',dict(at=time.time(),rc=result.returncode))
if result.returncode:raise RuntimeError('Authorized fixed query refused; raw outputs retained')
rows=None;errors=[]
encodings=list(dict.fromkeys(['utf-8-sig','cp'+str(ctypes.windll.kernel32.GetOEMCP()),'utf-16']))
for encoding in encodings:
    try:
        rows=json.loads(result.stdout.decode(encoding));break
    except (ValueError,UnicodeError) as exc:errors.append(dict(encoding=encoding,error=str(exc)))
if rows is None:raise ValueError('No strictly decodable process JSON; retain original bytes')
if isinstance(rows,dict):rows=[rows]
if not any(r.get('CommandLine') for r in rows):raise ValueError('No command lines available')
if not any(r['ProcessId']==os.getpid() and r.get('CommandLine') for r in rows):raise ValueError('Own process command line not available')
selected=[];python_rows=[];missing=[]
for row in rows:
    command_line=row.get('CommandLine')
    if not command_line:missing.append(row['ProcessId']);continue
    match=re.match(r'^\s*(?:"([^"]+)"|(\S+))',command_line)
    executable=ntpath.basename(next(v for v in match.groups() if v)).lower() if match else ''
    if executable not in ('python.exe','priority_ssh.exe'):continue
    python_rows.append(row)
    if r'd:\codex\r242' in command_line.lower() or 'rev07_attach01' in command_line.lower():selected.append(row)
proof=dict(at=time.time(),encoding=encoding,decode_attempts=errors,process_count=len(rows),missing_command_line_pids=missing,python_adapter_rows=python_rows,selected=selected,selected_count=len(selected),predicate='Executable basename python.exe or priority_ssh.exe, and command contains D:\\Codex\\r242 or rev07_attach01, case-insensitive; same as original inventory.ps1',null_scope='Null system/other process command lines are retained as missing; own checker command line is required. Original command predicate likewise did not match null command lines.')
save(R/'INVENTORY_CL511.json',proof)
print(json.dumps(dict(process_count=len(rows),python_adapter_count=len(python_rows),missing_command_line_count=len(missing),selected_count=len(selected),encoding=encoding)))
if selected:raise ValueError('Existing rehearsal controller/adapter found; no duplicate allowed')
