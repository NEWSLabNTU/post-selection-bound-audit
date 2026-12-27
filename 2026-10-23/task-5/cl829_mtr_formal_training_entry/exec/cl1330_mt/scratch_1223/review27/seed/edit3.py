from pathlib import Path
import json
M = Path(__file__).resolve().parent
p = M / 'hooks_mine.py'
t = p.read_text()
t = t.replace("    return out\n", "", 1) if False else t
i = t.rindex("    return out\n")
t = t[:i] + """    if 'die_at_state' in mine:
        import os
        import common41
        whole = common41.whole

        def write(path, data):
            if Path(path).name.startswith('STATE') and sys.argv[4:] != ['close']:
                os._exit(9)
            return whole(path, data)
        common41.whole = write
    return out
"""
p.write_text(t)
c = json.loads((M / 'cases.json').read_text())
c.update(other_truth_no_state=[["moved_truth"], ["after_records", "die_at_state"], ["stage"], None, True],
         other_truth_state=[["moved_truth"], ["after_records"], ["stage"], 2, True])
(M / 'cases.json').write_text(json.dumps(c))
