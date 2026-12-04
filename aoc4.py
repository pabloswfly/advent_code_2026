file_path = "data/aoc4.txt"

ex = """rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
"""

ex2= """rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r
"""

def process_text(file):
    mat = [line for line in file.splitlines()]
    return mat


def find_min_length(code):
  
  for length in range(1, len(code)):

    inst = ["?"] * length
    is_valid = True

    for i in range(0, len(code)):

      if code[i] == "?":
        continue
      
      next_i = i % length

      if inst[next_i] == "?":
        inst[next_i] = code[i]
        continue
      
      if inst[next_i] != code[i]:
        is_valid = False
        break
      
    if is_valid:
      return length
    
  return len(code)


#################### TASK 1 ####################

with open(file_path, "r") as file:
    #barcodes = process_text(ex2)
    barcodes = process_text(file.read())

print(sum((find_min_length(code) for code in barcodes)))

#################### TASK 2 ####################

mega_code = "".join(barcodes)
print(find_min_length(mega_code))