import sys
sys.setrecursionlimit(2000)


fix = lambda f : (
        (lambda x : f(lambda v : x(x)(v)))
        (lambda x : f(lambda v : x(x)(v)))
)

FILENAME = "input.txt"

waypoint_order = {
        "r": 0,
        "o": 1,
        "y": 2,
        "g": 3,
        "b": 4,
        "v": 5
}

def forward_dist(waypoint_from, waypoint_to):
    diff = (waypoint_order[waypoint_to] - waypoint_order[waypoint_from]) % len(waypoint_order)
    return len(waypoint_order) if diff == 0 else diff

with open(FILENAME) as infile:
    program = infile.readline().strip("\n")

total_dist = fix(
    lambda f: (
        lambda curr: lambda l:
        0 if (print(f"curr: {curr}, l: {l}, fwd_dist: {forward_dist(curr, l[0]) if len(l) > 0 else 0}") or len(l) == 0) else
        (forward_dist(curr, l[0]) + f(l[0])(l[1:]))
    )
)("r")(program)

print(total_dist)
