#!/bin/bash
set -eu
set -o pipefail
export LC_ALL=C
gpu=$(nvidia-smi --query-gpu=index,pci.bus_id,uuid --format=csv,noheader -i 1)
printf '%s\n' "$gpu"
test "$gpu" = '1, 00000000:04:00.0, GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581'
test "$(hostname -s)" = newslab-server-241
test "$(id -un)" = thsxw
test "$(id -u)" = 1000090
export CUDA_VISIBLE_DEVICES='' NVIDIA_VISIBLE_DEVICES=void
exec python3 -I -B -S - <<'CL417_CPU_LIVE_PY'
CMD = 'watcher-identity'
REQUEST = {'approval_sha256': 'c3784856fa54ae6c4e000f768e46667ad695fc737edf6e51f75ea310a3b9cb23', 'attempt_id': 'cl417-ab-rehearsal-20261125-exit-r2', 'authorized_action': 'LAB_AB_READBACK', 'candidate_site_lock_hex': '7b22617474656d70745f6964223a22636c3431372d61622d72656865617273616c2d32303236313132352d657869742d7232222c2262696e64696e675f646561646c696e655f6d6f6e6f746f6e69635f6e73223a353931323739343834353735343337342c2262756e646c655f66696c655f736861323536223a7b22636f6e74726f6c2f636f64655f70696e732e6a736f6e223a2231643362623163323331326639636130356335613930656330623432313838313062656362613166343431613761643766623934386163363535366363346630222c22636f6e74726f6c2f6465706c6f795f696e707574732e6a736f6e223a2230323437613632366533356365616439323932333438376362333162303033313934393162363265306336323061393866393763376665333861323566336230222c22636f6e74726f6c2f7665726966795f6465706c6f792e7079223a2239303165623833626637386535313462366130373034376130656161616430343662376637366635333463343938393232356137616462623466386465373963222c22636f6e74726f6c2f776174636865722f5343524950545f5348413235362e6a736f6e223a2265313665653261613134373832613234326239383133393163643930656132393639636234383933663137663865336335646635373662386432313731663039222c22636f6e74726f6c2f776174636865722f736372697074732f30303030303030305f30345f30302e302f636c3431372d61622d72656865617273616c2d32303236313132352d657869742d72322f73746172745f3234312e7368223a2230356636393430333132323033663237663235616431656131383164353163646339326332353133663938663035616332633839396130643735643965396236222c22636f6e74726f6c2f776174636865722f77617463685f7368617265642e7079223a2263626535643566313464383563623839643134613239643963653331616232643262616234386463396564383766613365393933643830343466316661386665227d2c2263616e6f6e6963616c5f736861646f775f726f6f74223a222f686f6d652f74687378772f636c3431375f6578706f737572652f61625f736861646f772f636c3431372d61622d72656865617273616c2d32303236313132352d657869742d7232222c226370755f6c6976655f65766964656e63655f736861323536223a2264663136383066376431626435646333633034663531366637326638396134656461303337353333616139373333663631626465386236373833636530326466222c22657865637574696f6e5f656e7669726f6e6d656e74223a7b22434c3431375f484f53545f5049445f56494557223a227069643a5b343032363533313833365d222c22434c3431375f484f53545f5749544e4553535f504944223a2232343639333336222c22434c3431375f484f53545f5749544e4553535f5449434b53223a22353931313938343737222c22484f4d45223a222f686f6d652f74687378772f636c3431375f6578706f737572652f61625f736861646f772f636c3431372d61622d72656865617273616c2d32303236313132352d657869742d7232222c224c435f414c4c223a2243222c2250415448223a222f7573722f62696e3a2f62696e227d2c227072657061726174696f6e5f736861323536223a2235663637363731643732376633643033306633643863353234366138643134326464656532393836336130363337353331626431356663613865333836373536222c2272756e5f6c696d69745f7365636f6e6473223a323538302c22736368656d61223a22636c3431372d6c61622d736974652d6c6f636b2d7631222c22736861646f775f7069645f696e746567726174696f6e5f7233223a7b22636f6e74726f6c6c65725f72656164795f736861323536223a2237383234346438306234633131393762343734373431643337616333623030643037636330653764313237306436663061363032313737613865623266666434222c22657869745f67726163655f7365636f6e6473223a3131392c227072656465636573736f725f657869745f736861323536223a2232643630636538373531383563666162353737316333346263366230643238303336633763326231653831636366613631623335333937313235376565396536222c22726f6c655f736861323536223a7b22636f6e74726f6c2f636865636b5f7368617265645f72322e7079223a2230623437363837363639396531646539343234643137323138373362616339623065396635323938633163306362366331626138303965666364646633613332222c22636f6e74726f6c2f657869745f6964656e746974795f72322e7079223a2230383537663263376265336231653462343732343833383835653236636665353634636537346562306230383365666662303862333266393133313366376534222c22636f6e74726f6c2f686f73745f65766964656e63652e7079223a2231646439333563643364396533663662333964356535393537353531626632356635396334626665363834396265316537646132386266326162346666366461222c22636f6e74726f6c2f6964656e746974795f62726f6b65722e7079223a2234653165646262353064363839306364333162613664623430336464646636623539323539306461343132623934613135323132316165376535363361616531222c22636f6e74726f6c2f6f6273657276655f7368617265645f72322e7079223a2265373630643661653234366430643162316561313732333230616462656532366430623931366632383263393436326564373065613534346665646539623334222c22636f6e74726f6c2f736861646f775f6c696e6b732e7079223a2235653961333064653439376364396666393361333135353733643131336135303561643939646164623762613063613763633163366232383765336134303866222c22636f6e74726f6c2f736861646f775f70726f632e7079223a2237386631386132333761306433653438383430333064633065616563323339383837336230366232303861376339383436323734656566376536376364393136222c22636f6e74726f6c2f736861646f775f70726f635f626173652e7079223a2261346461393263333464376432653730323835366561376263636665623432633162393862626133376538313932386637333733636235643066633232383631222c22636f6e74726f6c2f7368617265645f636f6d6d6f6e2e7079223a2262666462373563386635313762663664333731656337633438643137353337383765326235616631633262353434643363396263623935636133396235393461222c22636f6e74726f6c2f73746172745f736861646f775f72332e7079223a2231356133626336623762356265383439326633313030616437653535663161613733393832343437383566663861396364386139303561326165626537613964222c22636f6e74726f6c2f73746172745f7368617265642e7079223a2239333837323862653863666563333831613062623939353561383062333566626230363464316639653035306263653863663266323939366162343534396130222c22636f6e74726f6c2f7375706572766973655f707269766174655f73636f70652e7079223a2233346162663235616230313638356238333932613731636630646431333661353665333566376231323362333639396432656463376266303661396638313262227d7d2c2273697465223a7b226163636f756e74223a227468737877222c2261646472657373223a2231302e342e34322e323431222c22626f6f745f6964223a2266313039646562322d613438382d346538302d616661612d343830636636633635643539222c226367726f75705f7265636f7264223a22303a3a2f757365722e736c6963652f757365722d313030303039302e736c6963652f73657373696f6e2d33303431322e73636f70655c6e222c226770755f626466223a2230303030303030303a30343a30302e30222c226770755f75756964223a224750552d33656233633436612d376130632d363163342d306537612d666638336434333961353831222c22686f7374223a226e6577736c61622d7365727665722d323431222c226e616d65737061636573223a7b226d6e74223a226d6e743a5b343032363533333932355d222c226e6574223a226e65743a5b343032363533333932375d222c22706964223a227069643a5b343032363533333932365d227d2c226e76696469615f736d69223a222f7573722f62696e2f6e76696469612d736d69222c226f627365727665725f686f73745f7069645f6e73223a227069643a5b343032363533313833365d222c22756964223a313030303039307d2c2273746172745f73657175656e6365223a7b2270617468223a22636f6e74726f6c2f736861646f775f73657175656e63652e7368222c22736861323536223a2262356430616531363434393665313232386566643966373833366231663336663036353836313362303138343761663834346436316530663063353935356563227d2c227374617465223a22415050524f5645445f5348415245445f3234315f4c41425f4f4e4c59227d0a', 'deploy_sha256': '0247a626e35cead92923487cb31b00319491b62e0c620a98f97c7fe38a25f3b0', 'prepare_sha256': '5f67671d727f3d030f3d8c5246a8d142ddee29863a0637531bd15fca8e386756', 'ready_sha256': '78244d80b4c1197b474741d37ac3b00d07cc0e7d1270d6f0a602177a8eb2ffd4', 'signed_approval_hex': '7b22616374696f6e223a224c41425f41425f4f4e455f415454454d5054222c22617474656d70745f6964223a22636c3431372d61622d72656865617273616c2d32303236313132352d657869742d7232222c226c6f636b5f736861323536223a2261353362633939333263323236653531663832623632343435613937643161356638323666376634623931643734363939613063663735623738656366363466227d0a', 'site_lock_sha256': 'a53bc9932c226e51f82b62445a97d1a5f826f7f4b91d74699a0cf75b78ecf64f', 'authority_dispatch_sha256': '9c5f93d3a5d0b2d488f032f7b518fa26c936064e8b4fdadf96fc20f83db5799c'}
"""Shadow-only approval, watcher release and independent exit interfaces.
The host transport supplies CMD and REQUEST only after separate signed approval.
"""
import ctypes
import hashlib
import json
import os
from pathlib import Path
import re
import runpy
import socket
import stat
import subprocess
import sys
import tempfile
import time

