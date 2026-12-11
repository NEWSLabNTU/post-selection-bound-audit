"""Prepare review-only input and probe files from the frozen failed attempt."""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAST = HERE.parent / "ab_241_native_cpu_preflight"
PATHS = "/mnt/evo/thsxw/unitraj_av2_v1/repos"
PROBE_SHA = "04f813c7057100cfd7b5b6de8ca061ea3af1f96fb49b8d619c8ec850be74a0ba"
INPUT_SHA = "e41f3541887dbad712e6e5d393d8856e9ecf559f02509443fac6e80af9d3ee56"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def pinned(path, expected):
    raw = path.read_bytes()
    if sha(raw) != expected:
        raise ValueError(f"source SHA differs: {path}")
    return raw


def replace_one(raw, old, new):
    if raw.count(old) != 1:
        raise ValueError("previous probe context differs")
    return raw.replace(old, new)


def main():
    previous = pinned(PAST / "native_probe.py", PROBE_SHA).decode()
    spec = json.loads(pinned(PAST / "records/cpu_input.json", INPUT_SHA))
    spec["process"] = {
        "argv_flags": ["-B"],
        "env": {"PYTHONPATH": f"{PATHS}/MetaDrive:{PATHS}/ScenarioNet", "PYTHONHASHSEED": "20261007",
                "CUDA_VISIBLE_DEVICES": "", "NVIDIA_VISIBLE_DEVICES": "", "HF_HUB_OFFLINE": "1",
                "TRANSFORMERS_OFFLINE": "1"},
    }
    spec["package_identity"] = {
        "metadrive": {"path": f"{PATHS}/MetaDrive/metadrive/__init__.py", "metadata_version": "0.4.3",
                      "sha256": "ca707531ce36f05447e5c89f4507398bfcb11c907b8f613f5849212ba3b50524"},
        "scenarionet": {"path": f"{PATHS}/ScenarioNet/scenarionet/__init__.py", "metadata_version": "0.0.1",
                       "sha256": "9592c51e3ec5da7c28e0739a8489aa5d3308e0259f226c892e7bbfd644319228"},
    }
    spec["authority"] = None
    probe = replace_one(previous, "import site\n", "")
    probe = replace_one(probe, '    require(sys.flags.no_site and sys.dont_write_bytecode, "pre-site start and read-only bytecode")',
                        '    require(not sys.flags.no_site and not sys.flags.isolated and not sys.flags.ignore_environment\n'
                        '            and sys.dont_write_bytecode, "normal site and read-only bytecode")')
    probe = replace_one(probe, '    values, spec = config["contract"], config["fixture"]',
                        '    values, spec = config["contract"], config["fixture"]\n'
                        '    require(config["authority"] is not None, "CPU draft awaiting decision")\n'
                        '    require(sys.orig_argv[1:-1] == config["process"]["argv_flags"], "startup flags")\n'
                        '    for name, value in config["process"]["env"].items():\n'
                        '        require(os.getenv(name) == value, f"process binding {name}")\n'
                        '    python_paths = config["process"]["env"]["PYTHONPATH"].split(os.pathsep)\n'
                        '    require(sys.path[1:3] == python_paths, "repository path order at Python startup")')
    start, end = probe.index("def runtime("), probe.index("def exercise_workers(")
    probe = probe[:start] + probe[end:]
    probe = replace_one(probe, 'from types import SimpleNamespace\n', '')
    start = probe.index('    # Enable the interpreter')
    end = probe.index('\n\n\nif __name__', start)
    probe = probe[:start] + '''    # A separate standard-library preflight checks these .pth bytes before this normal-site process starts.
    emit("normal_site_startup", paths=sys.path, flags=str(sys.flags),
         loaded_hooks=[name for name in sys.modules if name.startswith(("__editable__", "_cuda_bindings"))])
    check_sources(values, route)
    rt = route.load_runtime(values)
    route.check_bound_sources(values)
    emit("candidate_runtime", ok=True, route=rt.route_record)
    for name, distribution in (
        ("metadrive", "metadrive-simulator"), ("scenarionet", "scenarionet"),
    ):
        expected = config["package_identity"][name]
        module = sys.modules.get(name)
        raw = getattr(module, "__file__", None)
        observed = {"path": os.path.realpath(raw) if raw else None,
                    "sha256": site_code.sha256_file(raw) if raw else None,
                    "metadata_version": importlib.metadata.version(distribution)}
        emit("repository_identity", module=name, observed=observed, expected=expected, raw_path=raw)
        require(observed == expected and raw == expected["path"], f"actual import identity {name}")
    for name, dist in (
        ("metadrive.scenario.scenario_description", "metadrive-simulator"),
        ("scenarionet.common_utils", "scenarionet"), ("pytorch_lightning", "pytorch-lightning"),
        ("torch", "torch"), ("h5py", "h5py"),
    ):
        require(name in sys.modules, f"candidate did not load {name}")
        require(report_module(name, dist, site_code.sha256_file), f"recording imported module {name}")
    exercise_workers(rt, route, samples, determinism, fixture, spec)
    return 0''' + probe[end:]
    compile(probe, "NEXT_CPU_PROBE_DRAFT.py", "exec")
    drafts = {
        "NEXT_CPU_PROBE_DRAFT.py": probe.encode(),
        "NEXT_CPU_INPUT_DRAFT.json": (json.dumps(spec, sort_keys=True, indent=2) + "\n").encode(),
    }
    for name, raw in drafts.items():
        with (HERE / name).open("xb") as handle:
            handle.write(raw)
        print(f"{sha(raw)}  {name}")


if __name__ == "__main__":
    main()
