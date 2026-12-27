nvidia-smi >&2
# CL1017-06, read-only on 133: the 06 main-ledger rows of the 95 first-hour windows, gzip on stdout; nothing written.
set -eu
W=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
L="$W/ledger_densetnt_20261006/predictions.sqlite"
echo "NOW $(date -Is)" >&2
ls -l --time-style=full-iso "$L" >&2
PYTHONPATH="$W/runtime/dense06_np1264" CUDA_VISIBLE_DEVICES= nice -n 19 "$W/venv/bin/python" -B - 1>&2 <<'PY'
import sys, numpy, torch
print('VERSIONS_133 python', sys.version.split()[0], 'numpy', numpy.__version__, numpy.__file__, 'torch', torch.__version__, 'cuda', torch.version.cuda, 'cudnn', torch.backends.cudnn.version())
PY
CUDA_VISIBLE_DEVICES= nice -n 19 "$W/venv/bin/python" -B - "$L" <<'PY'
import gzip, hashlib, json, sqlite3, struct, sys
wins = ["db3c0d561501dfd7", "84100db1b19f7ad0", "aa4a663f58a1fc8a", "e177ee8af240a3d2", "6fdedb81d4cfd4b8", "bc5184153c9b8154", "dc8a47dae4d49219", "31814500da0541bf", "433546ecea89b376", "2ec13afe79c5ead8", "e087f8c7979e737f", "e2231717633fd3f7", "c2713a2adebc567d", "259c1102b32dd9cf", "9d7df3a74a97bf46", "cf2f0824181b55a3", "956403380d72df50", "8646bfb172c01ac0", "54776d0f36728ab5", "3bf72128fbb84434", "3134e4abf6a4df23", "318e253851a2ce36", "b6a3c14b84192932", "dc679d7f6630fa09", "838ba39559925b34", "224ee7e331ff2174", "e2123685b712e696", "9395d2b12b5855d3", "ab6a4946363bbfa8", "6d94cddb6f836b2f", "c658959fde68d446", "9890d19f87cc76c8", "6bafcf40ba086a6", "6e019ab6803a52f7", "18eb805b2d05b4d0", "1541ecfe3fcaaa94", "fc4aeeb2f3e5f515", "3759ca31be62552f", "c515c71abfe3de14", "edbc994f362b7b19", "6b8e43443e7ee9ff", "f3478853a9e09f39", "22d8cb9425f91832", "a64ef0189aebbe85", "a7863b7adb6d1122", "5c1bf18d9b8f9737", "4c938d3f244e11ad", "621992aaa5ef9ed7", "4a4c21232c2492ad", "dd94c909308d6382", "889d2da30b446178", "708692444f1111f8", "ad6744a204e700bd", "85426f5ccd460de0", "fbbf09d4f1ce3992", "5d23553f6ee22f1e", "dff2f3700fd0cf79", "83f3cff3befc811b", "470d6626fbba2e91", "5739ecf1cf21def6", "755e70c693142f60", "49fe54ed639c7e81", "d60834001a0beb68", "f2d17088c55320dc", "77bc81816f9caf81", "877e98de9abd9745", "f98fabc384c464f4", "b0321db81337660e", "5e89c643cdf710bb", "32d73958397e64df", "141570c7d4f27a80", "8aa641c345266d0f", "b22b9a552aa23ee6", "148dd8ce2448e807", "53d9b35dbd0a7c58", "ba98bc8d4e61e2b0", "cbd09d48fa188b75", "b94d3a96e7e1939", "287af9336ca7821d", "2fa16dbd3868768f", "61785fea0314f129", "ea9a4fc3212a6349", "a546edf687d7b435", "4f52b97ba30d8905", "e862acb22da76e52", "6559e0f222da5662", "d4253a4ef84cbc61", "f3011e3d467f5309", "5d904a2c3bca0454", "568e2137bf88019c", "da48efa439080fc1", "75c6952d0332413d", "67ca85890e486d02", "5b6e16614f5c47b5", "8e8052b4f96b2199"]
db = sqlite3.connect(f'file:{sys.argv[1]}?mode=ro&immutable=1', uri=True)
cols = 'model,seed,checkpoint_sha256,window_id,sdc_id,anchor,action,consumed_ids,outgoing,incoming,top_index,xy60,scores'
h, n, per = hashlib.sha256(), 0, {}
out = gzip.GzipFile(fileobj=sys.stdout.buffer, mode='wb', compresslevel=1, mtime=0)
for w in wins:
    k = 0
    for row in db.execute(f'SELECT {cols} FROM predictions WHERE window_id=? ORDER BY action', (w,)):
        head = json.dumps(list(row[:11])).encode()
        rec = struct.pack('<III', len(head), len(row[11]), len(row[12])) + head + row[11] + row[12]
        out.write(rec); h.update(rec); n += 1; k += 1
    per[w] = k
out.close(); sys.stdout.buffer.flush()
print('ROWS', n, 'STREAM_SHA256', h.hexdigest(), 'WINDOWS', len(per), 'ZERO_ROW_WINDOWS', sum(v == 0 for v in per.values()), file=sys.stderr, flush=True)
PY
echo "END $(date -Is)" >&2
