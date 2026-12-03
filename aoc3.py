import numpy as np

file_path = "data/aoc3.txt"

ex1 = """..#....
....#..
.#....#
...#...
#....#.
..#....
....#..
"""


def find_next_corner(r1, c1, r2, c2):
    d_c = c2 - c1
    d_r = r2 - r1

    r3, c3 = r2 + d_c, c2 - d_r

    return r3, c3


def process_text(file):
    mat = np.array([list(line) for line in file.splitlines()])
    return mat


#################### TASK 1 ####################

with open(file_path, "r") as file:
    #mat = process_text(ex1)
    mat = process_text(file.read())

trees = list(zip(*np.where(mat == "#")))
rows, cols = mat.shape
n_squares = 0

for i, (r1, c1) in enumerate(trees):
    for (r2, c2) in trees[i + 1:]:

        if r1 != r2:
            continue

        d = c2 - c1

        if r1 + d < rows and c1 + d < cols \
           and mat[r1 + d, c1] == "#" and mat[r1 + d, c1 + d] == "#":
            n_squares += 1

print(f"Number of squares: {n_squares}")


#################### TASK 2 ####################

squares = set()

for i, (r1, c1) in enumerate(trees):
    for (r2, c2) in trees[i + 1:]:

        r3, c3 = find_next_corner(r1, c1, r2, c2)

        if 0 <= r3 < rows and 0 <= c3 < cols and mat[r3, c3] == "#":

            r4, c4 = find_next_corner(r2, c2, r3, c3)

            if 0 <= r4 < rows and 0 <= c4 < cols and mat[r4, c4] == "#":
                squares.add(frozenset({(r1, c1), (r2, c2), (r3, c3), (r4, c4)}))

print(f"Number of squares: {len(squares)}")