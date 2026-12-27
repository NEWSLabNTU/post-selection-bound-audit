from pathlib import Path
import hashlib,os,sys,json,base64,zlib,time
X=Path('/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/cl1169_recv_export')
B=64*1024*1024
def h(b):return hashlib.sha256(b).hexdigest()
def entries(spec):
    for obj in reversed(spec):
        yield obj['manifest'],obj['manifest_bytes'],obj['manifest_sha256']
    for obj in spec:
        yield obj['file'],obj['bytes'],obj['sha256']
def main():
    import shutil
    raw=(X/'VERIFIED.json').read_bytes()
    assert h(raw)=='baf775430d56601a7f7775eae45d6794b700f1a5acb6dc87d657312d2db733e5'
    folder=X/'parts'
    folder.mkdir()
    for name,size,digest in entries(json.loads(raw)):
        start=time.monotonic()
        before=shutil.disk_usage(X).free
        print('PACK_BEGIN',name,before,flush=True)
        assert before>=100000000000
        source=hashlib.sha256()
        with (X/name).open('rb') as f:
            for offset in range(0,size,B):
                buf=f.read(B)
                source.update(buf)
                assert len(buf)==min(B,size-offset)
                packed=zlib.compress(buf,1)
                tag=name+'.'+str(offset//B)
                encoded=base64.b64encode(packed).replace(b'+',b'_p').replace(b'/',b'_s')
                with (folder/(tag+'.frame')).open('xb') as out:
                    out.write(('#'+tag+' '+h(buf)+' '+h(packed)+' ').encode())
                    out.write(encoded)
                    out.write(b'\n')
                with (folder/(tag+'.ok')).open('x') as done:done.write(h(buf))
                if offset//B%20==0:print('PACK',tag,flush=True)
            assert not f.read(1)
        print('PACK_END',name,source.hexdigest(),digest,time.monotonic()-start,flush=True)
        assert source.hexdigest()==digest
    print('PACK_PASS')
if __name__=='__main__':main()
