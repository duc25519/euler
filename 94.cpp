#include <iostream>
#include <cmath>
using namespace std;
using ll = long long;

const ll MAX = (ll)(1e9);

inline ll is_square(ll n){
    ll a = sqrtl(n);
    return a * a == n ? a : -1;
}

int main(){
    ll t = 0, i = 2;
    while (true){
        if (6 * i - 2 > MAX)  break;
        if (is_square((2 * i - 1) * (2 * i - 1) - i * i) != -1){
            cout << "Found: " << 2 * i << ' ' <<  2 * i - 1 << ' ' << 2 * i - 1 << '\n';
            t += (6 * i - 2);
        }
        if (is_square((2 * i + 1) * (2 * i + 1) - i * i) != -1){
            cout << "Found: " << 2 * i << ' ' <<  2 * i + 1 << ' ' << 2 * i + 1 << '\n';
            t += (6 * i + 2);
        }
        i += 1;
    }
    cout << t;
}