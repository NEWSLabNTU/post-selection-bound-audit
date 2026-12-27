from c15 import *
import difflib,ast
root=P/'wf2'
old=P/'wf'
cursor=T/'cl1315_wf_cursor_r2'
diff=[]
def revise(f,a):
 x=root/f.name
 diff.extend(difflib.unified_diff(t(f).splitlines(True),a.splitlines(True),str(f.relative_to(T)),str(x.relative_to(T))))
 x.write_bytes(a.encode())
a=t(old/'intake.py').split('def supervised')[0].replace('self.proof=p.copy()',"""self.proof=self.original.take_scan_completion(s,p)
        need(len(bytes.fromhex(self.proof['source_order']))==32)
        need(self.original.record_private_qualification(t,dict(self.proof)) is True)""")
a=a.replace("b=path.read_bytes()", """checked(path,cert.files[path.name])
            b=path.read_bytes()""").replace("        need(all(x==cov", """        need(len({d['source_order'] for d in proofs.values()})==1)
        need(all(x==cov""")
revise(old/'intake.py',a)
a=t(root/'caller.py')
a=a.replace("        t=self.original.authenticated_reservation(s,obj)\n        return (t.pid==os.getpid() and t.unopened is obj and t.transaction==self._txn\n                and t.claim==self._claim and t.committed is True and t.seals==self._seals)", """        return self._source[0]==s and obj.state=='claimed'
    def require_seed_prelog(self,s,obj,b):
        result=super().require_seed_prelog(s,obj,b)
        t=self._reservation
        need(t.transaction==self._txn and t.claim==self._claim and t.seals==self._seals)
        return result""")
(root/'caller.py').write_bytes(a.encode())
files=[]
for line in t(old/'READS.tsv').splitlines():
 d,pth=line.split('\t');x=T/pth
 assert h(x)==d
 files.append(root/x.name if x.name=='intake.py' else x)
files.append(root/'caller.py')
for name in ('origin.py','p5_cpu.py','cursor.py'):
 files.append(cursor/name if (cursor/name).exists() else T/'cl1315_wf_cursor'/name)
for f in files:
 if f.suffix=='.py':ast.parse(t(f))
(root/'diff.txt').write_bytes(''.join(diff).encode())
(root/'READS.tsv').write_bytes(''.join(h(f)+'\t'+f.relative_to(T).as_posix()+'\n' for f in files).encode())
print(len(files),h(root/'READS.tsv'))
