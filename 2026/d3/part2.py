import sys
sys.setrecursionlimit(2000)


fix = lambda f : (
        (lambda x : f(lambda v : x(x)(v)))
        (lambda x : f(lambda v : x(x)(v)))
)

FILENAME = "input.txt"

with open(FILENAME) as infile:
    grid = [l.strip("\n") for l in infile.readlines()]

def dist(p1, p2):
    return (p2[0] - p1[0])**2 + (p2[1] - p1[1])**2

trees = []
for i in range(len(grid)):
    for j in range(len(grid[i])):
        if grid[i][j] == '#':
            trees.append((i, j))

edges_by_length = {}
for i in range(len(trees)):
    for j in range(len(trees)):
        if i == j:
            continue

        d = dist(trees[i], trees[j])
        e = (trees[i], trees[j])
        if d not in edges_by_length:
            edges_by_length[d] = set()

        edges_by_length[d].add(e)


print(len(edges_by_length))
num_squares = 0
for d in sorted(edges_by_length.keys()):
    print(f"edges of length {d}, {len(edges_by_length[d])}")
    for e in edges_by_length[d]:
        # Assuming e1 = (p0, p1), we can calculate p2 and p3 by rotating 90 degs, remember that rotation is an isomery
        dx = e[1][0] - e[0][0]
        dy = e[1][1] - e[0][1]

        p2 = (e[1][0] - dy, e[1][1] - dx)
        p3 = (p2[0] - dx, p2[1] - dy)

        if (e[1], p2) in edges_by_length[d] and (p2, p3) in edges_by_length[d] and (p3, e[0]) in edges_by_length[d]:
            num_squares += 1

# Each directed edge can belong up to 1 square, but each edge on the square counts as 1
print(num_squares // 4)

