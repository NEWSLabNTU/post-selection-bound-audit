"""One-off edit of my own unrun draft cl137wf_s07.py: split run() into load + compare_all(); prints both digests."""
from pathlib import Path
from hashlib import sha256
p = Path(__file__).resolve().parents[1] / 'cl137wf/cl137wf_s07.py'
raw = p.read_bytes(); print('before', sha256(raw).hexdigest())
text = raw.decode('utf-8')
start = text.index('def run(cfg, cfgsha):\n')
end = text.index('def plan_only(cfg, cfgsha):\n')
old = text[start:end]
head, loop = old.split("    torch.cuda.reset_peak_memory_stats()\n", 1)
# head: imports, ledger, plan, loaded; wrap everything after out.mkdir() in try
head_lines = head.split('\n')
mk = head_lines.index("    out.mkdir()")
pre = '\n'.join(head_lines[:mk + 1])
body = '\n'.join('    ' + l if l else l for l in head_lines[mk + 1:])
loop_body = loop.split("    try:\n", 1)[1].split("    except Exception as exc:\n", 1)[0]
setup = loop.split("    try:\n", 1)[0]
new_run = (pre + '\n    try:\n' + body.rstrip(' ') +
           "        torch.cuda.reset_peak_memory_stats()\n"
           "        compare_all(cfg, cfgsha, ledger, adapter, plan, out)\n"
           "    except Exception as exc:\n"
           "        write(out / 'ERROR.json', dict(at=now(), error_type=type(exc).__name__, error=str(exc), traceback=traceback.format_exc()))\n"
           "        raise\n"
           "    finally:\n"
           "        if torch.cuda.is_available():\n"
           "            write(out / 'GPU_MEMORY.json', dict(at=now(), max_allocated=torch.cuda.max_memory_allocated(), max_reserved=torch.cuda.max_memory_reserved()))\n\n\n")
dedented = '\n'.join(l[4:] if l.startswith('    ') else l for l in loop_body.split('\n'))
new_cmp = ("def compare_all(cfg, cfgsha, ledger, adapter, plan, out):\n"
           "    \"\"\"Forward every in-place R(o,i) once and compare with the ledger output of the same action.\"\"\"\n"
           + setup + dedented.rstrip() + "\n    return result\n\n\n")
text = text[:start] + new_run + new_cmp + text[end:]
with p.open('w', encoding='utf-8', newline='') as f: f.write(text)
print('after', sha256(p.read_bytes()).hexdigest())
