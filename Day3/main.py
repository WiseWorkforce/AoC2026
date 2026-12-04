import os
import timeit
import math
from collections import Counter
import itertools

def open_file(filename):
    d = os.path.dirname(os.path.realpath(__file__))
    f = open(d + "/" + filename)
    f = f.read().split("\n")
    return f

input = open_file("input.txt")
input = [list(x) for x in input]

def part1(input):
    num_lines = len(input)
    num_squares = 0
    for row,line in enumerate(input):
        for col, chr in enumerate(line):
            if chr == "#":
                hashtags_current_row = [idx for idx,x in enumerate(line) if x == "#"]
                for h in hashtags_current_row:
                    if h > col: # Only check squares pointing right
                        #coords to check
                        # (row, col) = left top
                        # (row, h) = right top
                        # (row + (h-col), col) = left bottom
                        # (row + (h-col), h) = right bottom
                        if row + (h-col) < num_lines:
                            coords_to_check = [[row, col], (row, h), (row+(h-col),col), (row+(h-col),h)]
                            if (input[coords_to_check[0][0]][coords_to_check[0][1]] == "#" and 
                                    input[coords_to_check[1][0]][coords_to_check[1][1]] == "#" and
                                    input[coords_to_check[2][0]][coords_to_check[2][1]] == "#" and
                                    input[coords_to_check[3][0]][coords_to_check[3][1]] == "#"):
                                num_squares += 1
    return num_squares

def get_angle(tree1,tree2,tree3):
    a = math.dist(tree1,tree2)
    b = math.dist(tree2, tree3)
    c = math.dist(tree1, tree3)
    step1 = (a*a) + (c*c) - (b*b)
    step2 = 2 * a * c
    cos_c = step1 / step2
    return round(math.degrees(math.acos(cos_c)))

def get_all_trees(input):
    trees = []
    for row,line in enumerate(input):
        for col, chr in enumerate(line):
            if chr == "#":
                trees.append((row,col))
    return trees

def distance_to_all_trees(src, trees):
    dists = {}
    single_dists = []
    for tree in trees:
        if ((tree[0] == src[0] and tree[1] > src[1]) or (tree[0] > src[0])) and src != tree: # same row, should be right
            dist = math.dist(src,tree)
            if dist in dists.keys():
                dists[dist].append(tree)
            else:
                dists[dist] = [tree]
    return dists



def get_fourth_tree(tree1, tree2, tree3):
    # Check if the angle is 90 degrees
    angle = get_angle(tree1, tree2, tree3)
    if angle == 90:
        r = tree3[0] + (tree2[0] - tree1[0])
        c = tree3[1] + (tree2[1] - tree1[1])
        tree4 = (r, c)
        return tree4
    return False


def part2(input):
    trees = get_all_trees(input)
    num_squares = 0
    i = 0
    c = []
    for t1 in trees:
        i += 1
        for t2 in trees:
            if t1 != t2:
                dx = t2[1] - t1[1]
                dy = t2[0] - t1[0]
                # Square 1
                t3 = (t1[0] + dx,t1[1] - dy)
                t4 = (t2[0] + dx,t2[1]-dy)
                if (t3 in trees and t4 in trees):
                    num_squares +=1
                # Square 2
                t3 = (t1[0] - dx, t1[1] + dy)
                t4 = (t2[0] - dx, t2[1] + dy)
                if (t3 in trees and t4 in trees):
                    num_squares +=1
    return int(num_squares/8)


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