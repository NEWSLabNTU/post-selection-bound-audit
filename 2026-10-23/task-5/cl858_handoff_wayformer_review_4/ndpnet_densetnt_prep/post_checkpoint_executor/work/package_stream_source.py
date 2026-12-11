from pathlib import Path
w=Path(__file__).parent
s=(w/'build_native.py').read_text()
s=s.replace('import datetime, gzip, hashlib, json, struct, sys','import datetime, gzip, hashlib, io, json, struct, sys, tarfile, builtins\ndef print(*a,**k):builtins.print(*a,file=sys.stderr,**k)')
s=s.replace("ROOT/'access.jsonl'","ROOT/'access_stream.jsonl'")
s=s.replace("out=ROOT/'native_v1';out.mkdir();(out/'payloads').mkdir()", "out=ROOT/'native_v1'\n    reference={r['window_id']:r for r in rows(out/'windows.jsonl')}\n    archive=tarfile.open(fileobj=sys.stdout.buffer,mode='w|')\n    total_bytes=0\n    def put(name,data):\n        info=tarfile.TarInfo('native_v1/'+name);info.size=len(data);info.mode=0o600\n        archive.addfile(info,io.BytesIO(data))")
s=s.replace("with (out/name).open('xb') as dest:dest.write(gzip.compress(native,compresslevel=1,mtime=0))", "assert hashlib.sha256(native).hexdigest()==reference[sid]['payload_sha256'],(sid,'rebuild differs from original')\n                    compressed=gzip.compress(native,compresslevel=1,mtime=0);put(name,compressed);total_bytes+=len(compressed)")
s=s.replace("with (out/'windows.jsonl').open('x') as f:\n            for sid in wanted:f.write(json.dumps(found[sid],separators=(',',':'))+'\\n')", "put('windows.jsonl',(''.join(json.dumps(found[sid],separators=(',',':'))+'\\n' for sid in wanted)).encode())")
s=s.replace("bytes=sum(p.stat().st_size for p in (out/'payloads').iterdir())",'bytes=total_bytes,rebuild_payload_hash_matches=len(found)')
s=s.replace("(out/'summary.json').write_text(json.dumps(result,indent=2));print('RESULT',json.dumps(result),flush=True)","put('summary.json',json.dumps(result,indent=2).encode());archive.close();print('RESULT',json.dumps(result),flush=True)")
(w/'build_stream.py').write_text(s)
