#include <cmath>
#include <ios>
#include <iostream>
#include <vector>
#include <format>
using namespace std;
using ll = long long;
using ld = long double;

ld log_helper(ll a, ll b){
    return log2(a) + b * log2(10);
}

ll p(ll L, ll n, bool debug = true){
    ll z = 0, c = L + 1;
    ll t = 0, r = 0;
    // vector<ll> v = {};
    while (t < n){
        ld x = log_helper(L, z);
        ld y = log_helper(c, z);
        ll s = ceil(x);
        if (s <= y){
            t += 1;
            if (debug){
                cout << format("Found n = {}, p = {}\n",  t, s);
            }
            if (t == n){
                r = s;
                break;
            }
        }
        z += 1;
    }
    return r;
}

int main(){
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr);
    cout << p(123, 678910, false);
}