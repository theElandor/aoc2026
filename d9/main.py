from os import kill
import sys
import time
sys.setrecursionlimit(100000000)
GRID = [list(x) for x in open(sys.argv[1]).read().splitlines()]
DIRECTIONS = [(-1,0), (0,-1), (1,0), (0,1)]
DONE = [False]
GLOB = set()
VISITED = set()
M = len(GRID)
N = len(GRID[0])
TILES = "F | 7 - J L".split()
SCORES = {"|": 2,
          "-": 3,
          "F": 5,
          "7": 7,
          "L": 11,
          "J": 13}
# UDLR
MAP = {(-1,0):"U", #U
       (0,-1):"L", #L
       (1,0): "D", #D
       (0,1): "R"} #R

CURRENT = {"F": [(1,0),(0,1)],
           "-": [(0,-1),(0,1)],
           "7": [(0,-1),(1,0)],
           "J": [(0,-1), (-1,0)],
           "L": [(-1,0), (0,1)],
           "|": [(-1,0), (1,0)]}

PORTS =   {"|": "1100",
           "-": "0011",
           "F": "0101",
           "7": "0110",
           "L": "1001",
           "J": "1010",
           "#": "0000",
           ".": "1111"}

def check_neig(ctile,x,y,dx,dy):
    # (x,y) -> pivot position
    # (dx, dy) -> direction I am checking
    ntile = GRID[x+dx][y+dy]
    if ntile == ".": return True
    cports = PORTS[ctile]
    nports = PORTS[ntile]
    if MAP[(dx,dy)] == "U":
        #my up and other down must agree
        return cports[0] == nports[1]
    elif MAP[(dx,dy)] == "D":
        #my down and other up must agree
        return cports[1] == nports[0]
    elif MAP[(dx,dy)] == "L":
        # my left and other right must agree
        return cports[2] == nports[3]
    elif MAP[(dx,dy)] == "R":
        # my right and other left must agree
        return cports[3] == nports[2]
    return False

# check adjacency 
def check(tile, x, y):
    # checks if tile can be placed in GRID in position i,j
    (d1x, d1y), (d2x, d2y) = CURRENT[tile]
    #LJ or L-J are valid for example
    # if we connect out of the grid we are dead
    if x+d1x not in range(M): return False
    if x+d2x not in range(M): return False
    if y+d1y not in range(N): return False
    if y+d2y not in range(N): return False
    # both n1 and n2 must be valid neighbors
    for dx, dy in DIRECTIONS:
        if x+dx not in range(M) or y+dy not in range(N): continue
        if not check_neig(tile,x,y,dx,dy): return False
    return True
    
def count():
    counter = 0
    for x in range(M):
        for y in range(N):
            if GRID[x][y] not in ". #".split():
                counter += 1
    return counter

def count_comps():
    counter = 0
    for i in range(M):
        for j in range(N):
            if GRID[i][j] != "#":
                counter += 1
    return counter

def is_filled():
    for i in range(M):
        for j in range(N):
            if GRID[i][j] == ".":
                return False
    return True

def get_neigs(x,y):
    # get possible neighbors
    ctile = GRID[x][y]
    neigs = []
    for dx, dy in DIRECTIONS:
        if x+dx not in range(M) or y+dy not in range(N):
            continue
        ntile = GRID[x+dx][y+dy]
        #print(dx, dy, ctile, ntile)
        cports = PORTS[ctile]
        nports = PORTS[ntile]
        if MAP[(dx,dy)] == "U":
            #my up and other down must agree
            if cports[0] == nports[1] == "1":
                neigs.append((dx,dy))
        elif MAP[(dx,dy)] == "D":
            #my down and other up must agree
            if cports[1] == nports[0] == "1":
                neigs.append((dx,dy))
        elif MAP[(dx,dy)] == "L":
            # my left and other right must agree
            if cports[2] == nports[3] == "1":
                neigs.append((dx,dy))
        elif MAP[(dx,dy)] == "R":
            # my right and other left must agree
            if cports[3] == nports[2] == "1":
                neigs.append((dx,dy))
    return neigs

# we want to save the size of the cycle
def find_cycles(current, prev):
    # we don't want cycles untill we filled up the grid
    # once we filled up the grid, we want a single cycle 
    # that starts from the first node, visits all, and gets back 
    x,y = current
    #print(x,y)
    cantgo = (-prev[0], -prev[1])
    n = [d for d in get_neigs(x,y) if d != cantgo] # alredy valid neigbors
    n = [(dx,dy) for dx,dy in n if GRID[x+dx][y+dy] != "."]
    if len(n) == 0: return False
    dx, dy = n[0]
    if (x+dx, y+dy) in VISITED: return True
    VISITED.add((x+dx,y+dy))
    return find_cycles((x+dx,y+dy), (dx,dy))

def fill():
    for i in range(M):
        for j in range(N):
            current = GRID[i][j]
            if current != ".": continue
            # try to place every possible tile
            for tile in TILES:
                if check(tile, i, j):
                    GRID[i][j] = tile
                    VISITED.add((i,j))
                    t = find_cycles((i,j), (-CURRENT[tile][1][0], -CURRENT[tile][1][1]))
                    if t and len(VISITED) != count_comps(): 
                        GRID[i][j] = current
                        VISITED.clear()
                        continue
                    VISITED.clear()
                    if fill(): return True
                    GRID[i][j] = current
            return False
    if is_filled():
        VISITED.clear()
        find_cycles((0,0),(-1,0))
        if len(VISITED) == count_comps():
            print_grid()
            print("f", len(VISITED))
            return True
    return False

def deduce():
    for i in range(M):
        for j in range(N):
            valid = []
            if GRID[i][j] != ".": continue
            for tile in TILES:
                if check(tile, i, j):
                    valid.append(tile)
            if len(valid) == 1:
                #print(i,j,valid[0])
                GRID[i][j] = valid[0]
                return True

def score():
    total = 0
    for i in range(M):
        for j in range(N):
            if GRID[i][j] not in ". #".split():
                total = total + (SCORES[GRID[i][j]]*(i + 1 + (1000*j)))
    return total

def print_grid():
    print("=================")
    for i in range(M):
        for j in range(N):
            print(GRID[i][j], end="")
        print("")
    print("=================")

print_grid()
while deduce():
    continue
print_grid()
fill()
print(f"score: {score()}")