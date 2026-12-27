"""Metadata only. No file opens, directory listings or fallback. Library without a CLI."""
import os, stat, hashlib, json
from pathlib import Path
from collections import Counter

SCOPE='25a39acaf7d36bad6ed7c689d8f2a3906d3bb37a5d80c57067b7f4b48c28ae05'
def compact(v):
    return (json.dumps(v,sort_keys=True,separators=(',',':'))+'\n').encode()

LEGACY=Path('/mnt/evo/thsxw/womd_train')
MOVED=Path('/home/thsxw/cl829_evo_relocated_20261202/womd_train')
PHYSICAL='7039cdc8a1ddb96fc30a9e2b302a56e09506276ae4946890a931aaad6f76a358'

def source(p):
    if LEGACY not in p.parents:return p
    tail=p.relative_to(LEGACY)
    if len(tail.parts)!=3 or tail.parts[0]!='converted_v2' or tail.name!='raw_identity.jsonl':
        raise ValueError('scope')
    return MOVED/tail

def mapped_parent():
    for a in reversed(LEGACY.parents):
        if not stat.S_ISDIR(a.lstat().st_mode):return False
        if not os.access(a,os.X_OK,effective_ids=True,follow_symlinks=False):raise PermissionError
    return stat.S_ISLNK(LEGACY.lstat().st_mode) and os.readlink(LEGACY)==str(MOVED)

def inspect(inputs,*,mounted=False):
    manifest={str(p):d for p,d in inputs.items()}
    if len(inputs)!=407 or len(manifest)!=407 or hashlib.sha256(compact(manifest)).hexdigest()!=SCOPE:
        raise ValueError('scope')
    physical={str(source(p)):d for p,d in inputs.items()}
    if len(physical)!=407 or hashlib.sha256(compact(physical)).hexdigest()!=PHYSICAL:
        raise ValueError('mapping')
    counts=Counter()
    state={}
    nodes=set()
    for logical in sorted(inputs):
        try:
            p=logical if mounted else source(logical)
            if logical!=p and not mapped_parent():
                counts['mapping']+=1
                continue
            if not isinstance(p,Path) or not p.is_absolute() or '..' in p.parts:
                counts['path']+=1
                continue
            for ancestor in reversed(p.parents):
                mode=ancestor.lstat().st_mode
                if stat.S_ISLNK(mode):
                    counts['link']+=1
                    break
                if not stat.S_ISDIR(mode):
                    counts['path']+=1
                    break
                if not os.access(ancestor,os.X_OK,effective_ids=True,follow_symlinks=False):
                    counts['permission']+=1
                    break
            else:
                s=p.lstat()
                node=s.st_dev,s.st_ino
                if stat.S_ISLNK(s.st_mode):counts['link']+=1
                elif not stat.S_ISREG(s.st_mode):counts['type']+=1
                elif s.st_size<=0:counts['empty']+=1
                elif not os.access(p,os.R_OK,effective_ids=True,follow_symlinks=False):counts['permission']+=1
                elif node in nodes:counts['alias']+=1
                elif logical!=p and (not mapped_parent() or not os.path.samestat(logical.stat(),s)):
                    counts['mapping']+=1
                elif mounted and not os.statvfs(p).f_flag & os.ST_RDONLY:
                    counts['writable']+=1
                else:
                    nodes.add(node)
                    state[logical]=(*node,s.st_size,s.st_mtime_ns,s.st_ctime_ns,s.st_mode,s.st_nlink)
                    counts['ok']+=1
        except FileNotFoundError:counts['missing']+=1
        except PermissionError:counts['permission']+=1
        except NotADirectoryError:counts['path']+=1
        except (OSError,ValueError,NotImplementedError):counts['metadata']+=1
    return state,dict(counts)

def fingerprint(state):
    if len(state)!=407:raise ValueError('incomplete')
    return hashlib.sha256(compact([state[p] for p in sorted(state)])).hexdigest()
