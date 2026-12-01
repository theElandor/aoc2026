import sys
filename = sys.argv[1]
numbers = [int(x) for x in open(filename).read().splitlines()]
d = {x:numbers.count(x) for x in numbers}
sd = sorted(d, key=lambda x:d[x], reverse=True)
print(sd[-1]*sd[-2]*sd[-3])
