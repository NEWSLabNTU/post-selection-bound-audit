"""CL602 local test: a stand-in entry with the real entry's order (train_entry.py:33-35, 242-258, 688-719, 411-413, 853): first line
entry_env.capture_startup (the real module, copied), heavy imports, seeding, model build, data build with a numpy shuffle, a seeded loader
generator, then a module-level run_fit that calls Trainer.fit(model=..., train_dataloaders=..., ckpt_path=...).  It also records, itself
and without any hook, the digest of the model as built, in the 11-22 rebuild's format, as the truth the hook's capture must equal.

usage: python3 -B train_entry.py OUT_DIR"""
import entry_env  # first statement, as in the real entry

STARTUP = entry_env.capture_startup()

import hashlib  # noqa: E402
import importlib  # noqa: E402
import json  # noqa: E402
import os  # noqa: E402
import random  # noqa: E402
import sys  # noqa: E402

_HERE = os.path.dirname(os.path.abspath(__file__))
if _HERE not in sys.path:
    sys.path.insert(0, _HERE)

import entry_budget  # noqa: E402
import entry_determinism  # noqa: E402

SEED = 20261007
LIMIT = 134217728


class Model:
    def __init__(self, torch):
        self.weight = torch.randn(8)
        self.bias = torch.randn(3)

    def state_dict(self):
        return {'bias': self.bias, 'weight': self.weight}


class Loader:
    def __init__(self, data, generator):
        self.data, self.generator = data, generator


def run_fit(trainer, model, loader, ckpt_path):
    trainer.fit(model=model, train_dataloaders=loader, ckpt_path=ckpt_path)


def main():
    out = sys.argv[1]
    np = importlib.import_module('numpy')
    torch = importlib.import_module('torch')
    pl = importlib.import_module('pytorch_lightning')
    random.seed(SEED)
    np.random.seed(SEED)
    torch.manual_seed(SEED)
    seeded = {'python': entry_determinism.python_state_sha(), 'numpy': entry_determinism.numpy_state_sha(np),
              'torch': entry_determinism.torch_state_sha(torch)}
    model = Model(torch)
    params = {n: hashlib.sha256(t.detach().cpu().contiguous().numpy().tobytes()).hexdigest() for n, t in model.state_dict().items()}
    truth = {'param_bytes_sha256': hashlib.sha256(json.dumps(params, sort_keys=True).encode()).hexdigest(), 'seeded': seeded}
    truth_state = os.path.join(out, 'truth_state.pt')
    entry_budget.save_state_bounded(torch, model.state_dict(), truth_state, LIMIT, None)
    with open(truth_state, 'rb') as handle:
        truth['initial_model_state_sha256'] = hashlib.sha256(handle.read()).hexdigest()
    data = [np.random.standard_normal(8).astype(np.float32) for _ in range(20)]
    np.random.shuffle(data)
    generator = torch.Generator()
    generator.manual_seed(SEED)
    loader = Loader(data, generator)
    trainer = pl.Trainer(steps=25, step_path=os.path.join(out, 'steps.jsonl'), checkpoint_path=os.path.join(out, 'checkpoint.json'))
    run_fit(trainer, model, loader, None)
    user_site_paths = [p for p in sys.path if 'site-packages' in p and ('hookbase' in p or '.local' in p)]
    startup = {'heavy_modules_at_first_line': STARTUP['heavy_modules_at_first_line'], 'no_user_site': STARTUP['flags']['no_user_site'],
               'usercustomize_loaded': 'usercustomize' in sys.modules, 'user_site_paths': user_site_paths}
    with open(os.path.join(out, 'truth_init.json'), 'x', encoding='utf-8') as handle:
        json.dump(truth, handle, sort_keys=True)
    with open(os.path.join(out, 'startup.json'), 'x', encoding='utf-8') as handle:
        json.dump(startup, handle, sort_keys=True)


if __name__ == '__main__':
    main()
