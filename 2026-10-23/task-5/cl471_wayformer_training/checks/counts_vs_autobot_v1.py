"""CL471: per-batch record counts of the lzf roots present now against the AutoBot formal config's h_count (read from the fetched 241
config file, no hand-copied numbers), plus the total over AutoBot's 20 roots.  Compares counts only, not keys."""
import json, pathlib, re
H = pathlib.Path(__file__).resolve().parent.parent
roots = json.load(open(H / 'ref241/configs/formal-s20261007-v1.json', encoding='utf-8'))['fields']['train_roots']['value']
auto = {re.search(r'batch-(\d{4})', r['root_id']).group(1): r['h_count'] for r in roots}
seen = {m.group(1): int(m.group(2)) for m in re.finditer(r'^ROOT train-s02-batch-(\d{4})\S* records (\d+)',
        (H / 'records/prelaunch_audit_142_v1.txt').read_text(encoding='utf-8'), re.M)}
diff = [(b, seen[b], auto.get(b)) for b in sorted(seen) if seen[b] != auto.get(b)]
print('autobot roots', len(auto), 'total', sum(auto.values()))
print('compared batches', len(seen), sorted(seen), 'differences', len(diff), diff)
print('not compared', sorted(set(auto) - set(seen)))
