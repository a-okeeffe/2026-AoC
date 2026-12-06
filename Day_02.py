#Day_02.py

#open the input file and create a dict
with open(r'inputs/inpt_day02.txt') as file:
    instructions = file.readline()

locations = {
    'r' : 0,
    'o' : 1,
    'y' : 2,
    'g' : 3,
    'b' : 4,
    'v' : 5
}

x1 = 0
x2 = 0
distance = 0

for dest in instructions:
    x1 = x2
    x2 = locations.get(dest)
    if x1 < x2:
        distance = distance + x2 - x1
    else:
        distance = distance + 6 - x1 + x2

print(distance)

# part 2

order = 'rvbgyo'
long_instructions = ''.join(sorted(instructions, key=lambda word: [order.index(x) for x in word]))
x1 = 0
x2 = 0
distance = 0

for dest in long_instructions:
    x1 = x2
    x2 = locations.get(dest)
    if x1 < x2:
        distance = distance + x2 - x1
    else:
        distance = distance + 6 - x1 + x2

print(distance)
