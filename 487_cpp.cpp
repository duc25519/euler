#include <format>
#include <iostream>
#include <vector>
using namespace std;
using ll = __int128;

ll pow_mod(ll a, ll b, ll c) {
    ll t = 1;
    while (b) {
        if (b % 2 == 1) {
            t = (t * a) % c;
        }
        a = (a * a) % c;
        b >>= 1;
    }
    return t;
}

ll inverse(ll a, ll m) {
    return a <= 1 ? a : m - (ll)(m / a) * inverse(m % a, m) % m;
}

// helper
ll sub_mod(ll a, ll b, ll c) {
    a %= c;
    b %= c;
    return (2 * c + (a - b)) % c;
}

ll interpolate(vector<pair<ll, ll>> data, ll p, ll mod) {
    unsigned k = data.size();

    vector<ll> x = {}, y = {};
    for (auto p : data) {
        x.push_back(p.first);
        y.push_back(p.second);
    }

    ll r = 0;
    vector<ll> l(k, 1);
    for (int j = 0; j < k; j++) {
        for (int m = 0; m < k; m++) {
            if (m != j) {
                ll num = sub_mod(p, x[m], mod);
                ll den = sub_mod(x[j], x[m], mod);
                l[j] = l[j] * num % mod;
                l[j] = l[j] * inverse(den, mod) % mod;
            }
        }
        ll q = y[j] * l[j] % mod;
        r = (r + q) % mod;
    }
    return r;
}

vector<ll> prefix_sum_mod(vector<ll> v, ll mod) {
    if (v.empty()) {
        return {};
    }
    vector<ll> r = {v[0]};
    for (int i = 1; i < v.size(); i++) {
        r.push_back((r.back() + v[i]) % mod);
    }
    return r;
}

// primes
bool miller_rabin(ll n) {
    vector<ll> primes = {2, 3, 5, 7, 11, 13, 17, 19, 23, 29};

    for (ll p : primes) {
        if (n == p)
            return true;
        else if (n % p == 0)
            return false;
    }

    ll d = n - 1, s = 0;
    while (d % 2 == 0) {
        d >>= 1;
        s += 1;
    }

    for (ll p : primes) {
        ll x = pow_mod(p, d, n);
        ll y = 0;
        for (int _i = 0; _i < s; _i++) {
            y = ((__int128)(x)*x) % n;
            if (y == 1 && x != 1 && x != n - 1) return false;
            x = y;
        }
        if (y != 1) {
            return false;
        }
    }
    return true;
}

template <typename T>
vector<pair<ll, T>> enumerate(vector<T> v) {
    vector<pair<ll, T>> result = {};
    for (int i = 0; i < v.size(); i++) {
        result.push_back({i, v[i]});
    }
    return result;
}

int main() {
    ll A = 2e9;
    vector<ll> primes = {};

    for (ll i = A + 1; i < A + 2000; i += 2) {
        if (miller_rabin(i)) {
            primes.push_back(i);
        }
    }

    ll t = 0;
    ll k = 10000;
    ll N = 1000000000;
    ll S_4_100 = 35375333830;
    for (ll p : primes) {
        vector<ll> powers = {};
        for (ll i = 0; i < k + 5; i++) {
            powers.push_back(pow_mod(i, k, p));
        }
        auto f = prefix_sum_mod(powers, p);
        auto S = prefix_sum_mod(f, p);
        auto data = enumerate(S);
        ll a = interpolate(data, 100, p);
        cout << format("{} {}\n", p, a);
        t += a;
    }
    cout << t;
}