from functools import cache

def legendre(a: int, p: int) -> int:
    z = pow(a % p, (p - 1) // 2, p)
    return -1 if z == p - 1 else z

# def tonelli_shanks(n: int, p: int) -> int:
print(legendre(12345, 331))
    
    
    