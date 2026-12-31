#!/bin/bash
nvidia-smi --query-gpu=index --format=csv,noheader </dev/null >/dev/null 2>&1 || { printf '%s\n' HOLD; exit 75; }
set -euo pipefail
umask 077
ulimit -c 0
exec 2>/dev/null
trap 'printf "%s\n" HOLD' EXIT
cd /home/thsxw/WF_W06_30H
[[ "$(hostname)" == newslab-server-241 && "$(id -u)" == 1000090 && "$(id -un)" == thsxw && "$(pwd -P)" == "$PWD" ]]
py='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
printf '%s  %s\n' '181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8' "$py" | sha256sum --status --strict -c -
# Only public software is above the final LF. exec transfers the remaining input to the holder.
exec env -u LD_PRELOAD -u LD_LIBRARY_PATH -u BASH_ENV -u ENV CUDA_VISIBLE_DEVICES="" OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 "$py" -IB -X utf8 -c '
import hashlib,json,sys
from pathlib import Path
try:
    loader_bytes=bytes.fromhex("222222496d706f7274207468652065786163742041504920696e20746865206f726967696e616c2069736f6c617465642070726f6365737320776974686f7574206c6f63616c207061746820736561726368696e672e2222220a696d706f7274207379732c686173686c69622c74797065732c7a697066696c652c696f0a0a646566206c6f61642862756e646c652c6578706563746564293a0a20202020696620747970652862756e646c6529206973206e6f74206279746573206f7220686173686c69622e7368613235362862756e646c65292e6865786469676573742829213d65787065637465643a72616973652056616c75654572726f72282762756e646c6527290a202020206966206e6f74207379732e666c6167732e69736f6c61746564206f72206e6f74207379732e646f6e745f77726974655f62797465636f6465206f72207379732e666c6167732e6f7074696d697a653a72616973652056616c75654572726f72282772756e74696d6527290a202020206e616d65733d2827616e63686f725f6b272c27636f6e74726163745f68272c276f726465725f68272c27686f6c6465725f6b272c2761646d697373696f6e5f6b27290a20202020696620616e79286e20696e207379732e6d6f64756c657320666f72206e20696e206e616d6573293a72616973652056616c75654572726f7228276f6363757069656427290a2020202077697468207a697066696c652e5a697046696c6528696f2e4279746573494f2862756e646c652929206173207a3a0a20202020202020206966206c656e287a2e6e616d656c697374282929213d6c656e28736574287a2e6e616d656c697374282929293a72616973652056616c75654572726f7228276475706c696361746527290a2020202020202020666f72206e20696e206e616d65733a0a2020202020202020202020206d3d74797065732e4d6f64756c6554797065286e290a2020202020202020202020207379732e6d6f64756c65735b6e5d3d6d0a2020202020202020202020206578656328636f6d70696c65287a2e72656164286e2b272e707927292c6e2c2765786563272c646f6e745f696e68657269743d54727565292c76617273286d29290a2020202072657475726e207379732e6d6f64756c65735b2761646d697373696f6e5f6b275d0a")
    if hashlib.sha256(loader_bytes).hexdigest()!="89fe7038b7cb55cf1a814db2e2342f0a21cd79be00aca73f696c2416636da400":
        raise ValueError("loader")
    pin="e64a1dc079263ca42e267c7dff48e9d0326511687cc2b994e7606aa83fd585e4"
    boot={}
    exec(compile(loader_bytes,"boot_k.py","exec",dont_inherit=True),boot)
    api=boot["load"](Path("batch_m.pyz").read_bytes(),pin)
    api.h.host()
    api.h.roots()
    raw=sys.stdin.buffer.read()
    a=json.loads(raw)
    api.h.need(api.encode(a)==raw)
    api.h.keys(a,"batch_pin unavailable_pin verified_disposition deadline checks gates seals start until controls approved_sha256".split())
    src=api.sources(leader="06",deadline=a["deadline"],batch_pin=a["batch_pin"],
                    unavailable_pin=a["unavailable_pin"],verified_disposition=a["verified_disposition"])
    kb,custody=api.candidate("06",evidence=src,checks=a["checks"],gates=a["gates"],
                             seals=a["seals"],mode="LEDGER",first=None)
    order,proposed=api.wf.order_candidate("06",custody=custody,start=a["start"],
                                          until=a["until"],controls=a["controls"])
    api.h.need(proposed==a["approved_sha256"])
    state=api.stage("06",keeper_bytes=kb,order_bytes=order,
                    approved_sha256=a["approved_sha256"],software_pin=pin)
    api.h.need(state=="CONTROL_READY")
except BaseException:
    print("HOLD",flush=True)
    sys.exit(75)
print("CONTROL_READY",flush=True)
'
{"approved_sha256":"c6ec40d18442af6f75b64ec0cac7f5b90c61b0ab7fbc2bf03c3ba6a03b624cd1","batch_pin":"3725ca0dcaab9115b2dac2843d68c659f65325b12920b94dcb58285717090517","checks":{"construction":"11694c15418cbeece5a94e9861362fbcc7ec11d0fe375b0ff39e57d2c6e47c32","custody":"3725ca0dcaab9115b2dac2843d68c659f65325b12920b94dcb58285717090517","eligibility":"da9494838faaaa27eb73d33c9f052592c3be93ec6e0851c0951751cebb6c2b5f","freeze":"f0e9a6d0a5635ef52cf77cd051eddc09f6a50d9e6ed330cd39f0814a0bec6ed5","independent":"65b7112a6727a4b94e31713c45d11fe128e5d452547c161c1b808fff046b1b01","ordered":"7744ba0b0c8a9cba2000256329e4258cc473dfe29fec96a1c1d40b6b6a5f480a","resources":"1ce902c9370ff91c6cf773c275a002550da5014b0126483478660980907f67ae"},"controls":{"downstream_release":false,"exclusive":true,"offline":true,"once":true,"original":true,"unrevoked":true,"unused":true},"deadline":1798725600000000000,"gates":{"06":{"pass":true,"receipt":"da9494838faaaa27eb73d33c9f052592c3be93ec6e0851c0951751cebb6c2b5f"},"07":{"pass":true,"receipt":"da9494838faaaa27eb73d33c9f052592c3be93ec6e0851c0951751cebb6c2b5f"},"08":{"pass":true,"receipt":"da9494838faaaa27eb73d33c9f052592c3be93ec6e0851c0951751cebb6c2b5f"}},"seals":{"N1_a0":"174bb0c4c1239fb485e5a7071f6534c1a6ceb4f07b1b9674af607430a3f28310","N1b_a0":"f1ac548505d3035bd47fd6621ab7b20a0a91c8cbbe720af69e739ddcb9a4beb1","N2_a0":"9185d5f6fb14777592a378bb3afc361008dd3cfa28c423b3c7a662ef26ce559b","N2_a1":"fe49b93c20593c907e8de5a8a37d3f2c82882ac6b1d8bc01609a7e9f53e56bb6"},"start":1798663140000000000,"unavailable_pin":"e8792d59a2d98b3e68643f82fcc35875b010b206879785fa55de9dab5e996623","until":1798670340000000000,"verified_disposition":"NO_USABLE_INDEPENDENT_SOURCE"}
