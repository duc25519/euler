#include <cmath>
#include <cstdint>
#include <ios>
#include <iostream>
#include <vector>

using namespace std;
using u64 = uint64_t;

vector<u64> odd_sieve(u64 n) {
    vector<u64> v = {};
    vector<bool> A(n + 1, true);

    //  we only sieve odd values
    for (int i = 3; i * i <= n; i += 2) {
        if (A[i]) {
            for (int j = i * i; j <= n; j += 2 * i) {
                A[j] = false;
            }
        }
    }
    v = {2, 3};
    auto i = 5;
    while (i <= n) {
        if (i + 2 <= n && A[i + 2]) {
            v.push_back(i + 2);
        }
        if (A[i]) {
            v.push_back(i);
        }
        i += 6;
    }
    return v;
}

struct PrimeSieve {
    u64 l, r, lim, n, s;
    vector<u64> primes;
    vector<bool> sieve;
    bool init_sieve_first_run;
    PrimeSieve(u64 n, u64 s) {
        this->n = n;
        this->s = s;

        this->l = 0;
        this->r = s;

        this->lim = 1 + sqrtl(n);
        vector<bool> A(lim + 1, true);

        //  we only sieve odd values
        for (int i = 3; i * i <= lim; i += 2) {
            if (A[i]) {
                for (int j = i * i; j <= lim; j += 2 * i) {
                    A[j] = false;
                }
            }
        }
        this->primes = {2, 3};
        auto i = 5;
        while (i <= n) {
            if (i + 2 <= lim && A[i + 2]) {
                this->primes.push_back(i + 2);
            }
            if (A[i]) {
                this->primes.push_back(i);
            }
            i += 6;
        }
        
    }

    void request_sieve() {
        if (this->init_sieve_first_run) {
            this->l = 0;
            this->r = this->s;
        }
    }
};

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr);
    auto o = odd_sieve(1000000);
    for (int i : o) {
        cout << i << '\n';
    }
}