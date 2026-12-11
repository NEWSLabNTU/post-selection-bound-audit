import importlib, importlib.machinery, importlib.util, json, os, random, sys, time
SRC, EVO, MAXSTEPS = sys.argv[1], sys.argv[2], int(sys.argv[3])
ROOT = "train-s02-batch-0001-autobot-full"
OLD = "/mnt/disk1/thsxw/unitraj_av2_v1"
out = {"note": "throughput test only; not a study training run"}
def emit():
    print("RESULT_JSON " + json.dumps(out, sort_keys=True), flush=True)
try:
    import numpy as np, torch
    from omegaconf import OmegaConf
    out["torch"] = torch.__version__
    sys.path.insert(0, SRC)
    unitraj = importlib.import_module("unitraj")
    for short in ("datasets", "models"):  # same route-package approach as the CL107 entry: package __init__ files are not run
        name = "unitraj." + short
        spec = importlib.machinery.ModuleSpec(name, None, is_package=True)
        spec.submodule_search_locations = [os.path.join(SRC, "unitraj", short)]
        mod = importlib.util.module_from_spec(spec)
        sys.modules[name] = mod
        setattr(unitraj, short, mod)
    AutoBotDataset = importlib.import_module("unitraj.datasets.autobot_dataset").AutoBotDataset
    AutoBotEgo = importlib.import_module("unitraj.models.autobot.autobot").AutoBotEgo
except Exception as e:
    out["import_error"] = repr(e)[:800]; emit(); sys.exit(0)
try:
    seed = 20261006
    random.seed(seed); np.random.seed(seed); torch.manual_seed(seed)
    torch.set_float32_matmul_precision("medium")
    base = OmegaConf.load(os.path.join(SRC, "unitraj/configs/config.yaml"))
    method = OmegaConf.load(os.path.join(SRC, "unitraj/configs/method/autobot.yaml"))
    OmegaConf.set_struct(base, False); base.method = method
    cfg = OmegaConf.merge(base, method); OmegaConf.set_struct(cfg, False)
    if "val_data_path" in cfg: del cfg["val_data_path"]
    overlay = {"seed": seed, "debug": False, "devices": [0], "ckpt_path": None, "load_num_workers": 4,
               "cache_path": EVO + "/data", "train_data_path": ["data/%s/h5_trainorder" % ROOT], "max_data_num": [15772],
               "starting_frame": [0], "use_cache": True, "overwrite_cache": False, "remove_outliers": False,
               "train_batch_size": 128, "learning_rate": 0.00075}
    for k, v in overlay.items(): cfg[k] = v
    cfg.method.train_batch_size = 128; cfg.method.learning_rate = 0.00075
    t = time.time(); ds = AutoBotDataset(config=cfg, is_validation=False); out["dataset_build_s"] = round(time.time() - t, 2)
    out["dataset_len"] = len(ds)
    n = 0
    for v in ds.data_loaded.values():
        p = v["h5_path"]
        if p.startswith(OLD):
            v["h5_path"] = EVO + p[len(OLD):]; n += 1
    paths = sorted(set(v["h5_path"] for v in ds.data_loaded.values()))
    out["h5_paths_remapped"] = n; out["h5_paths_after"] = paths[:3]
    for p in paths:
        fd = os.open(p, os.O_RDONLY); os.posix_fadvise(fd, 0, 0, os.POSIX_FADV_DONTNEED); os.close(fd)
    loader = torch.utils.data.DataLoader(ds, batch_size=128, num_workers=4, shuffle=False, drop_last=False, collate_fn=ds.collate_fn)
    dev = torch.device("cuda:0")
    model = AutoBotEgo(config=cfg).to(dev); model.train()
    opt = torch.optim.Adam(model.parameters(), lr=0.00075, eps=1e-4)
    def to_dev(x):
        if torch.is_tensor(x): return x.to(dev)
        if isinstance(x, dict): return {k: to_dev(v) for k, v in x.items()}
        if isinstance(x, list): return [to_dev(v) for v in x]
        return x
    rows, it = [], iter(loader)
    for step in range(MAXSTEPS):
        t0 = time.time()
        try: batch = next(it)
        except StopIteration: break
        t1 = time.time()
        batch = to_dev(batch)
        res = model(batch)
        loss = res[1] if isinstance(res, (tuple, list)) else res
        opt.zero_grad(set_to_none=True); loss.backward(); opt.step(); torch.cuda.synchronize()
        t2 = time.time()
        rows.append((t1 - t0, t2 - t1))
    out["steps"] = len(rows)
    out["peak_mem_mib"] = round(torch.cuda.max_memory_allocated() / 2**20, 1)
    body = rows[3:] if len(rows) > 6 else rows
    if body:
        dw = sorted(r[0] for r in body); cp = sorted(r[1] for r in body)
        tot_d, tot_c = sum(dw), sum(cp)
        out["data_wait_mean_s"] = round(tot_d / len(body), 4); out["data_wait_median_s"] = round(dw[len(dw) // 2], 4)
        out["compute_mean_s"] = round(tot_c / len(body), 4); out["compute_median_s"] = round(cp[len(cp) // 2], 4)
        out["data_wait_share"] = round(tot_d / (tot_d + tot_c), 4)
        out["samples_per_s_excl_first3"] = round(128 * len(body) / (tot_d + tot_c), 1)
        out["first3_steps"] = [[round(a, 3), round(b, 3)] for a, b in rows[:3]]
except Exception as e:
    import traceback
    out["error"] = repr(e)[:800]; out["traceback_tail"] = traceback.format_exc()[-1500:]
emit()
