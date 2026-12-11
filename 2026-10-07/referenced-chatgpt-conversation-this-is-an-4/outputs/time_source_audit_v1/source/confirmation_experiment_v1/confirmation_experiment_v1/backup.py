"""Export the small reproducible result set after all three models finish."""
from pathlib import Path
import tarfile
from .common import read_json, require, sha256, write_json


def backup(args):
    root = Path(args.workspace).resolve()
    destination = Path(args.output).resolve()
    require(root not in destination.parents and destination != root, 'Write the archive outside the workspace')
    require(not destination.exists(), 'Backup exists; use a new filename')
    required = ('inventory','pools','panel','replay','results','tables','models.json')
    for name in required:
        require((root/name).exists(),'Missing confirmation records: '+name)
    summary = read_json(root/'tables'/'summary.json')
    require(summary.get('status')=='complete' and summary.get('scenes')==100, 'Only back up a verified complete confirmation')
    destination.parent.mkdir(parents=True,exist_ok=True)
    temporary = destination.with_suffix(destination.suffix+'.tmp')
    with tarfile.open(temporary,'w:gz') as archive:
        for name in required:
            archive.add(root/name,arcname=name)
        if (root/'logs').is_dir():archive.add(root/'logs',arcname='logs')
    temporary.replace(destination)
    report=dict(backup=str(destination),bytes=destination.stat().st_size,sha256=sha256(destination),
                raw_databases_included=False,model_weights_included=False)
    write_json(destination.with_suffix(destination.suffix+'.json'),report)
    print('Backup:',destination,flush=True)
    print('SHA256:',report['sha256'],flush=True)
