p = 'src/wmo_start_common.sh.in'
s = open(p, encoding='utf-8', newline='').read()
a = '''  ( while [ ! -e "$EV/EXIT" ]; do
      wmo_card
      echo "last_event $(tail -1 "$ROOT/run/EVENTS.jsonl" 2>/dev/null | grep -o '"time": "[^"]*"' || echo none)"
      for i in'''
b = '''  ( while :; do                                        # at least one sample, also of a process that leaves at once
      wmo_card
      echo "last_event $(tail -1 "$ROOT/run/EVENTS.jsonl" 2>/dev/null | grep -o '"time": "[^"]*"' || echo none)"
      [ -e "$EV/EXIT" ] && break
      for i in'''
assert s.count(a) == 1
open(p, 'w', encoding='utf-8', newline='').write(s.replace(a, b))
