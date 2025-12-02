# The clerk quickly discovers that there are still invalid IDs in the ranges in your list. Maybe the young Elf was doing other silly patterns as well?

# Now, an ID is invalid if it is made only of some sequence of digits repeated at least twice. So, 12341234 (1234 two times), 123123123 (123 three times), 1212121212 (12 five times), and 1111111 (1 seven times) are all invalid IDs.

# From the same example as before:

# 11-22 still has two invalid IDs, 11 and 22.
# 95-115 now has two invalid IDs, 99 and 111.
# 998-1012 now has two invalid IDs, 999 and 1010.
# 1188511880-1188511890 still has one invalid ID, 1188511885.
# 222220-222224 still has one invalid ID, 222222.
# 1698522-1698528 still contains no invalid IDs.
# 446443-446449 still has one invalid ID, 446446.
# 38593856-38593862 still has one invalid ID, 38593859.
# 565653-565659 now has one invalid ID, 565656.
# 824824821-824824827 now has one invalid ID, 824824824.
# 2121212118-2121212124 now has one invalid ID, 2121212121.
# Adding up all the invalid IDs in this example produces 4174379265.

# What do you get if you add up all of the invalid IDs using these new rules?

# Your puzzle answer was 69564213293.

input = "824-1475,967620-1012917,2727216511-2727316897,56345-141494,8811120-8999774,5727326-5922513,935306-961989,76751455-76787170,723458-849157,144648-162230,1597-3207,326085-472746,14-34,66-132,9453977670-9454023729,959903262-960027272,17168-26699,190-332,3351-5602,1-11,371280315-371448887,6252062-6312899,9696887156-9697040132,37-58,32770-52161,6443650762-6443689882,473092-582157,3309726-3347079,852735-912990,8294840594-8294926063,3773964-3884030,7718304-7809359,601947-677833,3434304207-3434405118,449-673,64525269-64702774,31545468-31784543,184451-308951,5771-11485"
id_list = input.split(",")


def factors(num: int):
    end = int(num / 2)
    for i in range(1, end + 1):
        if num % i == 0:
            yield i


def wrap(string: str, width: int):
    sequence = []
    str_len = len(string)
    for i, j in zip(range(0, str_len, width), range(width, str_len + 1, width)):
        sequence.append(string[i:j])
    return sequence


def is_valid(id: str):
    if id.startswith("0"):
        return False

    length = len(id)
    for f in factors(length):
        sequence = wrap(id, f)
        if len(set(sequence)) == 1:
            return False

    return True


sum = 0
for ids in id_list:
    start, end = ids.split("-")
    for i in range(int(start), int(end) + 1):
        if not is_valid(str(i)):
            sum += i
print(sum)
