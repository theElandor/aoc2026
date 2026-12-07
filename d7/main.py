import sys
from z3 import *
from collections import defaultdict

CONN = set()

def connected(G, current):
    CONN.add(current)
    if current not in G: return
    for n in G[current]:
        if n in CONN: continue
        connected(G, n)

def add_extra(V, s):
    extra = open("pos.txt").read().splitlines()
    for line in extra:
        source, value = line.split(":")
        if source not in "SHOVEL_x SHOVEL_y".split(): continue
        if source not in V: V[source] = Real(source)
        if value not in V: V[value] = Real(value)
        print(f"added {source} == {value}")
        s.add(V[source] == value)

lines = open(sys.argv[1]).read().splitlines()
G = defaultdict(list)
NODES = set()
for line in lines:
    p = line.split()
    source = p[0]
    NODES.add(source)
    if p[2] == "at":
        x,y = map(int, p[3].split(","))
    elif p[2] == "between":
        dests = [p[3],p[5]]
        for d in dests:
            NODES.add(d)
            G[source].append(d)
            G[d].append(source)
    else:
        dx, dy = p[2].split(",")
        dx, dy = eval(dx), eval(dy)
        dest = p[-1]
        NODES.add(dest)
        G[source].append(dest)
        G[dest].append(source)

current = sys.argv[2]
connected(G, current)
USELESS = [x for x in NODES if x not in CONN]
print(len(NODES), len(USELESS))

s = Solver()
V = {}
for line in lines:
    p = line.split()
    source = p[0]
    if source in USELESS: continue
    if source+"_x" not in V:
        V[source+"_x"] = Real(source+"_x")
        V[source+"_y"] = Real(source+"_y")
    if p[2] == "at":
        x,y = map(int, p[3].split(","))
        s.add(V[str(source)+"_x"] == x)
        s.add(V[str(source)+"_y"] == y)
    elif p[2] == "between":
        h1, h2 = p[3], p[5]
        if h1 in USELESS or h2 in USELESS: continue
        if h1+"_x" not in V:
            V[h1+"_x"] = Real(h1+"_x")
            V[h1+"_y"] = Real(h1+"_y")
        if h2+"_x" not in V:
            V[h2+"_x"] = Real(h2+"_x")
            V[h2+"_y"] = Real(h2+"_y")
        s.add(2 * V[source+"_x"] == V[h1+"_x"] + V[h2+"_x"])
        s.add(2 * V[source+"_y"] == V[h1+"_y"] + V[h2+"_y"])
    else:
        dx, dy = p[2].split(",")
        dx, dy = int(dx), int(dy)
        dest = p[-1]
        if dest in USELESS: continue
        if dest+"_x" not in V:
            V[dest+"_x"] = Real(dest+"_x")
            V[dest+"_y"] = Real(dest+"_y")
        s.add(V[source+"_x"] == V[dest+"_x"] + dx)
        s.add(V[source+"_y"] == V[dest+"_y"] + dy)

add_extra(V,s)
if s.check() == sat:
    m = s.model()
    if current == "SHOVEL":
        print(f"{m[V["SHOVEL_x"]], m[V["SHOVEL_y"]]}")
    elif current == "X":
        print(f"{m[V["X_x"]], m[V["X_y"]]}")
    else:
        print("not known")
else:
    print("Impossible")

#with open("pos.txt",'w') as f:
#    for k,v in V.items():
#        f.write(f"{k}:{m[v]}\n")
