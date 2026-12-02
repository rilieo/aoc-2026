from collections import defaultdict

waypoints = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5
}

def calculate_distance(program: str) -> int:
    length = 6
    distance = waypoints[program[0]] if program[0] != "r" else length

    for i in range(len(program)-1):
        curr, next_pt = program[i], program[i+1]
        if waypoints[next_pt] > waypoints[curr]:
            distance += (waypoints[next_pt] - waypoints[curr])
        else:
            distance += (length - waypoints[curr] + waypoints[next_pt])

    return distance

def part_1(program: str) -> int:
    return calculate_distance(program)

def part_2(program: str) -> int:
    count = defaultdict(int)

    for waypoint in program:
        count[waypoint] += 1

    rearranged = "r" * count["r"]

    for waypoint in "vbgyo":
        rearranged += (waypoint * count[waypoint])

    return calculate_distance(rearranged)

with open("test_1.txt") as data:
    for program in data:
        print(f"part_1={part_1(program.strip())}")

with open("test_2.txt") as data:
    for program in data:
        print(f"part_2={part_2(program.strip())}")

with open("input.txt") as data:
    program = ""
    for line in data:
        program += line.strip()
    print(f"part_1={part_1(program)}")
    print(f"part_2={part_2(program)}")