ROOT = Path("/home/thsxw/cl417_exposure/ab_shadow/cl417-ab-rehearsal-20261125-exit-r2")
PY = "/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python"
UID = 1000090
LOCK_PATH = "control/site_lock.json"
APPROVAL_PATH = "control/approval.json"
READY_PATH = "records/controller_ready.json"
HANDOFF_PATH = "records/launch_handoff.json"
ATTEMPT_PATH = "records/attempt_started.json"
SUP = "control/supervise_private_scope.py"
BROKER = "control/identity_broker.py"
OBS = "control/host_evidence.py"
KNOWN = {
    SUP: "34abf25ab01685b8392a71cf0dd136a56e35f7b123b3699d2edc7bf06a9f812b",
    BROKER: "4e1edbb50d6890cd31ba6db403dddf6b592590da412b94a152121ae7e563aae1",
    OBS: "1dd935cd3d9e3f6b39d5e5957551bf25f59c4bfe6849be1e7da28bf2ab4ff6da",
}
HEX = re.compile(r"[0-9a-f]{64}\Z")


def need(flag, reason):
    if not flag:
        raise ValueError(reason)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def encode(obj):
    return (json.dumps(obj, ensure_ascii=True, sort_keys=True, separators=(",", ":")) + "\n").encode()


def local_bytes(relative, limit=1024*1024):
    path = ROOT / relative
    st = path.lstat()
    need(path.resolve(strict=True) == path and stat.S_ISREG(st.st_mode)
         and st.st_uid == UID and st.st_nlink == 1 and st.st_size <= limit,
         "unbound file: " + relative)
    return path.read_bytes()


