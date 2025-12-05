from adventofcode import load_content

content = load_content(5)

testData = [
    "3-5",
    "10-14",
    "16-20",
    "12-18",
    "",
    "1",
    "5",
    "8",
    "11",
    "17",
    "32"
]

def parse_data(rows):
    ranges = []
    ingredients = []
    for row in rows:
        if row != "":
            if row.find("-") > 0:
                ranges.append( [ int(t) for t in row.split("-")])
            else:
                ingredients.append(int(row))

    return [ranges, ingredients]


def ingredient_in_range(ingredient, ranges):
    return any(r[0] <= ingredient <= r[1] for r in ranges)


def part1(rows):
    [ranges, ingredients] = parse_data(rows)

    return len([i for i in ingredients if ingredient_in_range(i, ranges)])

def ranges_overlap(range1, range2):
    res = range1[0] <= range2[1] and range1[1] >= range2[0]
    return res

def part2(rows):

    [ranges, _ingredients] = parse_data(rows)

    sorted_ranges = sorted(ranges)

    distinct_ranges = []

    for r in sorted_ranges:
        found = False
        for overlapping in distinct_ranges:
            if found := any(ranges_overlap(r, r1) for r1 in overlapping):
                overlapping.append(r)

        if not found:
            distinct_ranges.append([r])

    res = 0
    for dr in distinct_ranges:
        start = min(r[0] for r in dr)
        end = max(r[1] for r in dr)

        res += end - start + 1

    return res

print("Part 1")
print(f"Test : {part1(testData)}")
print(f"Actual : {part1(content)}")

print("Part 2")
print(f"Test : {part2(testData)} ")
print(f"Actual : {part2(content)} ")
