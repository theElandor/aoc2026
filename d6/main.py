import sys
from collections import defaultdict, deque

def part1(G:dict, corners:list):
    # BFS from all corners
    Q = deque()
    R = defaultdict(int)
    seen = {c:set() for c in corners}
    for c in corners: 
        Q.append((c,c))
        seen[c].add(c)
    while Q:
        source, current = Q.popleft()
        R[current] += 1
        if R[current] == 4:
            return current
        for d in G[current]:
            if d in seen[source]: continue
            seen[source].add(d)
            Q.append((source, d))
    return -1

def distance(G, source, dest):
    Q = deque()
    seen = set()
    Q.append((source, 0))
    seen.add(source)
    while Q:
        current, distance = Q.popleft()
        if current == dest: return distance
        for d in G[current]:
            if d in seen: continue
            seen.add(d)
            Q.append((d, distance+1))
    return -1

def solve(d1, d2, d3, p1, p2, p3, d4=None, p4=None):
    x1, y1 = p1
    x2, y2 = p2
    x3, y3 = p3
    if p4: x4, y4 = p4
    sols = []
    for x in range(1,100):
        for y in range(1,100):
            first = abs(x-x1) + abs(y-y1) == d1
            second = abs(x-x2) + abs(y-y2) == d2
            third = abs(x-x3) + abs(y-y3) == d3
            if p4:
                fourth = abs(x-x4) + abs(y-y4) == d4
                if first and second and third and fourth: sols.append((x,y))
            else:
                if first and second and third: sols.append((x, y))
    return sols

lines = open(sys.argv[1]).read().splitlines()
G = defaultdict(list)
for line in lines:
    source, dest = int(line.split("-")[0]), [int(x) for x in line.split("-")[1].split(",")]
    for d in dest:
        G[d].append(source)
        G[source].append(d)
corners = [k for k,v in G.items() if len(v) == 2]
print(f"Corners: {corners}")
print(f"Nodes: {len(G.keys())}")
print(sys.argv[1])

center = part1(G, corners)
target = 2026
d1 = distance(G, 1, target)
d2 = distance(G, 2, target)
d3 = distance(G, 3, target)
p1 = [47, 30]
p2 = [29, 59]
p3 = [56, 35]
sols = solve(d1, d2, d3, p1, p2, p3)
print(sols)
