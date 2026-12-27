import json, collections, os, sys
sys.stdout.reconfigure(encoding="utf-8"); H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); R = [json.loads(l) for l in open(H + "/records/searchlog_rerun_all.jsonl", encoding="utf-8")]; print(len(R), collections.Counter((r["channel"], r["status"], bool(r.get("sel"))) for r in R)); q = collections.OrderedDict()
for r in R: q.setdefault(r.get("sel"), []).append((r["channel"], r["status"], r["hits"], r.get("start"), len(r["ids"]), r.get("by"), r["query"][:60]))
for k, v in q.items(): print(k, v)
