#include <gmp.h>
#include <gmpxx.h>

#include <iostream>

mpz_class fpow(mpz_class a, mpz_class b) {
    mpz_class t = 1;
    while (b > 0) {
        if (b % 2 == 1) t = t * a;
        a *= a;
        b /= 2;
    }
    return t;
}

const mpz_class f(mpz_class x) { return 1; }

inline mpz_class g(mpz_class x) { return x * x; }

inline mpz_class F(mpz_class x) { return x; }

inline mpz_class G(mpz_class x) {
    mpz_class t = x * (x + 1) * (2 * x + 1);
    return t / 6;
}

mpz_class H(mpz_class n) {
    mpz_class t = sqrt(n);
    mpz_class x = 0, y = 0, z = 0;
    for (mpz_class i = 1; i < t + 1; i++) {
        x += f(i) * G(n / i);
        y += g(i) * F(n / i);
    }
    return x + y - F(t) * G(t);
}

const mpz_class mod = fpow(10, 9) + 7;

const inline mpz_class f_mod(mpz_class x) { return 1; }

inline mpz_class g_mod(mpz_class x) { return (x * x) % mod; }

inline mpz_class F_mod(mpz_class x) { return x % mod; }

inline mpz_class G_mod(mpz_class x) {
    mpz_class t = x * (x + 1) * (2 * x + 1);
    return (t / 6) % mod;
}

mpz_class H_mod(mpz_class n) {
    mpz_class t = sqrt(n);
    mpz_class x = 0, y = 0, z = 0;
    for (mpz_class i = 1; i < t + 1; i++) {
        x += f_mod(i) * G_mod(n / i);
        y += g_mod(i) * F_mod(n / i);
        x %= mod;
        y %= mod;
    }
    return (((x + y) % mod) - (F_mod(t) * G_mod(t) % mod) + mod) % mod;
}

int main() {
    mpz_class n = fpow(10, 15);
    std::cout << H(n) << '\n';
    std::cout << H_mod(n) << '\n';
}