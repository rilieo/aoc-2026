START = 50

def part_1(data, current, count):
    for line in data:
        direction, rotation = line[0], int(line[1:])

        rotation = -1 * rotation if direction == "L" else rotation
        current = (current + rotation) % 100

        if current == 0: count += 1
    return count

def part_2(data, current, count):
    for line in data:
        direction, rotation = line[0], int(line[1:])
        count += abs(rotation) // 100

        remainder_rotation = rotation % 100
        remainder_rotation = -1 * remainder_rotation if direction == "L" else remainder_rotation
        new_current = (current + remainder_rotation)

        if (remainder_rotation > 0 and new_current >= 100) or (remainder_rotation < 0 and new_current < 1 and current > 0):
            count += 1

        current = new_current % 100

    return count

with open("input.txt") as data:
    print(f"part 1={part_1(data, START, 0)}")

with open("input.txt") as data:
    print(f"part 2={part_2(data, START, 0)}")