# Day 5

with open(r'inputs/inpt_day05.txt') as file:
    buttons = file.readline().split()
    
# buttons needs to be a list of buttons
# do this in 2 parts
# part 1 - create a function to perform an operation with a given number and a given button
# part 2 - find every possible number output -> run for each button, then each combination of 2 buttons, then each combination of 3 buttons
# alternatively: turn the buttons into functions first instead of re-running every time (?)

def button_func(button, number):
    butt = button[1:-1]
    
    if butt == 'oct':
        return int(oct(number)[2:])
    elif butt == 'bksp':
        if number == 0:
            return 0
        elif len(str(number)) == 1:
            return 0
        else:
            return int(str(number)[:-1])
    elif butt[0] == '*':
        return int(number * int(butt[1]))
    elif butt[0] == '/':
        return int(number / int(butt[1]))
    elif len(butt) == 1:
        return int((number * 10) + int(butt))
    else:
        return int(str(number).replace(butt[0], butt[3]))
    
numberset = set()

    
for i in range(0, len(buttons)):
    ibutton = button_func(buttons[i], 0)
    numberset.add(ibutton)
    for j in range(0, len(buttons)):
        jbutton = button_func(buttons[j], ibutton)
        numberset.add(jbutton)
        for k in range(0, len(buttons)):
            numberset.add(button_func(buttons[k], jbutton))
            
total = 0
for number in numberset:
    total = total + number

print(total)

# part 2 - any number of button presses

big_numberset = set()
big_numberset.add(0)
numbers_adding = True

while numbers_adding:
    numbers_adding = False
    iterset = big_numberset.copy()
    for big_num in iterset:
        for button in buttons:
            x = button_func(button, big_num)
            if (not (x in big_numberset)) and (len(str(x)) <= 4):
                big_numberset.add(x)
                numbers_adding = True
            
            
big_total = 0
for number in big_numberset:
    big_total = big_total + number
    

print(big_total)

