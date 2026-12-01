from collections import defaultdict

def multiply_ids(nums: list[int], reverse: bool=False) -> int:
    count = defaultdict(int)
    product = 1

    for num in nums:
        count[num] += 1

    sorted_count = sorted(count.items(), key=lambda x:x[1], reverse=reverse)

    for i in range(3):
        product *= sorted_count[i][0]

    return product

with open("input.txt") as data:
    nums = []
    for num in data:
        nums.append(int(num))

    print(f"part_1={multiply_ids(nums, True)}")
    print(f"part_2={multiply_ids(nums)}")