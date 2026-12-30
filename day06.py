#!/usr/bin/env python3

# load input
from argparse import ArgumentParser
p, data = ArgumentParser(), list()
p.add_argument('filename')
with open(p.parse_args().filename, "r") as file:
    for line in file:
        data.append(line.rstrip())

# process
connections = dict()
for d in data:
    arr = d.split(",")
    a, b = arr[0].split("-")
    a, b = int(a), int(b)
    if a not in connections:
        connections[a] = set()
    connections[a].add(b)
    if b not in connections:
        connections[b] = set()
    connections[b].add(a)
    for i in range(1, len(arr)):
        b = int(arr[i])
        if b not in connections:
            connections[b] = set()
        connections[a].add(b)
        connections[b].add(a)

# part 1
from math import sqrt
n = int(sqrt(len(connections.keys())))
grid = [[-1] * n for _ in range(n)]
corner = -1
for k in connections.keys():
    if len(connections[k]) == 2:
        corner = k
        break
grid[0][0] = corner
grid[0][1], grid[1][0] = connections[corner]
seen = set([grid[0][0], grid[1][0], grid[0][1]])
for r in range(n):
    for c in range(n):
        if grid[r][c] != -1:
            continue
        if r == 0:
            a,b = list(connections[grid[r][c-1]] - seen)
            if len(connections[a]) > 3:
                a,b = b,a
            grid[r][c] = a
            seen.add(a)
        elif c == 0:
            grid[r][c] = list(connections[grid[r-1][c]] - seen)[0]
            seen.add(grid[r][c])
        else:
            grid[r][c] = list((connections[grid[r][c-1]] & connections[grid[r-1][c]]) - seen)[0]
            seen.add(grid[r][c])
print("Centre:", grid[n//2][n//2])

# part 2
# The light with ID 1 goes at coordinates 47,30.
# The light with ID 2 goes at coordinates 29,59.
# The light with ID 3 goes at coordinates 56,35.
if n > 3: # ignore example
    from numpy import rot90
    grid = rot90(grid, k=3) # trial and error
    # reflect wasn't needed
    for r in range(n):
        for c in range(n):
            # offset = 20, 26 (x,y)
            if grid[r][c] == 2026:
                print(f"2026: {c+20},{r+26}")