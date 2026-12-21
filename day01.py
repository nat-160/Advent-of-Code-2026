#!/usr/bin/env python3

# load input
from argparse import ArgumentParser
p, data = ArgumentParser(), list()
p.add_argument('filename')
with open(p.parse_args().filename, "r") as file:
    for line in file:
        data.append(int(line.rstrip()))

# part 1
from collections import Counter
from math import prod
counts = Counter(data)
print("Most common:", prod(n for n,_ in counts.most_common(3)))

# part 2
print("Least common:", prod(n for n, _ in counts.most_common()[-3:]))