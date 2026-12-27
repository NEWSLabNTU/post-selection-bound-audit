from pathlib import Path
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
t = (F / 'make34.py').read_text('utf-8')
t = t.replace("import hashlib\nfrom pathlib import Path\n\nfrom make33 import difference\n", "import difflib\nimport hashlib\nfrom pathlib import Path\n")
body = (F / 'make33.py').read_text('utf-8')
k = body.index('def difference')
t = t.replace("def build(old", body[k:body.index('\n\n\n', k)] + "\n\n\ndef build(old")
(F / 'make34.py').write_text(t, 'utf-8', newline='\n')
