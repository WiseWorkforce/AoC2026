import os
import timeit

def open_file(filename):
    d = os.path.dirname(os.path.realpath(__file__))
    f = open(d + "/" + filename)
    f = f.read().split("\n")
    return f

TO_NUM = {"r" : 0, "o" : 1, "y" : 2, "g" : 3, "b" : 4, "v" : 5}

input = [TO_NUM[x] for x in list(open_file("input.txt")[0])]

def part1(input):
    start = 0
    travel = 0
    for n in input:
        if n == start:
            travel += 6
        elif n > start:
            travel += n - start
        elif n < start:
            travel += (6-start) + n
        start = n
    return travel

def generate_dists(item, lst):
    m = []
    for i in lst:
        if i == item:
            distance = 6
        elif i > item:
            distance = i - item
        elif i < item:
            distance = (6-i) + item
        m.append(distance)
    return m

def part2(input):
    new_lst = []
    i = 0
    while True:
        if len(input) == 0:
            break
        m = generate_dists(i,input) # generate the distances from the current value
        max_idx = m.index(max(m)) # get the index from this max distance value
        new_lst.append(input.pop(max_idx)) # Remove from the input list and append to the new list
    total = part1(new_lst) # Calculate the travel distance from part1
    return total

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