# --- Part Two ---
# You're sure that's the right password, but the door won't open. You knock, but nobody answers. You build a snowman while you think.

# As you're rolling the snowballs for your snowman, you find another security document that must have fallen into the snow:

# "Due to newer security protocols, please use password method 0x434C49434B until further notice."

# You remember from the training seminar that "method 0x434C49434B" means you're actually supposed to count the number of times any click causes the dial to point at 0, regardless of whether it happens during a rotation or at the end of one.

# Following the same rotations as in the above example, the dial points at zero a few extra times during its rotations:

# The dial starts by pointing at 50.
# The dial is rotated L68 to point at 82; during this rotation, it points at 0 once.
# The dial is rotated L30 to point at 52.
# The dial is rotated R48 to point at 0.
# The dial is rotated L5 to point at 95.
# The dial is rotated R60 to point at 55; during this rotation, it points at 0 once.
# The dial is rotated L55 to point at 0.
# The dial is rotated L1 to point at 99.
# The dial is rotated L99 to point at 0.
# The dial is rotated R14 to point at 14.
# The dial is rotated L82 to point at 32; during this rotation, it points at 0 once.
# In this example, the dial points at 0 three times at the end of a rotation, plus three more times during a rotation. So, in this example, the new password would be 6.

# Be careful: if the dial were pointing at 50, a single rotation like R1000 would cause the dial to point at 0 ten times before returning back to 50!

# Using password method 0x434C49434B, what is the password to open the door?

input_path = "puzzle_2.txt"
with open(input_path, "r") as file:
    max = 100
    min = 0

    dial = 50
    z_count = 0

    for line in file:
        direction = line[0]
        count = int(line.rpartition(direction)[2])

        if direction == "L":
            new_dial = dial - count

        if direction == "R":
            new_dial = dial + count

        if new_dial == 0:
            z_count += 1
        elif new_dial < min and dial > min:
            abs_new_dial = abs(new_dial)
            z_count += int(abs_new_dial / max) + 1
        elif new_dial < min:
            abs_new_dial = abs(new_dial)
            z_count += int(abs_new_dial / max)
        elif new_dial >= max:
            z_count += int(new_dial / max)

        dial = new_dial % max

    print(z_count)
