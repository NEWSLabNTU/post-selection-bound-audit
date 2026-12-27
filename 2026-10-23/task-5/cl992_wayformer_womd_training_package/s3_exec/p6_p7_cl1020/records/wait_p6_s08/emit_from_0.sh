set -eu
nice -n 19 /usr/bin/python3 -I -S -B - <<'PY'
MANIFEST_JSON = '{\n "files": [\n  {\n   "bytes": 182659484,\n   "name": "checkpoint/epoch=150-bf41ce3af9768476e.ckpt",\n   "sha256": "92814961b533ec65df92cd84da8fca6e0bba7d0e30f8555998249aa5ab9d84f1",\n   "source": "/tmp3/thsxw_wf/womd_v1/train/womd-s20261008-v1/checkpoints/epoch=150-bf41ce3af9768476e.ckpt"\n  },\n  {\n   "name": "configs/womd-s20261008-v1-application-corrected.json",\n   "sha256": "c6b369b613ac4ad82cb5373315a0139184f34aa1e8e21e5adf226a3933cacfcd",\n   "source": "/tmp3/thsxw_wf/womd_v1/configs/womd-s20261008-v1-application-corrected.json"\n  },\n  {\n   "name": "configs/application_womd-s20261008-v1.json",\n   "sha256": "2482b63f6d6cd192efde198e3536c674b625202bf859b4a3927a5b34b88f71dd",\n   "source": "/tmp3/thsxw_wf/womd_v1/configs/application_womd-s20261008-v1.json"\n  },\n  {\n   "name": "source/unitraj/configs/config.yaml",\n   "sha256": "d26a1f3fa61130ccc8af1c6e69730dea730ad329347257bc06dc4325cbbb6b2b",\n   "source": "/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch/unitraj/configs/config.yaml"\n  },\n  {\n   "name": "source/unitraj/configs/method/wayformer.yaml",\n   "sha256": "eecbb0074d3f350124cc1a65ef099a9e240811d51b2cde0ca6538dd49d214392",\n   "source": "/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch/unitraj/configs/method/wayformer.yaml"\n  },\n  {\n   "name": "source/unitraj/datasets/__init__.py",\n   "sha256": "0e80f3215659857ea89608bbacfd5a1917e890d8a0bd28997efea3eaac065485",\n   "source": "/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch/unitraj/datasets/__init__.py"\n  },\n  {\n   "name": "source/unitraj/datasets/base_dataset.py",\n   "sha256": "c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3",\n   "source": "/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch/unitraj/datasets/base_dataset.py"\n  },\n  {\n   "name": "source/unitraj/datasets/common_utils.py",\n   "sha256": "f26f3866d4058beea7f5f139db572ca0cfdda748b6950f6ae546852876ff1e7a",\n   "source": "/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch/unitraj/datasets/common_utils.py"\n  },\n  {\n   "name": "source/unitraj/datasets/types.py",\n   "sha256": "ba69838632f0068e486619a5f692c7cf04c2ae57b5d4d17261163fed2a36d850",\n   "source": "/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch/unitraj/datasets/types.py"\n  },\n  {\n   "name": "source/unitraj/datasets/wayformer_dataset.py",\n   "sha256": "d2bb739f1d9f9a3cb99b9590639816bc785ce0f294eb5e41ab52c192a7a34490",\n   "source": "/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch/unitraj/datasets/wayformer_dataset.py"\n  },\n  {\n   "name": "source/unitraj/models/__init__.py",\n   "sha256": "b9f44e55ab7cf669c2e82d8c6d28092249593f34503b45c56cb9b4eeacb7e120",\n   "source": "/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch/unitraj/models/__init__.py"\n  },\n  {\n   "name": "source/unitraj/models/base_model/__init__.py",\n   "sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",\n   "source": "/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch/unitraj/models/base_model/__init__.py"\n  },\n  {\n   "name": "source/unitraj/models/base_model/base_model.py",\n   "sha256": "86ff41e6f2826fa075c4543ca590658ca7c0792dd1d7b20f5e3424c15fde2e65",\n   "source": "/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch/unitraj/models/base_model/base_model.py"\n  },\n  {\n   "name": "source/unitraj/models/wayformer/__init__.py",\n   "sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",\n   "source": "/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch/unitraj/models/wayformer/__init__.py"\n  },\n  {\n   "name": "source/unitraj/models/wayformer/wayformer.py",\n   "sha256": "98c0ea8b7ce3e047e4cc6bfe225947e2e435fa9a3dbc4886e03eb0cdaf46f873",\n   "source": "/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch/unitraj/models/wayformer/wayformer.py"\n  },\n  {\n   "name": "source/unitraj/models/wayformer/wayformer_utils.py",\n   "sha256": "c77e50ce7bda331ba3182fad81bd94d1488426a10adea5110db844508d41f369",\n   "source": "/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch/unitraj/models/wayformer/wayformer_utils.py"\n  },\n  {\n   "name": "source/unitraj/train.py",\n   "sha256": "0deb418f88847c1cddd04e630124f66c94b258787a1009842f6a2ff8d2fa03e3",\n   "source": "/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch/unitraj/train.py"\n  },\n  {\n   "name": "source/unitraj/utils/__init__.py",\n   "sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",\n   "source": "/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch/unitraj/utils/__init__.py"\n  },\n  {\n   "name": "source/unitraj/utils/utils.py",\n   "sha256": "a1e36373ad8509ecbf40999323375c9ecc7017962d60b7f7fd197a3d0ad0523a",\n   "source": "/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch/unitraj/utils/utils.py"\n  },\n  {\n   "name": "source/unitraj/utils/visualization.py",\n   "sha256": "55b79348239c39584f79ebde3be220ab4757c659ffe7ec919da517e94c97fe80",\n   "source": "/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch/unitraj/utils/visualization.py"\n  },\n  {\n   "name": "entry/entry_budget.py",\n   "sha256": "98c38758bfe7d89b1011e315d9ae58feb5eb9b10c823a6e8048a72b4bac19219",\n   "source": "/home/thsxw/wf_train/entry/entry_budget.py"\n  },\n  {\n   "name": "entry/entry_checkpoint.py",\n   "sha256": "c9ab6d4a26f023afb3ddd7f59bc6f078eb9613efb12c69ed9aea8e1036bfe400",\n   "source": "/home/thsxw/wf_train/entry/entry_checkpoint.py"\n  },\n  {\n   "name": "entry/entry_config.py",\n   "sha256": "2a4229aaecd4ea45e589da8f7dfd71723144dd6d1a1c659b8aa6b68c54d61835",\n   "source": "/home/thsxw/wf_train/entry/entry_config.py"\n  },\n  {\n   "name": "entry/entry_determinism.py",\n   "sha256": "54e99293bec350ea6803cebbb2dce0008cc7d7240e23239bfea3c4c5a93eae4f",\n   "source": "/home/thsxw/wf_train/entry/entry_determinism.py"\n  },\n  {\n   "name": "entry/entry_env.py",\n   "sha256": "9f2eff168408ab4be7d8c76fc34fa4ae418d4111f2946de1a64ff5c5f686c5e9",\n   "source": "/home/thsxw/wf_train/entry/entry_env.py"\n  },\n  {\n   "name": "entry/entry_launcher.py",\n   "sha256": "efbefcc96cc3aa4ac6a0834f7d5eca55dd4a7da724d95f37bcd3b7636a403884",\n   "source": "/home/thsxw/wf_train/entry/entry_launcher.py"\n  },\n  {\n   "name": "entry/entry_ledger.py",\n   "sha256": "829c778746aaa1b54842d6d4d29cb3165316c2b8a4ba81778ccd553c57c52988",\n   "source": "/home/thsxw/wf_train/entry/entry_ledger.py"\n  },\n  {\n   "name": "entry/entry_lr_adapter.py",\n   "sha256": "eff4a9e86df9388795025dac05560312797f2cf0de7dfcf99b7d625f79c61ba0",\n   "source": "/home/thsxw/wf_train/entry/entry_lr_adapter.py"\n  },\n  {\n   "name": "entry/entry_samples.py",\n   "sha256": "3b6f8a8be796f92ccdb57363304297701caf8f6413ec1d8394a13daf80a788cd",\n   "source": "/home/thsxw/wf_train/entry/entry_samples.py"\n  },\n  {\n   "name": "entry/entry_stop.py",\n   "sha256": "6dece0b72b716d36dfab7578ee7e75ed32adfe1fff16b031f84888f02fe303c9",\n   "source": "/home/thsxw/wf_train/entry/entry_stop.py"\n  },\n  {\n   "name": "entry/entry_verification.py",\n   "sha256": "69327cf2c473ca2aba8fdcc0f1451dc16e9e2c71a16e7a735abe55c7ab3bc3be",\n   "source": "/home/thsxw/wf_train/entry/entry_verification.py"\n  },\n  {\n   "name": "entry/lineage_check.py",\n   "sha256": "0143da89810f0b29b5606c746b82535e88f6ce921056fe651281869ba1f9c7b0",\n   "source": "/home/thsxw/wf_train/entry/lineage_check.py"\n  },\n  {\n   "name": "entry/train_entry.py",\n   "sha256": "84f288925bb5565264219f56bbede594c452479e16afd097768961cbc20a8955",\n   "source": "/home/thsxw/wf_train/entry/train_entry.py"\n  }\n ],\n "seed": 20261008\n}'
__name__='resume'
"""P6 step 1 (runs on 142, read-only): check every listed file against its bound digest, then write one tar to stdout.
Nothing is written on the host.  Messages go to stderr.  Nothing is sent unless every digest matches.
usage: python3 -I -S -B emit.py   (the manifest JSON is the variable MANIFEST_JSON put in front by make_p6.py)"""
import hashlib
import io
import json
import os
import stat
import sys
import tarfile


