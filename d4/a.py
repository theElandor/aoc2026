import sys
import math
from itertools import combinations_with_replacement
COLORS = 'r o y g b v'.split()
GENS = []
def replace(s:str, i):
    #print(s, i)
    if i == len(s):
        GENS.append(s)
    else:
        if s[i] == "?":
            for c in COLORS:
                replace(s[:i]+c+s[i+1:], i+1)
        else:
            replace(s, i+1)
        
def solve(code:str): 
    for l in range(1, len(code)+1):
        p = code[:l]
        times = math.ceil(len(code)/l)
        test = p*times
        good = True
        for i in range(len(code)):
            if test[i] != code[i]:
                good = False
                break
        if good:
            return l
    return 0

def solve_all(code:str) -> int:
    if "?" in code:
        if code.count("?") in  [len(code), len(code)-1]:
            return 1
        GENS.clear()
        replace(code, 0)
        A = [(x, solve(x)) for x in GENS]
        sol = min(A, key=lambda x:x[1])
        print(f"{code} -> {sol[0]} -> {sol[1]}")
        return sol[1]
    else:
        return solve(code)

filename = sys.argv[1]
codes = open(filename).read().splitlines()
total = 0
for code in codes:
    x = solve_all(code)
    total += x
print(total)

# rgbrgbrgbr
# 