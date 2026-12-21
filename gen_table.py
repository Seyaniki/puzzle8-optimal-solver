import sys
from collections import deque
from array import array

GOAL = "123456780"

def bfs():
    dist = {GOAL: 0}
    q = deque([GOAL])
    while q:
        s = q.popleft()
        d = dist[s] + 1
        b = s.index('0')
        r, c = divmod(b, 3)
        lst = list(s)
        for nr, nc in ((r-1, c), (r+1, c), (r, c-1), (r, c+1)):
            if 0 <= nr < 3 and 0 <= nc < 3:
                nb = nr * 3 + nc
                lst[b], lst[nb] = lst[nb], lst[b]
                ns = ''.join(lst)
                if ns not in dist:
                    dist[ns] = d
                    q.append(ns)
                lst[b], lst[nb] = lst[nb], lst[b]  # restore
    return dist

def main():
    dist = bfs()
    print("reachable states:", len(dist), file=sys.stderr)
    # sanity: max distance
    md = max(dist.values())
    print("max distance:", md, file=sys.stderr)
    # build (base9_value, distance) pairs, sort by base9 value
    pairs = [(int(s, 9), d) for s, d in dist.items()]
    pairs.sort()
    keys = array('i', (p[0] for p in pairs))
    dists = bytes(p[1] for p in pairs)
    with open('keys.bin', 'wb') as f:
        keys.tofile(f)
    with open('dists.bin', 'wb') as f:
        f.write(dists)
    print("wrote keys.bin", len(keys) * 4, "bytes; dists.bin", len(dists), "bytes", file=sys.stderr)

if __name__ == '__main__':
    main()