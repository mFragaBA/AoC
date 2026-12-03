import sys
sys.setrecursionlimit(2000)


fix = lambda f : (
        (lambda x : f(lambda v : x(x)(v)))
        (lambda x : f(lambda v : x(x)(v)))
)

FILENAME = "input.txt"

with open(FILENAME) as infile:
    grid = [l.strip("\n") for l in infile.readlines()]

def has_square(i, j, u, v):
    return (u-i) == (v-j) and grid[u][v] == '#' and grid[i][v] == '#' and grid[u][j] == '#'

num_squares = 0
for i in range(len(grid)):
    for j in range(len(grid[i])):
        if grid[i][j] != '#':
            continue

        for u in range(i+1, len(grid)):
            for v in range(j+1, len(grid[u])):
                if has_square(i, j, u, v):
                    print(f"has square at ({i},{j})-({u},{v})")
                    num_squares += 1

print(num_squares)
