file_path = "data/aoc2.txt"

ex = "vvvvvv"

#################### TASK 1 ####################

with open(file_path, "r") as file:
    program = file.readline().strip()
#program = ex

wheel = "roygbv"
big = wheel * 3
start = 0
total = 0

for c in program:
    dist = big.index(c, start + 1) - start
    start = (start + dist) % len(wheel)
    total += dist

print(total)


#################### TASK 2 ####################

# When rearranged to maximize distance, the program 
# becomes a sequence of long strings of each color, 
# so the total distance is the length of the program 
# times the distance between the same two colors (6) 
# minus 5 for each time that we change to a new color.
print(len(program) * 6 - 5)