from pathlib import Path
D = Path(__file__).resolve().parents[1]
def edit(name, pairs):
    f = D / name; t = f.read_text(encoding='utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (name, a, t.count(a)); t = t.replace(a, b)
    f.write_bytes(t.encode())
edit('code/handover/make_p7g_release.py', [
 ("poll_seconds=60, session='wfp7_s%s_later')", "poll_seconds=15, session='wfp7_s%s_later', allocator=None)"),
 ("GATES = P7 + '/sets/input_gates'\n", "GATES = P7 + '/sets/input_gates'\nALLOC = 'PYTORCH_CUDA_ALLOC_CONF=%s ' % SITE['allocator'] if SITE['allocator'] else ''      # the waiter's segments inherit it\n"),
 ("OMP_NUM_THREADS=4 nice -n 5", "OMP_NUM_THREADS=4 {ALLOC}nice -n 5")])
edit('code/make_handover_package.py', [
 ("make_handover_package.py OUT_DIR  ->", "make_handover_package.py OUT_DIR SEGMENT_1_WAITER_FOLDER [ALLOCATOR]  ->"),
 ("def config():", "def config(first='waiter_s06', allocator=None):"),
 ("segment_1_exit=P7 + '/waiter_s06/EXIT.json'", "segment_1_exit='%s/%s/EXIT.json' % (P7, first)"),
 ("site=None,", "site=PKG + '/SITE.json' if allocator else None,"),
 ("poll_seconds=60,", "poll_seconds=15,"),
 ("def main(out):", "def main(out, first, allocator=None):"),
 ("    cfg = config()\n", "    cfg = config(first, allocator)\n    site = [('SITE.json', json.dumps(dict(allocator=allocator)).encode())] if allocator else []\n"),
 ("+ [('CONFIG_SEED_06.json', cfg)]", "+ [('CONFIG_SEED_06.json', cfg)] + site"),
 ("    main(Path(sys.argv[1]))", "    main(Path(sys.argv[1]), *sys.argv[2:])")])
