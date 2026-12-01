file_path = "data/aoc1.txt"

ex = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""

#################### TASK 1 ####################

from collections import Counter
from math import prod

counts = Counter(map(int, open(file_path)))
#counts = Counter(map(int, ex.strip().split("\n")))
common = counts.most_common()

print(prod(k for k, _ in common[:3]))   # top 3 most common

#################### TASK 2 ####################
print(prod(k for k, _ in common[-3:]))  # 3 least common