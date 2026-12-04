import sys
filename = sys.argv[1]
line = "".join(open(filename).read().splitlines())
def matches(kernel, line):
    K = len(kernel)
    L = len(line)
    for i in range(L):
        if line[i] == kernel[i%K]: continue
        elif line[i] == "?": continue
        elif kernel[i%K] == "?":
            kernel = kernel[:i%K]+line[i]+kernel[i%K+1:]
        else: return False
    return True

for l in range(1,10000):
    kernel = line[:l]
    if matches(kernel, line):
        print(l)
        break