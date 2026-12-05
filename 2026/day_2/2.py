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

if __name__ == "__main__":
    with open("input.txt") as f:
        p1(f.read())