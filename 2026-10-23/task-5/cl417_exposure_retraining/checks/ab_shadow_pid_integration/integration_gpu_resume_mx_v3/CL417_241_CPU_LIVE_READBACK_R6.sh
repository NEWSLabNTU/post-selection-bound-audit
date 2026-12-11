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
BASE_POLICY = {'policy': {'candidate_files': {'start_shared.py': '938728be8cfec381a0bb9955a80b35fbb064d1f9e050bce8cf2f2996ab4549a0', 'start_shadow_r3.py': '15a3bc6b7b5be8492f3100ad7e55f1aa7398244785ff8a9cd8a905a2aebe7a9d', 'live_cpu_scope_241.py': '1db47e7239c44e5f4851e2f606e144b8dec876b52809131c07c14fbe76d11b3b'}, 'deploy_sha': '14991d55333331a1be972e3d625a32e53708acab6361d43d5c1a06125d6556a8', 'launch_bundle': {'control/code_pins.json': 'bfd8735847123b190ea06d39b74a220b65419c6ce3d62783e9b9a6be5d1caf25', 'control/verify_deploy.py': '901eb83bf78e514b6a07047a0eaaad046b7f76f534c4989225a7adbb4f8de79c', 'control/watcher/SCRIPT_SHA256.json': '8f6cd3bc86192999aff18a9f3508232be6a6d73a5c6ecc465143e27e20bf7000', 'control/watcher/scripts/00000000_04_00.0/cl417-ab-rehearsal-20261125-exit-r6/start_241.sh': 'fccb786c58ec7dde752f64321a4b52866b762f88bdd3846f4e8ff3d2043ccb65', 'control/watcher/watch_shared.py': '6a6a93b4d84640ecd70ed42580b517ea4debd52c0ebe7c2ae99403834af6da61'}, 'launch_roles': {'control/check_shared_r2.py': '1b804247bfd905e8bcf36df2756cb318069bb8ff8435bf01a3f7adca5e4dc358', 'control/exit_identity_r2.py': '0857f2c7be3b1e4b472483885e26cfe564ce74eb0b083effb08b32f91313f7e4', 'control/host_evidence.py': '56fea8c1cf50e849ac785781f884fba27eef87fbaf2887cdb7cd83ca6b9487d3', 'control/identity_broker.py': 'a713c6c58498f57afcd80c253f1a36d60a4cb9ada5bc569df19efb25f7221d03', 'control/observe_shared_r2.py': 'c06c516a52761b4ec87f44ed38356662441a036b56c6af570d041c1b9b0f84f3', 'control/shadow_links.py': '5e9a30de497cd9ff93a315573d113a505ad99dadb7ba0ca7cc1c6b287e3a408f', 'control/shadow_proc.py': '78f18a237a0d3e4884030dc0eaec2398873b06b208a7c9846274eef7e67cd916', 'control/shadow_proc_base.py': 'a4da92c34d7d2e702856ea7bccfeb42c1b98bba37e81928f7373cb5d0fc22861', 'control/shared_common.py': 'bfdb75c8f517bf6d371ec7c48d1753787e2b5af1c2b544d3c9bcb95ca39b594a', 'control/start_shadow_r3.py': '15a3bc6b7b5be8492f3100ad7e55f1aa7398244785ff8a9cd8a905a2aebe7a9d', 'control/start_shared.py': '938728be8cfec381a0bb9955a80b35fbb064d1f9e050bce8cf2f2996ab4549a0', 'control/supervise_private_scope.py': '34abf25ab01685b8392a71cf0dd136a56e35f7b123b3699d2edc7bf06a9f812b'}, 'original_roles': {'control/check_shared_r2.py': {'bytes': 11926, 'sha256': '1b804247bfd905e8bcf36df2756cb318069bb8ff8435bf01a3f7adca5e4dc358'}, 'control/code_pins.json': {'bytes': 1213, 'sha256': 'bfd8735847123b190ea06d39b74a220b65419c6ce3d62783e9b9a6be5d1caf25'}, 'control/exit_identity_r2.py': {'bytes': 4009, 'sha256': '0857f2c7be3b1e4b472483885e26cfe564ce74eb0b083effb08b32f91313f7e4'}, 'control/host_evidence.py': {'bytes': 8155, 'sha256': '56fea8c1cf50e849ac785781f884fba27eef87fbaf2887cdb7cd83ca6b9487d3'}, 'control/identity_broker.py': {'bytes': 7872, 'sha256': 'a713c6c58498f57afcd80c253f1a36d60a4cb9ada5bc569df19efb25f7221d03'}, 'control/observe_shared_r2.py': {'bytes': 7925, 'sha256': 'c06c516a52761b4ec87f44ed38356662441a036b56c6af570d041c1b9b0f84f3'}, 'control/shadow_links.py': {'bytes': 8741, 'sha256': '5e9a30de497cd9ff93a315573d113a505ad99dadb7ba0ca7cc1c6b287e3a408f'}, 'control/shadow_proc.py': {'bytes': 4471, 'sha256': '78f18a237a0d3e4884030dc0eaec2398873b06b208a7c9846274eef7e67cd916'}, 'control/shadow_proc_base.py': {'bytes': 7047, 'sha256': 'a4da92c34d7d2e702856ea7bccfeb42c1b98bba37e81928f7373cb5d0fc22861'}, 'control/shadow_sequence.sh': {'bytes': 459, 'sha256': 'b5d0ae164496e1228efd9f7836b1f36f0658613b01847af844d61e0f0c5955ec'}, 'control/shared_common.py': {'bytes': 2595, 'sha256': 'bfdb75c8f517bf6d371ec7c48d1753787e2b5af1c2b544d3c9bcb95ca39b594a'}, 'control/start_shadow_r3.py': {'bytes': 5697, 'sha256': '7156a53f660213495e6df93c22108cdc637ba7be7ca326266ab8cd2c8d34b034'}, 'control/start_shared.py': {'bytes': 5914, 'sha256': 'ad8193654d36884b2b80b2ba2c08c772f641b76721a129928eb6a34578387310'}, 'control/supervise_private_scope.py': {'bytes': 26672, 'sha256': '34abf25ab01685b8392a71cf0dd136a56e35f7b123b3699d2edc7bf06a9f812b'}, 'control/verify_deploy.py': {'bytes': 7816, 'sha256': '901eb83bf78e514b6a07047a0eaaad046b7f76f534c4989225a7adbb4f8de79c'}, 'control/watcher/SCRIPT_SHA256.json': {'bytes': 137, 'sha256': '8f6cd3bc86192999aff18a9f3508232be6a6d73a5c6ecc465143e27e20bf7000'}, 'control/watcher/scripts/00000000_04_00.0/cl417-ab-rehearsal-20261125-exit-r6/start_241.sh': {'bytes': 3778, 'sha256': 'fccb786c58ec7dde752f64321a4b52866b762f88bdd3846f4e8ff3d2043ccb65'}, 'control/watcher/watch_shared.py': {'bytes': 24779, 'sha256': '6a6a93b4d84640ecd70ed42580b517ea4debd52c0ebe7c2ae99403834af6da61'}, 'fixtures/cl417-ab-pure-synthetic/train/0.h5': {'bytes': 12311325, 'sha256': '3ce473de1040f8c02c4465d31cef63b960ea44e5d1b238eacce2b1aa3428d985'}, 'fixtures/cl417-ab-pure-synthetic/train/file_list.pkl': {'bytes': 17037, 'sha256': '8a702533d9161c282d1d8af2437762792181f7f8ca3b0d3bdcc8a625dbcb4b6c'}, 'inputs/cache/cl417-ab-pure-synthetic/train/file_list.pkl': {'bytes': 17041, 'sha256': '9cafe1c2a19978af9e3b4733a6359b2111c06a54caf3a4e9a6cbf3c2204e241c'}}, 'predecessor_sha': '2862d92236a47a421e56f92c64d25d9174fee3bfc95330e42afaeebfc5f1a62c', 'prepare_scope': {'action': 'PREPARE_CPU_SCOPE', 'attempt_id': 'cl417-ab-rehearsal-20261125-exit-r6', 'prepare_seconds': 810, 'role_sha256': {'control/exit_identity_r2.py': '0857f2c7be3b1e4b472483885e26cfe564ce74eb0b083effb08b32f91313f7e4', 'control/identity_broker.py': 'a713c6c58498f57afcd80c253f1a36d60a4cb9ada5bc569df19efb25f7221d03', 'control/shadow_links.py': '5e9a30de497cd9ff93a315573d113a505ad99dadb7ba0ca7cc1c6b287e3a408f', 'control/shadow_proc.py': '78f18a237a0d3e4884030dc0eaec2398873b06b208a7c9846274eef7e67cd916', 'control/shadow_proc_base.py': 'a4da92c34d7d2e702856ea7bccfeb42c1b98bba37e81928f7373cb5d0fc22861', 'control/shared_common.py': 'bfdb75c8f517bf6d371ec7c48d1753787e2b5af1c2b544d3c9bcb95ca39b594a', 'control/supervise_private_scope.py': '34abf25ab01685b8392a71cf0dd136a56e35f7b123b3699d2edc7bf06a9f812b'}, 'root': '/home/thsxw/cl417_exposure/ab_shadow/cl417-ab-rehearsal-20261125-exit-r6', 'schema': 'cl417-scope-prepare-v1'}, 'sequence': {'path': 'control/shadow_sequence.sh', 'sha256': 'b5d0ae164496e1228efd9f7836b1f36f0658613b01847af844d61e0f0c5955ec'}, 'static_receipt_sha256': 'a626f184cdd8b8987db5158b991986de87d6146ea1b246ed15bf91e6f0895ea9'}, 'static_inventory': {'control/check_shared_r2.py': {'bytes': 11926, 'sha256': '1b804247bfd905e8bcf36df2756cb318069bb8ff8435bf01a3f7adca5e4dc358'}, 'control/code_pins.json': {'bytes': 1213, 'sha256': 'bfd8735847123b190ea06d39b74a220b65419c6ce3d62783e9b9a6be5d1caf25'}, 'control/exit_identity_r2.py': {'bytes': 4009, 'sha256': '0857f2c7be3b1e4b472483885e26cfe564ce74eb0b083effb08b32f91313f7e4'}, 'control/host_evidence.py': {'bytes': 8155, 'sha256': '56fea8c1cf50e849ac785781f884fba27eef87fbaf2887cdb7cd83ca6b9487d3'}, 'control/identity_broker.py': {'bytes': 7872, 'sha256': 'a713c6c58498f57afcd80c253f1a36d60a4cb9ada5bc569df19efb25f7221d03'}, 'control/observe_shared_r2.py': {'bytes': 7925, 'sha256': 'c06c516a52761b4ec87f44ed38356662441a036b56c6af570d041c1b9b0f84f3'}, 'control/shadow_links.py': {'bytes': 8741, 'sha256': '5e9a30de497cd9ff93a315573d113a505ad99dadb7ba0ca7cc1c6b287e3a408f'}, 'control/shadow_proc.py': {'bytes': 4471, 'sha256': '78f18a237a0d3e4884030dc0eaec2398873b06b208a7c9846274eef7e67cd916'}, 'control/shadow_proc_base.py': {'bytes': 7047, 'sha256': 'a4da92c34d7d2e702856ea7bccfeb42c1b98bba37e81928f7373cb5d0fc22861'}, 'control/shadow_sequence.sh': {'bytes': 459, 'sha256': 'b5d0ae164496e1228efd9f7836b1f36f0658613b01847af844d61e0f0c5955ec'}, 'control/shared_common.py': {'bytes': 2595, 'sha256': 'bfdb75c8f517bf6d371ec7c48d1753787e2b5af1c2b544d3c9bcb95ca39b594a'}, 'control/start_shadow_r3.py': {'bytes': 5697, 'sha256': '7156a53f660213495e6df93c22108cdc637ba7be7ca326266ab8cd2c8d34b034'}, 'control/start_shared.py': {'bytes': 5914, 'sha256': 'ad8193654d36884b2b80b2ba2c08c772f641b76721a129928eb6a34578387310'}, 'control/supervise_private_scope.py': {'bytes': 26672, 'sha256': '34abf25ab01685b8392a71cf0dd136a56e35f7b123b3699d2edc7bf06a9f812b'}, 'control/verify_deploy.py': {'bytes': 7816, 'sha256': '901eb83bf78e514b6a07047a0eaaad046b7f76f534c4989225a7adbb4f8de79c'}, 'control/watcher/SCRIPT_SHA256.json': {'bytes': 137, 'sha256': '8f6cd3bc86192999aff18a9f3508232be6a6d73a5c6ecc465143e27e20bf7000'}, 'control/watcher/scripts/00000000_04_00.0/cl417-ab-rehearsal-20261125-exit-r6/start_241.sh': {'bytes': 3778, 'sha256': 'fccb786c58ec7dde752f64321a4b52866b762f88bdd3846f4e8ff3d2043ccb65'}, 'control/watcher/watch_shared.py': {'bytes': 24779, 'sha256': '6a6a93b4d84640ecd70ed42580b517ea4debd52c0ebe7c2ae99403834af6da61'}, 'fixtures/cl417-ab-pure-synthetic/train/0.h5': {'bytes': 12311325, 'sha256': '3ce473de1040f8c02c4465d31cef63b960ea44e5d1b238eacce2b1aa3428d985'}, 'fixtures/cl417-ab-pure-synthetic/train/file_list.pkl': {'bytes': 17037, 'sha256': '8a702533d9161c282d1d8af2437762792181f7f8ca3b0d3bdcc8a625dbcb4b6c'}, 'inputs/cache/cl417-ab-pure-synthetic/train/file_list.pkl': {'bytes': 17041, 'sha256': '9cafe1c2a19978af9e3b4733a6359b2111c06a54caf3a4e9a6cbf3c2204e241c'}, 'inputs/frozen/frozen_h_manifest.jsonl': {'bytes': 91648, 'sha256': 'fd5e630eaf7190d4296c9f8ca4822111422f7a61555945d6a39612a71a35088a'}, 'staged/deploy/entry_budget.py': {'bytes': 23391, 'sha256': '98c38758bfe7d89b1011e315d9ae58feb5eb9b10c823a6e8048a72b4bac19219'}, 'staged/deploy/entry_checkpoint.py': {'bytes': 19624, 'sha256': 'c9ab6d4a26f023afb3ddd7f59bc6f078eb9613efb12c69ed9aea8e1036bfe400'}, 'staged/deploy/entry_config.py': {'bytes': 46691, 'sha256': 'b76d053c8725f068c0e6c4022af6288f42412d81a385d31d651454abce8a5d6d'}, 'staged/deploy/entry_determinism.py': {'bytes': 6046, 'sha256': '62a54dc1960694a686407b3afe1a95d06b3d95ddeaae0b56e3bd4389ddb0ca5e'}, 'staged/deploy/entry_env.py': {'bytes': 16660, 'sha256': '9f2eff168408ab4be7d8c76fc34fa4ae418d4111f2946de1a64ff5c5f686c5e9'}, 'staged/deploy/entry_launcher.py': {'bytes': 7081, 'sha256': 'efbefcc96cc3aa4ac6a0834f7d5eca55dd4a7da724d95f37bcd3b7636a403884'}, 'staged/deploy/entry_ledger.py': {'bytes': 16232, 'sha256': '5a3d366c0061167f4e9a29d427cdbc7a1b45238f720b5b658a28ea7a6f518a7c'}, 'staged/deploy/entry_lr_adapter.py': {'bytes': 2392, 'sha256': 'eff4a9e86df9388795025dac05560312797f2cf0de7dfcf99b7d625f79c61ba0'}, 'staged/deploy/entry_samples.py': {'bytes': 15901, 'sha256': '3b6f8a8be796f92ccdb57363304297701caf8f6413ec1d8394a13daf80a788cd'}, 'staged/deploy/entry_stop.py': {'bytes': 7991, 'sha256': '6dece0b72b716d36dfab7578ee7e75ed32adfe1fff16b031f84888f02fe303c9'}, 'staged/deploy/entry_verification.py': {'bytes': 8179, 'sha256': '69327cf2c473ca2aba8fdcc0f1451dc16e9e2c71a16e7a735abe55c7ab3bc3be'}, 'staged/deploy/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md': {'bytes': 2551, 'sha256': '470ef5cca0e6f9387eb72c1e2fa0703c316159105922eda6fbd43639c2c7fbba'}, 'staged/deploy/frozen/formal_application.json': {'bytes': 961, 'sha256': 'd13d8e7157cc17bb4c51cd55c9e6cd3655a9a10bba5065fcdfd8ed20b01fcd03'}, 'staged/deploy/frozen/frozen_h_manifest.jsonl': {'bytes': 91648, 'sha256': 'fd5e630eaf7190d4296c9f8ca4822111422f7a61555945d6a39612a71a35088a'}, 'staged/deploy/frozen/frozen_roots.json': {'bytes': 503, 'sha256': 'bd85c495264d908e81bd6aade8486879e95c3be40b3614fe403f9126d7925c4c'}, 'staged/deploy/job/job.json': {'bytes': 518, 'sha256': 'f432bb2ffa147f4f0e1b816399783743ae71bd422e023b74dab8218ba6bee19d'}, 'staged/deploy/job/job_payload.json': {'bytes': 39396, 'sha256': '03601c07cd66a86b61304acba6971cf99f5e4824d4ecf4187800e0652cfd2fae'}, 'staged/deploy/job_formal_local.py': {'bytes': 62331, 'sha256': '602d6157535fe38a68a64fc666f6270fa2e67c57d262dd8d25c71e09df5101d5'}, 'staged/deploy/lineage_check.py': {'bytes': 25799, 'sha256': '71fa2a11b4aea0ebe4d93bf04659a76e2380672a7b9d0ca53589172d3b390f66'}, 'staged/deploy/train_entry.py': {'bytes': 77564, 'sha256': 'c67875a05117c72e4c4f9bf57bcddf7272551c1ba300ddd64da2b4037c0fcd25'}}, 'deployment': {'attempt_id': 'cl417-ab-rehearsal-20261125-exit-r6', 'files': {'entry_budget.py': '98c38758bfe7d89b1011e315d9ae58feb5eb9b10c823a6e8048a72b4bac19219', 'entry_checkpoint.py': 'c9ab6d4a26f023afb3ddd7f59bc6f078eb9613efb12c69ed9aea8e1036bfe400', 'entry_config.py': 'b76d053c8725f068c0e6c4022af6288f42412d81a385d31d651454abce8a5d6d', 'entry_determinism.py': '62a54dc1960694a686407b3afe1a95d06b3d95ddeaae0b56e3bd4389ddb0ca5e', 'entry_env.py': '9f2eff168408ab4be7d8c76fc34fa4ae418d4111f2946de1a64ff5c5f686c5e9', 'entry_launcher.py': 'efbefcc96cc3aa4ac6a0834f7d5eca55dd4a7da724d95f37bcd3b7636a403884', 'entry_ledger.py': '5a3d366c0061167f4e9a29d427cdbc7a1b45238f720b5b658a28ea7a6f518a7c', 'entry_lr_adapter.py': 'eff4a9e86df9388795025dac05560312797f2cf0de7dfcf99b7d625f79c61ba0', 'entry_samples.py': '3b6f8a8be796f92ccdb57363304297701caf8f6413ec1d8394a13daf80a788cd', 'entry_stop.py': '6dece0b72b716d36dfab7578ee7e75ed32adfe1fff16b031f84888f02fe303c9', 'entry_verification.py': '69327cf2c473ca2aba8fdcc0f1451dc16e9e2c71a16e7a735abe55c7ab3bc3be', 'frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md': '470ef5cca0e6f9387eb72c1e2fa0703c316159105922eda6fbd43639c2c7fbba', 'frozen/formal_application.json': 'd13d8e7157cc17bb4c51cd55c9e6cd3655a9a10bba5065fcdfd8ed20b01fcd03', 'frozen/frozen_h_manifest.jsonl': 'fd5e630eaf7190d4296c9f8ca4822111422f7a61555945d6a39612a71a35088a', 'frozen/frozen_roots.json': 'bd85c495264d908e81bd6aade8486879e95c3be40b3614fe403f9126d7925c4c', 'job/job.json': 'f432bb2ffa147f4f0e1b816399783743ae71bd422e023b74dab8218ba6bee19d', 'job/job_payload.json': '03601c07cd66a86b61304acba6971cf99f5e4824d4ecf4187800e0652cfd2fae', 'job_formal_local.py': '602d6157535fe38a68a64fc666f6270fa2e67c57d262dd8d25c71e09df5101d5', 'lineage_check.py': '71fa2a11b4aea0ebe4d93bf04659a76e2380672a7b9d0ca53589172d3b390f66', 'train_entry.py': 'c67875a05117c72e4c4f9bf57bcddf7272551c1ba300ddd64da2b4037c0fcd25'}, 'input_roots': [{'arm_list': 'inputs/cache/cl417-ab-pure-synthetic/train/file_list.pkl', 'arm_list_sha256': '9cafe1c2a19978af9e3b4733a6359b2111c06a54caf3a4e9a6cbf3c2204e241c', 'bytes': 12311325, 'h5': 'fixtures/cl417-ab-pure-synthetic/train/0.h5', 'h5_sha256': '3ce473de1040f8c02c4465d31cef63b960ea44e5d1b238eacce2b1aa3428d985', 'link': 'inputs/cache/cl417-ab-pure-synthetic/train/0.h5', 'mtime_seconds': None, 'source_list': 'fixtures/cl417-ab-pure-synthetic/train/file_list.pkl', 'source_list_sha256': '8a702533d9161c282d1d8af2437762792181f7f8ca3b0d3bdcc8a625dbcb4b6c'}], 'run_identity': 'cl417-ab-rehearsal-20261125-exit-r6', 'schema': 'cl417-shadow-deploy-v1', 'scope': 'approved-synthetic-only'}}
"""CPU-only mount envelope and one live site readback, both separately approved."""
import argparse
import gzip
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import runpy
import socket
import stat
import subprocess
import sys
import time

