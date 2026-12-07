# Day 6

with open(r'inputs/inpt_day06.txt') as file:
    rows = file.read().splitlines()
    
# process: (?)
# map all of the connections
# delete any ID's that only have 2 or 3 connections
# repeat until there is only 1 ID left

# recursive function to find the middle (removes edges and corners until size = 1
def find_middle(idset):
    if len(idset) == 0:
        return '-1'
    if len(idset) == 1:
        return max(idset)
    
    new_id_set = idset.copy()
    removed_ids = []
    for curr_id, linked_ids in idset.items():
        if len(linked_ids) < 4:
            removed_ids.append(curr_id)
            new_id_set.pop(curr_id)
    for curr_id, linked_ids in new_id_set.items():
        for linked_id in new_id_set[curr_id]:
            if linked_id in removed_ids:
                new_id_set[curr_id].remove(linked_id)
              
    if len(new_id_set) == 1:
        return max(idset)
    return find_middle(new_id_set)


# creating a dictionary of ID's whose value is a list of connected ID's
ids = {}

for row in rows:
    row_comps = row.split('-')
    row_id = row_comps[0]
    connections = row_comps[1].split(',')
    if row_id in ids:
        ids[row_id].append(connections)
    else:
        ids[row_id] = connections
    for connection in connections:
        if connection in ids:
            ids[connection].append(row_id)
        else:
            ids[connection] = [row_id]
            
print(find_middle(ids))


