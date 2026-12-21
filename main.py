import os
import base64
import zlib
from array import array
from bisect import bisect_left

HERE = os.path.dirname(os.path.abspath(__file__))


def _load():
    # The repository ships one precomputed table (see gen_table.py): for every
    # reachable board its optimal distance. It is stored as
    # base64(zlib(keys || dists)); keys are the sorted base-9 encodings of the
    # 181,440 reachable boards (4 bytes each) and dists the matching
    # distances (1 byte each). Decoding it is timed as part of the run.
    with open(os.path.join(HERE, 'table.b64'), 'rb') as f:
        raw = zlib.decompress(base64.b64decode(f.read()))
    n = len(raw) // 5
    keys = array('i')
    keys.frombytes(raw[:4 * n])
    return keys, raw[4 * n:]


KEYS, DISTS = _load()


def solve():
    indir = os.environ.get('MAKEFUN_INPUT_DIR') or '/input'
    outdir = os.environ.get('MAKEFUN_OUTPUT_DIR') or '/output'
    tid = None
    infile = None
    for fn in os.listdir(indir):
        if fn.endswith('.in'):
            tid = fn[:-3]
            infile = os.path.join(indir, fn)
            break
    with open(infile, 'r') as f:
        # Split on any whitespace run: robust to CRLF endings and any
        # trailing blank lines the harness might leave behind.
        tok = f.read().split()
    T = int(tok[0])
    keys = KEYS
    dists = DISTS
    n = len(keys)
    bl = bisect_left
    out = []
    ap = out.append
    for s in tok[1:T + 1]:
        v = int(s, 9)
        idx = bl(keys, v)
        if idx < n and keys[idx] == v:
            ap(dists[idx])
        else:
            ap(-1)
    with open(os.path.join(outdir, tid + '.out'), 'w') as f:
        f.write('\n'.join(map(str, out)))
        f.write('\n')


if __name__ == '__main__':
    solve()