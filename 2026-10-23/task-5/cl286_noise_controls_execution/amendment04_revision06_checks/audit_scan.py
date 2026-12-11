"""Read-only audit of retained strace logs; unresolved mutation paths fail closed."""
import ast,collections,hashlib,json,posixpath,re
from pathlib import Path
ROOT=Path('/home/thsxw/cl131/cl286_rehearsal241_02')
TRUTH='/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5'
mutators={'creat','truncate','truncate64','mkdir','mkdirat','rmdir','unlink','unlinkat','rename','renameat','renameat2',
          'link','linkat','symlink','symlinkat','chmod','fchmodat','chown','lchown','fchownat','utime','utimes','utimensat',
          'mknod','mknodat','setxattr','lsetxattr','removexattr','lremovexattr'}
counts=collections.Counter();outside=[];unresolved=[];truth_opens=[];external_hdf5=[];devices=collections.Counter();own_proc=[];files=[]
targets=collections.Counter()
for path in sorted((ROOT/'audit').iterdir()):
    if not path.suffix[1:].isdigit():continue
    pending=None;ended=False;sha=hashlib.sha256()
    with path.open('rb') as stream:
        for raw in stream:
            sha.update(raw)
            line=raw.decode('utf-8','replace').strip()
            if line.startswith('+++'):ended=True
            if '<unfinished ...>' in line:
                pending=line.split('<unfinished ...>')[0];continue
            if line.startswith('<... '):
                if pending is None:
                    unresolved.append(dict(file=path.name,line=line,reason='resumed syscall without prefix'));continue
                line=pending+line.split(' resumed>',1)[1];pending=None
            match=re.match(r'(\w+)\((.*)\)\s+=\s+(.*)',line)
            if not match:continue
            call,args,result=match.groups()
            if result.startswith('-1'):continue
            if call in ('open','openat','openat2','creat') and TRUTH in line:
                truth_opens.append(dict(file=path.name,line=line))
            if call in ('open','openat','openat2','creat'):
                opened=re.match(r'\d+<([^<>]+)',result)
                if opened and Path(opened[1]).suffix.lower() in ('.h5','.hdf5') and not Path(opened[1]).is_relative_to(ROOT):
                    external_hdf5.append(dict(file=path.name,path=opened[1],line=line))
            mutation=call in mutators or call in ('open','openat','openat2') and re.search(r'\bO_(WRONLY|RDWR|CREAT|TRUNC|TMPFILE)\b',args)
            if not mutation:continue
            counts[call]+=1
            strings=[ast.literal_eval(s) for s in re.findall(r'"(?:[^"\\]|\\.)*"',args)]
            resolved=[]
            if call in ('open','openat','openat2','creat'):
                hit=re.match(r'\d+<([^>]+)>',result)
                if hit:resolved=[hit[1].split('<',1)[0]]
            if not resolved:
                if call in ('symlink','symlinkat'):strings=strings[-1:]
                cwd=re.search(r'AT_FDCWD<([^>]+)>',args)
                for value in strings:
                    if value.startswith('/'):resolved.append(value)
                    elif cwd:resolved.append(posixpath.normpath(posixpath.join(cwd[1],value)))
                    else:unresolved.append(dict(file=path.name,line=line,reason='relative mutation without decoded cwd'))
            if not resolved:
                unresolved.append(dict(file=path.name,line=line,reason='mutation target unresolved'))
            for value in resolved:
                targets[value]+=1
                if value in ('/dev/null','/dev/tty') or re.fullmatch('/dev/nvidia(?:[0-9]+|ctl|-uvm|-uvm-tools)',value):
                    devices[value]+=1
                elif re.fullmatch('/proc/'+path.suffix[1:]+'/task/[0-9]+/comm',value):
                    own_proc.append(dict(file=path.name,path=value,line=line))
                elif not Path(value).is_relative_to(ROOT):
                    outside.append(dict(file=path.name,syscall=call,path=value,line=line))
    if pending:unresolved.append(dict(file=path.name,line=pending,reason='unfinished syscall at snapshot'))
    files.append(dict(name=path.name,bytes=path.stat().st_size,sha256=sha.hexdigest(),tracee_exited=ended))
report=dict(trace_files=files,syscall_counts=dict(counts),mutation_targets=len(targets),
            outside_regular_paths=outside,unresolved=unresolved,development_h5_opens=truth_opens,external_hdf5_opens=external_hdf5,
            device_interface_opens=dict(devices),own_thread_name_interfaces=own_proc,
            live_trace_files=sum(not f['tracee_exited'] for f in files),
            scope='All traced remote command descendants; audit launcher itself only creates its named files inside ROOT/audit. Native SSH authentication/session bookkeeping is outside application scope.')
print(json.dumps(report,sort_keys=True))
