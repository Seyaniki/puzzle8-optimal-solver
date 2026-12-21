import os
from bisect import bisect_left
from array import array

HERE = os.path.dirname(os.path.abspath(__file__))

def _load():
    with open(os.path.join(HERE, 'keys.bin'), 'rb') as f:
        keys = array('i')
        keys.frombytes(f.read())
    with open(os.path.join(HERE, 'dists.bin'), 'rb') as f:
        dists = f.read()
    return keys, dists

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
        data = f.read()
    lines = data.split('\n')
    T = int(lines[0])
    keys = KEYS
    dists = DISTS
    n = len(keys)
    bl = bisect_left
    out = []
    ap = out.append
    for i in range(1, T + 1):
        v = int(lines[i], 9)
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