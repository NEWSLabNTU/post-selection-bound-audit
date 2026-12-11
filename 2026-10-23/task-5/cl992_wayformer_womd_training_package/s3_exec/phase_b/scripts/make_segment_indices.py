# CL992-S3 binding table r2 (owner 2026-12-08 23:32, item 4): the segment sample_indices_file for the data read check.
# The entry hashes the manifest of the whole dataset (train_entry.py 712-716) before it loads the indices (722) and
# before the loader takes the subset (731 -> 345), so the indices do not enter run_start's manifest_sha256 (828).  The
# file lists every dataset index 0..N-1, N being the samples P10 read (the formal run's sample set); the entry needs a
# nonempty list of ints >= 0 (602-604) with max < len(rows) (723).  Compact JSON, one line, LF.  Opened with 'x'.
# usage: python -I -B make_segment_indices.py N OUT
import hashlib, json, sys


def main():
    n, out = int(sys.argv[1]), sys.argv[2]
    assert n > 0
    data = (json.dumps(list(range(n)), separators=(',', ':')) + '\n').encode('ascii')
    with open(out, 'xb') as f:
        f.write(data)
    print('SEGMENT_INDICES n=%d first=0 last=%d bytes=%d sha256=%s' % (n, n - 1, len(data), hashlib.sha256(data).hexdigest()))


if __name__ == '__main__':
    sys.exit(main())
