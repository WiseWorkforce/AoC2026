import os
import timeit

from collections import Counter
import math

def open_file(filename):
    d = os.path.dirname(os.path.realpath(__file__))
    f = open(d + "/" + filename)
    f = f.read().split("\n")
    return f

input = open_file("input.txt")

def part1(input):
    print([int(x) for x in list(dict(sorted(Counter(input).items(),key=lambda item:item[1], reverse=True)).keys())[:3]])
    return math.prod([int(x) for x in list(dict(sorted(Counter(input).items(),key=lambda item:item[1], reverse=True)).keys())[:3]])

def part2(input):
    return math.prod([int(x) for x in list(dict(sorted(Counter(input).items(),key=lambda item:item[1])).keys())[:3]])

t1 = timeit.default_timer()
p1 = part1(input)
t2 = timeit.default_timer()
print("Part 1: " + str(p1))
print(t2 - t1)
t1 = timeit.default_timer()
p2 = part2(input)
t2 = timeit.default_timer()
print("Part 2: " + str(p2))
print(t2 - t1)