def module(relative):
    data = local_bytes(relative)
    need(sha(data) == KNOWN[relative], "loaded role changed")
    return runpy.run_path(str(ROOT / relative))


def validate(request, lockraw, readyraw, appraw, now, root):
    required = {"authority_dispatch_sha256", "site_lock_sha256", "approval_sha256",
                "ready_sha256", "prepare_sha256", "deploy_sha256"}
    need(required <= request.keys() and all(HEX.fullmatch(request[key]) for key in required),
         "unbound authorization and site digests")
    need([sha(lockraw), sha(readyraw), sha(appraw)] ==
         [request["site_lock_sha256"], request["ready_sha256"], request["approval_sha256"]],
         "handoff digests do not bind exact bytes")
    lock, ready, app = (json.loads(raw) for raw in (lockraw, readyraw, appraw))
    need(lock["state"] == "APPROVED_SHARED_241_LAB_ONLY" and
         lock["schema"] == "cl417-lab-site-lock-v1" and
         lock["attempt_id"] == ready["attempt_id"] == root.name and lock["canonical_shadow_root"] == str(root),
         "scope identity differs")
    need(app == {"action": "LAB_AB_ONE_ATTEMPT", "attempt_id": root.name,
                 "lock_sha256": request["site_lock_sha256"]}, "approval does not match the live lock")
    need(lock["preparation_sha256"] == request["prepare_sha256"], "preparation differs")
    need(lock["shadow_pid_integration_r3"]["controller_ready_sha256"] == request["ready_sha256"]
         and lock["bundle_file_sha256"]["control/deploy_inputs.json"] == request["deploy_sha256"]
         and ready["prepare_deadline_monotonic_ns"] == lock["binding_deadline_monotonic_ns"],
         "deployment, ready or clock boundary differs")
    if now is not None:
        need(now + 2_000_000_000 < ready["prepare_deadline_monotonic_ns"], "preparation window expired")
    return lock, ready


def exclusive(path, raw):
    with path.open("xb") as stream:
        stream.write(raw)
        stream.flush()
        os.fsync(stream.fileno())
    sync(path.parent)


