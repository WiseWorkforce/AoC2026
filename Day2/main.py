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
            distance = (6-item) + i
        m.append(distance)
    return m

def part2(input):
    item = 0
    nums = 0
    while True:
        if len(input) == 0:
            break
        m = generate_dists(item,input) # generate the distances from the current value
        max_val = max(m)
        m_idxs = sorted({j for j, x in enumerate(m) if x == max_val}, reverse=True)
        item = input[m_idxs[0]]
        # Remove the max distance values from the list
        for idx in m_idxs:
            del input[idx]
        nums += max_val # first entry is plus the actual distance, after that add 6 for each of the same occurence
        nums += sum([6 for x in range(0,len(m_idxs)-1)])
    return nums

def challenge1(input):
    t = 0
    for l in input:
        i = [TO_NUM[x] for x in list(l)]
        t += part1(i)
    return t

def challenge2(input):
    t = 0
    cnt = 0
    for l in input:
        i = [TO_NUM[x] for x in list(l)]
        p2 = part2(i)
        t += p2
        cnt += 1
    return t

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
input = open_file("challenge.txt")
t1 = timeit.default_timer()
c1 = challenge1(input)
t2 = timeit.default_timer()
print("Challenge 1: " + str(c1))
print(t2 - t1)
input = open_file("challenge.txt")
t1 = timeit.default_timer()
c1 = challenge2(input)
t2 = timeit.default_timer()
print("Challenge 2: " + str(c1))
print(t2 - t1)