def emit(manifest, out, log):
    held, bad = [], []
    for row in manifest['files']:
        path = row['source']
        if os.path.realpath(path) != path or not stat.S_ISREG(os.lstat(path).st_mode):
            bad.append((path, 'not a regular file at its own path'))
            continue
        with open(path, 'rb') as handle:
            data = handle.read()
        got = hashlib.sha256(data).hexdigest()
        if got != row['sha256']:
            bad.append((path, 'digest ' + got))
        if row.get('bytes') is not None and len(data) != row['bytes']:
            bad.append((path, 'size %d' % len(data)))
        held.append((row['name'], data))
    if bad:
        for item in bad:
            log.write('REFUSED %s: %s\n' % item)
        log.write('NOTHING_SENT\n')
        return 3
    with tarfile.open(fileobj=out, mode='w|', format=tarfile.USTAR_FORMAT) as tar:
        for name, data in held:
            info = tarfile.TarInfo(name)
            info.size, info.mode = len(data), 0o444
            tar.addfile(info, io.BytesIO(data))
    out.flush()
    log.write('EMITTED files=%d bytes=%d\n' % (len(held), sum(len(d) for _, d in held)))
    return 0


if __name__ == '__main__':
    sys.exit(emit(json.loads(MANIFEST_JSON), sys.stdout.buffer, sys.stderr))  # noqa: F821

buf=io.BytesIO()
if emit(json.loads(MANIFEST_JSON),buf,sys.stderr): sys.exit(3)
raw=buf.getvalue()
offset=0
if offset>len(raw) or hashlib.sha256(raw[:offset]).hexdigest()!='e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855': sys.exit("REFUSED prefix")
print("TAR",len(raw),hashlib.sha256(raw).hexdigest(),file=sys.stderr,flush=True)
sys.stdout.buffer.write(raw[offset:])

PY
