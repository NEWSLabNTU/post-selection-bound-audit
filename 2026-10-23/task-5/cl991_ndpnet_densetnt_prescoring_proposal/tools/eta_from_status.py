import json, sys, datetime as dt
path = sys.argv[1]
with open(path, encoding="utf-8", errors="replace") as f:
    lines = [l.rstrip("\r\n") for l in f]
for l in lines:
    if l.startswith("DENSE_EPOCHS "):
        rec = json.loads(l[len("DENSE_EPOCHS "):])
        ep = rec["epochs"]
        secs = [e["seconds"] for e in ep]
        n = len(ep)
        mean_all = sum(secs) / n
        last3 = secs[-3:]
        mean3 = sum(last3) / len(last3)
        mtime = dt.datetime.fromisoformat(rec["mtime"])
        left = 30 - n
        print(f"DenseTNT seed {rec['seed']}: epochs_done={n}/30 mtime={rec['mtime']}")
        print(f"  mean_all_h={mean_all/3600:.4f} mean_last3_h={mean3/3600:.4f} total_h={sum(secs)/3600:.3f}")
        if left > 0:
            for lab, m in (("mean_all", mean_all), ("mean_last3", mean3)):
                print(f"  {lab}: remaining {left} epochs ~ {left*m/3600:.2f} h -> {(mtime + dt.timedelta(seconds=left*m)).isoformat(timespec='minutes')}")
    if l.startswith("NDP_MEMORY "):
        rec = json.loads(l[len("NDP_MEMORY "):])
        last = rec["records"][-1]
        print(f"NDPNet seed {rec['seed']}: epochs_done={last['formal_epochs_completed']}/32 updates={last['optimizer_updates']} mtime={rec['mtime']}")
        mtime = dt.datetime.fromisoformat(rec["mtime"])
        left = 32 - last["formal_epochs_completed"]
        for h in (2.98, 3.07):
            print(f"  at {h} h/epoch: remaining {left} ~ {left*h:.2f} h -> {(mtime + dt.timedelta(hours=left*h)).isoformat(timespec='minutes')}")
