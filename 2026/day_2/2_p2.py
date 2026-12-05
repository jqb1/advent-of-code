from collections import defaultdict


def p1(program):
    distance = 0
    cur_w = 0
    waypoints = ["r", "o", "y", "g", "b", "v"]
    for step in program:
        cur_w += 1
        distance += 1
        cur_w = cur_w % len(waypoints)
        while waypoints[cur_w] != step:
            cur_w += 1
            distance += 1
            cur_w = cur_w % len(waypoints)
        print(distance)


def p2():
    with open("input.txt") as f:
        distance = 0
        cur_w = 5
        waypoints = ['v', 'b', 'g', 'y', 'o', 'r']
        res = ''
        program = defaultdict(int)
        c = 0
        for step in f.read():
            program[step] += 1
            c += 1

        for _ in range(c):
            while program[waypoints[cur_w]] <= 0:
                cur_w += 1
                distance += 1
                cur_w = cur_w % len(waypoints)
            program[waypoints[cur_w]] -= 1
            res += waypoints[cur_w]
        print(res)
        print(p1(res))

p2()
