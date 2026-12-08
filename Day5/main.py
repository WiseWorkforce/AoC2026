import os
import timeit
from itertools import product

def open_file(filename):
    d = os.path.dirname(os.path.realpath(__file__))
    f = open(d + "/" + filename)
    f = f.read().split("\n")
    return f

input = open_file("input.txt")[0]
input = [x.replace("[","").replace("]","") for x in input.split(" ")]

def get_singles(num):
    return [['0'], [str(num)]]

def get_doubles(num, input):
    doubles = []
    for p in input: # double
        double = [num, p]
        doubles.append(double)
    return doubles

def get_triples(doubles, input):
    triples = []
    for d in doubles:
        for p in input:
            triple = d.copy()
            triple.append(p)
            triples.append(triple)
    return triples

def part1(input):
    combs = list(set(product(input,repeat=3)))
    outputs = set()
    for c in combs:
        output = '0'
        for i in c:
            if i.isdigit():
                if output == '0':
                    output = i
                else:
                    output += i
            elif i[0] == "*": # multiply
                output = str(int(output) * int(i[1:]))
            elif i[0] == "/": # divide
                output = str(int(int(output) / int(i[1:])))
            elif '->' in i: # replace
                int1 = i[0]
                int2 = i[-1:]
                output = str(output).replace(int1,int2)
            elif i == 'oct':
                output = oct(int(output))[2:]
            elif i == 'bksp':
                if len(str(output)) > 1:
                    output = str(output)[:-1]
                else:
                    output = '0'
        if output not in outputs:
            outputs.add(output)
    outputs = [int(x) for x in outputs]
    return sum(outputs)       

def part2(input):
    num_buttons = len(input)
    start = 0
    max = 9999
    seen = {start}
    q = [start]
    while q:
        v = q.pop(0)
        for x in range(0,num_buttons):
            button = input[x]
            if button.isdigit():
                n = v * 10 + int(button)
            elif button == 'bksp':
                n = v // 10 # [bksp]
            elif button[0] == "*": # multiply
                n = v * int(button[1:]) # [*9]
            elif button[0] == "/": # divide
                n = v // int(button[1:]) # [/3]
            elif '->' in button: # replace
                n = int(str(v).replace(button[0], button[-1:]))
            elif button == 'oct':
                n = int(oct(v)[2:]) # [oct]
            if 0 <= n <= max and n not in seen:
                seen.add(n)
                q.append(n)
    print(sum(seen))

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