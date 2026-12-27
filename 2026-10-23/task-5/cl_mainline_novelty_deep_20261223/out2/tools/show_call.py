import json, os, sys
sys.stdout.reconfigure(encoding="utf-8"); H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); R = [json.loads(l) for l in open(H + "/records/commands_all.jsonl", encoding="utf-8")]
for i in map(int, sys.argv[1:]): print(i, R[i]["time"], R[i]["who"], R[i]["tool"], "\n", R[i]["text"][:1500], "\n")
