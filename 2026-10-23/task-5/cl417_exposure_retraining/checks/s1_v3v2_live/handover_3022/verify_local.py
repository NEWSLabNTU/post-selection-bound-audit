"""Exercise the controller with #3022, synthetic publications, and one-shot launch fixtures."""

import ast
import base64
from contextlib import ExitStack
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
from unittest.mock import Mock, patch


HERE = Path(__file__).resolve().parent


def module(name):
    spec = importlib.util.spec_from_file_location(name, HERE / (name + ".py"))
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


c = module("controller")
f = module("freeze")


def check(label, actual, expected):
    print(f"{label} observed={actual!r} expected={expected!r}", flush=True)
    if actual != expected:
        raise AssertionError(label)


def raises(label, kind, call):
    try:
        call()
    except kind:
        check(label, kind.__name__, kind.__name__)
    else:
        check(label, "returned normally", kind.__name__)


def load_bound():
    config = json.loads((HERE / "MANIFEST.json").read_bytes())
    frozen = json.loads((HERE / "REQUESTS.json").read_bytes())
    check("manifest pin", c.sha((HERE / "MANIFEST.json").read_bytes()), frozen["manifest_sha256"])
    for name, digest in frozen["request_sha256"].items():
        payload = (HERE / name).read_bytes()
        check(name + " digest", c.sha(payload), digest)
        check(name + " first command", payload.splitlines()[0].split()[0], b"nvidia-smi")
    stage = (HERE / "stage_241.sh").read_text(encoding="ascii")
    serialized = next(line.split(" for name, data in ", 1)[1].rsplit(".items()}", 1)[0]
                      for line in stage.splitlines() if line.startswith("bundle = "))
    for name, payload in ast.literal_eval(serialized).items():
        expected = frozen["manifest_sha256"] if name == "MANIFEST.json" else config["files"][name]
        check("staged payload " + name, c.sha(base64.b64decode(payload, validate=True)), expected)
    compare = (f.ORIGINAL / "script/cmp_v3v2_cl612_241.sh").read_bytes()
    check("unaltered comparator stdin", c.sha(compare), f.C05)
    check("bound comparator argv", c.compare_argv(), frozen["comparator_argv"])
    check("comparator exec passes remaining script as Python stdin",
          b'exec nice -n 19 env CUDA_VISIBLE_DEVICES= "$PY" -I -B -\n' in compare, True)
    check("judge argv shape", c.judge_argv(HERE, HERE / "stdout.txt"),
          [sys.executable, "-I", "-B", str(HERE / "judge_v3v2_cl612_r2.py"), str(HERE / "stdout.txt")])
    return config, frozen


def check_coverage(config, directory):
    raw = (f.SOURCE / "stdout.txt").read_text(encoding="utf-8")
    judge_file = (f.ORIGINAL / "compare/judge_v3v2_cl612_r2.py").resolve()
    check("unaltered actual judge", c.sha(judge_file.read_bytes()), f.C06)
    observed = []
    for label, text, target, expected_rc, expected_state in (
        ("archived #3022", raw, 23, 0, "ALL_HOLD"),
        ("coverage below trigger", raw, 24, 0, "INCOMPLETE"),
        ("wrong native v3 run", raw.replace("/runs/" + config["runs"]["v3"]["id"] + "|b ",
                                            "/runs/wrong-id|b ", 1), 23, 0, "INCOMPLETE"),
        ("science difference", raw.replace('["$.cl89_meta.binding_config_sha256"]|expected=[]',
                                           '["$.cl89_meta.source_sha256"]|expected=[]', 1), 23, 10, "DISCREPANCY"),
        ("incomplete stream", raw[:raw.rindex("R_END|")], 23, 40, "INCOMPLETE"),
    ):
        path = directory / f"fixture_{len(observed):02d}.txt"
        path.write_bytes(text.encode("utf-8"))
        argv = [sys.executable, "-I", "-B", str(judge_file), str(path)]
        result = subprocess.run(argv, capture_output=True, encoding="utf-8", check=False)
        verdict = c.evaluate(text, result.stdout, 0, result.returncode, config, target)
        check(label + " judge rc", result.returncode, expected_rc)
        check(label + " controller disposition", verdict["status"], expected_state)
        observed.append(verdict["status"])
        if label == "science difference":
            check("first discrepancy retained", "$.cl89_meta.source_sha256" in verdict["first_difference"], True)
        if label == "archived #3022":
            check("archived contiguous verified cursor", verdict["verified_epoch"], 23)
            check("archived SHA pairs", sum(map(len, verdict["checkpoint_sha256"].values())), 46)


