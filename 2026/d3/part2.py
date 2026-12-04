import sys
sys.setrecursionlimit(2000)


fix = lambda f : (
        (lambda x : f(lambda v : x(x)(v)))
        (lambda x : f(lambda v : x(x)(v)))
)

FILENAME = "input.txt"

with open(FILENAME) as infile:
    grid = [l.strip("\n") for l in infile.readlines()]

trees = set()
for i in range(len(grid)):
    for j in range(len(grid[i])):
        if grid[i][j] == '#':
            trees.add((i, j))

edges = set()
for t in trees:
    for t2 in trees:
        if t != t2:
            edges.add((t, t2))


print(len(edges))
num_squares = 0
for e in edges:
    # Assuming e1 = (p0, p1), with p0 the top left edge
    p0 = e[0]
    p1 = e[1]

    dx = p1[0] - p0[0]
    dy = p1[1] - p0[1]

    if dx <= 0 or dy < 0:
        continue

    p2 = (p1[0] - dy, p1[1] + dx)
    p3 = (p0[0] - dy, p0[1] + dx)

    if p2 in trees and p3 in trees:
        num_squares += 1

# Each directed edge can belong up to 1 square, but each edge on the square counts as 1
print(num_squares)