ROOT = Path("/home/thsxw/cl417_exposure/ab_shadow/cl417-ab-rehearsal-20261125-exit-r6")
VERSION = ROOT / "control/live_r4"
NAME = ROOT.name
UID = 1000090
HOST = "newslab-server-241"
GPU = "GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581"
BUS = "00000000:04:00.0"
BASE = "/mnt/evo/thsxw/unitraj_av2_v1"
ENV_ROOT = BASE + "/env/miniforge3/envs/unitraj_cu128"
PY = ENV_ROOT + "/bin/python"
SOURCE = BASE + "/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch"
H5 = ROOT / "fixtures/cl417-ab-pure-synthetic/train/0.h5"
H5_LINK = ROOT / "inputs/cache/cl417-ab-pure-synthetic/train/0.h5"
BWRAP = "/usr/bin/bwrap"
SUP = ROOT / "control/supervise_private_scope.py"
PREPARE = ROOT / "control/prepare_scope.json"
READY = ROOT / "records/controller_ready.json"
NO_LAUNCH = ("control/approval.json", "control/site_lock.json", "records/launch_handoff.json",
             "records/attempt_started.json", "control/watcher/release/mx")
OVERLAY = ("start_shared.py", "start_shadow_r3.py")
RO_TREES = (SOURCE, ENV_ROOT, BASE + "/repos/MetaDrive", BASE + "/repos/ScenarioNet",
            str(ROOT / "fixtures"), str(ROOT / "inputs"), str(ROOT / "staged"), str(VERSION))
PROTECTED_PROBES = ("/home/thsxw/.ssh", "/home/thsxw/.codex", "/home/thsxw/.config",
                    BASE + "/runtime", BASE + "/docs", BASE + "/data",
                    BASE + "/isolation/task_E_read_acceptance_v0_10/inputs",
                    BASE + "/isolation/task_E_read_acceptance_v0_10/runtime",
                    "/home/thsxw/cl417_exposure/ctl/watch5", "/home/thsxw/cl417_exposure/mx_r3",
                    "/home/thsxw/cl417_exposure/my_r3", "/home/thsxw/cl417_exposure/smoke/my_r3_b2",
                    "/home/thsxw/cl417_exposure/smoke/my_r3_b3")
NVIDIA_DEVICES = ("/dev/nvidiactl", "/dev/nvidia-uvm", "/dev/nvidia1")
SYS_PATHS = ("/usr", "/etc/ld.so.cache",
             "/sys/devices", "/sys/bus/pci")


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def encode(obj):
    return (json.dumps(obj, ensure_ascii=True, sort_keys=True, separators=(",", ":")) + "\n").encode()


def emit(event, value):
    print(json.dumps({"event": event, "value": value}, sort_keys=True), flush=True)


def read_exact(path, maximum=1 << 20):
    st = path.lstat()
    require(path.resolve(strict=True) == path and stat.S_ISREG(st.st_mode)
            and st.st_uid == UID and st.st_nlink == 1 and st.st_size <= maximum,
            "unbound artifact: " + str(path))
    with path.open("rb") as handle:
        return handle.read(maximum + 1)


def checked(path, expected, maximum=1 << 20):
    raw = read_exact(path, maximum)
    require(sha(raw) == expected, "SHA mismatch: " + str(path))
    return raw


def write_new(path, raw):
    require(path.parent.resolve(strict=True) == path.parent, "aliased output parent")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o400)
    with os.fdopen(fd, "wb") as stream:
        stream.write(raw)
        stream.flush()
        os.fsync(stream.fileno())
    directory = os.open(path.parent, os.O_DIRECTORY | os.O_RDONLY | os.O_NOFOLLOW)
    try:
        os.fsync(directory)
    finally:
        os.close(directory)
    checked(path, sha(raw))


def no_launch_records():
    for name in NO_LAUNCH:
        require(not os.path.lexists(ROOT / name), "existing launch artifact: " + name)


def system_file(path):
    st = Path(path).lstat()
    require(stat.S_ISREG(st.st_mode) and st.st_uid == 0 and not st.st_mode & 0o022,
            "required trusted local tool unavailable: " + path)
    return st


def preconditions(policy):
    require(socket.gethostname() == HOST and os.getuid() == os.geteuid() == UID,
            "host or account differs")
    require(ROOT.resolve(strict=True) == ROOT and ROOT.stat().st_uid == UID,
            "shadow root is not canonical and owned")
    require(os.environ.get("CUDA_VISIBLE_DEVICES") == "" and os.environ.get("NVIDIA_VISIBLE_DEVICES") == "void",
            "CPU mode is not bound")
    no_launch_records()
    static = json.loads(checked(ROOT / "records/cpu_static_stage.json", policy["static_receipt_sha256"]))
    require(static["root"] == str(ROOT) and static["state"] == "CPU_STATIC_STAGED"
            and static["boot_id"] == Path("/proc/sys/kernel/random/boot_id").read_text().strip(),
            "static receipt or boot differs")
    for relative, role in policy["original_roles"].items():
        checked(ROOT / relative, role["sha256"], role["bytes"])
    for relative, proof in (("control/deploy_inputs.json", "deploy_sha"),
                            ("records/predecessor_exit.json", "predecessor_sha")):
        checked(ROOT / relative, policy[proof])
    return static


def bwrap_argv(legacy_links, prep_sha):
    # Default root is an empty mount tree; do not project the host /home or /mnt.
    cmd = [BWRAP, "--unshare-user", "--clearenv", "--chdir", str(ROOT)]
    for name in ("passwd", "group", "nsswitch.conf"):
        cmd.extend(("--ro-bind", str(VERSION / name), "/etc/" + name))
    for src in SYS_PATHS:
        cmd.extend(("--ro-bind", src, src))
    for name, target in legacy_links.items():
        if target is None:
            cmd.extend(("--ro-bind", name, name))
        else:
            cmd.extend(("--symlink", target, name))
    cmd.extend(("--bind", "/proc", "/proc", "--dev", "/dev", "--tmpfs", "/dev/shm",
                "--tmpfs", "/tmp", "--bind", str(ROOT), str(ROOT)))
    for src in RO_TREES:
        cmd.extend(("--ro-bind", src, src))
    for role in OVERLAY:
        cmd.extend(("--ro-bind", str(VERSION / role), str(ROOT / "control" / role)))
    for node in NVIDIA_DEVICES:
        cmd.extend(("--dev-bind", node, node))
    defaults = {"PATH": "/usr/bin:/bin", "LC_ALL": "C", "HOME": str(ROOT),
                "CUDA_VISIBLE_DEVICES": "", "NVIDIA_VISIBLE_DEVICES": "void",
                "SSH_CONNECTION": os.environ.get("SSH_CONNECTION", "")}
    for key, value in defaults.items():
        cmd.extend(("--setenv", key, value))
    cmd.extend(("--", PY, "-I", "-B", "-S", str(VERSION / "live_cpu_scope_241.py"), "enter", prep_sha))
    return cmd