def sync(directory):
    if os.name == "posix":
        fd = os.open(directory, os.O_DIRECTORY | os.O_RDONLY | os.O_NOFOLLOW)
        try:
            os.fsync(fd)
        finally:
            os.close(fd)


def handoff_argv(request, root):
    return [PY, "-I", "-B", "-S", str(root / SUP), "request-launch", str(root),
            "--preparation-sha256", request["prepare_sha256"], "--ready-sha256", request["ready_sha256"],
            "--lock-sha256", request["site_lock_sha256"], "--approval-sha256", request["approval_sha256"]]


def release_line(identity, table, start_sha):
    path = "00000000_04_00.0/" + identity + "/start_241.sh"
    need(table == {path: start_sha} and HEX.fullmatch(start_sha), "release script pin differs")
    return f"RELEASE mx {identity} {start_sha}\n".encode()


def release_atomic(target, raw):
    fd, path = tempfile.mkstemp(prefix=".cl417-release-", dir=target.parent)
    with os.fdopen(fd, "wb") as stream:
        stream.write(raw)
        stream.flush()
        os.fsync(stream.fileno())
    rename = ctypes.CDLL(None, use_errno=True).renameat2
    rename.argtypes = (ctypes.c_int, ctypes.c_char_p, ctypes.c_int, ctypes.c_char_p, ctypes.c_uint)
    if rename(-100, os.fsencode(path), -100, os.fsencode(target), 1):
        raise OSError(ctypes.get_errno(), "exclusive watcher release publication failed; preserve evidence")
    sync(target.parent)


def alive(boot, expected_pid, expected_ticks):
    row = module(BROKER)["snapshot"](expected_pid, boot, UID, owned=True)
    need(row and row["ticks"] == expected_ticks and row["directory_uid"] == UID,
         "bound site process birth gone or changed")
    return row


def verified_watcher(lock, ready, request):
    expect = request["watcher_birth"]
    watcher = alive(ready["boot_id"], expect["pid"], expect["ticks"])
    init = ready["pid1_birth"]
    alive(ready["boot_id"], init["pid"], init["ticks"])
    need(watcher["namespace"] == ready["live_namespaces"]["pid"] and
         watcher["cgroup"] == ready["cgroup_record"] and watcher["nspid"][-1] == expect["inner_pid"],
         "watcher outside the live scope")
    path = "control/watcher/watch_shared.py"
    cmdline = Path(f'/proc/{watcher["pid"]}/cmdline').read_bytes().split(b"\x00")
    need(os.fsencode(ROOT / path) in cmdline and sha(local_bytes(path)) == lock["bundle_file_sha256"][path],
         "not the bound watcher command")
    log = [json.loads(row) for row in local_bytes("control/watcher/watch.log").splitlines()]
    need(any(row.get("event") == "watch_start" and row.get("pid") == expect["inner_pid"] for row in log),
         "watcher start has not been observed")
    phase = json.loads(local_bytes("control/watcher/state.json"))["mx"]
    need(phase["phase"] == "waiting_release", "watcher is not waiting for this release")
    table_path = "control/watcher/SCRIPT_SHA256.json"
    table = local_bytes(table_path)
    need(sha(table) == lock["bundle_file_sha256"][table_path], "watcher table changed")
    start_path = "control/watcher/scripts/00000000_04_00.0/" + ROOT.name + "/start_241.sh"
    want = lock["bundle_file_sha256"][start_path]
    need(sha(local_bytes(start_path)) == want, "start script changed")
    token = release_line(ROOT.name, json.loads(table), want)
    need(phase["release_expected"] == token.decode().strip(), "watcher expects a different token")
    return token


def find_watcher(lock, ready, request):
    init = ready["pid1_birth"]
    alive(ready["boot_id"], init["pid"], init["ticks"])
    broker = module(BROKER)
    pending, seen, matches = [init["pid"]], set(), []
    while pending:
        pid = pending.pop()
        need(pid not in seen and len(seen) < 32, "unexpected private scope size")
        seen.add(pid)
        row = broker["snapshot"](pid, ready["boot_id"], UID, owned=True)
        if row is None or row["namespace"] != ready["live_namespaces"]["pid"]:
            continue
        cmd = Path(f"/proc/{pid}/cmdline").read_bytes().split(b"\x00")
        if os.fsencode(ROOT / "control/watcher/watch_shared.py") in cmd:
            matches.append({"pid": pid, "ticks": row["ticks"], "inner_pid": row["nspid"][-1]})
        pending.extend(map(int, Path(f"/proc/{pid}/task/{pid}/children").read_text().split()))
    need(len(matches) == 1, "one prepared watcher has not been observed")
    token = verified_watcher(lock, ready, {**request, "watcher_birth": matches[0]})
    return {"state": "WATCHER_WAITING_RELEASE", "watcher_birth": matches[0],
            "release_sha256": sha(token), "release_line": token.decode()}


