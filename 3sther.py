import time

MOD = 998244353
MAX_N = 10**11
MAX_M = int(MAX_N**(2/3))

phi = list(range(MAX_M + 1))

def sieve():
    for i in range(2, MAX_M + 1):
        if phi[i] == i:
            for j in range(i, MAX_M + 1, i):
                phi[j] -= phi[j] // i

    for i in range(1, MAX_M + 1):
        phi[i] += phi[i - 1]
    
memo = {}

def get_sum(x: int) -> int:
    if x <= MAX_M:
        return phi[x]
    if x in memo:
        return memo[x]
    
    res = x * (x + 1) // 2
    l = 2
    while l <= x:
        q = x // l
        r = x // q
        res -= (r - l + 1) * get_sum(q)
        l = r + 1
        
    memo[x] = res
    return res

def F_fast(N: int) -> int:
    """
    Computes sum_{k=1}^N phi(k) * floor(N/k)^2
    """
    res = 0
    l = 1
    while l <= N:
        v = N // l
        r = N // v
        res += v * v * (get_sum(r) - get_sum(l - 1))
        l = r + 1
        
    return res

def G_fast(N: int) -> int:
    F_val = F_fast(N)
    G_val = (F_val + N * (N + 1) // 2) // 2
    return G_val

if __name__ == "__main__":
    sieve()
    N = 10**11
    result = G_fast(N)
    print(f"G({N}) = {result}")
    print(f"G({N}) mod {MOD} = {result % MOD}")