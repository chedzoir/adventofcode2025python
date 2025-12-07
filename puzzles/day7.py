from adventofcode import load_content

content = load_content(7)

testData = [
    ".......S.......",
    "...............",
    ".......^.......",
    "...............",
    "......^.^......",
    "...............",
    ".....^.^.^.....",
    "...............",
    "....^.^...^....",
    "...............",
    "...^.^...^.^...",
    "...............",
    "..^...^.....^..",
    "...............",
    ".^.^.^.^.^...^.",
    "..............."
]

def walk_path(rows):
    start_pos = (rows[0].find("S"), 0)
    tachynon_locations = [[start_pos]]

    splits = []
    counts = {}
    counts[start_pos] = 1

    for _row in rows[1:]:
        new_counts = {}

        last_tachyons = tachynon_locations[-1]
        next_tachyons = []

        for tachyon in last_tachyons:
            (x,y) = tachyon
            paths_to_this_point = counts[(x,y)]
        
            if rows[y+1][x] == ".":
                next_tachyons.append((x,y+1))
                new_counts[(x,y+1)] = paths_to_this_point if (x,y+1) not in new_counts else paths_to_this_point + new_counts[(x,y+1)]
            else:
                splits.append((x,y+1))
                next_tachyons.append((x-1, y+1))
                next_tachyons.append((x+1, y+1))
                new_counts[(x+1,y+1)] = paths_to_this_point if (x+1,y+1) not in new_counts else paths_to_this_point + new_counts[(x+1,y+1)]
                new_counts[(x-1,y+1)] = paths_to_this_point if (x-1,y+1) not in new_counts else paths_to_this_point + new_counts[(x-1,y+1)]

        counts = new_counts
         
        tachynon_locations.append(list(set(next_tachyons)))

    return splits, counts


def part1(rows):
    splits, _counts = walk_path(rows)
    return len(set(splits))
    
def part2(rows):
    _splits, counts = walk_path(rows)

    return sum(counts.values())

print("Part 1")
print(f"Test : {part1(testData)}")
print(f"Actual : {part1(content)}")

print("Part 2")
print(f"Test : {part2(testData)} ")
print(f"Actual : {part2(content)} ")
