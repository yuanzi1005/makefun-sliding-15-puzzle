import sys

# Exact solver for the 4x4 sliding 15-puzzle: prints the minimum
# number of single-tile slides for each board in the input.
# Method: IDA* (iterative-deepening A*) with the Manhattan distance
# as the admissible bound, so the first solution found is proven
# optimal. The starting bound is raised to Manhattan plus linear
# conflicts (also admissible, so optimality is preserved); inside
# the search the Manhattan part is updated incrementally for the
# single tile that moves, boards are packed into one integer
# (4 bits per cell), and a transposition table prunes revisits
# within each round. Answers are printed and flushed board by
# board, so a hard board cannot take earlier answers down with it.

GOAL = 0x0FEDCBA987654321

# MD[tile][cell] = Manhattan distance from cell to tile's home cell.
MD = [[0] * 16 for _ in range(16)]
for tile in range(1, 16):
    home = tile - 1
    hr, hc = divmod(home, 4)
    for cell in range(16):
        r, c = divmod(cell, 4)
        MD[tile][cell] = abs(r - hr) + abs(c - hc)

# DELTA[tile][from][to] = change in Manhattan distance when the
# tile slides from one cell to an adjacent one.
DELTA = [[[MD[t][to] - MD[t][frm] for to in range(16)]
          for frm in range(16)] for t in range(16)]

# Neighbour cells of each cell (where the blank can swap to).
NEIGHBOURS = []
for cell in range(16):
    r, c = divmod(cell, 4)
    ns = []
    if r > 0:
        ns.append(cell - 4)
    if r < 3:
        ns.append(cell + 4)
    if c > 0:
        ns.append(cell - 1)
    if c < 3:
        ns.append(cell + 1)
    NEIGHBOURS.append(tuple(ns))


def linear_conflicts(board):
    """Twice the number of non-overlapping linear conflicts.

    A linear conflict is a pair of tiles that sit in their goal
    row (or column) in reversed order; at least two extra moves
    are needed per disjoint conflicting pair, which keeps the
    bound admissible.
    """
    extra = 0
    # Rows.
    for r in range(4):
        tiles = []
        for c in range(4):
            t = board[r * 4 + c]
            if t and (t - 1) // 4 == r:
                tiles.append((t - 1) % 4)
        used = [False] * len(tiles)
        for i in range(len(tiles)):
            if used[i]:
                continue
            for j in range(i + 1, len(tiles)):
                if not used[j] and tiles[i] > tiles[j]:
                    used[i] = used[j] = True
                    extra += 2
                    break
    # Columns.
    for c in range(4):
        tiles = []
        for r in range(4):
            t = board[r * 4 + c]
            if t and (t - 1) % 4 == c:
                tiles.append((t - 1) // 4)
        used = [False] * len(tiles)
        for i in range(len(tiles)):
            if used[i]:
                continue
            for j in range(i + 1, len(tiles)):
                if not used[j] and tiles[i] > tiles[j]:
                    used[i] = used[j] = True
                    extra += 2
                    break
    return extra


def solve(board):
    """Return the optimal number of moves for one board (list of 16)."""
    state = 0
    blank = 0
    manhattan = 0
    for cell, t in enumerate(board):
        state |= t << (cell * 4)
        if t == 0:
            blank = cell
        else:
            manhattan += MD[t][cell]
    if state == GOAL:
        return 0
    # Solvability guard (the brief promises solvable boards, but
    # an unsolvable one must not hang the search): on a 4-wide
    # board, inversions plus the blank's row from the bottom
    # must be odd.
    tiles = [t for t in board if t]
    inversions = sum(1 for i in range(15) for j in range(i + 1, 15)
                     if tiles[i] > tiles[j])
    if (inversions + (4 - blank // 4)) % 2 == 0:
        return -1

    # Starting bound: Manhattan + linear conflicts is admissible
    # (never above the true optimum), so the first solution found
    # at or under any bound up to the optimum is itself optimal.
    bound = manhattan + linear_conflicts(board)
    delta = DELTA
    neighbours = NEIGHBOURS
    goal = GOAL
    INF = 10 ** 9

    while True:
        seen = {state: 0}
        next_bound = [INF]
        found = [-1]

        def dfs(st, bl, g, mh, prev):
            if st == goal:
                found[0] = g
                return True
            for nb in neighbours[bl]:
                if nb == prev:
                    continue
                tile = (st >> (nb * 4)) & 15
                nmh = mh + delta[tile][nb][bl]
                ng = g + 1
                f = ng + nmh
                if f > bound:
                    if f < next_bound[0]:
                        next_bound[0] = f
                    continue
                nst = st ^ (tile << (nb * 4)) ^ (tile << (bl * 4))
                old = seen.get(nst)
                if old is not None and old <= ng:
                    continue
                seen[nst] = ng
                if dfs(nst, nb, ng, nmh, bl):
                    return True
            return False

        if dfs(state, blank, 0, manhattan, -1):
            return found[0]
        if next_bound[0] == INF:
            return -1
        bound = next_bound[0]


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    out = sys.stdout
    for i in range(0, len(data) - 15, 16):
        out.write(str(solve(data[i:i + 16])) + "\n")
        out.flush()


if __name__ == "__main__":
    main()
