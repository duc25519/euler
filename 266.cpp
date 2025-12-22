#include <algorithm>
#include <bitset>
#include <cmath>
#include <format>
#include <iostream>
#include <numeric>
#include <sstream>
#include <string>
#include <utility>
#include <vector>
using namespace std;
using ll = long long;
string empty_string = "";

ll mul_mod(ll a, ll b, ll c) {
    // a * b % c;
    ll t = 0;
    while (b) {
        if (b & 1) {
            t = (t + a) % c;
        }
        a = (a + a) % c;
        b /= 2;
    }
    return t;
}

bool isprime(ll n) {
    if (n < 2) {
        return false;
    } else if (n == 2 || n == 3) {
        return true;
    } else if (n % 2 == 0 || n % 3 == 0) {
        return false;
    }

    int i = 5;
    while (i * i <= n) {
        if (n % i == 0 || n % (i + 2) == 0) {
            return false;
        }
        i += 6;
    }
    return true;
}

template <typename T>
string join(vector<T> v) {
    if (v.empty()) {
        return "";
    }
    stringstream ss;
    for (int i = 0; i < v.size() - 1; i++) {
        ss << v[i] << ", ";
    }
    ss << v.back();
    return ss.str();
}

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr);
    vector<ll> v = {}, X = {}, Y = {};
    for (ll i = 0; i < 190; i++) {
        if (isprime(i)) {
            v.push_back(i);
        }
    }

    const int n = v.size(), h = n / 2;  // n = 42;
    cout << format("n = {}, h = {}\n", n, h);
    if (n != 42 || h != 21) {
        cout << "Invalid prime check!";
        return 0;
    }
    vector<double> w(n), A = {}, B = {};

    transform(v.begin(), v.end(), w.begin(),
              [](ll x) { return log(static_cast<double>(x)); });

    for (int i = 0; i < h; i++) {
        A.push_back(w[i]);
        B.push_back(w[i + h]);
        X.push_back(v[i]);
        Y.push_back(v[i + h]);
    }
    double s_w = accumulate(w.begin(), w.end(), 0.0), L = s_w / 2;
    cout << format("L = {}\n", L);
    vector<pair<double, ll>> la, lb;
    for (int i = 0; i < (1 << h); i++) {
        bitset<32> mask(i);

        double sa = 0, sb = 0;
        // sadly, have to implement this myself
        for (int j = 0; j < h; j++) {
            if (mask[j]) {
                sa += A[j];
                sb += B[j];
            }
        }
        la.push_back(make_pair(sa, i));
        lb.push_back(make_pair(sb, i));
        if (i % 100000 == 0) {
            cout << format("Iteration {}\n", i);
        }
    }
    auto comp = [](pair<double, ll> p1, pair<double, ll> p2) {
        return p1.first < p2.first;
    };
    cout << format("LA size: {}\n", la.size()) << '\n';
    sort(la.begin(), la.end(), comp);
    sort(lb.begin(), lb.end(), comp);

    cout << format("{:10} {:10}\n", "la", "lb");
    for (int i = 0; i < 10; i++) {
        cout << format("{:10} {:10}\n", la[i].first, lb[i].first);
    }

    // what the hell am I writing
    double t = pow(10, 8);
    double rv = 0, rc = 0;
    ll rm = 0, re = 0;

    for (const auto [v, m] : la) {
        if (v <= L) {
            double d = L - v;
            int idx = lower_bound(lb.begin(), lb.end(), make_pair(d, 0), comp) -
                      lb.begin();
            idx -= 1;
            double c = lb.at(idx).first;
            ll e = lb.at(idx).second;
            double f = v + c;
            if (L - f <= t) {
                cout << format("Masks {} and {}, values {} + {} = {}\n", m, e,
                               v, c, f);
                rv = v;
                rc = c;
                rm = m;
                re = e;
                cout << format("Error: {}\n", L - f);
                t = L - f;
            }
        }
    }

    bitset<32> m1(rm), m2(re);
    cout << m1 << '\n' << m2 << '\n';
    vector<int> z = {}, q = {};
    for (int i = 0; i < h; i++) {
        if (m1[i]) {
            z.push_back(X[i]);
        }
        if (m2[i]) {
            q.push_back(Y[i]);
        }
    }
    cout << format("Z: {}\n", join(z));
    cout << format("Q: {}\n", join(q));
    ll M = 1;
    for (int i = 0; i < 16; i++) {
        M *= 10;
    }
    cout << format("M = {}\n", M);
    ll Q = 1;
    // for (ll i : v) {
    //     T *= i;
    // }
    for (ll i : z) {
        cout << i << ' ';
        Q = mul_mod(Q, i, M);
    }
    for (ll i : q) {
        cout << i << ' ';
        Q = mul_mod(Q, i, M);
    }

    cout << format("\nResult: {}\n", Q);
    cout << flush;
}