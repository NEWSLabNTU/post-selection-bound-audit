from pathlib import Path
p=Path(__file__).resolve().parent/'retired.py';s=p.read_text(encoding='utf-8')
a="""            here=os.readlink(p/'cwd') if any(a.endswith(('.py','.sh')) and not a.startswith('/') for a in args) else '/'
        except (FileNotFoundError,ProcessLookupError,PermissionError):continue
        if any(os.path.join(here,a).startswith(str(code)+os.sep) for a in args):return True
"""
b="""        except (FileNotFoundError,ProcessLookupError,PermissionError):continue
        try:here=os.readlink(p/'cwd')
        except OSError:here='/'
        if any(os.path.join(here,a).startswith(str(code)+os.sep) for a in args):return True
"""
assert s.count(a)==1;p.write_bytes(s.replace(a,b).encode());print('ok')
