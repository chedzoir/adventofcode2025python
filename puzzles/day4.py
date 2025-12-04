from adventofcode import load_content

content = load_content(4)

testData = [
    "..@@.@@@@.",
    "@@@.@.@.@@",
    "@@@@@.@.@@",
    "@.@@@@..@.",
    "@@.@@@@.@@",
    ".@@@@@@@.@",
    ".@.@.@.@@@",
    "@.@@@.@@@@",
    ".@@@@@@@@.",
    "@.@.@@@.@."
]

def get_cell(rows, x, y):
    if y < 0 or y >= len(rows) or x < 0 or x >= len(rows[0]):
        return None
    
    return rows[y][x]

def get_neighbours(x,y):
    neighbours = []
    for y_delta in [-1,0,1]:
        for x_delta in [-1,0,1]:
            if y_delta == 0 and x_delta == 0:
                continue
            neighbours.append((x+x_delta,y+y_delta))
    return neighbours

def remove_roles(rows):
    res = 0

    cells = []
    for y, row in enumerate(rows):
        for x, cell in enumerate(row):
            if (cell == "@"):
                neighbour_vals =  [ get_cell(rows, xn, yn) for (xn,yn) in get_neighbours(x,y)]
                count_of_occupied = [ n for n in neighbour_vals if n == "@"]

                if len(count_of_occupied) < 4:
                    res += 1
                    cells.append((x,y))

    for (x,y) in cells:
        rows[y][x] = "."

    return res, rows


def part1(rows):
    new_rows = [list(row) for row in rows]
    res, new_rows = remove_roles(new_rows)
    return res

def part2(rows):

    new_rows = [list(row) for row in rows]
    res, new_rows = remove_roles(new_rows)
    
    last_count = res
    while last_count > 0:
        removed, new_rows = remove_roles(new_rows)
        res += removed
        last_count = removed

    return res

print("Part 1")
print(f"Test : {part1(testData)}")
print(f"Actual : {part1(content)}")

print("Part 2")
print(f"Test : {part2(testData)} ")
print(f"Actual : {part2(content)} ")