def system_layout():
    system_file(BWRAP)
    system_file("/usr/bin/nsenter")
    legacy = {}
    for path in ("/bin", "/sbin", "/lib", "/lib64"):
        entry = Path(path).lstat()
        if stat.S_ISLNK(entry.st_mode):
            dest = os.readlink(path)
            require(dest in {"/usr" + path, "usr" + path, "usr/lib", "/usr/lib", "usr/lib64", "/usr/lib64"},
                    "system path alias outside projected /usr")
            legacy[path] = dest
        else:
            require(stat.S_ISDIR(entry.st_mode) and entry.st_uid == 0, "unexpected system path " + path)
            legacy[path] = None
    for path in NVIDIA_DEVICES:
        require(stat.S_ISCHR(Path(path).lstat().st_mode), "required device node missing: " + path)
    return legacy


def on_host_prepare(policy, payloads, foreground_only=False):
    preconditions(policy)
    legacy = system_layout()
    require(not os.path.lexists(VERSION) and not os.path.lexists(PREPARE)
            and not os.path.lexists(READY), "scope has already been prepared")
    files = {key: gzip.decompress(bytes.fromhex(value)) for key, value in payloads.items()}
    require({key: sha(value) for key, value in files.items()} == policy["candidate_files"],
            "CPU preparation bytes differ")
    nss = host_nss_records()
    VERSION.mkdir(mode=0o700)
    for name, raw in nss.items():
        write_new(VERSION / name, raw)
    for name, raw in files.items():
        write_new(VERSION / name, raw)
    prep_raw = encode(policy["prepare_scope"])
    write_new(PREPARE, prep_raw)
    emit("CPU_LIVE_WITNESS_REQUEST", {"prepare_sha256": sha(prep_raw),
                                     "prepare_seconds": policy["prepare_scope"]["prepare_seconds"],
                                     "bwrap_sha256": hashlib.sha256(Path(BWRAP).read_bytes()).hexdigest(),
                                     "deploy_inputs_sha256": policy["deploy_sha"]})
    argv = bwrap_argv(legacy, sha(prep_raw))
    if foreground_only:
        return foreground(argv, policy, sha(prep_raw))
    os.execv(BWRAP, argv)


def mount_operand(path):
    with open("/proc/self/mountinfo", encoding="utf-8") as stream:
        rows = stream.read().splitlines()
    flags = os.O_RDONLY | os.O_CLOEXEC
    fd = os.open(path, flags)
    try:
        with open(f"/proc/self/fdinfo/{fd}", encoding="utf-8") as stream:
            mids = re.findall(r"^mnt_id:\s+(\d+)$", stream.read(), re.M)
    finally:
        os.close(fd)
    return mount_row(rows, mids)


def mount_row(rows, mids):
    require(len(mids) == 1, "mount ID missing or ambiguous")
    matches = [line for line in rows if line.split(" ", 1)[0] == mids[0]]
    require(len(matches) == 1, "effective mount row missing or ambiguous")
    fields = matches[0].split()
    require(" - " in matches[0] and len(fields) >= 10, "invalid mount row")
    return {"id": mids[0], "mountpoint": fields[4], "effective_ro": "ro" in fields[5].split(","),
            "raw": matches[0]}


def verify_mounts(proof):
    for path in RO_TREES + tuple(str(ROOT / "control" / name) for name in OVERLAY):
        row = proof[path]
        require(row["effective_ro"] and row["mountpoint"] == path, "read-only mount not bound: " + path)
    for path in (str(ROOT / "control"), str(ROOT / "records"), str(ROOT / "mx_shadow")):
        require(not proof[path]["effective_ro"], "required dedicated mount is not writable: " + path)
    require(proof["/"]["raw"].split(" - ", 1)[1].split()[0] == "tmpfs",
            "root is not the isolated tmpfs")


def protected_absences(paths=PROTECTED_PROBES):
    result = {}
    for path in paths:
        try:
            os.lstat(path)
        except FileNotFoundError:
            result[path] = "ENOENT"
        else:
            raise ValueError("a protected probe is visible in the private scope")
    return result


def projection_evidence():
    readonly = RO_TREES + tuple(str(ROOT / "control" / name) for name in OVERLAY)
    proof = {path: mount_operand(path) for path in readonly + ("/", str(ROOT / "control"), str(ROOT / "records"), str(ROOT / "mx_shadow"))}
    verify_mounts(proof)
    absences = protected_absences()
    original = H5.stat()
    alias = H5_LINK.stat()
    require(H5_LINK.is_symlink() and H5_LINK.resolve(strict=True) == H5
            and (original.st_dev, original.st_ino) == (alias.st_dev, alias.st_ino),
            "H5 projection differs")
    return {"mounts": proof, "protected": absences, "alias": [original.st_dev, original.st_ino]}


def inside_enter(prep_sha):
    checked(PREPARE, prep_sha)
    report = projection_evidence()
    report["nss"] = verify_nss()
    emit("OUTER_PROJECTION", report)
    os.execv(PY, [PY, "-I", "-B", "-S", str(SUP), "witness", str(ROOT), "--preparation-sha256", prep_sha])


def inside_inspect(prep_sha):
    checked(PREPARE, prep_sha)
    ready = json.loads(read_exact(READY))
    report = projection_evidence()
    report["nss"] = verify_nss()
    report["adjacent_stack"] = verify_adjacent_stack()
    ns = {kind: os.readlink("/proc/self/ns/" + kind) for kind in ("pid", "mnt", "net")}
    init = {kind: os.readlink("/proc/1/ns/" + kind) for kind in ns}
    require(os.getuid() == UID and init == ns == ready["live_namespaces"]
            and ns["pid"] != ready["host_pid_view"] and os.readlink("/proc/self") == str(os.getpid()),
            "unexpected proc, uid or private namespace")
    require(not os.path.lexists(ROOT / "control/host_proc")
            and not os.path.lexists("/proc/" + str(ready["host_witness_pid"])), "host process view exposed")
    observer_cgroup = Path("/proc/self/cgroup").read_text()
    cg = Path("/proc/1/cgroup").read_text()
    pid1_ticks = int(Path("/proc/1/stat").read_text().rsplit(") ", 1)[1].split()[19])
    inside_boot = Path("/proc/sys/kernel/random/boot_id").read_text().strip()
    require(cg == ready["cgroup_record"] and pid1_ticks == ready["pid1_birth"]["ticks"]
            and inside_boot == ready["boot_id"], "private PID 1 cgroup, boot or birth differs")
    os.environ.update(CL417_HOST_PID_VIEW=ready["host_pid_view"],
                      CL417_HOST_WITNESS_PID=str(ready["host_witness_pid"]),
                      CL417_HOST_WITNESS_TICKS=str(ready["host_witness_ticks"]))
    scoped = runpy.run_path(str(ROOT / "control/shadow_proc.py"))
    class InspectingBridge(scoped["Bridge"]):
        def ask(self, request):
            reply = super().ask(request)
            if request == {"op": "hello"}:
                self.hello = reply["peer"]
            return reply
    bridge = InspectingBridge(ROOT)
    need_peer = bridge.hello
    require(need_peer["cgroup"] == observer_cgroup and need_peer["boot"] == inside_boot
            and need_peer["namespace"] == ns["pid"] and need_peer["nspid"][-1] == os.getpid(),
            "broker peer does not bind to the independent observer")
    require(bridge.host_is_current(), "restricted broker no longer ties this client to controller")
    with runpy.run_path(str(ROOT / "control/shadow_proc.py"))["launch_gate"](ROOT):
        gate = (ROOT / "control/launch_gate.lock").stat()
    pid = str(os.getpid())
    report.update(uid=UID, namespaces=ns, cgroup=cg, self_pid=pid, gate=[gate.st_dev, gate.st_ino],
                  pid1_cgroup=cg, pid1_ticks=pid1_ticks, boot_id=inside_boot,
                  observer_cgroup=observer_cgroup, observer_broker_peer=need_peer)
    for role in OVERLAY:
        report[role] = sha(read_exact(ROOT / "control" / role))
    return report


def propose_site_lock(policy, ready, ready_sha, mountproof):
    observation_mounts = {
        "host": os.readlink("/proc/self/ns/mnt"),
        "projected": os.readlink(f"/proc/{ready['host_witness_pid']}/ns/mnt"),
    }
    require(len(set(observation_mounts.values())) == 2, "host and projected observer mounts coincide")
    env = {"PATH": "/usr/bin:/bin", "LC_ALL": "C", "HOME": str(ROOT),
           "CL417_HOST_PID_VIEW": ready["host_pid_view"],
           "CL417_HOST_WITNESS_PID": str(ready["host_witness_pid"]),
           "CL417_HOST_WITNESS_TICKS": str(ready["host_witness_ticks"])}
    return {"schema": "cl417-lab-site-lock-v1", "state": "APPROVED_SHARED_241_LAB_ONLY",
            "attempt_id": NAME, "canonical_shadow_root": str(ROOT), "run_limit_seconds": 2580,
            "execution_environment": env, "start_sequence": policy["sequence"],
            "bundle_file_sha256": policy["launch_bundle"],
            "site": {"host": HOST, "address": "10.4.42.241", "account": "thsxw", "uid": UID,
                     "namespaces": ready["live_namespaces"], "cgroup_record": ready["cgroup_record"],
                     "observer_host_pid_ns": ready["host_pid_view"], "boot_id": ready["boot_id"],
                     "nvidia_smi": "/usr/bin/nvidia-smi", "gpu_uuid": GPU, "gpu_bdf": BUS, "gpu_index": 1, "shadow_gpu_ordinal": 0,
                     "observation_mount_namespaces": observation_mounts},
            "shadow_pid_integration_r3": {"controller_ready_sha256": ready_sha,
                                          "predecessor_exit_sha256": policy["predecessor_sha"],
                                          "exit_grace_seconds": 119,
                                          "role_sha256": policy["launch_roles"]},
            "cpu_live_evidence_sha256": sha(encode(mountproof)),
            "preparation_sha256": sha(encode(policy["prepare_scope"])),
            "binding_deadline_monotonic_ns": ready["prepare_deadline_monotonic_ns"]}


def on_host_probe(policy, lock_candidate=True):
    static = preconditions(policy)
    data = checked(PREPARE, sha(encode(policy["prepare_scope"])))
    for name, want in policy["candidate_files"].items():
        checked(VERSION / name, want)
    until = time.monotonic() + 20
    while not os.path.lexists(READY) and time.monotonic() < until:
        time.sleep(0.2)
    ready_raw = read_exact(READY)
    ready = json.loads(ready_raw)
    require(ready["attempt_id"] == NAME and ready["boot_id"] == static["boot_id"]
            and ready["pid1_inner"] == 1 and ready["host_projection"] == "LIMITED_PEERCRED_RPC"
            and ready["transport_watch"] == ready["launch_interlock"] == "READY"
            and ready["supervisor_sha256"] == policy["prepare_scope"]["role_sha256"]["control/supervise_private_scope.py"],
            "ready identity is not bound")
    deadline = ready["prepare_deadline_monotonic_ns"]
    require(time.monotonic_ns() + 20_000_000_000 < deadline, "under 20 seconds left for live readback")
    broker = runpy.run_path(str(ROOT / "control/identity_broker.py"))
    orig = json.loads(read_exact(ROOT / "records/witness_origin.json"))["birth"]
    controller = broker["snapshot"](ready["host_witness_pid"], ready["boot_id"], UID, owned=True)
    pid1 = ready["pid1_birth"]
    live = broker["snapshot"](pid1["pid"], ready["boot_id"], UID, owned=True)
    wrapper = broker["snapshot"](live["parent"], ready["boot_id"], UID, owned=True) if live else None
    witness = broker["snapshot"](orig[0], ready["boot_id"], UID, owned=True)
    require(controller and live and witness and wrapper and wrapper["parent"] == controller["pid"] and live["ticks"] == pid1["ticks"]
            and live["nspid"] == (pid1["pid"], 1) and controller["ticks"] == ready["host_witness_ticks"]
            and witness["ticks"] == orig[1] and witness["namespace"] == orig[3]
            and orig[2] == ready["boot_id"] and ready["host_pid_view"] == static["site_host_pid_view"]
            and all(row["directory_uid"] == UID for row in (controller, live, witness)),
            "witness, controller or private PID 1 birth changed")
    argv = ["/usr/bin/nsenter", "--target", str(pid1["pid"]), "--user", "--mount", "--net", "--pid", "--root", "--wd",
            "--preserve-credentials", PY, "-I", "-B", "-S", "-", "inspect", sha(data)]
    done = subprocess.run(argv, input=PROBE_CHILD, capture_output=True, text=True, timeout=15)
    emit("PRIVATE_SCOPE_CHECK_RAW", {"rc": done.returncode, "stdout": done.stdout, "stderr": done.stderr})
    require(done.returncode == 0, "private projection or broker check failed")
    report = json.loads(done.stdout)
    verify_mounts(report["mounts"])
    require(report["namespaces"] == ready["live_namespaces"]
            and report["pid1_cgroup"] == live["cgroup"] == ready["cgroup_record"]
            and report["boot_id"] == live["boot"] == ready["boot_id"]
            and report["pid1_ticks"] == live["ticks"] == ready["pid1_birth"]["ticks"]
            and set(report["protected"]) == set(PROTECTED_PROBES)
            and set(report["protected"].values()) == {"ENOENT"} and report["alias"] ==
            [static["fileset"][0][key] for key in ("device", "inode")],
            "private protection evidence differs")
    gate = (ROOT / "control/launch_gate.lock").lstat()
    peer = (ROOT / "control/identity.sock").lstat()
    require([gate.st_dev, gate.st_ino] == report["gate"] and stat.S_ISSOCK(peer.st_mode)
            and stat.S_ISREG(gate.st_mode) and gate.st_nlink == 1 and gate.st_uid == peer.st_uid == UID,
            "private lock or broker socket is not bound")
    for role in OVERLAY:
        require(report[role] == policy["candidate_files"][role], "overlaid launch role differs")
    before = json.loads(checked(ROOT / "records/predecessor_exit.json", policy["predecessor_sha"]))
    require(before["boot_id"] == ready["boot_id"] and before["state"] == "GONE"
            and before["two_proc_directory_absences"] == [True, True]
            and set(before["files_sha256"]) == {"shadow_predecessor/code/job/job.pid",
                                                "shadow_predecessor/code/job/terminal.json"},
            "synthetic predecessor differs")
    for name, file_sha in before["files_sha256"].items():
        checked(ROOT / name, file_sha)
    require(not os.path.lexists("/proc/" + str(before["birth"]["pid"])), "predecessor PID is no longer absent")
    no_launch_records()
    now = time.monotonic_ns()
    require(now < deadline and not os.path.lexists(ROOT / "control/launch_hold.json")
            and not os.path.lexists(ROOT / "records/transport_lost.json"), "scope expired or held")
    if not lock_candidate:
        return {"boot_id": ready["boot_id"], "host_witness": witness, "controller": controller,
                "namespace_wrapper": wrapper, "private_pid1": live, "probe": report}
    lock = propose_site_lock(policy, ready, sha(ready_raw), report)
    emit("LIVE_SITE_READY_FOR_GPU_SIGNOFF", {"ready_sha256": sha(ready_raw), "ready": ready,
         "deploy_inputs_sha256": policy["deploy_sha"], "predecessor_exit_sha256": policy["predecessor_sha"],
         "candidate_site_lock_sha256": sha(encode(lock)), "candidate_site_lock": lock,
         "remaining_seconds": (deadline - now) // 10**9, "host_witness": witness,
         "controller": controller, "private_pid1": live, "gate": report["gate"],
         "broker_socket": [peer.st_dev, peer.st_ino], "authorization": "PENDING_USER"})


