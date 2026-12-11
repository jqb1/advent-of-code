def part_1(lines):
    total = 0
    for line in lines:
        line = line.strip()
        found = False
        for div_by in range(1, len(line)):
            if found:
                continue
            rows = [list(line[i:i+div_by]) for i in range(0, len(line), div_by)]
            broke = False
            for c in range(div_by):
                col = [r[c] if c < len(r) else "?" for r in rows]
                if len(set(col) - {"?"}) > 1:
                    broke = True
                    break
            if not broke:
                total += div_by
                found = True
                print(line, div_by)
        if not found:
            total += len(line)
    print(total)


if __name__ == "__main__":
    with open("input.txt") as f:
        lines = f.readlines()
        part_1(lines)
        part_1(["".join(line.strip() for line in lines)])
