from adventofcode import load_content

content = load_content(3)

test_data = [
    "987654321111111",
    "811111111111119",
    "234234234234278",
    "818181911112111"
]

def find_first_highest_digit(batteries):
    digit = 0
    index = 0

    for t in batteries:
        if (int(t) > digit):
            digit = int(t)
            index = batteries.index(t)

    return [digit, index]



def find_joltage(batteries, number_of_batteries = 12):
    result = 0
    curr_index = -1
    for t in range(number_of_batteries):
        [digit, index] = find_first_highest_digit(batteries[curr_index+1:len(batteries)-number_of_batteries+1+t])
        result = result * 10 + digit
        curr_index += index + 1

    return result

def part1(rows):

    result = 0
    for row in rows:
        result += find_joltage(row, 2)
    return result

def part2(rows):
    result = 0
    for row in rows:
        result += find_joltage(row)

    return result

print("Part 1")
print(f"Test : {part1(test_data)}")
print(f"Actual : {part1(content)}")

print("Part 2")
print(f"Test : {part2(test_data)} ")
print(f"Actual : {part2(content)} ")