def main(mode, request):
    actions = {"handoff": "LAB_AB_ONE_ATTEMPT", "release": "LAB_AB_WATCHER_RELEASE",
               "watcher-identity": "LAB_AB_READBACK", "observe": "LAB_AB_READBACK",
               "independent-readback": "LAB_AB_READBACK"}
    need(mode in actions and request["authorized_action"] == actions[mode],
         "action does not match its reviewed authority")
    need(socket.gethostname() == "newslab-server-241" and os.getuid() == os.geteuid() == UID
         and ROOT.resolve(strict=True) == ROOT, "unexpected host, uid or root")
    readyraw = local_bytes(READY_PATH)
    if mode == "handoff":
        lockraw = bytes.fromhex(request["candidate_site_lock_hex"])
        appraw = bytes.fromhex(request["signed_approval_hex"])
        lock, ready = validate(request, lockraw, readyraw, appraw, time.monotonic_ns(), ROOT)
        need(sha(local_bytes("control/prepare_scope.json")) == request["prepare_sha256"]
             and sha(local_bytes("control/deploy_inputs.json")) == request["deploy_sha256"],
             "physical deployment or preparation differs")
        alive(ready["boot_id"], ready["pid1_birth"]["pid"], ready["pid1_birth"]["ticks"])
        sup = module(SUP)
        with sup["gate"](ROOT):
            need(not sup["held"](ROOT) and
                 not any(os.path.lexists(ROOT / name) for name in (LOCK_PATH, APPROVAL_PATH, HANDOFF_PATH, ATTEMPT_PATH)),
                 "a prior handoff, approval or hold exists")
            validate(request, lockraw, readyraw, appraw, time.monotonic_ns(), ROOT)
            exclusive(ROOT / LOCK_PATH, lockraw)
            exclusive(ROOT / APPROVAL_PATH, appraw)
        os.execv(PY, handoff_argv(request, ROOT))
    lock, ready = validate(request, local_bytes(LOCK_PATH), readyraw, local_bytes(APPROVAL_PATH), None, ROOT)
    if mode == "watcher-identity":
        print(json.dumps(find_watcher(lock, ready, request)), flush=True)
        return
    if mode == "release":
        exact = json.loads(local_bytes(ATTEMPT_PATH))
        need((exact["attempt_id"], exact["lock_sha256"], exact["approval_sha256"]) ==
             (ROOT.name, request["site_lock_sha256"], request["approval_sha256"]),
             "release would target a different consumed attempt")
        sup = module(SUP)
        with sup["gate"](ROOT):
            need(not sup["held"](ROOT) and time.monotonic_ns() <
                 exact["started_monotonic_ns"] + exact["run_limit_seconds"] * 1000000000,
                 "release after hold or deadline")
            raw = verified_watcher(lock, ready, request)
            target = ROOT / "control/watcher/release/mx"
            if not target.parent.exists():
                target.parent.mkdir(mode=0o700)
            st = target.parent.lstat()
            need(target.parent.resolve(strict=True) == target.parent and
                 stat.S_ISDIR(st.st_mode) and st.st_uid == UID and not os.path.lexists(target),
                 "release path occupied or unbound")
            release_atomic(target, raw)
        print(json.dumps({"state": "RELEASE_WRITTEN", "bytes_sha256": sha(raw)}), flush=True)
        return
    need(mode in ("observe", "independent-readback"), "unsupported exact operation")
    relative = "records/host_entry.json" if mode == "observe" else "records/exit_births.json"
    target = ROOT / OBS
    need(sha(local_bytes(OBS)) == KNOWN[OBS] and sha(local_bytes(relative)) == request["receipt_sha256"],
         "evidence input or reader changed")
    os.execv(PY, [PY, "-I", "-B", "-S", str(target), mode, str(ROOT),
                  "--lock-sha256", request["site_lock_sha256"], "--approval-sha256", request["approval_sha256"],
                  "--receipt-sha256", request["receipt_sha256"], "--query-seconds", "30"])


if __name__ == "__main__":
    main(CMD, REQUEST)

CL417_CPU_LIVE_PY
