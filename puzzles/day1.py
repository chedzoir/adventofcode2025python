from adventofcode import load_content

content = load_content(1)

test_date = [
    "L68",
"L30",
"R48",
"L5",
"R60",
"L55",
"L1",
"L99",
"R14",
"L82"
]

def spin_the_wheel(rows, method):
    res = 0
    pos = 50
    was_at_zero = False
    for row in rows:
        direction = row[0]
        distance = int(row[1:])

        actual_move = distance % 100
        if direction == "L":
            pos -= actual_move
        elif direction == "R":
            pos += actual_move

        new_pos = pos % 100

        # If we're at zero add 1
        if new_pos == 0:
            res += 1

        if method == "0x434C49434B":
            # If we're going to go around the clock, count the times around
            res += int((distance - actual_move) / 100)

            # If we've gone past 0 and we weren't at zero before then we passed zero
            if not was_at_zero and (pos > 100 or pos < 0):
                res += 1

        pos = new_pos
        was_at_zero = pos == 0
    return res    

def part1(rows):
    return spin_the_wheel(rows, "")
    
def part2(rows):
    return spin_the_wheel(rows, "0x434C49434B")

print("Part 1")
print(f"Test : {part1(test_date)}")
print(f"Actual : {part1(content)}")

print("Part 2")
print(f"Test : {part2(test_date)} ")
print(f"Actual : {part2(content)} ")
