# Day 6

with open(r'inputs/inpt_day06.txt') as file:
    rows = file.read().splitlines()
    
# process: (?)
# map all of the connections
# delete any ID's that only have 2 or 3 connections
# repeat until there is only 1 ID left

# recursive function to find the middle (removes edges and corners until size = 1
def find_middle(idset):
    #print('dict length: ' + len(idset))
    if len(idset) == 0:
        return '-1'
    if len(idset) == 1:
        return next(iter(idset))
    
    new_id_set = idset.copy()
    removed_ids = []
    for curr_id, linked_ids in idset.items():
        if len(linked_ids) < 4:
            #print('main id: ' + curr_id)
            #print('linked ids: ' + linked_ids + '\n')
            removed_ids.append(curr_id)
            new_id_set.pop(curr_id)
    for curr_id, linked_ids in new_id_set.items():
        for linked_id in new_id_set[curr_id]:
            if linked_id in removed_ids:
                new_id_set[curr_id].remove(linked_id)
              
    #if len(new_id_set) == 1:
    #    return next(iter(new_id_set))
    return find_middle(new_id_set)


# creating a dictionary of ID's whose value is a list of connected ID's
ids = {}

for row in rows:
    row_comps = row.split('-')
    row_id = row_comps[0]
    connections = row_comps[1].split(',')
    if row_id in ids:
        for connection in connections:
            ids[row_id].append(connection)
    else:
        ids[row_id] = connections
    for connection in connections:
        if connection in ids:
            ids[connection].append(row_id)
        else:
            ids[connection] = [row_id]

print(find_middle(ids))

# part 2

# find the distance between two points
def find_dist(known, end):
    # base case: we've found the goal
    if end in known:
        return 0
    # copy the known set so we don't mess with the for loop
    next_known = known.copy()
    for loc in known:
        # go through every destination in the known ids
        for dest in ids[loc]:
            if dest == end:
                return 1
            
            if not (dest in next_known):
                next_known.append(dest)

    return 1 + find_dist(next_known, end)

# above destination gives us distance in steps
# known points:
# 1 = [47,30]
# 2 = [29,59]
# 3 = [56,35]
print(len(ids))
print('12 - ', find_dist(['1'],'2')) # giving 51
print('21 - ', find_dist(['2'],'1')) # giving 117
print('13 - ', find_dist(['1'],'3')) # giving 14 # correct
print('31 - ', find_dist(['3'],'1')) # giving 14 # correct
#print('23 - ', find_dist(['2'],'3')) # giving 123
#print('32 - ', find_dist(['3'],'2')) # giving 51 # correct

#print('1, 2026', find_dist(['1'],'2026') )



