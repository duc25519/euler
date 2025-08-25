#include <iostream>
#include <type_traits>
#include <vector>

using namespace std;
using ll = long long;

ll repunit_min_div(ll p) {
    ll a = 1, t = 1;
    if (p % 2 == 0 || p % 5 == 0) {
        return -1;
    }
    while (a != 0) {
        a = (10 * a + 1) % p;
        t += 1;
    }
    return t;
}

ll fpow(ll a, ll b, ll c) {
    ll t = 1;
    while (b) {
        if (b & 1) t = (t * a) % c;
        a = (a * a) % c;
        b >>= 1;
    }
    return t;
}

bool small_miller_rabin(ll n) {
    const vector<ll> p = {2, 3, 5, 7};
    ll d = n - 1, s = 0;
    while (d % 2 == 0) {
        d /= 2;
        s += 1;
    }
    for (ll i : p) {
        if (n == i)
            return true;
        else if (n % i == 0)
            return false;
        ll a = i;
        ll x = fpow(a, d, n), y = 0;
        for (int _ = 0; _ < s; _++) {
            y = fpow(x, 2, n);
            if (y == 1 && x != 1 && x != n - 1) return false;
            x = y;
        }
        if (y != 1) {
            return false;
        }
    }
    return true;
}

int main() {
    ll z = 40, i = 5;
    vector<ll> b = {};
    while (z > 0) {
        for (ll j : {i, i + 2}) {
            if (small_miller_rabin(j)) {
                ll a = repunit_min_div(j);
                if (a > -1 && fpow(10, 9, a) == 0) {
                    z -= 1;
                    b.push_back(j);
                }
            }
        }
        i += 6;
    }
    for (ll i : b) cout << i << ' ';
    cout << '\n';
    cout << b.size() << '\n';
    ll t = 0;
    for (ll i : b) t += i;
    cout << t << '\n';
}