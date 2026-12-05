from collections import defaultdict

with open("input.txt") as f:
    d = defaultdict(int)
    for line in f.readlines():
        id_ = line.strip()
        d[id_] += 1
    print(d)
    id_counts = sorted(d.items(), key=lambda x: x[1])
    print(id_counts)
    print(int(id_counts[0][0]) * int(id_counts[1][0]) * int(id_counts[2][0]))
