from pathlib import Path
p=Path(__file__).resolve().parent/'records/commands_stage.jsonl'
b=p.read_bytes()
print('head',repr(b[:80]))
print('tail',repr(b[-100:]))
for i,z in enumerate(b.splitlines(),1):
    print(i,len(z),repr(z[:12]),repr(z[-8:]))

