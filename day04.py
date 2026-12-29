#!/usr/bin/env python3

# load input
from argparse import ArgumentParser
p, data = ArgumentParser(), list()
p.add_argument('filename')
with open(p.parse_args().filename, "r") as file:
    for line in file:
        data.append(line.rstrip())

# part 1
# the longest strings are len 8 (10 for sample), so still brute force
# you cannot change instruction, so it will always repeat
# probably some efficient regex way of doing this but im stupid 
# hopefully pt 2 doesnt require knowing the ? in each str
from math import ceil
cost = 0
for barcode in data:
    for i in range(1, len(barcode) + 1):
        segments = set(barcode[i * j: i * j + i] for j in range(ceil(len(barcode)/i)))
        for j in range(i):
            chars = set(segment[j] for segment in segments if j < len(segment))
            chars.discard("?")
            if len(chars) > 1:
                break
        else:
            cost += i
            break
print("Cost:", cost)

# part 2
# oh thank god
cost = 0
barcode = "".join(data)
for i in range(1, len(barcode) + 1):
    segments = set(barcode[i * j: i * j + i] for j in range(ceil(len(barcode)/i)))
    for j in range(i):
        chars = set(segment[j] for segment in segments if j < len(segment))
        chars.discard("?")
        if len(chars) > 1:
            break
    else:
        cost += i
        break
print("Cost:", cost)