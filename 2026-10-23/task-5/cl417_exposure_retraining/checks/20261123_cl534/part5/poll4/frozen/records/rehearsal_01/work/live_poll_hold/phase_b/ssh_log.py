import json, os, sys
d = os.path.dirname(os.path.abspath(__file__))
n = len(os.listdir(os.path.join(d, "calls"))) + 1
with open(os.path.join(d, "calls", "%d" % n), "x") as f:
    f.write("%d %d %d" % (sys.flags.isolated, sys.flags.dont_write_bytecode, sys.flags.utf8_mode))
with open(os.path.join(d, "answers.json")) as f:
    a = json.load(f)
sys.stdout.write(a[min(n, len(a)) - 1])
