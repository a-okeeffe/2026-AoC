# Day 3

with open(r'inputs/inpt_day03.txt') as file:
    rows = file.read().splitlines()
    
## goal: count squares
# top_lefts will be a collection of information on possible squares, centering around the top left corner
# each item in the list will be a set of information regarding the corner (in the form of lists)
# the format will be [[i], [j], [i1, i2, ..., in], [j1, j2, ..., jm]]
# where i and j are the row and column of the current '#', respectively
# and the following lists are the rows and colums across from i,j that contain a '#'
# e.g. if there is a '#' at 1,1 and 1,5 - then 5 would be in the list of j's for 1,1
# similarly, if there is a '#' at 1,1 and 6,1 - then 6 would be in the list of i's for 1,1
top_lefts = []

# This entire loop is just for setting up top_lefts
for i in range(0, len(rows)):
    for j in range(0,len(rows[i])):
        if rows[i][j] == '#':
            current = [[i], [j], [], []]
            
            i_list = []
            for row in range(i + 1, len(rows)):
                if rows[row][j] == '#':
                    current[2].append(row)
                
            j_list = []
            for col in range(j + 1, len(rows[i])):
                if rows[i][col] == '#':
                    current[3].append(col)
            
            top_lefts.append(current)

# Now we have to check top_lefts for squares
squares = 0
for corner in top_lefts:
# upon further review I don't think I need to know i and j but we'll see what I need for part 2
    x = corner[0][0]
    y = corner[1][0]
    i_list = corner[2]
    j_list = corner[3]
    for i in i_list:
        for j in j_list:
            if ((i - x)==(j - y)) and (rows[i][j] == '#'):
                squares = squares + 1

print(squares)

# - confirmed the first for loop is hitting every instance of '#'
#count = 0
#for row in rows:
#    count = count + row.count('#')
#print(count)
#print(len(top_lefts))
    
    
 
# part 2 - we're looking at rotated squares now
squares_rot = 0
# we'll check every square in x > i, y > i for a '#', find x - i, y - i, and then see if
# x + (x - i), y + (y - i) and the 4th corner exist. Or something like that
# using top_lefts so I don't have to bother with 'empty' cells
for item in top_lefts:
    i = item[0][0]
    j = item[1][0]
    for i2 in range(i + 1, len(rows)):
        for j2 in range(j + 1, len(rows[i])):
            if rows[i2][j2] == '#':
                i_delta = i2 - i
                j_delta = j2 - j
                i3 = i2 + j_delta
                j3 = j2 - i_delta
                i4 = i3 - i_delta
                j4 = j3 - j_delta
                if (i3 >= 0) and (j3 >= 0) and (i4 >= 0) and (j4 >= 0) and (i3 < len(rows)) and (j3 < len(rows[0])) and (i4 < len(rows)) and (j4 < len(rows[0])):
                    if (rows[i3][j3] == '#') and (rows[i4][j4] == '#'):
                        squares_rot = squares_rot + 1
                        
print(squares + squares_rot)
                        
    
       
