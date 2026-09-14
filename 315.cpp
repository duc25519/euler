#include <algorithm>
#include <bit>
#include <cmath>
#include <cstddef>
#include <ios>
#include <iostream>
#include <string>
#include <type_traits>
#include <unordered_map>
#include <vector>
using namespace std;
using ll = long long;
using ull = unsigned long long;

ll digital_root(ll n) {
    ll t = 0;
    while (n > 0) {
        t += n % 10;
        n /= 10;
    }
    return t;
}

vector<ll> digital_root_sequence(ll n) {
    vector<ll> v = {n};
    while (v.back() >= 10) {
        v.push_back(digital_root(v.back()));
    }
    return v;
}

unordered_map<char, ll> segments = {
    {'e', 0b0000000}, {'0', 0b1011111}, {'1', 0b0000101}, {'2', 0b1110110},
    {'3', 0b1110101}, {'4', 0b0101101}, {'5', 0b1111001}, {'6', 0b1111011},
    {'7', 0b1001101}, {'8', 0b1111111}, {'9', 0b1111101}};

unordered_map<char, ll> popcounts = {};

ll sam(ll n) {
    vector<ll> v = digital_root_sequence(n);

    ll t = 0;
    for (ll i : v) {
        string s = to_string(i);
        for (char j : s) {
            t += popcounts[j] * 2;
        }
    }
    return t;
}

string rjust(string s, int len, char x) {
    string r = "";
    for (int i = 0; i < len - s.size(); i++) {
        r.push_back(x);
    }
    return r + s;
}

ll qax(ll n) {
    vector<ll> v = digital_root_sequence(n);
    vector<string> l = {};
    for (ll i : v) {
        l.push_back(to_string(i));
    }

    l.push_back("e");
    ll t = 0;
    for (char j : l[0]) {
        t += popcounts[j];
    }
    for (int i = 0; i < l.size() - 1; i++) {
        string a = l[i], b = l[i + 1];
        int m = max(a.size(), b.size());
        a = rjust(a, m, 'e');
        b = rjust(b, m, 'e');
        ll z = 0;
        for (int j = 0; j < m; j++) {
            int pc = popcount((ull)segments[a[j]] ^ segments[b[j]]);
            z += pc;
        }
        t += z;
    }
    return t;
}

vector<ll> primerange(ll l, ll r) {
    ll lim = sqrt(r);
    vector<char> mark(lim + 1, false);
    vector<ll> primes;
    for (ll i = 2; i <= lim; i++) {
        if (mark[i] == false) {
            primes.emplace_back(i);
            for (ll j = i * i; j <= lim; j += i) {
                mark[j] = true;
            }
        }
    }
    vector<char> isPrime(r - l + 1, true);
    for (ll i : primes) {
        for (ll j = max(i * i, (l + i - 1) / i * i); j <= r; j += i) {
            isPrime[j - l] = false;
        }
    }
    if (l == 1) {
        isPrime[0] = false;
    }
    vector<ll> res = {};
    for (int i = 0; i < isPrime.size(); i++) {
        if (isPrime[l + i]) {
            res.emplace_back(l + i);
        }
    }
    return res;
}

bool isPrime(ll n) {
    if (n < 2) {
        return false;
    } else if (n == 2 || n == 3) {
        return true;
    }
    if (n % 2 == 0 || n % 3 == 0) return false;
    for (ll i = 5; i * i <= n; i += 6) {
        if (n % i == 0 || n % (i + 2) == 0) {
            return false;
        }
    }
    return true;
}

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr);
    for (auto [key, value] : segments) {
        popcounts[key] = popcount((ull)value);
    }
    ll t = 0;
    for (ll i = 1e7; i <= 2e7; i++) {
        if (isPrime(i)) {
            ll s = sam(i), q = qax(i);
            // cout << i << ' ' << s << ' ' << q << '\n';
            t += s - q;
        }
    }
    cout << t;
}