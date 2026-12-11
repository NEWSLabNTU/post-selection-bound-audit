from pathlib import Path
import hashlib,json,difflib,sys
D=Path(__file__).resolve().parent
C=D.parent.parent/'amendment04_revision12_candidate/amendment04'
source=C/'tests/test_capacity_revision12.py'
old=source.read_text(encoding='utf-8')
new=old.replace('sys.path.insert(0, str(Path(__file__).resolve().parents[1]))',
    'sys.dont_write_bytecode = True\nfrom instrumentation import install_scope, operations, record_identity, record_receipt\ninstall_scope()\nsys.path.insert(0, '+repr(str(C))+')')
new=new.replace('    observe(case + " final status",', '    record_receipt(receipt)\n    observe(case + " final status",',1)
new=new[:new.index('if __name__ == "__main__":')]+'''if __name__ == "__main__":
    base = Path(sys.argv[1]).resolve()
    base.mkdir()
    record_identity(truth, runtime)
    with directory_sync_observer() as events:
        with operations():
            exercise_child(base, "C_low")
'''
(D/'diagnose.py').write_text(new,encoding='utf-8')
(D/'diagnostic.diff').write_text(''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),str(source),'diagnose.py')),encoding='utf-8')
print('original_test',hashlib.sha256(source.read_bytes()).hexdigest())
print('interpreter',sys.executable,sys.version)
