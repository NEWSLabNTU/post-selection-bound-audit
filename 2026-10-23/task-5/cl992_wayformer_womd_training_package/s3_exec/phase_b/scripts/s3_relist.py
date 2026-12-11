# CL992-S3 phase B step 8: the lzf root's file_list.pkl = the raw root's, in the same (unsorted) order, with every
# h5_path moved from <raw root>/0.h5 to <lzf root>/0.h5, so that no lzf list points at a raw root (P10) and P9's
# prefix-unified comparison holds.  CL465's nuPlan repack copied the list unchanged and relied on a read-time path map;
# here the map stays None (as in the writer), so the list itself is rewritten.  Refuses any entry not at <raw>/0.h5.
# usage: python -B s3_relist.py RAW_ROOT LZF_ROOT
import pickle, sys


def main(raw, lzf):
    raw, lzf = raw.rstrip('/'), lzf.rstrip('/')
    with open(raw + '/file_list.pkl', 'rb') as f:
        v = pickle.load(f)
    for k, info in v.items():
        if info['h5_path'] != raw + '/0.h5':
            raise SystemExit('STOP: %s has h5_path %s, not %s/0.h5' % (k, info['h5_path'], raw))
        info['h5_path'] = lzf + '/0.h5'
    with open(lzf + '/file_list.pkl', 'xb') as f:
        f.write(pickle.dumps(v, protocol=pickle.HIGHEST_PROTOCOL))
    print('RELIST entries=%d %s/file_list.pkl' % (len(v), lzf), flush=True)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
