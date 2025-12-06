from adventofcode import load_content
import math

content = load_content(6, False)

testData = [
    "123 328  51 64 ",
    " 45 64  387 23 ",
    "  6 98  215 314",
    "*   +   *   + "
]

def part1(rows):

    calcs = [row.split() for row in rows]

    results = []
    for idx, operator in enumerate(calcs[-1]):
        vals = [int(c[idx]) for c in calcs[:-1]]
        if (operator == "+"):
            results.append(sum(vals))
        else:
            results.append(math.prod(vals))

    return sum(results)

def concatenate(row):
    operator = None
    res = ""

    for c in row:
        if c in ("*", "+"):
            operator = c
        elif c not in ( " ", "\n"):
            res = res + c

    return res, operator
        

def transpose(grid):

    column_count = max(len(row) for row in grid)

    result = [[] for _ in range(column_count)]

    for row in grid:
        for idx, char in enumerate(list(row)):
            result[idx].append(char)

    result.append([])
    return result

def part2(rows):
    sheet = transpose(rows)

    current_operator = None
    vals = []
    results = []
    for row in sheet:
        val, operator = concatenate(row)
        if val == "":

            if current_operator == "+":
                results.append(sum(vals))
            elif current_operator == "*":
                results.append(math.prod(vals))

            current_operator = None
            vals = []
        else:
            if operator is not None:
                current_operator = operator
            vals.append(int(val))

    return sum(results)

print("Part 1")
print(f"Test : {part1(testData)}")
print(f"Actual : {part1(content)}")

print("Part 2")
print(f"Test : {part2(testData)} ")
print(f"Actual : {part2(content)} ")
