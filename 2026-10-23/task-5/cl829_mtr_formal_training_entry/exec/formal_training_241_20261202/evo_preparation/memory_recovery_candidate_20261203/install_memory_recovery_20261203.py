"""Review candidate: install new files, then use the existing standard-library parsers."""
import base64
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path('/home/thsxw/mtr_formal_241/evo_memory_recovery_20261203')


def main():
    packet = json.loads(Path(sys.argv[1]).read_bytes())
    ROOT.mkdir(exist_ok=False)
    assert ROOT.resolve(strict=True) == ROOT
    for row in packet['files']:
        path = Path(row['path'])
        assert path.is_relative_to(ROOT)
        data = base64.b64decode(row['base64'],validate=True)
        assert len(data) == row['bytes'] and hashlib.sha256(data).hexdigest() == row['sha256']
        path.parent.mkdir(parents=True,exist_ok=True)
        assert path.parent.resolve(strict=True) == path.parent
        with path.open('xb') as stream:
            stream.write(data)
    sys.path.insert(0,str(ROOT/'entry_evo'))
    import entry_config
    import entry_ledger
    import mtr_runtime
    results=[]
    for seed in (20261006,20261007,20261008):
        path=ROOT/f'MTR_WOMD_S{seed}_EVO_CANDIDATE.json'
        doc=json.loads(path.read_bytes())
        values=entry_config.resolve({key:value for key,value in doc.items() if key!='mtr'},'train')
        entry_config.check_flow(values,'train','train')
        options=mtr_runtime.check_options(values,doc['mtr'],'train',{})
        entry_ledger.load_formal_application(values)
        assert not Path(values['output_dir']).exists()
        results.append({'seed':seed,'config':str(path),'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
                        'resolve':'PASS','check_flow':'PASS','mtr_check_options':'PASS',
                        'application_loader':'PASS','registration':options['registration']})
    assert not any(key in sys.modules for key in ('torch','numpy','h5py','pytorch_lightning'))
    with (ROOT/'TARGET_PARSE_RECEIPT.json').open('x') as stream:
        json.dump(results,stream,indent=2,sort_keys=True)
    print('EVO_TARGET_PRE_RUNTIME_PARSE',json.dumps(results,sort_keys=True))


if __name__=='__main__':
    main()
