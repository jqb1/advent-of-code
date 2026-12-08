def part_1(lines):
    squares = 0
    map_matr = [[col for col in row.strip()] for row in lines]
    for r, row in enumerate(map_matr):
        for k, spot in enumerate(row):
            if spot == "#":
                squares += check_square(map_matr, r, k)
    print(squares)

def check_square(map_matr, r, k):
    square_num = 0
    map_size = len(map_matr)
    for i in range(k+1, map_size):
        if map_matr[r][i] == "#":
            side_l = i - k
            ## if

            if k+side_l >= map_size or r+side_l >= map_size:
                continue
            if map_matr[r][k] == "#" and map_matr[r][k+side_l] == "#" and map_matr[r+side_l][k] == "#" and map_matr[r+side_l][k+side_l] == "#":
                square_num += 1
                print("matched", r, k, i-k)
    return square_num


if __name__ == "__main__":
    with open("input.txt") as f:
        part_1(f.readlines())