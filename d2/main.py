from collections import Counter
POSITIONS = {'r':1, 'o':2, 'y':3, 'g':4, 'b':5, 'v':6}
def distance(c1, c2):
    p1,p2 = POSITIONS[c1], POSITIONS[c2]
    if p2 > p1: return p2-p1
    else: return 6 - (p1-p2)
#program = "rybryb"
#program ="roygbvroygbvroygbv"
#program = "rrbbyy"
program = open("input").read()
d = Counter(program)
ways = 'roygbv'
print(program)
cpos = 0
total = 0
sol = ""
K = d.keys()
N = len(ways)
while len(sol) != len(program):
    best_distance = 0
    cletter = ways[cpos]
    for proposal in K:
        if d[proposal] == 0: continue
        prop_dist = distance(cletter, proposal)
        if prop_dist > best_distance:
            best_distance = prop_dist
            picked = proposal
            npos = (cpos + prop_dist)%N
    # found proposal
    sol = sol + picked
    cpos = npos
    total += best_distance
    d[picked] -= 1
print(sol)
print(total)