def publication_fixtures(directory):
    run = {"id": "a" * 32, "root": directory.as_posix()}
    native = directory / "runs" / run["id"]
    native.mkdir(parents=True)
    (native / "step_log_rank0.jsonl").touch()
    (directory / "checkpoints").mkdir()
    lineage = directory / "RUN_LINEAGE.jsonl"
    row = {"kind": "checkpoint_complete", "run_id": run["id"],
           "checkpoint_sha256": "b" * 64, "global_step": 1}
    with lineage.open("ab") as out:
        for epoch in (1, 2, 3):
            name = c.checkpoint_path(run, epoch)
            out.write(json.dumps(dict(row, epoch=epoch, checkpoint_path=name)).encode() + b"\n")
            if epoch != 3:
                Path(name).touch()
        out.write(b'{"kind": "checkpoint_complete"')
    ready, pending = c.published(run, 100)
    check("late file leaves unpublished target pending", (sorted(ready), pending), ([1, 2], [3]))
    check("multiple publications coalesce", c.next_publications(ready, pending, 0), [1, 2])
    check("no repeated invocation through cursor 2", c.next_publications(ready, pending, 2), [])
    Path(c.checkpoint_path(run, 3)).touch()
    ready, pending = c.published(run, 100)
    check("late file triggers once when complete", c.next_publications(ready, pending, 2), [3])
    check("late file stays consumed at cursor 3", c.next_publications(ready, pending, 3), [])
    raises("loss of an accepted cursor cannot advance", c.Blocked,
           lambda: c.next_publications({2: ready[2], 3: ready[3]}, [], 1))


def activation_fixtures(directory, config, frozen):
    digest = frozen["manifest_sha256"]
    directory.mkdir()
    with ExitStack() as stack:
        stack.enter_context(patch.object(c, "site", return_value={"synthetic": True}))
        stack.enter_context(patch.object(c, "sync_dir"))  # Windows cannot fsync a directory.
        spawn = stack.enter_context(patch.object(c.subprocess, "Popen"))
        identity = {"pid": 55, "sid": 55, "birth_ticks": 123, "uid": 1, "argv": ["bound"]}
        stack.enter_context(patch.object(c, "process", return_value=identity))
        spawn.return_value = Mock(pid=55)
        status = stack.enter_context(patch.object(c, "status",
                                                  side_effect=ConnectionError("lost launch reply")))
        (directory / "state.json").write_text("{}", encoding="utf-8")
        raises("synthetic lost activation reply after sole spawn", ConnectionError,
               lambda: c.activate(directory, digest, config, {}))
        check("activator used detached session", spawn.call_args.kwargs["start_new_session"], True)
        check("activation durable before lost reply",
              c.read_json(directory / "ACTIVATION.json")["manifest_sha256"], digest)
        check("spawn identity remains readable", c.read_json(directory / "SPAWN.json")["process"], identity)
        raises("second activation cannot pass exclusive reservation", FileExistsError,
               lambda: c.activate(directory, digest, config, {}))
        check("lost reply did not trigger another spawn", spawn.call_count, 1)
        check("only the first activation reached receipt", status.call_count, 1)
    try:
        __import__("fcntl")
    except ImportError:
        # Exercise the controller's acquisition and fail-closed branch locally.
        # The real kernel lock is then independently read back on 241.
        flock = Mock(side_effect=[None, BlockingIOError()])
        contract = Mock(flock=flock, LOCK_EX=2, LOCK_NB=4)
        with patch.dict(sys.modules, {"fcntl": contract}):
            with c.claim(directory / "owner.lock"):
                raises("second observer refuses nonblocking lock conflict", c.Blocked,
                       lambda: c.claim(directory / "owner.lock"))
        check("both calls requested kernel exclusive nonblocking flags", [a.args[1] for a in flock.call_args_list], [6, 6])
        print("KERNEL_LOCK Windows fixture injects contention. Require Linux lock readback on 241.")
    else:
        with c.claim(directory / "owner.lock"):
            raises("actual kernel refuses second nonblocking owner", c.Blocked,
                   lambda: c.claim(directory / "owner.lock"))


def main():
    config, frozen = load_bound()
    with tempfile.TemporaryDirectory(dir=HERE / "records") as temp:
        path = Path(temp)
        check_coverage(config, path)
        publication_fixtures(path / "publications")
        activation_fixtures(path / "activation", config, frozen)
        payload = b"stdin-byte-fixture\nthird-line\n"
        result = c.capture([sys.executable, "-I", "-B", "-c",
                            "import sys; sys.stdout.buffer.write(sys.stdin.buffer.read())"],
                           path / "pipe_out", path / "pipe_err", 5, stdin=payload)
        check("capture sends unmodified bytes through a pipe", result["stdout_sha256"], c.sha(payload))
        check("capture preserves child rc", result["rc"], 0)
    print("RESULT: PASS")


if __name__ == "__main__":
    main()
