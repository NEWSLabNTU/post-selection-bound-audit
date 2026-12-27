from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'rehearsal/run41.py'
t = p.read_text('utf-8')
a = "    case('real mode, all fields of a real release', 'host', mode='real', rehearsal=issue41.DROP)\n"
assert t.count(a) == 1
t = t.replace(a, "    # elsewhere it is not the host; on the host itself the made-up counts are not those of the read\n"
  "    site = socket.gethostname() == issue41.release41.HOST\n"
  "    case('real mode, all fields of a real release', 'counts' if site else 'host', mode='real', rehearsal=issue41.DROP)\n")
if '\nimport socket\n' not in t:
    assert t.count('import os\nimport subprocess\n') == 1 or t.count('import os\n') == 1, t[:900]
    t = t.replace('import os\n', 'import os\nimport socket\n', 1)
p.write_text(t, 'utf-8', newline='\n')
print('ok')
