from adventofcode import load_content
import math

content = load_content(8)

testData = [
    "162,817,812",
"57,618,57",
"906,360,560",
"592,479,940",
"352,342,300",
"466,668,158",
"542,29,236",
"431,825,988",
"739,650,466",
"52,470,668",
"216,146,977",
"819,987,18",
"117,168,530",
"805,96,715",
"346,949,466",
"970,615,88",
"941,993,340",
"862,61,35",
"984,92,344",
"425,690,689"
]

def parse_row(row):
    [x,y,z] = row.split(",")
    return (int(x),int(y),int(z))

def calc_distance(point1, point2):
    (x1,y1,z1) = point1
    (x2,y2,z2) = point2

    return math.sqrt(math.pow(x1-x2,2) + math.pow(y1-y2,2) + math.pow(z1-z2,2))

def add_to_circuit(circuits, points):
    [pt1, pt2] = points
    if len(circuits) == 0:
        circuits.append(set([pt1, pt2]))
        return True, circuits

    pt1_cir = None
    pt2_cir = None

    new_circuits = []
    done = True
    for circuit in circuits:
        if pt1 in circuit:
            pt1_cir = circuit
        elif pt2 in circuit:
            pt2_cir = circuit
        else:
            new_circuits.append(circuit)

    if pt1_cir is not None and pt2_cir is not None:
        new_circuits.append(pt1_cir | pt2_cir)
    elif pt1_cir is not None:
        pt1_cir.add(pt2)
        new_circuits.append(pt1_cir)
    elif pt2_cir is not None:
        pt2_cir.add(pt1)
        new_circuits.append(pt2_cir)
    else:
        new_circuits.append(set([pt1, pt2]))

    return done, new_circuits



def get_distances(rows):

    points = [ parse_row(row) for row in rows]

    distances = {}
    ct = 0
    for i, pt1 in enumerate(points):
        for j, pt2 in enumerate(points[i+1:]):
            ct += 1
            distance = calc_distance(pt1,pt2)
            distances[distance] = [pt1, pt2]

    return distances

def part1(rows, size = 10):

    distances = get_distances(rows)

    circuits = []

    for i in range(0,size):
        min_dist = min(distances.keys())

        done = False

        while not done:
            done, circuits = add_to_circuit(circuits, distances[min_dist])

        del distances[min_dist]
    
    circuit_sizes = sorted([len(c) for c in circuits], reverse=True)

    return math.prod(circuit_sizes[:3])

def part2(rows):
    distances = get_distances(rows)

    circuits = []

    boxes = len(rows)

    while True:
        min_dist = min(distances.keys())

        done = False

        while not done:
            done, circuits = add_to_circuit(circuits, distances[min_dist])

        if len(circuits[0]) == boxes:
            [pt1, pt2] = distances[min_dist]
            return pt1[0] * pt2[0]
            
        del distances[min_dist]

print("Part 1")
print(f"Test : {part1(testData)}")
print(f"Actual : {part1(content, 1000)}")

print("Part 2")
print(f"Test : {part2(testData)} ")
print(f"Actual : {part2(content)} ")
