import sys
from itertools import combinations
from collections import defaultdict
def distance(p1,p2) -> int:
    r1, c1 = p1
    r2, c2 = p2
    return abs(r1-r2) + abs(c1-c2)

filename = sys.argv[1]
grid = open(filename).read().splitlines()
T = []
M = len(grid)
N = len(grid[0])
for i in range(M):
    for j in range(N):
        if grid[i][j] == "#":
            T.append((i,j))
points = set(T)
#print(len(points))
counter = 0
# normal squares
for qx,qy in T:
    for l in range(1, M):
        if (qx+l, qy) in points and (qx, qy+l) in points and (qx+l, qy+l) in points:
            counter += 1
print(counter)
extra = 0
for qx, qy in T:
    for dx in range(1,max(M,N)):
        for dy in range(1,max(M,N)):
            nx, ny = qx, qy
            if (nx+dx, ny+dy) not in points: continue
            nx, ny = nx+dx, ny+dy
            #print(f"-> {nx, ny}")
            if (nx+dy, ny-dx) not in points: continue
            nx, ny = nx+dy, ny-dx
            #print(f"-> {nx, ny}")
            if (nx-dx, ny-dy) not in points: continue
            nx, ny = nx-dx, ny-dy
            #print(f"-> {nx, ny}")
            extra += 1
            #print(f"found {qx, qy}")
print(counter, extra, counter+extra)