def main():
    command = argparse.ArgumentParser()
    command.add_argument("mode", choices=("enter", "inspect"))
    command.add_argument("prepare_sha256")
    args = command.parse_args()
    if args.mode == "enter":
        inside_enter(args.prepare_sha256)
    else:
        print(json.dumps(read_proc_cpu_evidence(args.prepare_sha256), sort_keys=True))




original_inspect = inside_inspect
"""Shared real-entry adapter for foreground CPU acceptance and later live preparation."""
import copy
import errno


def bind_policy(base):
    policy = copy.deepcopy(base["policy"])
    raw = read_exact(ROOT / "records/cpu_static_stage.json")
    actual = json.loads(raw)
    require(actual["inventory"] == base["static_inventory"] and actual["root"] == str(ROOT)
            and actual["state"] == "CPU_STATIC_STAGED" and actual["uid"] == UID,
            "static role inventory or identity differs")
    h5 = H5.stat()
    obs = actual["fileset"][0]
    require((h5.st_dev, h5.st_ino, h5.st_size, h5.st_mtime_ns) ==
            (obs["device"], obs["inode"], obs["size"], obs["mtime_ns"]), "H5 readback differs")
    deploy = copy.deepcopy(base["deployment"])
    deploy["input_roots"][0]["mtime_seconds"] = h5.st_mtime_ns // 10**9
    wanted = sha(encode(deploy))
    require(actual["deploy_inputs_sha256"] == wanted, "deployment SHA cannot be reconstructed")
    policy.update(deploy_sha=wanted, static_receipt_sha256=sha(raw),
                  predecessor_sha=actual["predecessor_exit_sha256"])
    policy["launch_bundle"]["control/deploy_inputs.json"] = wanted
    return policy


def read_proc_cpu_evidence(prep_sha):
    # The actual restricted process resolves /proc through the opened directory FD.
    report = original_inspect(prep_sha)
    active = mount_operand("/proc")
    fs_type = active["raw"].split(" - ", 1)[1].split()[0]
    ready = json.loads(read_exact(READY))
    first_pid = ready["pid1_birth"]["pid"]
    uid_map = Path("/proc/self/uid_map").read_text().split()
    require(active["mountpoint"] == "/proc" and fs_type == "proc"
            and uid_map == [str(UID), str(UID), "1"]
            and not os.path.lexists("/proc/" + str(first_pid)),
            "effective private proc or UID mapping differs")
    # Check absence of an alternate proc filesystem from the mount table without listing process dirs.
    rows = Path("/proc/self/mountinfo").read_text().splitlines()
    alternatives = [row for row in rows if " - proc " in row and row.split()[4] != "/proc"]
    require(not alternatives, "additional proc projection exists")
    report.update(active_proc=active, uid_map=uid_map, inner_pid=os.getpid(),
                  pid1_host_hidden=True, alternate_proc_mounts=alternatives)
    return report


def foreground(proxy, policy, prep_sha):
    started = time.monotonic()
    child = subprocess.Popen(proxy, stdin=subprocess.DEVNULL)
    pulse = time.monotonic() + 14
    result = None
    error = None
    try:
        while not os.path.lexists(READY) and child.poll() is None and time.monotonic() < pulse:
            time.sleep(0.1)
        if not os.path.lexists(READY):
            raise ValueError("no private PID 1 ready receipt before bound foreground deadline")
        result = on_host_probe(policy, lock_candidate=False)
    except (ValueError, OSError, subprocess.SubprocessError, KeyError) as exc:
        error = repr(exc)
    finally:
        if child.poll() is None and os.path.lexists(ROOT / "control/launch_gate.lock"):
            stop = subprocess.run([PY, "-I", "-B", "-S", str(SUP), "request-stop", str(ROOT),
                                   "--preparation-sha256", prep_sha], stdin=subprocess.DEVNULL,
                                  capture_output=True, text=True, timeout=5)
            emit("FOREGROUND_REQUEST_STOP", {"rc": stop.returncode, "stdout": stop.stdout, "stderr": stop.stderr})
            if stop.returncode != 0 and error is None:
                error = "bound foreground stop was refused"
        try:
            rc = child.wait(timeout=22)
        except subprocess.TimeoutExpired:
            rc = None
    for name in ("controller.stdout", "controller_terminal.json"):
        path = ROOT / "records" / name
        if os.path.lexists(path):
            emit("FOREGROUND_CONTROLLER_READBACK", {"file": name, "text": read_exact(path, 65536).decode()})
    if result is not None:
        absent = {}
        for key in ("host_witness", "controller", "namespace_wrapper", "private_pid1"):
            pid = result[key]["pid"]
            path = "/proc/" + str(pid)
            a = not os.path.lexists(path)
            time.sleep(0.05)
            b = not os.path.lexists(path)
            absent[key] = {"pid": pid, "ticks": result[key]["ticks"], "absent_two_reads": [a, b]}
        emit("FOREGROUND_INDEPENDENT_EXIT", absent)
        term = ROOT / "records/controller_terminal.json"
        terminal = json.loads(read_exact(term)) if os.path.lexists(term) else None
        same_boot = Path("/proc/sys/kernel/random/boot_id").read_text().strip() == result["boot_id"]
        if not (all(v["absent_two_reads"] == [True, True] for v in absent.values())
                and terminal and terminal["scope_wrapper_rc"] == 0 and terminal["attempt_handoff"] is False
                and same_boot):
            error = error or "owned foreground process exits not fully established"
    no_launch_records()
    outcome = "PASS" if result is not None and rc == 0 and error is None else "FAILED"
    emit("FOREGROUND_CPU_DISPOSITION", {"state": outcome, "error": error, "wrapper_rc": rc,
                                      "elapsed_s": time.monotonic() - started})
    if outcome != "PASS":
        raise SystemExit(2)

"""Use exact shadow-only passwd/group records derived from the real SSH account."""

SIMPLE = r"[A-Za-z0-9_][A-Za-z0-9_.-]*"


def nss_records(name, uid, gid, group, root):
    import re
    if name != "thsxw" or uid != 1000090 or type(gid) is not int or gid <= 0 or not re.fullmatch(SIMPLE, group):
        raise ValueError("host NSS identity does not match the authorized SSH account")
    return {
        "passwd": f"{name}:x:{uid}:{gid}:CL417 shadow:{root}:/bin/bash\n".encode(),
        "group": f"{group}:x:{gid}:{name}\n".encode(),
        "nsswitch.conf": b"passwd: files\ngroup: files\nshadow: files\nhosts: files dns\n",
    }


def host_nss_records():
    import grp
    import pwd
    uid, gid = os.geteuid(), os.getegid()
    entry, group = pwd.getpwuid(uid), grp.getgrgid(gid)
    require(entry.pw_uid == os.getuid() and entry.pw_uid == uid and entry.pw_gid == gid and group.gr_gid == gid,
            "host SSH real/effective NSS binding differs")
    return nss_records(entry.pw_name, uid, gid, group.gr_name, ROOT)


def verify_nss():
    import grp
    import pwd
    uid, gid = os.geteuid(), os.getegid()
    entry, group = pwd.getpwuid(uid), grp.getgrgid(gid)
    wanted = nss_records(entry.pw_name, uid, gid, group.gr_name, ROOT)
    require(entry.pw_uid == os.getuid() == uid and entry.pw_gid == gid
            and entry.pw_dir == str(ROOT) and group.gr_gid == gid, "private NSS account and birth differ")
    fingerprints = {}
    for filename, raw in wanted.items():
        mounted = Path("/etc") / filename
        require(mounted.read_bytes() == raw and mount_operand(mounted)["effective_ro"],
                "NSS projection not exactly bound and readonly")
        fingerprints[filename] = sha(raw)
    return {"username": entry.pw_name, "uid": uid, "gid": gid, "group": group.gr_name,
            "home": entry.pw_dir, "etc": fingerprints}



def verify_adjacent_stack():
    base = ROOT / "staged/deploy/job/job_payload.json"
    payload = json.loads(read_exact(base, 1 << 20))
    common = payload["common"]
    require(common["unitraj_root"] == SOURCE and common["interpreter_path"] == PY
            and os.path.realpath(sys.executable) == os.path.realpath(PY),
            "private interpreter or candidate root differs")
    site = common["site_pth_bindings"]
    purelib = Path(site["purelib"])
    require(purelib.is_relative_to(Path(ENV_ROOT)), "site hooks outside approved environment")
    hooks = {}
    for name, want in site["files"].items():
        require(Path(name).name == name, "non-local site hook")
        raw = (purelib / name).read_bytes()
        require(len(raw) <= 1048576 and sha(raw) == want
                and mount_operand(purelib / name)["effective_ro"], "bound site hook differs: " + name)
        hooks[name] = want
    verified = {}
    for relative, want in common["bound_source_sha256"].items():
        relative_path = PurePosixPath(relative)
        target = Path(SOURCE) / relative
        require(not relative_path.is_absolute() and ".." not in relative_path.parts
                and target.resolve(strict=True) == target, "source code path outside projection")
        with target.open("rb") as handle:
            raw = handle.read(1048577)
        require(len(raw) <= 1048576 and sha(raw) == want and mount_operand(target)["effective_ro"],
                "bound readonly source differs: " + relative)
        verified[relative] = want
    for name, want in (("bash", "/bin/bash"), ("nvidia-smi", "/usr/bin/nvidia-smi"),
                       ("hostname", "/usr/bin/hostname"), ("nsenter", "/usr/bin/nsenter")):
        import shutil
        found = shutil.which(name, path="/usr/bin:/bin")
        require(found and os.path.realpath(found) == os.path.realpath(want), "private executable missing: " + name)
    # The first external command on the host separately requires physical index 1.
    program = ["/usr/bin/nvidia-smi", "--query-gpu=index,pci.bus_id,uuid", "--format=csv,noheader"]
    evidence = {}
    for label, query in (("projected_view", program), ("by_uuid", program + ["-i", GPU])):
        response = subprocess.run(query, capture_output=True, text=True, timeout=5, check=False)
        evidence[label] = {"rc": response.returncode, "stdout": response.stdout, "stderr": response.stderr}
    require(all(row["rc"] == 0 and row["stdout"].strip() == f"0, {BUS}, {GPU}" and not row["stderr"]
                for row in evidence.values()), "private NVML identity differs: " + json.dumps(evidence, sort_keys=True))
    require(payload["gpu_target"]["index"] == 0 and payload["gpu_target"]["visible"] == "0"
            and payload["gpu_target"]["uuid"] == GPU and payload["gpu_target"]["bus_id"] == BUS
            and payload["runs"][0]["env"]["CUDA_VISIBLE_DEVICES"] == "0",
            "shadow payload does not bind the projected GPU")
    return {"interpreter": PY, "site_pth": hooks, "candidate_sources": verified,
            "host_precheck_index": 1, "shadow_ordinal": 0, "private_nvml_raw": evidence}


