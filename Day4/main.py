import os
import timeit
from itertools import product

def open_file(filename):
    d = os.path.dirname(os.path.realpath(__file__))
    f = open(d + "/" + filename)
    f = f.read().split("\n")
    return f

input = open_file("input.txt")
#input = [int(x) for x in input]

def find_pattern(s):
    for size in range(1, len(s) + 1): 
        pattern = s[:size]# Make the size of the pattern increasingly bigger (until the full string)
        repeats, extra = divmod(len(s),size) # how often the pattern is possible to repeat and the rest of the characters at the end
        # It should fit at least once AND the pattern * number of repeats + slice of the rest (based on extra) should be the full string
        if repeats >= 1 and pattern * repeats + pattern[:extra] == s:
            leftover = s[repeats * size:]
            pattern_slice = pattern[:len(leftover)]
            if leftover == pattern_slice: # Check if the leftover is the same as the start of the pattern
                return len(pattern)
                #return len(pattern), pattern, s[repeats * size:] # return the pattern and the slice at the end
    return len(s)

def part1(input):
    total = 0
    for l in input:
        min_length = None
        if "?" in l:
            num_q = l.count("?")
            if num_q == len(l): # When the string only contains ?, always one
                min_length = 1
            else:
                # Get the character already in the string
                unique_chars = [x for x in set(l)if x != "?"]
                perms = product(unique_chars, repeat=num_q)
                for p in perms:
                    rep = ''
                    i = 0
                    for x in l:
                        if x == "?":
                            rep += p[i]
                            i += 1
                        else:
                            rep += x
                    m = find_pattern(rep)
                    if min_length is None:
                        min_length = m
                    elif min_length > m:
                        min_length = m
        else: # No ?, directly find pattern
            min_length = find_pattern(l)
        total += min_length
    return total

def chunk_string(string, length):
    return (string[0+i:length+i] for i in range(0, len(string), length))

def check_instructions(instruction, chunks):
    instruction = list(instruction)
    for chunk in chunks:
        for chunk_idx, character in enumerate(chunk):
            if character == instruction[chunk_idx]: # the character is the same, so that's cool
                continue
            elif instruction[chunk_idx] == "?" and character != "?": # When the instruction is a ?, but the chunk to check isn't, update the instruction with this color
                instruction[chunk_idx] = character
                continue
            elif character == "?": # When the charactor to check is a joker, continue as wel
                continue
            else: # instruction and chunk character does not corespond, so this length is not the solution
                return False
    return True


def part2(input):
    l = ''.join(input)
    # Step 1: split the string in increasingly large chunks
    for i in range(1,len(l)): 
        chunks = list(chunk_string(l, i))
        # Step 2: Check if the first chunk can be repeeated over the rest over the chunks (if so, this is the length, if not make the chunk one larger and check again)
        instruction = chunks[0]
        valid = check_instructions(instruction, chunks[1:])
        if valid:
            return i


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