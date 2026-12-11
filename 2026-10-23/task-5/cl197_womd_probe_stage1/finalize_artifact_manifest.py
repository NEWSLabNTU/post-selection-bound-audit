"""Hash final local delivery artifacts, preserving the preceding checksum manifest."""
import argparse,hashlib
from pathlib import Path

HERE=Path(__file__).resolve().parent

def sha(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda:f.read(4*1024*1024),b''):h.update(block)
    return h.hexdigest()

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--report',required=True);args=ap.parse_args()
    report=(HERE/args.report).resolve()
    assert report.parent==HERE and report.is_file()
    target=HERE/'SHA256SUMS_CL197.txt'
    archive=HERE/('SHA256SUMS_BEFORE_'+report.stem+'.txt')
    if target.exists():
        with archive.open('xb') as f:f.write(target.read_bytes())
    paths=sorted((p for p in HERE.rglob('*') if p.is_file() and p!=target and '__pycache__' not in p.parts
                  and not any(part.startswith('test_schedule_') for part in p.relative_to(HERE).parts[:-1])),
                 key=lambda p:p.relative_to(HERE).as_posix())
    entries=[(p,sha(p)) for p in paths]
    text=''.join(digest+'  '+p.relative_to(HERE).as_posix()+'\n' for p,digest in entries)
    with target.open('w',encoding='utf-8',newline='\n') as f:f.write(text)
    assert all(sha(p)==digest for p,digest in entries)
    print('Report SHA-256:',sha(report))
    print('Manifest artifacts:',len(entries))
    print('Manifest SHA-256:',sha(target))

if __name__=='__main__':main()
