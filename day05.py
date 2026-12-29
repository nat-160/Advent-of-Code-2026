#!/usr/bin/env python3

# load input
from argparse import ArgumentParser
p, data = ArgumentParser(), list()
p.add_argument('filename')
with open(p.parse_args().filename, "r") as file:
    for line in file:
        data.append(line.rstrip())
buttons = data[0].split(" ")

def push(display, button):
    if len(button) == 3:
        return display * 10 + int(button[1])
    if button[1] == "*":
        return display * int(button[2])
    if button[1] == "/":
        return display // int(button[2])
    if button[2] == "-":
        return int("".join((button[4] if c == button[1] else c) for c in str(display)))
    if button == "[oct]":
        return int(oct(display)[2:])
    if button == "[bksp]":
        return display // 10

# part 1
numbers = set()
for button1 in buttons:
    num1 = push(0, button1)
    numbers.add(num1)
    for button2 in buttons:
        num2 = push(num1, button2)
        numbers.add(num2)
        for button3 in buttons:
            num3 = push(num2, button3)
            numbers.add(num3)
print("3 Presses:", sum(numbers))

# part 2
# bfs
seen, unseen = set(), list([0])
while unseen:
    display = unseen.pop()
    for button in buttons:
        num = push(display, button)
        if num > 9999:
            continue
        if num not in seen:
            unseen.append(num)
            seen.add(num)
print("Reachable:", sum(seen))
