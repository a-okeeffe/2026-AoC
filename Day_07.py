# Day 7
with open(r'123.txt') as file:
    instructions = file.read().splitlines()
    # possible lines:
    # SMTH is at x,y
    # SMTH is between A and b
    # SMTH is x,y from SMTHL
locs = {}
ats = []
fro_bets = []
#betweens = []
known_sites = []
for line in instructions:
# pattern match with 1 of 3 instructions
    ins = line.split()
    known_sites.append(ins[0])
    if len(ins) == 4:
        # is at
        ats.append(ins)
    if len(ins) == 5:
        # is from
        fro_bets.append(ins)
    if len(ins) == 6:
        # is between
        fro_bets.append(ins)

# now we have a list for each instruction type
for instruction in ats:
    locs[instruction[0]] = list(map(int, instruction[3].split(',')))

    #print(fro_bets)
    while len(fro_bets) > 0:
        reruns = []
        for instruction in fro_bets:
            if (len(instruction) == 5) and (instruction[4] not in known_sites):
                continue
            if (len(instruction) == 6) and ((instruction[3] not in known_sites) or (instruction[5] not in known_sites)):
                continue
                
            if ('from' in instruction) and (instruction[4] in locs):
                coords = []
                x_delta = instruction[2].split(',')[0]
                y_delta = instruction[2].split(',')[1]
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
                
            elif ('between' in instruction) and (instruction[3] in locs) and (instruction[5] in locs):
                if ((instruction[3] not in known_sites) or (instruction[5] not in known_sites)):
                    continue
                x1 = locs[instruction[3]][0]
                y1 = locs[instruction[3]][1]
                x2 = locs[instruction[5]][0]
                y2 = locs[instruction[5]][1]
                
                coords = [(x1 + x2) / 2, (y1 + y2) / 2]
                
                locs[instruction[0]] = coords
            else:
                reruns.append(instruction)
            fro_bets = reruns.copy()

print(locs['SHOVEL'])
