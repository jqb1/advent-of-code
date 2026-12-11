from collections import deque


def part_1(lines):
    buttons = [line[1:-1] for line in lines[0].split()]
    possible = ['0']
    results = set(possible)
    q = deque([('0', 0)])

    while q:
        cur_res, step = q.popleft()
        results.add(cur_res)
        if step >= 3:
            continue
        for button in buttons:
            q.append((process_instr(cur_res, button), step+1))
    print(results)
    print(sum(int(r) for r in results))


def decor(func):
    def inner(*args):
        print(*args)
        r = func(*args)
        print(r)
        return r
    return inner


@decor
def process_instr(inpt: str, instr: str) -> str:
    if len(instr) == 1 and instr.isdigit():
        return str(int(inpt + instr))
    elif '->' in instr:
        return str(int(inpt.replace(instr[0], instr[-1])))
    elif '*' in instr:
        return str(int(inpt) * int(instr[-1]))
    elif '/' in instr:
        return str(int(inpt) // int(instr[-1]))
    elif 'oct' in instr:
        return oct(int(inpt))[2:]
    elif 'bksp' in instr:
        return inpt[:-1] if len(inpt) > 1 else '0'


if __name__ == "__main__":
    with open("input.txt") as f:
        lines = f.readlines()
        part_1(lines)
