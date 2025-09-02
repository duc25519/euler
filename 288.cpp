#include <gmp.h>
#include <gmpxx.h>

#include <iostream>
#include <vector>

using namespace std;

mpz_class min(mpz_class a, mpz_class b) { return (a < b) ? a : b; }

struct PERNG {
    // PERNG()
    mpz_class s0 = 290797, m = 50515093;
    PERNG() {
        this->s0 = 290797;
        this->m = 50515093;
    }
    void reset() { this->s0 = 290797; }
    mpz_class get() {
        mpz_class a = this->s0;
        this->s0 = (this->s0 * this->s0) % this->m;
        return a;
    }
};

vector<mpz_class> N(mpz_class p, mpz_class q) {
    vector<mpz_class> res(mpz_get_ui(q.get_mpz_t()) + 1);
    PERNG rng = PERNG();
    for (int i = 0; i < res.size(); i++) {
        res[i] = rng.get() % p;
    }
    return res;
}

vector<mpz_class> N_mod_pk(mpz_class p, mpz_class q, mpz_class k) {
    // N(p, q) % p^k
    return N(p, min(q, k - 1));
}

mpz_class s_pN(mpz_class p, mpz_class q) {
    // sum of digits of N(p, q) over base p, a.k.a the expansion above
    mpz_class t = 0;
    // vector<mpz_class> coeff = N(p, q);
    // for (mpz_class i : coeff) t += i;
    // return t;

    // our problem is that vectors are too large
    PERNG rng = PERNG();
    rng.reset();
    for (int i = 0; i <= q; i++) {
        t += rng.get() % p;
    }
    return t;
}

vector<mpz_class> expand(mpz_class p, mpz_class n) {
    vector<mpz_class> v = {};
    while (n > 0) {
        v.push_back(n % p);
        n /= p;
    }
    return v;
}

mpz_class fpow(mpz_class a, mpz_class b) {
    mpz_class t = 1;
    while (b > 0) {
        if (b % 2 == 1) t *= a;
        a *= a;
        b /= 2;
    }
    return t;
}

mpz_class n_mod_pk(mpz_class p, mpz_class q, mpz_class k) {
    mpz_class mod = fpow(p, k);
    PERNG rng;
    mpz_class result = 0, base = 1;
    for (mpz_class i = 0; i <= min(q, k - 1); i++) {
        result = (result + (rng.get() % p) * base) % mod;
        base = (base * p) % mod;
    }
    return result;
}

mpz_class demo(mpz_class p, mpz_class q, mpz_class k) {
    //  (n - s) / (p - 1)
    const mpz_class mod = fpow(p, k);
    // mpz_powm_sec(p, k);
    mpz_class n = n_mod_pk(p, q, k), s = s_pN(p, n);
    mpz_class inv;  // can't calculate inverse here yet
    mpz_t inv_t;
    mpz_invert(inv_t, p.get_mpz_t() - 1, mod.get_mpz_t());
    inv = mpz_class(inv_t);
    return ((n - s) + mod % mod) * inv % mod;
}

int main() { cout << demo(3, 10000, 20); }