#!/usr/bin/env python3
"""64-Maze Blitz: Fastest Python Solver Wins.

Reads the batch of mazes from the single /input/<id>.in file and
writes one shortest-path length per maze to /output/<id>.out.

Each maze: 'S' start, 'E' exit, '.' open, '#' wall; moves go up,
down, left or right to a non-wall cell inside the grid. The answer
is the fewest steps from S to E, or -1 when E cannot be reached.

Method: breadth-first search over a flat grid padded with a wall
border, layer by layer, so the distance is the layer count and no
per-cell distance array is needed. The grid is a bytes object, the
visited set a bytearray, and the queue a deque of flat indices.
"""

import os

WALL = 35  # ord('#')


def solve_maze(rows, R, C):
    """Shortest S->E steps in one maze given as a list of bytes rows."""
    W = C + 2
    # Flat grid with a one-cell wall border, so neighbours never leave it.
    grid = bytearray(b"#" * ((R + 2) * W))
    start = -1
    end = -1
    for r in range(R):
        row = rows[r]
        base = (r + 1) * W + 1
        grid[base:base + C] = row
        s = row.find(b"S")
        if s >= 0:
            start = base + s
        e = row.find(b"E")
        if e >= 0:
            end = base + e
    seen = bytearray(len(grid))
    seen[start] = 1
    # List used as a queue with a head index: faster than a deque here.
    queue = [start]
    head = 0
    dist = 0
    while head < len(queue):
        layer_end = len(queue)
        while head < layer_end:
            u = queue[head]
            head += 1
            if u == end:
                return dist
            # Four neighbours, inlined: left, right, up, down.
            # The end is reported the moment it is reached, so the
            # final layer is never expanded.
            v = u - 1
            if v == end:
                return dist + 1
            if not seen[v] and grid[v] != WALL:
                seen[v] = 1
                queue.append(v)
            v = u + 1
            if v == end:
                return dist + 1
            if not seen[v] and grid[v] != WALL:
                seen[v] = 1
                queue.append(v)
            v = u - W
            if v == end:
                return dist + 1
            if not seen[v] and grid[v] != WALL:
                seen[v] = 1
                queue.append(v)
            v = u + W
            if v == end:
                return dist + 1
            if not seen[v] and grid[v] != WALL:
                seen[v] = 1
                queue.append(v)
        dist += 1
    return -1


def main() -> None:
    in_dir = "/input"
    out_dir = "/output"
    names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
    assert len(names) == 1, f"expected exactly one .in file in {in_dir}, got {names}"
    in_name = names[0]
    stem = in_name[:-3]
    with open(os.path.join(in_dir, in_name), "rb") as f:
        data = f.read()
    tokens = data.split()
    t = int(tokens[0])
    idx = 1
    answers = []
    for _ in range(t):
        R = int(tokens[idx])
        C = int(tokens[idx + 1])
        idx += 2
        rows = tokens[idx:idx + R]
        idx += R
        answers.append(str(solve_maze(rows, R, C)))
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, stem + ".out"), "w", encoding="utf-8") as f:
        f.write("\n".join(answers))
        f.write("\n")


if __name__ == "__main__":
    main()
