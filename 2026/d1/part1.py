# TODO: functional approach:
#
# fix = lambda f : (
#         (lambda x : f(lambda v : x(x)(v)))
#         (lambda x : f(lambda v : x(x)(v)))
# )


FILENAME = "input.txt"

ids = {}

with open(FILENAME) as infile:
    for id in infile.readlines():
        id = int(id)
        if id not in ids:
            ids[id] = 0

        ids[id] += 1
        

id_counts = sorted(((ids[id], id) for id in ids), reverse=True)
id1 = id_counts[0][1]
id2 = id_counts[1][1]
id3 = id_counts[2][1]

print(f"{id1} * {id2} * {id3}")
print(f"{id1 * id2 * id3}")
