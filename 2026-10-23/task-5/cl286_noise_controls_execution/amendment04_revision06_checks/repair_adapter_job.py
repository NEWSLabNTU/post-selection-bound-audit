from pathlib import Path
import hashlib,json,shutil,subprocess
C=Path(__file__).resolve().parent
source=C/'PrioritySsh.cs'
if not (C/'PrioritySsh.v2.cs').exists():shutil.copyfile(source,C/'PrioritySsh.v2.cs')
before=(C/'PrioritySsh.v2.cs').read_bytes();s=before.decode().replace('\r\n','\n')
declarations='''
    [System.Runtime.InteropServices.StructLayout(System.Runtime.InteropServices.LayoutKind.Sequential)]
    struct BasicLimits {
        public long ProcessTime, JobTime;
        public uint Flags;
        public UIntPtr MinimumWorkingSet, MaximumWorkingSet;
        public uint ActiveProcesses;
        public UIntPtr Affinity;
        public uint Priority, Scheduling;
    }
    [System.Runtime.InteropServices.StructLayout(System.Runtime.InteropServices.LayoutKind.Sequential)]
    struct IoCounters {
        public ulong ReadOperations, WriteOperations, OtherOperations;
        public ulong ReadBytes, WriteBytes, OtherBytes;
    }
    [System.Runtime.InteropServices.StructLayout(System.Runtime.InteropServices.LayoutKind.Sequential)]
    struct ExtendedLimits {
        public BasicLimits Basic;
        public IoCounters Io;
        public UIntPtr ProcessMemory, JobMemory, PeakProcessMemory, PeakJobMemory;
    }
    [System.Runtime.InteropServices.DllImport("kernel32.dll", CharSet = System.Runtime.InteropServices.CharSet.Unicode, SetLastError = true)]
    static extern IntPtr CreateJobObject(IntPtr security, string name);
    [System.Runtime.InteropServices.DllImport("kernel32.dll", SetLastError = true)]
    static extern bool SetInformationJobObject(IntPtr job, int kind, ref ExtendedLimits limits, uint size);
    [System.Runtime.InteropServices.DllImport("kernel32.dll", SetLastError = true)]
    static extern bool AssignProcessToJobObject(IntPtr job, IntPtr process);
'''
s=s.replace('public static class PrioritySsh {','public static class PrioritySsh {'+declarations)
s=s.replace('        using (var child = Process.Start(info)) {','''        // Closing this non-inherited handle also terminates native SSH if Python times out
        // and terminates this adapter. No remote process is signalled by this local job.
        using (var job = new Microsoft.Win32.SafeHandles.SafeFileHandle(CreateJobObject(IntPtr.Zero, null), true)) {
          if (job.IsInvalid) throw new System.ComponentModel.Win32Exception();
          var limits = new ExtendedLimits();
          limits.Basic.Flags = 0x2000; // JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE
          if (!SetInformationJobObject(job.DangerousGetHandle(), 9, ref limits,
                  (uint)System.Runtime.InteropServices.Marshal.SizeOf(limits)))
              throw new System.ComponentModel.Win32Exception();
          using (var child = Process.Start(info)) {
            if (!AssignProcessToJobObject(job.DangerousGetHandle(), child.Handle)) {
                int jobError = System.Runtime.InteropServices.Marshal.GetLastWin32Error();
                child.Kill();
                throw new System.ComponentModel.Win32Exception(jobError);
            }''')
s=s.replace('            return child.ExitCode;\n        }','            return child.ExitCode;\n          }\n        }')
source.write_bytes(s.encode())
exe=Path('D:/Codex/r241/priority_ssh.exe');oldexe=hashlib.sha256(exe.read_bytes()).hexdigest()
shutil.copyfile(exe,exe.with_name('priority_ssh.v2.exe'))
r=subprocess.run([r'C:\Windows\Microsoft.NET\Framework64\v4.0.30319\csc.exe','/nologo','/target:exe','/out:'+str(exe),str(source)],capture_output=True)
assert r.returncode==0,(r.stdout,r.stderr)
record=dict(reason='Second network interruption showed clearing standard-handle inheritance alone was insufficient. Bind only the adapter-owned native SSH child to a local kill-on-close Windows job, so controller timeout remains bounded.',
            source_before=hashlib.sha256(before).hexdigest(),source_after=hashlib.sha256(source.read_bytes()).hexdigest(),exe_before=oldexe,exe_after=hashlib.sha256(exe.read_bytes()).hexdigest(),live_test_pending=True)
(C/'ADAPTER_JOB_REPAIR.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
print(json.dumps(record))
