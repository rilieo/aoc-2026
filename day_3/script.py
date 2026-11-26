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
    max_sum = 0
    for bank in banks:
        bank_str = str(bank)
        length = len(bank_str)

        max_nums = [("0", 0)] * 12

        for i in range(length - 12 + 1):
            first_digit, _ = max_nums[0]
            if int(bank_str[i]) > int(first_digit):
                max_nums[0] = (bank_str[i], i)

        for i in range(11, 0, -1):
            places_to_look = length - i + 1
            prev_max_idx = max_nums[12 - i - 1][1]
            for j in range(prev_max_idx+1, places_to_look):
                curr_digit, _ = max_nums[12 - i]
                if int(bank_str[j]) > int(curr_digit):
                    max_nums[12 - i] = (bank_str[j], j)

        just_digits = ""
        for digit, _ in max_nums:
            just_digits += digit

        max_sum += int(just_digits)
        
    return max_sum

with open("input.txt") as data:
    banks = []
    for batteries in data:
        banks.append(int(batteries))

    print(f"part_1={part_1(banks)}")
    print(f"part_2={part_2(banks)}")
