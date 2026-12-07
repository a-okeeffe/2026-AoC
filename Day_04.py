# Day 4

with open(r'inputs/inpt_day04.txt') as file:
    rows = file.read().splitlines()
    
mincodes = 0
for barcode in rows:
    # here we determine the minimum number of instructions necessary
    curr_min = 0
    sub = 1
    while (sub <= len(barcode)) and (curr_min == 0):
        # splits the barcode into subsections of length sub
        divs = list(barcode[0+i:sub+i] for i in range(0, len(barcode), sub))
        # trying to pattern match with the first subsection
        match = divs[0]
        curr_min = sub
        for item in divs:
            test_match = item
            if len(item) < sub:
                test_match = item + ('?' * (sub - len(item)))
            for i in range(0, len(item)):
                if not (match[i] == test_match[i]):
                    if (test_match[i] == '?'):
                        a = 1
                    elif (match[i] == '?'):
                        match = match[:i] + test_match[i] + match[i + 1:]
                    else:
                        curr_min = 0
        sub = sub + 1
    if curr_min == 0:
        curr_min = len(barcode)
    mincodes = mincodes + curr_min
    
print(mincodes)   
       
       
megabarcode = ''
for barcode in rows:
    megabarcode = megabarcode + barcode

curr_min = 0
sub = 1

while (sub <= len(megabarcode)) and (curr_min == 0):
    # splits the barcode into subsections of length sub
    divs = list(megabarcode[0+i:sub+i] for i in range(0, len(megabarcode), sub))
    # trying to pattern match with the first subsection
    match = divs[0]
    curr_min = sub
    for item in divs:
        test_match = item
        if len(item) < sub:
            test_match = item + ('?' * (sub - len(item)))
        for i in range(0, len(item)):
            if not (match[i] == test_match[i]):
                if (test_match[i] == '?'):
                    a = 1
                elif (match[i] == '?'):
                    match = match[:i] + test_match[i] + match[i + 1:]
                else:
                    curr_min = 0
    sub = sub + 1
    
print(curr_min)
       
