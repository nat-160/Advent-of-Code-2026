#!/usr/bin/env python3

# load input
from argparse import ArgumentParser
p, data = ArgumentParser(), list()
p.add_argument('filename')
with open(p.parse_args().filename, "r") as file:
    for line in file:
        data.append(line.rstrip())

# part 1
grid = list()
for d in data:
    grid.append(list(c == "#" for c in d))
n, m = len(grid), len(grid[0])
squares = 0
for r in range(n):
    for c in range(m):
        if grid[r][c]:
            for offset in range(1, m - c):
                if grid[r][c + offset] and r + offset < n:
                    if grid[r + offset][c] and grid[r + offset][c + offset]: 
                        squares += 1
print("Squares:", squares)

# part 2
# all squares are still corner -> right and "down"
# instead of searching for just c + offset we iterate r + offset and c + offset
# still small enough to bf
squares = 0
for r in range(n):
    for c in range(m):
        if grid[r][c]:
            for off_r in range(n - r):
                for off_c in range(1, m - c):
                    if grid[r + off_r][c + off_c]:
                        if r + off_r + off_c < n and c + off_c - off_r < m and grid[r + off_r + off_c][c + off_c - off_r]:
                            if r + off_c < n and 0 <= c - off_r and grid[r + off_c][c - off_r]:
                                squares += 1
print("Rotated squares:", squares)