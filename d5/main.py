from itertools import product
import sys
sys.setrecursionlimit(1000000000)
#BUTTONS = "[9] [*9] [/2] [1->9] [oct] [bksp]".split()
SEEN = set()
BUTTONS = "[*7] [*9] [bksp] [0->9] [/3] [1->9] [oct] [3] [5]".split()

def op(current, button):
    if len(button) == 3:
        value = button[1]
        current += value
    elif len(button) == 4:
        operator = button[1]
        if operator == "*":
            current = str(int(current)*int(button[2]))
        else:
            current = str(int(current)//int(button[2]))
    elif button[1:-1] == "oct":
        current = str(oct(int(current)))[2:]
    elif button[1:-1] == "bksp":
        if len(current) == 1:
            current = "0"
        else:
            current = current[:-1]
    elif button[2] == "-":
        source = button[1]
        dest = button[4]
        current = current.replace(source, dest)
    else:
        print("Error parsing")
        exit(0)
    return current

# part 2 recursive search with pruning
def search(current):
    for b in BUTTONS:
        n = op(current, b)
        if len(n) < 5 and int(n) not in SEEN:
            SEEN.add(int(n))
            search(n)
            
# PART 1 brute force
#current = "0"
#seen = set()
#all_buttons = list(product(buttons, repeat=3))
#for combination in all_buttons:
#    current = "0"
#    print(combination)
#    print(current)
#    for button in combination:
#        current = op(current, button)
#    seen.add(int(current))
#print(sum(seen))

search("0")
print(sum(SEEN))
        