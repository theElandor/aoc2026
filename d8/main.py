import time
import numpy as np
import math
OFFSET = 100000000000000
def simulate(seed, needed):
    N = 0
    while True:
        sub = seed[(N-1):(N-1)+N]
        seed += sub[::-1]
        if len(seed)>=needed: break
        N+=1
    return seed,N
def solve():
    #seed = "abcde"
    #ps = 60+OFFSET
    #pl = 8
    seed = "cthspkfg"
    ps = 1402+OFFSET
    pl = 16
    coeff = [1,1,-(2*(ps-len(seed)+pl))]
    roots = np.roots(coeff)
    K = math.ceil(roots[1])
    print(K)
    total = (K*(K+1)/2)+len(seed) # total chars we have at the end
    print(total)
    needed = 2*K-1
    print(needed)
    s, N= simulate(seed, needed)
    print(len(s))
    L = len(s)
    print(f"N:{N}, L:{L}, K:{K}")
    s1, s2 = None,None
    while L < K*(K+1)/2:
        L+=(N+1)
        N+=1
        #print(N)
        if (L+N+1 >= K*(K+1)/2):
            if not s1: s1=s[N-1:2*(N)-1]
            elif not s2: s2 = s[N-1:2*(N)-1]
            else:
                s1 = s2
                s2 = s[N-1:2*(N)-1]
        #print(s1,s2)
    print(L)
    final = s1[::-1]+s2[::-1]
    final_index = len(final)-1
    final_index -= L - ps + 1
    L = ps - 1
    #print(L, final_index)
    #print(final)
    print(final[final_index+1:final_index+pl+1])
solve()