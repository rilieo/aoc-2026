"""
Sum of all invalid ids, which are any sequence of repeating numbers
"""

def part_1(ids: list[str]) -> int:
    sum_of_invalids = 0

    for ide in ids:
        start, end = ide.split("-")
        start, end = int(start), int(end)

        for num in range(start, end+1):
            num_str = str(num)

            if len(num_str) % 2 != 0:
                continue

            first_half = num_str[len(num_str) // 2:]
            second_half = num_str[:len(num_str) // 2]

            if first_half == second_half:
                sum_of_invalids += num

    return sum_of_invalids

def part_2(ids: list[str]) -> int:
    sum_of_invalids = 0

    def is_invalid(num: str, length: int) -> bool:
        for candidate in range(1, length // 2 + 1):
            if length % candidate == 0:
                ptr1, ptr2 = 0, candidate

                while ptr2 < length:
                    inner_ptr1, inner_ptr2 = ptr1, ptr2
                    while inner_ptr1 < candidate:
                        if num[inner_ptr1] != num[inner_ptr2]:
                            break

                        inner_ptr1 += 1
                        inner_ptr2 += 1

                    if inner_ptr1 < candidate:
                        break

                    ptr2 += candidate

                if ptr2 == length:
                    return True

        return False

    for ide in ids:
        start, end = ide.split("-")
        start, end = int(start), int(end)

        for num in range(start, end+1):
            num_str = str(num)
            length = len(num_str)

            if is_invalid(num_str, length):
                sum_of_invalids += num

    return sum_of_invalids

with open("input.txt") as data:
    ids = []
    for line in data:
        ids = line.split(",")

    print(f"part_1={part_1(ids)}")
    print(f"part_2={part_2(ids)}")
