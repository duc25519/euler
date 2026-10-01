#include <array>
#include <cstdint>
#include <format>
#include <ios>
#include <iostream>
#include <map>
#include <string>
#include <type_traits>
#include <utility>
#include <vector>
using namespace std;
using u64 = uint64_t;

u64 mul_mod(u64 a, u64 b, u64 c) {
    a %= c;
    b %= c;
    if (b < a) {
        swap(a, b);
    }
    u64 r = 0;
    while (a > 0) {
        if (a & 1) {
            r = (r + b) % c;
        }
        b = (b << 1) % c;
        a >>= 1;
    }
    return r;
}

u64 pow_mod(u64 a, u64 b, u64 c) {
    a %= c;
    u64 r = 1;
    while (b > 0) {
        if (b & 1) {
            r = mul_mod(r, a, c);
        }
        a = mul_mod(a, a, c);
        b >>= 1;
    }
    return r;
}

int legendre(u64 a, u64 p) {
    if (a % p == 0) {
        return 0;
    }
    return pow_mod(a, (p - 1) / 2, p) == 1 ? 1 : -1;
}

vector<u64> tonelli_shanks(u64 a, u64 p) {
    if (legendre(a, p) != 1) {
        return {};
    }
    u64 q = p - 1, s = 0;
    while ((q & 1) == 0) {
        q >>= 1;
        s += 1;
    }
    if (s == 1) {
        u64 v = pow_mod(a, (p + 1) / 4, p);
        return {v, p - v};
    }
    u64 z = 2;
    while (legendre(z, p) != -1) {
        z += 1;
    }
    u64 c = pow_mod(z, q, p);
    u64 t = pow_mod(a, q, p);
    u64 m = s;
    u64 r = pow_mod(a, (q + 1) >> 1, p);

    while (t != 1) {
        u64 i = 1;
        z = mul_mod(t, t, p);
        while (z != 1 && i < m - 1) {
            i += 1;
            z = mul_mod(z, z, p);
        }
        u64 b = pow_mod(c, 1 << (m - i - 1), p);
        c = mul_mod(b, b, p);
        t = mul_mod(t, c, p);
        m = i;
        r = mul_mod(r, b, p);
    }
    return {r, p - r};
}

vector<u64> fibo_roots(u64 p) {
    vector<u64> res = {};
    for (u64 a : tonelli_shanks(5, p)) {
        u64 z = pow_mod(2, p - 2, p);
        res.push_back((a + 1) * z % p);
    }
    return res;
}

map<u64, int> factor(u64 n) {
    map<u64, int> d = {};
    for (int i : {2, 3}) {
        while (n % i == 0) {
            d[i] += 1;
            n /= i;
        }
    }

    u64 i = 5;
    while (n > 1) {
        for (int j : {i, i + 2}) {
            while (n % j == 0) {
                d[j] += 1;
                n /= j;
            }
        }
        i += 6;
    }
    return d;
}

bool is_primtive_root(u64 g, u64 p) {
    // assume p is prime, we factor p - 1
    auto d = factor(p - 1);
    for (auto [q, v] : d) {
        auto z = (p - 1) / q;
        if (pow_mod(g, z, p) == 1) {
            return false;
        }
    }
    return true;
}

struct PrimeGen {
    u64 n = 0, p = 2;
    u64 gap = 2;
    PrimeGen() {
        this->n = 0;
        this->p = 5;
    }

    u64 get() {
        if (this->n == 0) {
            this->n = 1;
            return 2;
        } else if (this->n == 1) {
            this->n = 2;
            return 3;
        } else if (this->n == 2) {
            this->n = 3;
            return 5;
        } else {
            
        }
    }
};

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr);
}