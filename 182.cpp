#include <ios>
#include <iostream>
#include <numeric>
#include <unordered_map>
using namespace std;
using ll = long long;

ll pow_mod(ll a, ll b, ll c) {
    ll t = 1;
    while (b > 0) {
        if (b & 1) t = (t * a) % c;
        a = (a * a) % c;
        b >>= 1;
    }
    return t;
}

int main() {
    // ios_base::sync_with_stdio(false);
    // cin.tie(nullptr);

    const ll p = 1009, q = 3643;
    const ll n = p * q, phi = (p - 1) * (q - 1);

    cout << "p = " << p << '\n';
    cout << "q = " << q << '\n';
    cout << "n = " << n << '\n';
    cout << "phi = " << phi << '\n';
    unordered_map<ll, ll> d = {};

    for (ll e = 2; e < phi; e++) {
        if (gcd(e, phi) == 1) {
            ll t = 0;
            for (ll m = 0; m < n; m++) {
                ll z = pow_mod(m, e, n);
                if (z == m) {
                    t += 1;
                }
            }
            d[e] = t;
            cout << e << ' ' << t << '\n';
        }
    }
    for (auto [key, value] : d) {
        // cout << key << ' ' << value << '\n';
    }
}