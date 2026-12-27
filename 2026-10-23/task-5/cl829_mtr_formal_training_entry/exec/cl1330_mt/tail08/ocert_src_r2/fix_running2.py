from pathlib import Path
D=Path(__file__).resolve().parent
p=D/'retired.py';s=p.read_text(encoding='utf-8')
def once(a,b):
    global s;assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
once('''    """Does any process of this account still run a program out of that folder? Relative program names are read against its own folder."""
''','''    """Does any python or shell of this account still execute a program out of that folder? Relative names are read against its own folder.
    A tmux server keeps the command line of its first session for as long as it lives, so other programs are not looked at."""
''')
once("        try:here=os.readlink(p/'cwd')\n","        if not args or not re.match('(python|bash|sh|dash)',args[0].rsplit('/',1)[-1].lstrip('-')):continue\n        try:here=os.readlink(p/'cwd')\n")
once("for a in args):return True","for a in args[1:] if a.endswith(('.py','.sh'))):return True")
once("import os,json\n","import os,json,re\n")
p.write_bytes(s.encode())
w=D.parent/'walk/cases_ocert2.py';s=w.read_text(encoding='utf-8')
once("    host_case('the old 08 program alive','07',","""    host_case('08 C launcher alive under its relative name','07',proc(4244,cmdline=b'/x/runtime/bin/python\\0-Bsu\\0code/caller.py\\0'+b'08\\0',cwd=str(RUN8).encode()),EARLY)
    host_case('tmux server and a viewer still name old programs','07',together(proc(4245,cmdline=b'tmux\\0new-session\\0-d\\0/bin/bash\\0'+str(OLD['07']).encode()+b'_code'+os.sep.encode()+b'job.sh\\0'),
        proc(4246,cmdline=b'less\\0'+str(RUN8/'code').encode()+os.sep.encode()+b'worker.py\\0'),proc(4247,cmdline=b'-bash\\0',cwd=str(RUN8/'code').encode())),DONE)
    host_case('the old 08 program alive','07',""")
w.write_bytes(s.encode());compile(s,'c','exec');print('ok')
