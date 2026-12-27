"""lists/card_two.txt: the 186-draw window of the repeat's start check, and the window at the 300-neighbour cap whose draw count is nearest to 400 (first by name)."""
import json
from pathlib import Path
H = Path(__file__).resolve().parents[1]; cost = json.loads((H / 'shards/COST.json').read_text()); cap = {}
for i in range(3):
    for x in map(json.loads, (H.parent / f'cl1179_checks/data/cap/part_{i}.jsonl').read_text().splitlines()):
        if 'window_id' in x: cap[x['window_id']] = x
k = next(a for a in next(iter(cap.values())) if a in ('max', 'most', 'max_neighbours', 'most_neighbours')); hit = [w for w, x in cap.items() if x[k] > 300 and cost[w][0] > 0]; print('windows', len(cap), 'field', k, 'over 300 with draws', len(hit))
w = min(hit, key=lambda w: (abs(cost[w][0] - 400), w)); two = ['84100db1b19f7ad0', w]; print([(x, cost[x], cap[x][k]) for x in two]); (H / 'lists/card_two.txt').open('x', newline='\n').write('\n'.join(two) + '\n')
