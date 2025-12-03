# The escalator doesn't move. The Elf explains that it probably needs more joltage to overcome the static friction of the system and hits the big red "joltage limit safety override" button. You lose count of the number of times she needs to confirm "yes, I'm sure" and decorate the lobby a bit while you wait.

# Now, you need to make the largest joltage by turning on exactly twelve batteries within each bank.

# The joltage output for the bank is still the number formed by the digits of the batteries you've turned on; the only difference is that now there will be 12 digits in each bank's joltage output instead of two.

# Consider again the example from before:

# 987654321111111
# 811111111111119
# 234234234234278
# 818181911112111
# Now, the joltages are much larger:

# In 987654321111111, the largest joltage can be found by turning on everything except some 1s at the end to produce 987654321111.
# In the digit sequence 811111111111119, the largest joltage can be found by turning on everything except some 1s, producing 811111111119.
# In 234234234234278, the largest joltage can be found by turning on everything except a 2 battery, a 3 battery, and another 2 battery near the start to produce 434234234278.
# In 818181911112111, the joltage 888911112111 is produced by turning on everything except some 1s near the front.
# The total output joltage is now much larger: 987654321111 + 811111111119 + 434234234278 + 888911112111 = 3121910778619.

# What is the new total output joltage?

# Your puzzle answer was 172981362045136.

input_path = "puzzle2.txt"
ttl_battery_required = 12


def find_largest_from_sub_bank(sub_bank, sub_bank_length):
    largest = sub_bank[0]
    for i in range(1, sub_bank_length):
        if int(sub_bank[i]) > int(largest):
            largest = sub_bank[i]
    return largest


def find_largest_from_bank(bank, count=0):
    if count == ttl_battery_required:
        return ""

    sub_bank_length = len(bank) - (ttl_battery_required - count - 1)
    sub_bank = bank[:sub_bank_length]

    largest = find_largest_from_sub_bank(sub_bank, sub_bank_length)

    remaining_bank = bank[bank.index(largest) + 1 :]
    return largest + find_largest_from_bank(remaining_bank, count + 1)


with open(input_path, "r") as file:
    sum = 0
    for bank in file:
        bank = bank.strip()
        selected = find_largest_from_bank(bank)
        sum += int(selected)

    print(sum)
