import sys
sys.setrecursionlimit(2000)


fix = lambda f : (
        (lambda x : f(lambda v : x(x)(v)))
        (lambda x : f(lambda v : x(x)(v)))
)

FILENAME = "input.txt"

with open(FILENAME) as infile:
    grid = [l.strip("\n") for l in infile.readlines()]

def forms_square(t1, t2, t3, t4):
    ds = []
    for (p1, p2) in [(t1, t2), (t1, t3), (t1, t4), (t2, t3), (t2, t4), (t3, t4)]:
        ds.append(dist(p1, p2))

    ds.sort()

    return ds[0] == ds[1] and ds[1] == ds[2] and ds[2] == ds[3] and ds[4] == ds[5] and 2*ds[0] == ds[4]

def dist(p1, p2):
    return (p2[0] - p1[0])**2 + (p2[1] - p1[1])**2

trees = []
for i in range(len(grid)):
    for j in range(len(grid[i])):
        if grid[i][j] == '#':
            trees.append((i, j))

edges_by_length = {}
for i in range(len(trees)):
    for j in range(i+1, len(trees)):
        d = dist(trees[i], trees[j])
        if d not in edges_by_length:
            edges_by_length[d] = []
        edges_by_length[d].append((trees[i], trees[j]))

squares_by_edge = {}
squares = set()

print(edges_by_length.keys())
for d in sorted(edges_by_length.keys()):
    print(f"edges of length {d}, {len(edges_by_length[d])}")
    for i in range(len(edges_by_length[d])):
        e1 = edges_by_length[d][i]

        for j in range(i+1, len(edges_by_length[d])):
            e2 = edges_by_length[d][j]
            if squares_by_edge.get(e2, 0) >= 2:
                continue

            points = set([e1[0], e1[1], e2[0], e2[1]])
            if len(points) < 4:
                continue

            if forms_square(e1[0], e1[1], e2[0], e2[1]):
                sq = sorted([e1[0], e1[1], e2[0], e2[1]])
                squares.add((sq[0], sq[1], sq[2], sq[3]))
                if e1 not in squares_by_edge:
                    squares_by_edge[e1] = 0
                if e2 not in squares_by_edge:
                    squares_by_edge[e2] = 0

                squares_by_edge[e1] += 1
                squares_by_edge[e2] += 1

            if squares_by_edge.get(e1, 0) >= 2:
                break

print(len(squares))

