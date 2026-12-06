#Day_01.py

#open the input file and create a dict
with open(r'inputs/inpt_day01.txt') as file:
    lines = file.read().splitlines()

num_codes = {}

# create kvp's the key being the code and the value being the number of occurrences
for line in lines:
    if num_codes.get(line, -1) == -1:
        num_codes[line] = 1
    else:
        num_codes[line] = num_codes[line] + 1

# get the highest occurrence codes and multiply them together

mult = 1
curr_code = 0

for i in range (0,3):
    curr_code = max(num_codes, key=num_codes.get)
    mult = mult * int(curr_code)
    num_codes.pop(curr_code)

print(mult)

## part 2

mult2 = 1
curr_code = 0

for i in range (0,3):
    curr_code = min(num_codes, key=num_codes.get)
    mult2 = mult2 * int(curr_code)
    num_codes.pop(curr_code)

print(mult2)
