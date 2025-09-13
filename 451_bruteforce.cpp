#include <fstream>
#include <ios>
#include <iostream>

using ll = long long;

ll I(ll n) {
    for (ll i = n - 2; i > 1; i--) {
        if (i * i % n == 1) {
            return i;
        }
    }
    return 1;
}

int main() {
    std::ios_base::sync_with_stdio(0);
    std::cin.tie(nullptr);
    auto out = std::ofstream("inverses.txt");

    ll t = 0;
    for (ll i = 3; i <= (ll)(2e7); i++) {
        ll z = I(i);
        if (i % 100 == 0) {
            std::cout << i << ' ' << t << '\n';
        }
        t += z;
    }
    std::cout << '\n' << t;
}