PROBE_CHILD = 'BASE_POLICY = {\'policy\': {\'candidate_files\': {\'start_shared.py\': \'938728be8cfec381a0bb9955a80b35fbb064d1f9e050bce8cf2f2996ab4549a0\', \'start_shadow_r3.py\': \'15a3bc6b7b5be8492f3100ad7e55f1aa7398244785ff8a9cd8a905a2aebe7a9d\', \'live_cpu_scope_241.py\': \'1db47e7239c44e5f4851e2f606e144b8dec876b52809131c07c14fbe76d11b3b\'}, \'deploy_sha\': \'14991d55333331a1be972e3d625a32e53708acab6361d43d5c1a06125d6556a8\', \'launch_bundle\': {\'control/code_pins.json\': \'bfd8735847123b190ea06d39b74a220b65419c6ce3d62783e9b9a6be5d1caf25\', \'control/verify_deploy.py\': \'901eb83bf78e514b6a07047a0eaaad046b7f76f534c4989225a7adbb4f8de79c\', \'control/watcher/SCRIPT_SHA256.json\': \'8f6cd3bc86192999aff18a9f3508232be6a6d73a5c6ecc465143e27e20bf7000\', \'control/watcher/scripts/00000000_04_00.0/cl417-ab-rehearsal-20261125-exit-r6/start_241.sh\': \'fccb786c58ec7dde752f64321a4b52866b762f88bdd3846f4e8ff3d2043ccb65\', \'control/watcher/watch_shared.py\': \'6a6a93b4d84640ecd70ed42580b517ea4debd52c0ebe7c2ae99403834af6da61\'}, \'launch_roles\': {\'control/check_shared_r2.py\': \'1b804247bfd905e8bcf36df2756cb318069bb8ff8435bf01a3f7adca5e4dc358\', \'control/exit_identity_r2.py\': \'0857f2c7be3b1e4b472483885e26cfe564ce74eb0b083effb08b32f91313f7e4\', \'control/host_evidence.py\': \'56fea8c1cf50e849ac785781f884fba27eef87fbaf2887cdb7cd83ca6b9487d3\', \'control/identity_broker.py\': \'a713c6c58498f57afcd80c253f1a36d60a4cb9ada5bc569df19efb25f7221d03\', \'control/observe_shared_r2.py\': \'c06c516a52761b4ec87f44ed38356662441a036b56c6af570d041c1b9b0f84f3\', \'control/shadow_links.py\': \'5e9a30de497cd9ff93a315573d113a505ad99dadb7ba0ca7cc1c6b287e3a408f\', \'control/shadow_proc.py\': \'78f18a237a0d3e4884030dc0eaec2398873b06b208a7c9846274eef7e67cd916\', \'control/shadow_proc_base.py\': \'a4da92c34d7d2e702856ea7bccfeb42c1b98bba37e81928f7373cb5d0fc22861\', \'control/shared_common.py\': \'bfdb75c8f517bf6d371ec7c48d1753787e2b5af1c2b544d3c9bcb95ca39b594a\', \'control/start_shadow_r3.py\': \'15a3bc6b7b5be8492f3100ad7e55f1aa7398244785ff8a9cd8a905a2aebe7a9d\', \'control/start_shared.py\': \'938728be8cfec381a0bb9955a80b35fbb064d1f9e050bce8cf2f2996ab4549a0\', \'control/supervise_private_scope.py\': \'34abf25ab01685b8392a71cf0dd136a56e35f7b123b3699d2edc7bf06a9f812b\'}, \'original_roles\': {\'control/check_shared_r2.py\': {\'bytes\': 11926, \'sha256\': \'1b804247bfd905e8bcf36df2756cb318069bb8ff8435bf01a3f7adca5e4dc358\'}, \'control/code_pins.json\': {\'bytes\': 1213, \'sha256\': \'bfd8735847123b190ea06d39b74a220b65419c6ce3d62783e9b9a6be5d1caf25\'}, \'control/exit_identity_r2.py\': {\'bytes\': 4009, \'sha256\': \'0857f2c7be3b1e4b472483885e26cfe564ce74eb0b083effb08b32f91313f7e4\'}, \'control/host_evidence.py\': {\'bytes\': 8155, \'sha256\': \'56fea8c1cf50e849ac785781f884fba27eef87fbaf2887cdb7cd83ca6b9487d3\'}, \'control/identity_broker.py\': {\'bytes\': 7872, \'sha256\': \'a713c6c58498f57afcd80c253f1a36d60a4cb9ada5bc569df19efb25f7221d03\'}, \'control/observe_shared_r2.py\': {\'bytes\': 7925, \'sha256\': \'c06c516a52761b4ec87f44ed38356662441a036b56c6af570d041c1b9b0f84f3\'}, \'control/shadow_links.py\': {\'bytes\': 8741, \'sha256\': \'5e9a30de497cd9ff93a315573d113a505ad99dadb7ba0ca7cc1c6b287e3a408f\'}, \'control/shadow_proc.py\': {\'bytes\': 4471, \'sha256\': \'78f18a237a0d3e4884030dc0eaec2398873b06b208a7c9846274eef7e67cd916\'}, \'control/shadow_proc_base.py\': {\'bytes\': 7047, \'sha256\': \'a4da92c34d7d2e702856ea7bccfeb42c1b98bba37e81928f7373cb5d0fc22861\'}, \'control/shadow_sequence.sh\': {\'bytes\': 459, \'sha256\': \'b5d0ae164496e1228efd9f7836b1f36f0658613b01847af844d61e0f0c5955ec\'}, \'control/shared_common.py\': {\'bytes\': 2595, \'sha256\': \'bfdb75c8f517bf6d371ec7c48d1753787e2b5af1c2b544d3c9bcb95ca39b594a\'}, \'control/start_shadow_r3.py\': {\'bytes\': 5697, \'sha256\': \'7156a53f660213495e6df93c22108cdc637ba7be7ca326266ab8cd2c8d34b034\'}, \'control/start_shared.py\': {\'bytes\': 5914, \'sha256\': \'ad8193654d36884b2b80b2ba2c08c772f641b76721a129928eb6a34578387310\'}, \'control/supervise_private_scope.py\': {\'bytes\': 26672, \'sha256\': \'34abf25ab01685b8392a71cf0dd136a56e35f7b123b3699d2edc7bf06a9f812b\'}, \'control/verify_deploy.py\': {\'bytes\': 7816, \'sha256\': \'901eb83bf78e514b6a07047a0eaaad046b7f76f534c4989225a7adbb4f8de79c\'}, \'control/watcher/SCRIPT_SHA256.json\': {\'bytes\': 137, \'sha256\': \'8f6cd3bc86192999aff18a9f3508232be6a6d73a5c6ecc465143e27e20bf7000\'}, \'control/watcher/scripts/00000000_04_00.0/cl417-ab-rehearsal-20261125-exit-r6/start_241.sh\': {\'bytes\': 3778, \'sha256\': \'fccb786c58ec7dde752f64321a4b52866b762f88bdd3846f4e8ff3d2043ccb65\'}, \'control/watcher/watch_shared.py\': {\'bytes\': 24779, \'sha256\': \'6a6a93b4d84640ecd70ed42580b517ea4debd52c0ebe7c2ae99403834af6da61\'}, \'fixtures/cl417-ab-pure-synthetic/train/0.h5\': {\'bytes\': 12311325, \'sha256\': \'3ce473de1040f8c02c4465d31cef63b960ea44e5d1b238eacce2b1aa3428d985\'}, \'fixtures/cl417-ab-pure-synthetic/train/file_list.pkl\': {\'bytes\': 17037, \'sha256\': \'8a702533d9161c282d1d8af2437762792181f7f8ca3b0d3bdcc8a625dbcb4b6c\'}, \'inputs/cache/cl417-ab-pure-synthetic/train/file_list.pkl\': {\'bytes\': 17041, \'sha256\': \'9cafe1c2a19978af9e3b4733a6359b2111c06a54caf3a4e9a6cbf3c2204e241c\'}}, \'predecessor_sha\': \'2862d92236a47a421e56f92c64d25d9174fee3bfc95330e42afaeebfc5f1a62c\', \'prepare_scope\': {\'action\': \'PREPARE_CPU_SCOPE\', \'attempt_id\': \'cl417-ab-rehearsal-20261125-exit-r6\', \'prepare_seconds\': 810, \'role_sha256\': {\'control/exit_identity_r2.py\': \'0857f2c7be3b1e4b472483885e26cfe564ce74eb0b083effb08b32f91313f7e4\', \'control/identity_broker.py\': \'a713c6c58498f57afcd80c253f1a36d60a4cb9ada5bc569df19efb25f7221d03\', \'control/shadow_links.py\': \'5e9a30de497cd9ff93a315573d113a505ad99dadb7ba0ca7cc1c6b287e3a408f\', \'control/shadow_proc.py\': \'78f18a237a0d3e4884030dc0eaec2398873b06b208a7c9846274eef7e67cd916\', \'control/shadow_proc_base.py\': \'a4da92c34d7d2e702856ea7bccfeb42c1b98bba37e81928f7373cb5d0fc22861\', \'control/shared_common.py\': \'bfdb75c8f517bf6d371ec7c48d1753787e2b5af1c2b544d3c9bcb95ca39b594a\', \'control/supervise_private_scope.py\': \'34abf25ab01685b8392a71cf0dd136a56e35f7b123b3699d2edc7bf06a9f812b\'}, \'root\': \'/home/thsxw/cl417_exposure/ab_shadow/cl417-ab-rehearsal-20261125-exit-r6\', \'schema\': \'cl417-scope-prepare-v1\'}, \'sequence\': {\'path\': \'control/shadow_sequence.sh\', \'sha256\': \'b5d0ae164496e1228efd9f7836b1f36f0658613b01847af844d61e0f0c5955ec\'}, \'static_receipt_sha256\': \'a626f184cdd8b8987db5158b991986de87d6146ea1b246ed15bf91e6f0895ea9\'}, \'static_inventory\': {\'control/check_shared_r2.py\': {\'bytes\': 11926, \'sha256\': \'1b804247bfd905e8bcf36df2756cb318069bb8ff8435bf01a3f7adca5e4dc358\'}, \'control/code_pins.json\': {\'bytes\': 1213, \'sha256\': \'bfd8735847123b190ea06d39b74a220b65419c6ce3d62783e9b9a6be5d1caf25\'}, \'control/exit_identity_r2.py\': {\'bytes\': 4009, \'sha256\': \'0857f2c7be3b1e4b472483885e26cfe564ce74eb0b083effb08b32f91313f7e4\'}, \'control/host_evidence.py\': {\'bytes\': 8155, \'sha256\': \'56fea8c1cf50e849ac785781f884fba27eef87fbaf2887cdb7cd83ca6b9487d3\'}, \'control/identity_broker.py\': {\'bytes\': 7872, \'sha256\': \'a713c6c58498f57afcd80c253f1a36d60a4cb9ada5bc569df19efb25f7221d03\'}, \'control/observe_shared_r2.py\': {\'bytes\': 7925, \'sha256\': \'c06c516a52761b4ec87f44ed38356662441a036b56c6af570d041c1b9b0f84f3\'}, \'control/shadow_links.py\': {\'bytes\': 8741, \'sha256\': \'5e9a30de497cd9ff93a315573d113a505ad99dadb7ba0ca7cc1c6b287e3a408f\'}, \'control/shadow_proc.py\': {\'bytes\': 4471, \'sha256\': \'78f18a237a0d3e4884030dc0eaec2398873b06b208a7c9846274eef7e67cd916\'}, \'control/shadow_proc_base.py\': {\'bytes\': 7047, \'sha256\': \'a4da92c34d7d2e702856ea7bccfeb42c1b98bba37e81928f7373cb5d0fc22861\'}, \'control/shadow_sequence.sh\': {\'bytes\': 459, \'sha256\': \'b5d0ae164496e1228efd9f7836b1f36f0658613b01847af844d61e0f0c5955ec\'}, \'control/shared_common.py\': {\'bytes\': 2595, \'sha256\': \'bfdb75c8f517bf6d371ec7c48d1753787e2b5af1c2b544d3c9bcb95ca39b594a\'}, \'control/start_shadow_r3.py\': {\'bytes\': 5697, \'sha256\': \'7156a53f660213495e6df93c22108cdc637ba7be7ca326266ab8cd2c8d34b034\'}, \'control/start_shared.py\': {\'bytes\': 5914, \'sha256\': \'ad8193654d36884b2b80b2ba2c08c772f641b76721a129928eb6a34578387310\'}, \'control/supervise_private_scope.py\': {\'bytes\': 26672, \'sha256\': \'34abf25ab01685b8392a71cf0dd136a56e35f7b123b3699d2edc7bf06a9f812b\'}, \'control/verify_deploy.py\': {\'bytes\': 7816, \'sha256\': \'901eb83bf78e514b6a07047a0eaaad046b7f76f534c4989225a7adbb4f8de79c\'}, \'control/watcher/SCRIPT_SHA256.json\': {\'bytes\': 137, \'sha256\': \'8f6cd3bc86192999aff18a9f3508232be6a6d73a5c6ecc465143e27e20bf7000\'}, \'control/watcher/scripts/00000000_04_00.0/cl417-ab-rehearsal-20261125-exit-r6/start_241.sh\': {\'bytes\': 3778, \'sha256\': \'fccb786c58ec7dde752f64321a4b52866b762f88bdd3846f4e8ff3d2043ccb65\'}, \'control/watcher/watch_shared.py\': {\'bytes\': 24779, \'sha256\': \'6a6a93b4d84640ecd70ed42580b517ea4debd52c0ebe7c2ae99403834af6da61\'}, \'fixtures/cl417-ab-pure-synthetic/train/0.h5\': {\'bytes\': 12311325, \'sha256\': \'3ce473de1040f8c02c4465d31cef63b960ea44e5d1b238eacce2b1aa3428d985\'}, \'fixtures/cl417-ab-pure-synthetic/train/file_list.pkl\': {\'bytes\': 17037, \'sha256\': \'8a702533d9161c282d1d8af2437762792181f7f8ca3b0d3bdcc8a625dbcb4b6c\'}, \'inputs/cache/cl417-ab-pure-synthetic/train/file_list.pkl\': {\'bytes\': 17041, \'sha256\': \'9cafe1c2a19978af9e3b4733a6359b2111c06a54caf3a4e9a6cbf3c2204e241c\'}, \'inputs/frozen/frozen_h_manifest.jsonl\': {\'bytes\': 91648, \'sha256\': \'fd5e630eaf7190d4296c9f8ca4822111422f7a61555945d6a39612a71a35088a\'}, \'staged/deploy/entry_budget.py\': {\'bytes\': 23391, \'sha256\': \'98c38758bfe7d89b1011e315d9ae58feb5eb9b10c823a6e8048a72b4bac19219\'}, \'staged/deploy/entry_checkpoint.py\': {\'bytes\': 19624, \'sha256\': \'c9ab6d4a26f023afb3ddd7f59bc6f078eb9613efb12c69ed9aea8e1036bfe400\'}, \'staged/deploy/entry_config.py\': {\'bytes\': 46691, \'sha256\': \'b76d053c8725f068c0e6c4022af6288f42412d81a385d31d651454abce8a5d6d\'}, \'staged/deploy/entry_determinism.py\': {\'bytes\': 6046, \'sha256\': \'62a54dc1960694a686407b3afe1a95d06b3d95ddeaae0b56e3bd4389ddb0ca5e\'}, \'staged/deploy/entry_env.py\': {\'bytes\': 16660, \'sha256\': \'9f2eff168408ab4be7d8c76fc34fa4ae418d4111f2946de1a64ff5c5f686c5e9\'}, \'staged/deploy/entry_launcher.py\': {\'bytes\': 7081, \'sha256\': \'efbefcc96cc3aa4ac6a0834f7d5eca55dd4a7da724d95f37bcd3b7636a403884\'}, \'staged/deploy/entry_ledger.py\': {\'bytes\': 16232, \'sha256\': \'5a3d366c0061167f4e9a29d427cdbc7a1b45238f720b5b658a28ea7a6f518a7c\'}, \'staged/deploy/entry_lr_adapter.py\': {\'bytes\': 2392, \'sha256\': \'eff4a9e86df9388795025dac05560312797f2cf0de7dfcf99b7d625f79c61ba0\'}, \'staged/deploy/entry_samples.py\': {\'bytes\': 15901, \'sha256\': \'3b6f8a8be796f92ccdb57363304297701caf8f6413ec1d8394a13daf80a788cd\'}, \'staged/deploy/entry_stop.py\': {\'bytes\': 7991, \'sha256\': \'6dece0b72b716d36dfab7578ee7e75ed32adfe1fff16b031f84888f02fe303c9\'}, \'staged/deploy/entry_verification.py\': {\'bytes\': 8179, \'sha256\': \'69327cf2c473ca2aba8fdcc0f1451dc16e9e2c71a16e7a735abe55c7ab3bc3be\'}, \'staged/deploy/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md\': {\'bytes\': 2551, \'sha256\': \'470ef5cca0e6f9387eb72c1e2fa0703c316159105922eda6fbd43639c2c7fbba\'}, \'staged/deploy/frozen/formal_application.json\': {\'bytes\': 961, \'sha256\': \'d13d8e7157cc17bb4c51cd55c9e6cd3655a9a10bba5065fcdfd8ed20b01fcd03\'}, \'staged/deploy/frozen/frozen_h_manifest.jsonl\': {\'bytes\': 91648, \'sha256\': \'fd5e630eaf7190d4296c9f8ca4822111422f7a61555945d6a39612a71a35088a\'}, \'staged/deploy/frozen/frozen_roots.json\': {\'bytes\': 503, \'sha256\': \'bd85c495264d908e81bd6aade8486879e95c3be40b3614fe403f9126d7925c4c\'}, \'staged/deploy/job/job.json\': {\'bytes\': 518, \'sha256\': \'f432bb2ffa147f4f0e1b816399783743ae71bd422e023b74dab8218ba6bee19d\'}, \'staged/deploy/job/job_payload.json\': {\'bytes\': 39396, \'sha256\': \'03601c07cd66a86b61304acba6971cf99f5e4824d4ecf4187800e0652cfd2fae\'}, \'staged/deploy/job_formal_local.py\': {\'bytes\': 62331, \'sha256\': \'602d6157535fe38a68a64fc666f6270fa2e67c57d262dd8d25c71e09df5101d5\'}, \'staged/deploy/lineage_check.py\': {\'bytes\': 25799, \'sha256\': \'71fa2a11b4aea0ebe4d93bf04659a76e2380672a7b9d0ca53589172d3b390f66\'}, \'staged/deploy/train_entry.py\': {\'bytes\': 77564, \'sha256\': \'c67875a05117c72e4c4f9bf57bcddf7272551c1ba300ddd64da2b4037c0fcd25\'}}, \'deployment\': {\'attempt_id\': \'cl417-ab-rehearsal-20261125-exit-r6\', \'files\': {\'entry_budget.py\': \'98c38758bfe7d89b1011e315d9ae58feb5eb9b10c823a6e8048a72b4bac19219\', \'entry_checkpoint.py\': \'c9ab6d4a26f023afb3ddd7f59bc6f078eb9613efb12c69ed9aea8e1036bfe400\', \'entry_config.py\': \'b76d053c8725f068c0e6c4022af6288f42412d81a385d31d651454abce8a5d6d\', \'entry_determinism.py\': \'62a54dc1960694a686407b3afe1a95d06b3d95ddeaae0b56e3bd4389ddb0ca5e\', \'entry_env.py\': \'9f2eff168408ab4be7d8c76fc34fa4ae418d4111f2946de1a64ff5c5f686c5e9\', \'entry_launcher.py\': \'efbefcc96cc3aa4ac6a0834f7d5eca55dd4a7da724d95f37bcd3b7636a403884\', \'entry_ledger.py\': \'5a3d366c0061167f4e9a29d427cdbc7a1b45238f720b5b658a28ea7a6f518a7c\', \'entry_lr_adapter.py\': \'eff4a9e86df9388795025dac05560312797f2cf0de7dfcf99b7d625f79c61ba0\', \'entry_samples.py\': \'3b6f8a8be796f92ccdb57363304297701caf8f6413ec1d8394a13daf80a788cd\', \'entry_stop.py\': \'6dece0b72b716d36dfab7578ee7e75ed32adfe1fff16b031f84888f02fe303c9\', \'entry_verification.py\': \'69327cf2c473ca2aba8fdcc0f1451dc16e9e2c71a16e7a735abe55c7ab3bc3be\', \'frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md\': \'470ef5cca0e6f9387eb72c1e2fa0703c316159105922eda6fbd43639c2c7fbba\', \'frozen/formal_application.json\': \'d13d8e7157cc17bb4c51cd55c9e6cd3655a9a10bba5065fcdfd8ed20b01fcd03\', \'frozen/frozen_h_manifest.jsonl\': \'fd5e630eaf7190d4296c9f8ca4822111422f7a61555945d6a39612a71a35088a\', \'frozen/frozen_roots.json\': \'bd85c495264d908e81bd6aade8486879e95c3be40b3614fe403f9126d7925c4c\', \'job/job.json\': \'f432bb2ffa147f4f0e1b816399783743ae71bd422e023b74dab8218ba6bee19d\', \'job/job_payload.json\': \'03601c07cd66a86b61304acba6971cf99f5e4824d4ecf4187800e0652cfd2fae\', \'job_formal_local.py\': \'602d6157535fe38a68a64fc666f6270fa2e67c57d262dd8d25c71e09df5101d5\', \'lineage_check.py\': \'71fa2a11b4aea0ebe4d93bf04659a76e2380672a7b9d0ca53589172d3b390f66\', \'train_entry.py\': \'c67875a05117c72e4c4f9bf57bcddf7272551c1ba300ddd64da2b4037c0fcd25\'}, \'input_roots\': [{\'arm_list\': \'inputs/cache/cl417-ab-pure-synthetic/train/file_list.pkl\', \'arm_list_sha256\': \'9cafe1c2a19978af9e3b4733a6359b2111c06a54caf3a4e9a6cbf3c2204e241c\', \'bytes\': 12311325, \'h5\': \'fixtures/cl417-ab-pure-synthetic/train/0.h5\', \'h5_sha256\': \'3ce473de1040f8c02c4465d31cef63b960ea44e5d1b238eacce2b1aa3428d985\', \'link\': \'inputs/cache/cl417-ab-pure-synthetic/train/0.h5\', \'mtime_seconds\': None, \'source_list\': \'fixtures/cl417-ab-pure-synthetic/train/file_list.pkl\', \'source_list_sha256\': \'8a702533d9161c282d1d8af2437762792181f7f8ca3b0d3bdcc8a625dbcb4b6c\'}], \'run_identity\': \'cl417-ab-rehearsal-20261125-exit-r6\', \'schema\': \'cl417-shadow-deploy-v1\', \'scope\': \'approved-synthetic-only\'}}\n"""CPU-only mount envelope and one live site readback, both separately approved."""\nimport argparse\nimport gzip\nimport hashlib\nimport json\nimport os\nfrom pathlib import Path, PurePosixPath\nimport re\nimport runpy\nimport socket\nimport stat\nimport subprocess\nimport sys\nimport time\n\nROOT = Path("/home/thsxw/cl417_exposure/ab_shadow/cl417-ab-rehearsal-20261125-exit-r6")\nVERSION = ROOT / "control/live_r4"\nNAME = ROOT.name\nUID = 1000090\nHOST = "newslab-server-241"\nGPU = "GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581"\nBUS = "00000000:04:00.0"\nBASE = "/mnt/evo/thsxw/unitraj_av2_v1"\nENV_ROOT = BASE + "/env/miniforge3/envs/unitraj_cu128"\nPY = ENV_ROOT + "/bin/python"\nSOURCE = BASE + "/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch"\nH5 = ROOT / "fixtures/cl417-ab-pure-synthetic/train/0.h5"\nH5_LINK = ROOT / "inputs/cache/cl417-ab-pure-synthetic/train/0.h5"\nBWRAP = "/usr/bin/bwrap"\nSUP = ROOT / "control/supervise_private_scope.py"\nPREPARE = ROOT / "control/prepare_scope.json"\nREADY = ROOT / "records/controller_ready.json"\nNO_LAUNCH = ("control/approval.json", "control/site_lock.json", "records/launch_handoff.json",\n             "records/attempt_started.json", "control/watcher/release/mx")\nOVERLAY = ("start_shared.py", "start_shadow_r3.py")\nRO_TREES = (SOURCE, ENV_ROOT, BASE + "/repos/MetaDrive", BASE + "/repos/ScenarioNet",\n            str(ROOT / "fixtures"), str(ROOT / "inputs"), str(ROOT / "staged"), str(VERSION))\nPROTECTED_PROBES = ("/home/thsxw/.ssh", "/home/thsxw/.codex", "/home/thsxw/.config",\n                    BASE + "/runtime", BASE + "/docs", BASE + "/data",\n                    BASE + "/isolation/task_E_read_acceptance_v0_10/inputs",\n                    BASE + "/isolation/task_E_read_acceptance_v0_10/runtime",\n                    "/home/thsxw/cl417_exposure/ctl/watch5", "/home/thsxw/cl417_exposure/mx_r3",\n                    "/home/thsxw/cl417_exposure/my_r3", "/home/thsxw/cl417_exposure/smoke/my_r3_b2",\n                    "/home/thsxw/cl417_exposure/smoke/my_r3_b3")\nNVIDIA_DEVICES = ("/dev/nvidiactl", "/dev/nvidia-uvm", "/dev/nvidia1")\nSYS_PATHS = ("/usr", "/etc/ld.so.cache",\n             "/sys/devices", "/sys/bus/pci")\n\n\ndef require(ok, reason):\n    if not ok:\n        raise ValueError(reason)\n\n\ndef sha(raw):\n    return hashlib.sha256(raw).hexdigest()\n\n\ndef encode(obj):\n    return (json.dumps(obj, ensure_ascii=True, sort_keys=True, separators=(",", ":")) + "\\n").encode()\n\n\ndef emit(event, value):\n    print(json.dumps({"event": event, "value": value}, sort_keys=True), flush=True)\n\n\ndef read_exact(path, maximum=1 << 20):\n    st = path.lstat()\n    require(path.resolve(strict=True) == path and stat.S_ISREG(st.st_mode)\n            and st.st_uid == UID and st.st_nlink == 1 and st.st_size <= maximum,\n            "unbound artifact: " + str(path))\n    with path.open("rb") as handle:\n        return handle.read(maximum + 1)\n\n\ndef checked(path, expected, maximum=1 << 20):\n    raw = read_exact(path, maximum)\n    require(sha(raw) == expected, "SHA mismatch: " + str(path))\n    return raw\n\n\ndef write_new(path, raw):\n    require(path.parent.resolve(strict=True) == path.parent, "aliased output parent")\n    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o400)\n    with os.fdopen(fd, "wb") as stream:\n        stream.write(raw)\n        stream.flush()\n        os.fsync(stream.fileno())\n    directory = os.open(path.parent, os.O_DIRECTORY | os.O_RDONLY | os.O_NOFOLLOW)\n    try:\n        os.fsync(directory)\n    finally:\n        os.close(directory)\n    checked(path, sha(raw))\n\n\ndef no_launch_records():\n    for name in NO_LAUNCH:\n        require(not os.path.lexists(ROOT / name), "existing launch artifact: " + name)\n\n\ndef system_file(path):\n    st = Path(path).lstat()\n    require(stat.S_ISREG(st.st_mode) and st.st_uid == 0 and not st.st_mode & 0o022,\n            "required trusted local tool unavailable: " + path)\n    return st\n\n\ndef preconditions(policy):\n    require(socket.gethostname() == HOST and os.getuid() == os.geteuid() == UID,\n            "host or account differs")\n    require(ROOT.resolve(strict=True) == ROOT and ROOT.stat().st_uid == UID,\n            "shadow root is not canonical and owned")\n    require(os.environ.get("CUDA_VISIBLE_DEVICES") == "" and os.environ.get("NVIDIA_VISIBLE_DEVICES") == "void",\n            "CPU mode is not bound")\n    no_launch_records()\n    static = json.loads(checked(ROOT / "records/cpu_static_stage.json", policy["static_receipt_sha256"]))\n    require(static["root"] == str(ROOT) and static["state"] == "CPU_STATIC_STAGED"\n            and static["boot_id"] == Path("/proc/sys/kernel/random/boot_id").read_text().strip(),\n            "static receipt or boot differs")\n    for relative, role in policy["original_roles"].items():\n        checked(ROOT / relative, role["sha256"], role["bytes"])\n    for relative, proof in (("control/deploy_inputs.json", "deploy_sha"),\n                            ("records/predecessor_exit.json", "predecessor_sha")):\n        checked(ROOT / relative, policy[proof])\n    return static\n\n\ndef bwrap_argv(legacy_links, prep_sha):\n    # Default root is an empty mount tree; do not project the host /home or /mnt.\n    cmd = [BWRAP, "--unshare-user", "--clearenv", "--chdir", str(ROOT)]\n    for name in ("passwd", "group", "nsswitch.conf"):\n        cmd.extend(("--ro-bind", str(VERSION / name), "/etc/" + name))\n    for src in SYS_PATHS:\n        cmd.extend(("--ro-bind", src, src))\n    for name, target in legacy_links.items():\n        if target is None:\n            cmd.extend(("--ro-bind", name, name))\n        else:\n            cmd.extend(("--symlink", target, name))\n    cmd.extend(("--bind", "/proc", "/proc", "--dev", "/dev", "--tmpfs", "/dev/shm",\n                "--tmpfs", "/tmp", "--bind", str(ROOT), str(ROOT)))\n    for src in RO_TREES:\n        cmd.extend(("--ro-bind", src, src))\n    for role in OVERLAY:\n        cmd.extend(("--ro-bind", str(VERSION / role), str(ROOT / "control" / role)))\n    for node in NVIDIA_DEVICES:\n        cmd.extend(("--dev-bind", node, node))\n    defaults = {"PATH": "/usr/bin:/bin", "LC_ALL": "C", "HOME": str(ROOT),\n                "CUDA_VISIBLE_DEVICES": "", "NVIDIA_VISIBLE_DEVICES": "void",\n                "SSH_CONNECTION": os.environ.get("SSH_CONNECTION", "")}\n    for key, value in defaults.items():\n        cmd.extend(("--setenv", key, value))\n    cmd.extend(("--", PY, "-I", "-B", "-S", str(VERSION / "live_cpu_scope_241.py"), "enter", prep_sha))\n    return cmd\n\n\ndef system_layout():\n    system_file(BWRAP)\n    system_file("/usr/bin/nsenter")\n    legacy = {}\n    for path in ("/bin", "/sbin", "/lib", "/lib64"):\n        entry = Path(path).lstat()\n        if stat.S_ISLNK(entry.st_mode):\n            dest = os.readlink(path)\n            require(dest in {"/usr" + path, "usr" + path, "usr/lib", "/usr/lib", "usr/lib64", "/usr/lib64"},\n                    "system path alias outside projected /usr")\n            legacy[path] = dest\n        else:\n            require(stat.S_ISDIR(entry.st_mode) and entry.st_uid == 0, "unexpected system path " + path)\n            legacy[path] = None\n    for path in NVIDIA_DEVICES:\n        require(stat.S_ISCHR(Path(path).lstat().st_mode), "required device node missing: " + path)\n    return legacy\n\n\ndef on_host_prepare(policy, payloads, foreground_only=False):\n    preconditions(policy)\n    legacy = system_layout()\n    require(not os.path.lexists(VERSION) and not os.path.lexists(PREPARE)\n            and not os.path.lexists(READY), "scope has already been prepared")\n    files = {key: gzip.decompress(bytes.fromhex(value)) for key, value in payloads.items()}\n    require({key: sha(value) for key, value in files.items()} == policy["candidate_files"],\n            "CPU preparation bytes differ")\n    nss = host_nss_records()\n    VERSION.mkdir(mode=0o700)\n    for name, raw in nss.items():\n        write_new(VERSION / name, raw)\n    for name, raw in files.items():\n        write_new(VERSION / name, raw)\n    prep_raw = encode(policy["prepare_scope"])\n    write_new(PREPARE, prep_raw)\n    emit("CPU_LIVE_WITNESS_REQUEST", {"prepare_sha256": sha(prep_raw),\n                                     "prepare_seconds": policy["prepare_scope"]["prepare_seconds"],\n                                     "bwrap_sha256": hashlib.sha256(Path(BWRAP).read_bytes()).hexdigest(),\n                                     "deploy_inputs_sha256": policy["deploy_sha"]})\n    argv = bwrap_argv(legacy, sha(prep_raw))\n    if foreground_only:\n        return foreground(argv, policy, sha(prep_raw))\n    os.execv(BWRAP, argv)\n\n\ndef mount_operand(path):\n    with open("/proc/self/mountinfo", encoding="utf-8") as stream:\n        rows = stream.read().splitlines()\n    flags = os.O_RDONLY | os.O_CLOEXEC\n    fd = os.open(path, flags)\n    try:\n        with open(f"/proc/self/fdinfo/{fd}", encoding="utf-8") as stream:\n            mids = re.findall(r"^mnt_id:\\s+(\\d+)$", stream.read(), re.M)\n    finally:\n        os.close(fd)\n    return mount_row(rows, mids)\n\n\ndef mount_row(rows, mids):\n    require(len(mids) == 1, "mount ID missing or ambiguous")\n    matches = [line for line in rows if line.split(" ", 1)[0] == mids[0]]\n    require(len(matches) == 1, "effective mount row missing or ambiguous")\n    fields = matches[0].split()\n    require(" - " in matches[0] and len(fields) >= 10, "invalid mount row")\n    return {"id": mids[0], "mountpoint": fields[4], "effective_ro": "ro" in fields[5].split(","),\n            "raw": matches[0]}\n\n\ndef verify_mounts(proof):\n    for path in RO_TREES + tuple(str(ROOT / "control" / name) for name in OVERLAY):\n        row = proof[path]\n        require(row["effective_ro"] and row["mountpoint"] == path, "read-only mount not bound: " + path)\n    for path in (str(ROOT / "control"), str(ROOT / "records"), str(ROOT / "mx_shadow")):\n        require(not proof[path]["effective_ro"], "required dedicated mount is not writable: " + path)\n    require(proof["/"]["raw"].split(" - ", 1)[1].split()[0] == "tmpfs",\n            "root is not the isolated tmpfs")\n\n\ndef protected_absences(paths=PROTECTED_PROBES):\n    result = {}\n    for path in paths:\n        try:\n            os.lstat(path)\n        except FileNotFoundError:\n            result[path] = "ENOENT"\n        else:\n            raise ValueError("a protected probe is visible in the private scope")\n    return result\n\n\ndef projection_evidence():\n    readonly = RO_TREES + tuple(str(ROOT / "control" / name) for name in OVERLAY)\n    proof = {path: mount_operand(path) for path in readonly + ("/", str(ROOT / "control"), str(ROOT / "records"), str(ROOT / "mx_shadow"))}\n    verify_mounts(proof)\n    absences = protected_absences()\n    original = H5.stat()\n    alias = H5_LINK.stat()\n    require(H5_LINK.is_symlink() and H5_LINK.resolve(strict=True) == H5\n            and (original.st_dev, original.st_ino) == (alias.st_dev, alias.st_ino),\n            "H5 projection differs")\n    return {"mounts": proof, "protected": absences, "alias": [original.st_dev, original.st_ino]}\n\n\ndef inside_enter(prep_sha):\n    checked(PREPARE, prep_sha)\n    report = projection_evidence()\n    report["nss"] = verify_nss()\n    emit("OUTER_PROJECTION", report)\n    os.execv(PY, [PY, "-I", "-B", "-S", str(SUP), "witness", str(ROOT), "--preparation-sha256", prep_sha])\n\n\ndef inside_inspect(prep_sha):\n    checked(PREPARE, prep_sha)\n    ready = json.loads(read_exact(READY))\n    report = projection_evidence()\n    report["nss"] = verify_nss()\n    report["adjacent_stack"] = verify_adjacent_stack()\n    ns = {kind: os.readlink("/proc/self/ns/" + kind) for kind in ("pid", "mnt", "net")}\n    init = {kind: os.readlink("/proc/1/ns/" + kind) for kind in ns}\n    require(os.getuid() == UID and init == ns == ready["live_namespaces"]\n            and ns["pid"] != ready["host_pid_view"] and os.readlink("/proc/self") == str(os.getpid()),\n            "unexpected proc, uid or private namespace")\n    require(not os.path.lexists(ROOT / "control/host_proc")\n            and not os.path.lexists("/proc/" + str(ready["host_witness_pid"])), "host process view exposed")\n    observer_cgroup = Path("/proc/self/cgroup").read_text()\n    cg = Path("/proc/1/cgroup").read_text()\n    pid1_ticks = int(Path("/proc/1/stat").read_text().rsplit(") ", 1)[1].split()[19])\n    inside_boot = Path("/proc/sys/kernel/random/boot_id").read_text().strip()\n    require(cg == ready["cgroup_record"] and pid1_ticks == ready["pid1_birth"]["ticks"]\n            and inside_boot == ready["boot_id"], "private PID 1 cgroup, boot or birth differs")\n    os.environ.update(CL417_HOST_PID_VIEW=ready["host_pid_view"],\n                      CL417_HOST_WITNESS_PID=str(ready["host_witness_pid"]),\n                      CL417_HOST_WITNESS_TICKS=str(ready["host_witness_ticks"]))\n    scoped = runpy.run_path(str(ROOT / "control/shadow_proc.py"))\n    class InspectingBridge(scoped["Bridge"]):\n        def ask(self, request):\n            reply = super().ask(request)\n            if request == {"op": "hello"}:\n                self.hello = reply["peer"]\n            return reply\n    bridge = InspectingBridge(ROOT)\n    need_peer = bridge.hello\n    require(need_peer["cgroup"] == observer_cgroup and need_peer["boot"] == inside_boot\n            and need_peer["namespace"] == ns["pid"] and need_peer["nspid"][-1] == os.getpid(),\n            "broker peer does not bind to the independent observer")\n    require(bridge.host_is_current(), "restricted broker no longer ties this client to controller")\n    with runpy.run_path(str(ROOT / "control/shadow_proc.py"))["launch_gate"](ROOT):\n        gate = (ROOT / "control/launch_gate.lock").stat()\n    pid = str(os.getpid())\n    report.update(uid=UID, namespaces=ns, cgroup=cg, self_pid=pid, gate=[gate.st_dev, gate.st_ino],\n                  pid1_cgroup=cg, pid1_ticks=pid1_ticks, boot_id=inside_boot,\n                  observer_cgroup=observer_cgroup, observer_broker_peer=need_peer)\n    for role in OVERLAY:\n        report[role] = sha(read_exact(ROOT / "control" / role))\n    return report\n\n\ndef propose_site_lock(policy, ready, ready_sha, mountproof):\n    observation_mounts = {\n        "host": os.readlink("/proc/self/ns/mnt"),\n        "projected": os.readlink(f"/proc/{ready[\'host_witness_pid\']}/ns/mnt"),\n    }\n    require(len(set(observation_mounts.values())) == 2, "host and projected observer mounts coincide")\n    env = {"PATH": "/usr/bin:/bin", "LC_ALL": "C", "HOME": str(ROOT),\n           "CL417_HOST_PID_VIEW": ready["host_pid_view"],\n           "CL417_HOST_WITNESS_PID": str(ready["host_witness_pid"]),\n           "CL417_HOST_WITNESS_TICKS": str(ready["host_witness_ticks"])}\n    return {"schema": "cl417-lab-site-lock-v1", "state": "APPROVED_SHARED_241_LAB_ONLY",\n            "attempt_id": NAME, "canonical_shadow_root": str(ROOT), "run_limit_seconds": 2580,\n            "execution_environment": env, "start_sequence": policy["sequence"],\n            "bundle_file_sha256": policy["launch_bundle"],\n            "site": {"host": HOST, "address": "10.4.42.241", "account": "thsxw", "uid": UID,\n                     "namespaces": ready["live_namespaces"], "cgroup_record": ready["cgroup_record"],\n                     "observer_host_pid_ns": ready["host_pid_view"], "boot_id": ready["boot_id"],\n                     "nvidia_smi": "/usr/bin/nvidia-smi", "gpu_uuid": GPU, "gpu_bdf": BUS, "gpu_index": 1, "shadow_gpu_ordinal": 0,\n                     "observation_mount_namespaces": observation_mounts},\n            "shadow_pid_integration_r3": {"controller_ready_sha256": ready_sha,\n                                          "predecessor_exit_sha256": policy["predecessor_sha"],\n                                          "exit_grace_seconds": 119,\n                                          "role_sha256": policy["launch_roles"]},\n            "cpu_live_evidence_sha256": sha(encode(mountproof)),\n            "preparation_sha256": sha(encode(policy["prepare_scope"])),\n            "binding_deadline_monotonic_ns": ready["prepare_deadline_monotonic_ns"]}\n\n\ndef on_host_probe(policy, lock_candidate=True):\n    static = preconditions(policy)\n    data = checked(PREPARE, sha(encode(policy["prepare_scope"])))\n    for name, want in policy["candidate_files"].items():\n        checked(VERSION / name, want)\n    until = time.monotonic() + 20\n    while not os.path.lexists(READY) and time.monotonic() < until:\n        time.sleep(0.2)\n    ready_raw = read_exact(READY)\n    ready = json.loads(ready_raw)\n    require(ready["attempt_id"] == NAME and ready["boot_id"] == static["boot_id"]\n            and ready["pid1_inner"] == 1 and ready["host_projection"] == "LIMITED_PEERCRED_RPC"\n            and ready["transport_watch"] == ready["launch_interlock"] == "READY"\n            and ready["supervisor_sha256"] == policy["prepare_scope"]["role_sha256"]["control/supervise_private_scope.py"],\n            "ready identity is not bound")\n    deadline = ready["prepare_deadline_monotonic_ns"]\n    require(time.monotonic_ns() + 20_000_000_000 < deadline, "under 20 seconds left for live readback")\n    broker = runpy.run_path(str(ROOT / "control/identity_broker.py"))\n    orig = json.loads(read_exact(ROOT / "records/witness_origin.json"))["birth"]\n    controller = broker["snapshot"](ready["host_witness_pid"], ready["boot_id"], UID, owned=True)\n    pid1 = ready["pid1_birth"]\n    live = broker["snapshot"](pid1["pid"], ready["boot_id"], UID, owned=True)\n    wrapper = broker["snapshot"](live["parent"], ready["boot_id"], UID, owned=True) if live else None\n    witness = broker["snapshot"](orig[0], ready["boot_id"], UID, owned=True)\n    require(controller and live and witness and wrapper and wrapper["parent"] == controller["pid"] and live["ticks"] == pid1["ticks"]\n            and live["nspid"] == (pid1["pid"], 1) and controller["ticks"] == ready["host_witness_ticks"]\n            and witness["ticks"] == orig[1] and witness["namespace"] == orig[3]\n            and orig[2] == ready["boot_id"] and ready["host_pid_view"] == static["site_host_pid_view"]\n            and all(row["directory_uid"] == UID for row in (controller, live, witness)),\n            "witness, controller or private PID 1 birth changed")\n    argv = ["/usr/bin/nsenter", "--target", str(pid1["pid"]), "--user", "--mount", "--net", "--pid", "--root", "--wd",\n            "--preserve-credentials", PY, "-I", "-B", "-S", str(VERSION / "live_cpu_scope_241.py"), "inspect", sha(data)]\n    done = subprocess.run(argv, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=15)\n    emit("PRIVATE_SCOPE_CHECK_RAW", {"rc": done.returncode, "stdout": done.stdout, "stderr": done.stderr})\n    require(done.returncode == 0, "private projection or broker check failed")\n    report = json.loads(done.stdout)\n    verify_mounts(report["mounts"])\n    require(report["namespaces"] == ready["live_namespaces"] and report["cgroup"] == ready["cgroup_record"]\n            and set(report["protected"]) == set(PROTECTED_PROBES)\n            and set(report["protected"].values()) == {"ENOENT"} and report["alias"] ==\n            [static["fileset"][0][key] for key in ("device", "inode")],\n            "private protection evidence differs")\n    gate = (ROOT / "control/launch_gate.lock").lstat()\n    peer = (ROOT / "control/identity.sock").lstat()\n    require([gate.st_dev, gate.st_ino] == report["gate"] and stat.S_ISSOCK(peer.st_mode)\n            and stat.S_ISREG(gate.st_mode) and gate.st_nlink == 1 and gate.st_uid == peer.st_uid == UID,\n            "private lock or broker socket is not bound")\n    for role in OVERLAY:\n        require(report[role] == policy["candidate_files"][role], "overlaid launch role differs")\n    before = json.loads(checked(ROOT / "records/predecessor_exit.json", policy["predecessor_sha"]))\n    require(before["boot_id"] == ready["boot_id"] and before["state"] == "GONE"\n            and before["two_proc_directory_absences"] == [True, True]\n            and set(before["files_sha256"]) == {"shadow_predecessor/code/job/job.pid",\n                                                "shadow_predecessor/code/job/terminal.json"},\n            "synthetic predecessor differs")\n    for name, file_sha in before["files_sha256"].items():\n        checked(ROOT / name, file_sha)\n    require(not os.path.lexists("/proc/" + str(before["birth"]["pid"])), "predecessor PID is no longer absent")\n    no_launch_records()\n    now = time.monotonic_ns()\n    require(now < deadline and not os.path.lexists(ROOT / "control/launch_hold.json")\n            and not os.path.lexists(ROOT / "records/transport_lost.json"), "scope expired or held")\n    if not lock_candidate:\n        return {"boot_id": ready["boot_id"], "host_witness": witness, "controller": controller,\n                "namespace_wrapper": wrapper, "private_pid1": live, "probe": report}\n    lock = propose_site_lock(policy, ready, sha(ready_raw), report)\n    emit("LIVE_SITE_READY_FOR_GPU_SIGNOFF", {"ready_sha256": sha(ready_raw), "ready": ready,\n         "deploy_inputs_sha256": policy["deploy_sha"], "predecessor_exit_sha256": policy["predecessor_sha"],\n         "candidate_site_lock_sha256": sha(encode(lock)), "candidate_site_lock": lock,\n         "remaining_seconds": (deadline - now) // 10**9, "host_witness": witness,\n         "controller": controller, "private_pid1": live, "gate": report["gate"],\n         "broker_socket": [peer.st_dev, peer.st_ino], "authorization": "PENDING_USER"})\n\n\ndef main():\n    command = argparse.ArgumentParser()\n    command.add_argument("mode", choices=("enter", "inspect"))\n    command.add_argument("prepare_sha256")\n    args = command.parse_args()\n    if args.mode == "enter":\n        inside_enter(args.prepare_sha256)\n    else:\n        print(json.dumps(read_proc_cpu_evidence(args.prepare_sha256), sort_keys=True))\n\n\n\n\noriginal_inspect = inside_inspect\n"""Shared real-entry adapter for foreground CPU acceptance and later live preparation."""\nimport copy\nimport errno\n\n\ndef bind_policy(base):\n    policy = copy.deepcopy(base["policy"])\n    raw = read_exact(ROOT / "records/cpu_static_stage.json")\n    actual = json.loads(raw)\n    require(actual["inventory"] == base["static_inventory"] and actual["root"] == str(ROOT)\n            and actual["state"] == "CPU_STATIC_STAGED" and actual["uid"] == UID,\n            "static role inventory or identity differs")\n    h5 = H5.stat()\n    obs = actual["fileset"][0]\n    require((h5.st_dev, h5.st_ino, h5.st_size, h5.st_mtime_ns) ==\n            (obs["device"], obs["inode"], obs["size"], obs["mtime_ns"]), "H5 readback differs")\n    deploy = copy.deepcopy(base["deployment"])\n    deploy["input_roots"][0]["mtime_seconds"] = h5.st_mtime_ns // 10**9\n    wanted = sha(encode(deploy))\n    require(actual["deploy_inputs_sha256"] == wanted, "deployment SHA cannot be reconstructed")\n    policy.update(deploy_sha=wanted, static_receipt_sha256=sha(raw),\n                  predecessor_sha=actual["predecessor_exit_sha256"])\n    policy["launch_bundle"]["control/deploy_inputs.json"] = wanted\n    return policy\n\n\ndef read_proc_cpu_evidence(prep_sha):\n    # The actual restricted process resolves /proc through the opened directory FD.\n    report = original_inspect(prep_sha)\n    active = mount_operand("/proc")\n    fs_type = active["raw"].split(" - ", 1)[1].split()[0]\n    ready = json.loads(read_exact(READY))\n    first_pid = ready["pid1_birth"]["pid"]\n    uid_map = Path("/proc/self/uid_map").read_text().split()\n    require(active["mountpoint"] == "/proc" and fs_type == "proc"\n            and uid_map == [str(UID), str(UID), "1"]\n            and not os.path.lexists("/proc/" + str(first_pid)),\n            "effective private proc or UID mapping differs")\n    # Check absence of an alternate proc filesystem from the mount table without listing process dirs.\n    rows = Path("/proc/self/mountinfo").read_text().splitlines()\n    alternatives = [row for row in rows if " - proc " in row and row.split()[4] != "/proc"]\n    require(not alternatives, "additional proc projection exists")\n    report.update(active_proc=active, uid_map=uid_map, inner_pid=os.getpid(),\n                  pid1_host_hidden=True, alternate_proc_mounts=alternatives)\n    return report\n\n\ndef foreground(proxy, policy, prep_sha):\n    started = time.monotonic()\n    child = subprocess.Popen(proxy, stdin=subprocess.DEVNULL)\n    pulse = time.monotonic() + 14\n    result = None\n    error = None\n    try:\n        while not os.path.lexists(READY) and child.poll() is None and time.monotonic() < pulse:\n            time.sleep(0.1)\n        if not os.path.lexists(READY):\n            raise ValueError("no private PID 1 ready receipt before bound foreground deadline")\n        result = on_host_probe(policy, lock_candidate=False)\n    except (ValueError, OSError, subprocess.SubprocessError, KeyError) as exc:\n        error = repr(exc)\n    finally:\n        if child.poll() is None and os.path.lexists(ROOT / "control/launch_gate.lock"):\n            stop = subprocess.run([PY, "-I", "-B", "-S", str(SUP), "request-stop", str(ROOT),\n                                   "--preparation-sha256", prep_sha], stdin=subprocess.DEVNULL,\n                                  capture_output=True, text=True, timeout=5)\n            emit("FOREGROUND_REQUEST_STOP", {"rc": stop.returncode, "stdout": stop.stdout, "stderr": stop.stderr})\n            if stop.returncode != 0 and error is None:\n                error = "bound foreground stop was refused"\n        try:\n            rc = child.wait(timeout=22)\n        except subprocess.TimeoutExpired:\n            rc = None\n    for name in ("controller.stdout", "controller_terminal.json"):\n        path = ROOT / "records" / name\n        if os.path.lexists(path):\n            emit("FOREGROUND_CONTROLLER_READBACK", {"file": name, "text": read_exact(path, 65536).decode()})\n    if result is not None:\n        absent = {}\n        for key in ("host_witness", "controller", "namespace_wrapper", "private_pid1"):\n            pid = result[key]["pid"]\n            path = "/proc/" + str(pid)\n            a = not os.path.lexists(path)\n            time.sleep(0.05)\n            b = not os.path.lexists(path)\n            absent[key] = {"pid": pid, "ticks": result[key]["ticks"], "absent_two_reads": [a, b]}\n        emit("FOREGROUND_INDEPENDENT_EXIT", absent)\n        term = ROOT / "records/controller_terminal.json"\n        terminal = json.loads(read_exact(term)) if os.path.lexists(term) else None\n        same_boot = Path("/proc/sys/kernel/random/boot_id").read_text().strip() == result["boot_id"]\n        if not (all(v["absent_two_reads"] == [True, True] for v in absent.values())\n                and terminal and terminal["scope_wrapper_rc"] == 0 and terminal["attempt_handoff"] is False\n                and same_boot):\n            error = error or "owned foreground process exits not fully established"\n    no_launch_records()\n    outcome = "PASS" if result is not None and rc == 0 and error is None else "FAILED"\n    emit("FOREGROUND_CPU_DISPOSITION", {"state": outcome, "error": error, "wrapper_rc": rc,\n                                      "elapsed_s": time.monotonic() - started})\n    if outcome != "PASS":\n        raise SystemExit(2)\n\n"""Use exact shadow-only passwd/group records derived from the real SSH account."""\n\nSIMPLE = r"[A-Za-z0-9_][A-Za-z0-9_.-]*"\n\n\ndef nss_records(name, uid, gid, group, root):\n    import re\n    if name != "thsxw" or uid != 1000090 or type(gid) is not int or gid <= 0 or not re.fullmatch(SIMPLE, group):\n        raise ValueError("host NSS identity does not match the authorized SSH account")\n    return {\n        "passwd": f"{name}:x:{uid}:{gid}:CL417 shadow:{root}:/bin/bash\\n".encode(),\n        "group": f"{group}:x:{gid}:{name}\\n".encode(),\n        "nsswitch.conf": b"passwd: files\\ngroup: files\\nshadow: files\\nhosts: files dns\\n",\n    }\n\n\ndef host_nss_records():\n    import grp\n    import pwd\n    uid, gid = os.geteuid(), os.getegid()\n    entry, group = pwd.getpwuid(uid), grp.getgrgid(gid)\n    require(entry.pw_uid == os.getuid() and entry.pw_uid == uid and entry.pw_gid == gid and group.gr_gid == gid,\n            "host SSH real/effective NSS binding differs")\n    return nss_records(entry.pw_name, uid, gid, group.gr_name, ROOT)\n\n\ndef verify_nss():\n    import grp\n    import pwd\n    uid, gid = os.geteuid(), os.getegid()\n    entry, group = pwd.getpwuid(uid), grp.getgrgid(gid)\n    wanted = nss_records(entry.pw_name, uid, gid, group.gr_name, ROOT)\n    require(entry.pw_uid == os.getuid() == uid and entry.pw_gid == gid\n            and entry.pw_dir == str(ROOT) and group.gr_gid == gid, "private NSS account and birth differ")\n    fingerprints = {}\n    for filename, raw in wanted.items():\n        mounted = Path("/etc") / filename\n        require(mounted.read_bytes() == raw and mount_operand(mounted)["effective_ro"],\n                "NSS projection not exactly bound and readonly")\n        fingerprints[filename] = sha(raw)\n    return {"username": entry.pw_name, "uid": uid, "gid": gid, "group": group.gr_name,\n            "home": entry.pw_dir, "etc": fingerprints}\n\n\n\ndef verify_adjacent_stack():\n    base = ROOT / "staged/deploy/job/job_payload.json"\n    payload = json.loads(read_exact(base, 1 << 20))\n    common = payload["common"]\n    require(common["unitraj_root"] == SOURCE and common["interpreter_path"] == PY\n            and os.path.realpath(sys.executable) == os.path.realpath(PY),\n            "private interpreter or candidate root differs")\n    site = common["site_pth_bindings"]\n    purelib = Path(site["purelib"])\n    require(purelib.is_relative_to(Path(ENV_ROOT)), "site hooks outside approved environment")\n    hooks = {}\n    for name, want in site["files"].items():\n        require(Path(name).name == name, "non-local site hook")\n        raw = (purelib / name).read_bytes()\n        require(len(raw) <= 1048576 and sha(raw) == want\n                and mount_operand(purelib / name)["effective_ro"], "bound site hook differs: " + name)\n        hooks[name] = want\n    verified = {}\n    for relative, want in common["bound_source_sha256"].items():\n        relative_path = PurePosixPath(relative)\n        target = Path(SOURCE) / relative\n        require(not relative_path.is_absolute() and ".." not in relative_path.parts\n                and target.resolve(strict=True) == target, "source code path outside projection")\n        with target.open("rb") as handle:\n            raw = handle.read(1048577)\n        require(len(raw) <= 1048576 and sha(raw) == want and mount_operand(target)["effective_ro"],\n                "bound readonly source differs: " + relative)\n        verified[relative] = want\n    for name, want in (("bash", "/bin/bash"), ("nvidia-smi", "/usr/bin/nvidia-smi"),\n                       ("hostname", "/usr/bin/hostname"), ("nsenter", "/usr/bin/nsenter")):\n        import shutil\n        found = shutil.which(name, path="/usr/bin:/bin")\n        require(found and os.path.realpath(found) == os.path.realpath(want), "private executable missing: " + name)\n    # The first external command on the host separately requires physical index 1.\n    program = ["/usr/bin/nvidia-smi", "--query-gpu=index,pci.bus_id,uuid", "--format=csv,noheader"]\n    evidence = {}\n    for label, query in (("projected_view", program), ("by_uuid", program + ["-i", GPU])):\n        response = subprocess.run(query, capture_output=True, text=True, timeout=5, check=False)\n        evidence[label] = {"rc": response.returncode, "stdout": response.stdout, "stderr": response.stderr}\n    require(all(row["rc"] == 0 and row["stdout"].strip() == f"0, {BUS}, {GPU}" and not row["stderr"]\n                for row in evidence.values()), "private NVML identity differs: " + json.dumps(evidence, sort_keys=True))\n    require(payload["gpu_target"]["index"] == 0 and payload["gpu_target"]["visible"] == "0"\n            and payload["gpu_target"]["uuid"] == GPU and payload["gpu_target"]["bus_id"] == BUS\n            and payload["runs"][0]["env"]["CUDA_VISIBLE_DEVICES"] == "0",\n            "shadow payload does not bind the projected GPU")\n    return {"interpreter": PY, "site_pth": hooks, "candidate_sources": verified,\n            "host_precheck_index": 1, "shadow_ordinal": 0, "private_nvml_raw": evidence}\n\n\nif __name__ == \'__main__\':\n    main()\n'
if __name__ == '__main__':
    on_host_probe(bind_policy(BASE_POLICY))
CL417_CPU_LIVE_PY
