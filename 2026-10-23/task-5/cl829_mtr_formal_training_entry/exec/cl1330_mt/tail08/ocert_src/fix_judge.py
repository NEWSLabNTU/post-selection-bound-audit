from pathlib import Path
p=Path(__file__).resolve().parent/'build.py';s=p.read_text(encoding='utf-8')
def once(a,b):
    global s;assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
once('''            "printf '%s' '{note.decode()}' > .pending_PEER\\n"
''','''            "/usr/bin/python3 -IBS - {v['end']} <<'CHECK'\\n"
            "import sys\\n"
            "sys.path.insert(0,'.')\\n"
            "import peer08\\n"
            "peer08.need(peer08.end()==sys.argv[1] and (peer08.CODE/'EXIT').read_bytes()!=b'0\\\\n')\\n"
            "CHECK\\n"
            "printf '%s' '{note.decode()}' > .pending_PEER\\n"
''')
once('''(json.dumps(v,sort_keys=True,separators=(',',':'))+'\\\\n').encode()==note)\\n"''','''(json.dumps(v,sort_keys=True,separators=(',',':'))+'\\\\n').encode()==note and note.count(b'\\\\n')==1)\\n"''')
p.write_bytes(s.encode());print('ok')
