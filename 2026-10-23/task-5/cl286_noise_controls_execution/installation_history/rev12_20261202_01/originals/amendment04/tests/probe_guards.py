"""Additional synthetic checks of Linux descriptor handling and the role receipt protocol."""
import test_support
import contextlib
import hashlib
import io
import json
import os
import sys
import tempfile
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from cl286_runtime import Access, csv_rows, digest
from cl286_truth import remote_journal, render, atomic_record, document_bytes

checks = []
def check(name, actual, expected):
    checks.append(dict(case="guard probes", name=name, actual=actual, expected=expected, ok=actual == expected))
    assert actual == expected, name

def stop(name, call, expected):
    try:
        call()
    except (OSError, ValueError) as exc:
        check(name, str(exc), expected)
    else:
        raise AssertionError(name)

def factory(path, partial=False):
    class PlainFile:
        def __init__(self):
            file = path.open("rb")
            self.f = SimpleNamespace(id=SimpleNamespace(get_vfd_handle=file.fileno),close=file.close)
            self.gate = "synthetic"
            if partial:
                raise ValueError("partial constructor")
        def get(self, wid):
            return wid
    return PlainFile

def receipt():
    return dict(opens=0, gets=0, closes=0)

root = Path(__file__).resolve().parents[2]
with tempfile.TemporaryDirectory(dir=root/"amendment04_work") as tmp:
    path=Path(tmp)/"pattern.bin"
    path.write_bytes(b"pattern"*1300000)
    r=receipt()
    a=Access(factory(path),r,["w"],digest(path))
    a.acquire()
    check("multiblock identity on the original descriptor",r["observed_h5_sha256"],hashlib.sha256(path.read_bytes()).hexdigest())
    check("pread preserves original descriptor offset",os.lseek(a.underlying.f.id.get_vfd_handle(),0,os.SEEK_CUR),0)
    stop("second open blocked",a.acquire,"second open in one role")
    stop("unexpected key blocked",lambda:a.get("x"),"duplicate or unexpected get x")
    stop("incomplete roster blocked",a.finish,"incomplete truth window coverage")
    check("permitted get",a.get("w"),"w")
    stop("duplicate get blocked",lambda:a.get("w"),"duplicate or unexpected get w")
    a.finish()
    with patch("os.pread",return_value=b""):
        stop("short pread stops",a.identity,"short read of first opened H5")
    a.close()
    check("counts after refused open/gets",[r["opens"],r["gets"],r["closes"],r["unique_windows"]],[1,1,1,1])
    r=receipt()
    b=Access(factory(path, True),r,[])
    stop("partial constructor logged",b.acquire,"partial constructor")
    b.close()
    check("partial constructor counted and closed",[r["opens"],r["closes"],r["unique_windows"]],[1,1,0])
    bad=Path(tmp)/"bad.csv"
    bad.write_text("a,a\n1,2\n")
    stop("duplicate header blocked",lambda:list(csv_rows(bad)),f"invalid CSV schema at {bad}")
    r={"role":"A1","opens":1}
    ack={"role":"A1","after_sha256":"a"*64}
    identity=dict(run_id='truth_run_01',mode='truth',freeze_sha256='f'*64,bindings_sha256='b'*64)
    session=SimpleNamespace(directory=Path(tmp),identity=identity,transport=dict(poll_seconds=.01,ack_wait_hours=24),error=None)
    response=dict(identity,sequence=1,role='A1',payload_sha256=hashlib.sha256(document_bytes(r)).hexdigest(),acknowledgement=ack)
    ack_path=Path(tmp)/'journal/001_A1.ack.json'
    atomic_record(ack_path,response)
    check("journal acknowledgement",remote_journal(r,session),ack)
    check("journal wire format",json.loads((Path(tmp)/'journal/001_A1.receipt.json').read_text())['payload'],r)
    atomic_record(ack_path,dict(response,role='B1'),replace=True)
    stop("wrong acknowledgement rejected",lambda:remote_journal(r,session),"acknowledgement does not identify this receipt")
    body=render(dict(search_sentences=[],retest_sentences=[],retest_rule=["N2-0",None]))
    check("prerequisite stop rendered","Investigate the recorded gate" in body,True)
print(json.dumps(dict(passed=True,checks=checks,exceptions=[]),ensure_ascii=True))
