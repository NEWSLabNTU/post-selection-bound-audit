# -*- coding: utf-8 -*-
"""Three edits to my own unfrozen drafts (before the acceptance plan is hashed)."""
import io
def sub(p, a, b):
    s = io.open(p, encoding='utf-8').read(); assert s.count(a) == 1, (p, a[:50], s.count(a)); io.open(p, 'w', encoding='utf-8', newline='\n').write(s.replace(a, b))
sub('lit2.py', '''        i = en.findtext("a:id", "", ns)
        if "/abs/" not in i: continue
''', '''        i = en.findtext("a:id", "", ns)
        if "/api/errors" in i: raise ValueError("arXiv error entry")      # an error entry is not an answer
''')
sub('checks.py', '''        s = c["text"]
        if c["tool"] in ("WebSearch", "StructuredOutput", "Write", "Edit"): continue
        via = "lit2.py" in s or "run_queries.py" in s
        if not via and re.search(r"\\b(?:curl|wget|Invoke-WebRequest|iwr|urlopen|requests\\.get)\\b", s): other.append((c["who"], c["time"], s[:120]))
        if via: continue
''', '''        s = re.sub(r"<<\\s*'?(\\w+)'?[^\\n]*\\n.*?\\n\\1(?=\\n|$)", " ", c["text"], flags=re.S)      # script text written to a file is not a command
        if c["tool"] in ("WebSearch", "StructuredOutput", "Write", "Edit", "__brief__", "ToolSearch", "Workflow", "SendUserFile") or "ccd_turn" in c["tool"]: continue
        if c["tool"] not in ("Bash", "PowerShell", "Read", "Glob", "Grep") and re.search(r"https?://", s): other.append((c["who"], c["time"], c["tool"], s[:120]))
        if re.search(r"(?:^|[\\s;|&(])(?:curl|wget|Invoke-WebRequest|iwr|Invoke-RestMethod)\\s", s): other.append((c["who"], c["time"], s[:120]))
        if "lit2.py" in s: continue                                 # the fetch tool refuses such a url by itself; its requests are checked above
''')
sub('checks.py', '''[c["who"] for c in A if c["text"].strip() not in {t.strip() for t in F.values()}]''', '''[c["who"] for c in A if not any(t.strip() in c["text"] for t in F.values())]''')
