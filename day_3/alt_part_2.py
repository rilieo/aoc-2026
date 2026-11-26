def part_1(banks: list[int]) -> int:
    max_sum = 0
    for bank in banks:
        bank_str = str(bank)
        max_first_digit, max_battery_idx = "0", 0
        max_second_digit = "0"
        # don't want to compare the last battery
        for i in range(len(bank_str)-1):
            if int(bank_str[i]) > int(max_first_digit):
                max_battery_idx = i
                max_first_digit = bank_str[i]

        for i in range(max_battery_idx+1, len(bank_str)):
            if int(bank_str[i]) > int(max_second_digit):
                max_second_digit = bank_str[i]

        num = max_first_digit + max_second_digit
        max_sum += int(num)

    return max_sum
    
def part_2(banks: list[int]) -> int:
    """
    Find length of each bank
    Since you need 12 digits, you can just iterate up to length - 12
        to find the first digit
    
    For each digit, you can just iterate up to length - (needed digits left)
    When length of digits left = needed digits left, the rest can be added to the digits to make the number
    """
    def find_max_joltage(bank: str, length: int) -> str:
        max_joltage = ""
        start = 0

        for i in range(12, 0, -1):
            max_num, max_idx = "0", start
            end = length - i + 1
            for j in range(start, end):
                if int(bank[j]) > int(max_num):
                    max_num = bank[j]
                    max_idx = j

            max_joltage += max_num
            start = max_idx + 1

        return max_joltage
    
    max_sum = 0
    for bank in banks:
        bank_str = str(bank)
        length = len(bank_str)

        max_joltage = find_max_joltage(bank_str, length)
        max_sum += int(max_joltage)

    return max_sum

with open("input.txt") as data:
    banks = []
    for batteries in data:
        banks.append(int(batteries))

    print(f"part_1={part_1(banks)}")
    print(f"part_2={part_2(banks)}")
