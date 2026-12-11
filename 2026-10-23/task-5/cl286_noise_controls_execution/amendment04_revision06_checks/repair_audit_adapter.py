from pathlib import Path
import hashlib,json,shutil,subprocess
C=Path(__file__).resolve().parent
path=C/'PrioritySsh.cs'
before=path.read_bytes()
shutil.copyfile(path,C/'PrioritySsh.v1.cs')
s=before.decode()
old=next(line for line in s.splitlines() if 'forwarded[forwarded.Length - 1] =' in line)
s=s.replace(old,'''        forwarded[forwarded.Length - 1] = "exec ionice -c 3 nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B /home/thsxw/cl131/cl286_rehearsal241_02/audit_exec.py " + forwarded[forwarded.Length - 1];''')
s=s.replace('public static class PrioritySsh {','''public static class PrioritySsh {
    [System.Runtime.InteropServices.DllImport("kernel32.dll", SetLastError = true)]
    static extern IntPtr GetStdHandle(int handle);
    [System.Runtime.InteropServices.DllImport("kernel32.dll", SetLastError = true)]
    static extern bool SetHandleInformation(IntPtr handle, uint mask, uint flags);''')
s=s.replace('        using (var child = Process.Start(info)) {', '''        // Do not leak the controller's pipe handles to native SSH when this wrapper is killed.
        foreach (int handle in new int[] { -10, -11, -12 }) {
            if (!SetHandleInformation(GetStdHandle(handle), 1, 0)) return 125;
        }
        using (var child = Process.Start(info)) {''')
path.write_bytes(s.encode())
exe=Path('D:/Codex/r241/priority_ssh.exe')
oldexe=hashlib.sha256(exe.read_bytes()).hexdigest()
shutil.copyfile(exe,exe.with_name('priority_ssh.v1.exe'))
r=subprocess.run([r'C:\Windows\Microsoft.NET\Framework64\v4.0.30319\csc.exe','/nologo','/target:exe','/out:'+str(exe),str(path)],capture_output=True)
assert r.returncode==0,r.stderr
record=dict(reason='Prevent detached strace from retaining SSH channels; prevent native SSH inheriting controller pipe handles on wrapper timeout.',
            source_before=hashlib.sha256(before).hexdigest(),source_after=hashlib.sha256(path.read_bytes()).hexdigest(),exe_before=oldexe,exe_after=hashlib.sha256(exe.read_bytes()).hexdigest(),remote_launcher_uploaded=False)
(C/'AUDIT_ADAPTER_REPAIR.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
print(json.dumps(record))
