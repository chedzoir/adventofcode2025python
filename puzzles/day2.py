import math
from adventofcode import load_content

content = load_content(2)

test_data = ["11-22,95-115,998-1012,1188511880-1188511890,222220-222224,1698522-1698528,446443-446449,38593856-38593862,565653-565659,824824821-824824827,2121212118-2121212124"]

def find_repeated_digits(lower, upper):
    if len(lower) % 2 == 1:
        return 0

    res = 0
    mid_point = int(len(lower)/2)
    start = int(lower[0:mid_point])
    end = int(upper[0:mid_point])

    lower_limit = int(lower)
    upper_limit = int(upper)

    for t in range(start, end+1):
        val_to_check = int(str(t) + str(t))
        if val_to_check >= lower_limit and val_to_check <= upper_limit:
            # print(lower, val_to_check, upper)
            res += val_to_check

    return res

def part1(rows):

    result = 0
    for row in rows[0].split(","):
        ranges = row.split("-")
        lower = ranges[0]
        upper = ranges[1]

        if len(lower) == len(upper):
            result += find_repeated_digits(lower, upper)
        else:            
            lower_digits = math.floor(math.log(int(lower),10))
            upper_digits = math.floor(math.log(int(upper),10))
            for i in range(lower_digits, upper_digits + 1):
                lower_lim = int(max(int(lower), math.pow(10, i)))
                upper_lim = int(min(int(upper), math.pow(10, i+1)-1))
                result += find_repeated_digits(str(lower_lim), str(upper_lim))


    return result

def crate_repeat_sequences(lower, upper, repeat_length):
    if len(lower) % repeat_length > 0 or int(len(lower) / repeat_length) == 1:
        return []

    start = int(lower[0:repeat_length])
    end = int(upper[0:repeat_length])

    lower_limit = int(lower)
    upper_limit = int(upper)

    res = []
    for t in range(start, end + 1):
        val_to_check = int("".join([str(t) for x in range(int(len(lower) / repeat_length))]))

        if val_to_check >= lower_limit and val_to_check <= upper_limit:
            res.append(val_to_check)        

    return res

def part2(rows):

    res = 0
    for row in rows[0].split(","):
        ranges = row.split("-")
        lower = ranges[0]
        upper = ranges[1]

        repeat_length = 1

        values = []
        while repeat_length < len(upper) / 2 + 1:
            if len(lower) == len(upper):
                values.extend( crate_repeat_sequences(lower, upper, repeat_length))
            else:
                lower_digits = math.floor(math.log(int(lower),10))
                upper_digits = math.floor(math.log(int(upper),10))
                for i in range(lower_digits, upper_digits + 1):
                    lower_lim = int(max(int(lower), math.pow(10, i)))
                    upper_lim = int(min(int(upper), math.pow(10, i+1)-1))
                    values.extend(crate_repeat_sequences(str(lower_lim), str(upper_lim),repeat_length))

            repeat_length += 1

        res += sum(set(values))

    return res

print("Part 1")
print(f"Test : {part1(test_data)}")
print(f"Actual : {part1(content)}")

print("Part 2")
print(f"Test : {part2(test_data)} ")
print(f"Actual : {part2(content)} ")
