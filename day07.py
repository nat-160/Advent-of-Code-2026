#!/usr/bin/env python3

# load input
from argparse import ArgumentParser

p, data = ArgumentParser(), list()
p.add_argument("filename")
with open(p.parse_args().filename, "r") as file:
    for line in file:
        data.append(line.rstrip())

# parse
locations = dict()
for d in data:
    segs = d.split(" ")
    if segs[0] in locations:
        print(d, locations[segs[0]])
    if "is at" in d:
        r, c = segs[3].split(",")
        locations[segs[0]] = [int(r), int(c)]
    elif "is between" in d:
        locations[segs[0]] = [segs[3], segs[3], segs[5], segs[5]]
    else:
        r, c = segs[2].split(",")
        locations[segs[0]] = [int(r), int(c), segs[4]]

# part 1
from collections import deque

stack = deque(["SHOVEL"])
while stack:
    peek = stack[-1]
    if len(locations[peek]) == 2:
        stack.pop()
    elif len(locations[peek]) == 3:
        r, c, n = locations[peek]
        if len(locations[n]) > 2:
            stack.append(n)
        else:
            i, j = locations[n]
            locations[peek] = [r + i, c + j]
            stack.pop()
    elif len(locations[peek]) == 4:
        r1, c1, r2, c2 = locations[peek]
        if type(r1) == str:
            if len(locations[r1]) > 2:
                stack.append(r1)
            else:
                locations[peek][0] = locations[r1][0]
                locations[peek][1] = locations[r1][1]
        elif type(r2) == str:
            if len(locations[r2]) > 2:
                stack.append(r2)
            else:
                locations[peek][2] = locations[r2][0]
                locations[peek][3] = locations[r2][1]
        else:
            locations[peek] = [(r1 + r2) // 2, (c1 + c2) // 2]
            stack.pop()
print("SHOVEL:", locations["SHOVEL"])

# part 2
stack = deque(["X"])
while stack:
    peek = stack[-1]
    if len(locations[peek]) == 2:
        stack.pop()
    elif len(locations[peek]) == 3:
        r, c, n = locations[peek]
        if len(locations[n]) > 2:
            stack.append(n)
        else:
            i, j = locations[n]
            locations[peek] = [r + i, c + j]
            stack.pop()
    elif len(locations[peek]) == 4:
        r1, c1, r2, c2 = locations[peek]
        if type(r1) == str:
            if len(locations[r1]) > 2:
                stack.append(r1)
            else:
                locations[peek][0] = locations[r1][0]
                locations[peek][1] = locations[r1][1]
        elif type(r2) == str:
            if len(locations[r2]) > 2:
                stack.append(r2)
            else:
                locations[peek][2] = locations[r2][0]
                locations[peek][3] = locations[r2][1]
        else:
            locations[peek] = [(r1 + r2) // 2, (c1 + c2) // 2]
            stack.pop()
print("X:", locations["X"])