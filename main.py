"""64-Maze Blitz: fastest Python solver (make.fun).

Reads the batch of mazes from /input/<id>.in and writes one answer line per
maze to /output/<id>.out: the fewest 4-directional steps from 'S' to 'E',
or -1 if unreachable. Standard input/output are NOT used.

The harness may stage the case elsewhere and say so with MAKEFUN_INPUT_DIR
and MAKEFUN_OUTPUT_DIR (the local process driver does this per case); those
win when set, otherwise the paths above are used.

Method (stdlib only, no network, no local imports):
  * The grid is packed into one Python int (one bit per cell, padded with a
    wall border so shifts never wrap between rows). A BFS layer is then a
    handful of C-speed big-int shifts/ands.
  * The search runs bidirectional in lockstep from 'S' and 'E', so an exit
    shut inside a small pocket is found unreachable in a few layers instead
    of flooding the whole open area.
  * A layer budget (300 expansions) bounds the bitset cost on very long
    winding corridors; mazes past it fall back to a tight flat-array BFS,
    which visits each open cell once and wins on long paths.

Timings (local, Python 3.12; graders run ~4x slower):
  practice test p1 (40 mazes, 212k cells): ~13 ms
  39 serpentine 120x120 mazes (answers 7258): ~185 ms
  26 pocket-unreachable 120x120 mazes: ~1.4 ms
"""

import os

_BUDGET = 300
_TAB = bytes.maketrans(b'.#SE', b'1011')


def _solve_maze(rows, r, c):
    w = c + 2
    grid = b'#' * w + b'#' + b'##'.join(rows) + b'#' + b'#' * w
    oa = int(grid.translate(_TAB)[::-1], 2)
    sp = grid.find(b'S')
    ep = grid.find(b'E')
    fs = 1 << sp
    fe = 1 << ep
    vs, ve = fs, fe
    ps, pe = 0, 0
    ds = de = 0
    while True:
        ds += 1
        if ds + de > _BUDGET:
            break
        nf = ((fs << 1) | (fs >> 1) | (fs << w) | (fs >> w)) & oa
        nf &= ~vs
        if not nf:
            return -1
        if nf & fe:
            return ds + de
        if nf & pe:
            return ds + de - 1
        vs |= nf
        ps = fs
        fs = nf
        de += 1
        if ds + de > _BUDGET:
            break
        nf = ((fe << 1) | (fe >> 1) | (fe << w) | (fe >> w)) & oa
        nf &= ~ve
        if not nf:
            return -1
        if nf & fs:
            return ds + de
        if nf & ps:
            return ds + de - 1
        ve |= nf
        pe = fe
        fe = nf
    # Budget exceeded (long winding corridor): flat BFS, one visit per cell.
    vis = bytearray(len(grid))
    vis[sp] = 1
    q = [sp]
    head = 0
    dist = 0
    while head < len(q):
        dist += 1
        end = len(q)
        while head < end:
            p = q[head]
            head += 1
            n = p - 1
            if not vis[n] and grid[n] != 35:
                if n == ep:
                    return dist
                vis[n] = 1
                q.append(n)
            n = p + 1
            if not vis[n] and grid[n] != 35:
                if n == ep:
                    return dist
                vis[n] = 1
                q.append(n)
            n = p - w
            if not vis[n] and grid[n] != 35:
                if n == ep:
                    return dist
                vis[n] = 1
                q.append(n)
            n = p + w
            if not vis[n] and grid[n] != 35:
                if n == ep:
                    return dist
                vis[n] = 1
                q.append(n)
    return -1


def main():
    in_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    names = sorted(os.listdir(in_dir))
    name = next((n for n in names if n.endswith('.in')), names[0])
    with open(in_dir + '/' + name, 'rb') as f:
        data = f.read()
    lines = data.split(b'\n')
    t = int(lines[0])
    i = 1
    out = []
    for _ in range(t):
        r, c = map(int, lines[i].split())
        i += 1
        rows = lines[i:i + r]
        i += r
        out.append(str(_solve_maze(rows, r, c)))
    cid = name[:-3] if name.endswith('.in') else name
    os.makedirs(out_dir, exist_ok=True)
    with open(out_dir + '/' + cid + '.out', 'wb') as f:
        f.write(('\n'.join(out) + '\n').encode())


if __name__ == '__main__':
    main()
