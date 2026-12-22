#!/usr/bin/env python3

# load input
from argparse import ArgumentParser
p, data = ArgumentParser(), list()
p.add_argument('filename')
with open(p.parse_args().filename, "r") as file:
    for line in file:
        data.append(line.rstrip())
data = data[0]

# part 1
current, dists, dist = "r", dict(), 0
dists["r"] = {"o":1,"y":2,"g":3,"b":4,"v":5,"r":6}
dists["o"] = {"y":1,"g":2,"b":3,"v":4,"r":5,"o":6}
dists["y"] = {"g":1,"b":2,"v":3,"r":4,"o":5,"y":6}
dists["g"] = {"b":1,"v":2,"r":3,"o":4,"y":5,"g":6}
dists["b"] = {"v":1,"r":2,"o":3,"y":4,"g":5,"b":6}
dists["v"] = {"r":1,"o":2,"y":3,"g":4,"b":5,"v":6}
for c in data:
    dist += dists[current][c]
    current = c
print("Distance travelled:", dist)

# part 2
from collections import Counter
counts = Counter(data)
distance = counts["r"] * 6
curr = "r"
if counts["v"]:
    distance += 5 + 6 * (counts["v"] - 1)
    curr = "v"
if counts["b"]:
    distance += dists[curr]["b"] + 6 * (counts["b"] - 1)
    curr = "b"
if counts["g"]:
    distance += dists[curr]["g"] + 6 * (counts["g"] - 1)
    curr = "g"
if counts["y"]:
    distance += dists[curr]["y"] + 6 * (counts["y"] - 1)
    curr = "y"
if counts["o"]:
    distance += dists[curr]["o"] + 6 * (counts["o"] - 1)
print("Optimized distance:", distance)