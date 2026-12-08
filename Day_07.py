# Day 7
with open(r'123.py') as file:
    instructions = file.read().splitlines()
# possible lines:
# SMTH is at x,y
# SMTH is between A and b
# SMTH is x,y from SMTHLS
locs = {}
ats = []
froms = []
betweens = []
for line in instructions:
    # pattern match with 1 of 3 instructions
    ins = line.split()
    if len(ins) == 4:
        # is at
        ats.append(ins)
    if len(ins) == 5:
        # is from
        froms.append(ins)
    if len(ins) == 6:
        # is between
        betweens.append(ins)
    
# now we have a list for each instruction type
for instruction in ats:
    locs[instruction[0]] = list(map(int, instruction[3].split(',')))
    
for instruction in froms:
    coords = []
    x_delta = instruction[2].split(',')[0]
    y_delta = instruction[2].split(',')[1]
    print(instruction)
    origin = locs[instruction[4]]
    if x_delta[0] == '+':
        coords.append(origin[0] + int(x_delta[1:]))
    else:
        coords.append(origin[0] - int(x_delta[1:]))
        
    if y_delta[0] == '+':
        coords.append(origin[0] + int(y_delta[1:]))
    else:
        coords.append(origin[0] - int(y_delta[1:]))
        
    locs[instruction[0]] = coords

for instruction in betweens:
    x1 = locs[instruction[3]][0]
    y1 = locs[instruction[3]][1]
    x2 = locs[instruction[5]][0]
    y2 = locs[instruction[5]][1]
    
    coords = [(x1 + x2) / 2, (y1 + y2) / 2]
    
    
print(loc['SHOVEL'])
