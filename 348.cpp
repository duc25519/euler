#include <iostream>
#include <cmath>
#include <string>
#include <vector>
using namespace std;
using ll = long long;

inline bool is_square(ll n){
    ll a = sqrtl(n);
    return a * a == n;
}

inline bool is_palin(ll n){
    string s = to_string(n);
    int len = s.size();
    for (int i = 0; i < len / 2; i++){
        if (s[i] != s[len - i - 1]) return false;
    }
    return true;
}

inline int count_sum(ll n){
    int t = 0;
    ll i = 2;
    while (i * i * i < n){
        ll z = n - i * i * i;
        if (is_square(z)){
            t += 1;
        }
        i += 1;
        
    }
    return t;
}

int main(){
    ll i = 1, t = 0;
    int z = 0;
    while (z < 5){
        i += 1;
        if (is_palin(i) and count_sum(i) == 4){
            z += 1;
            t += i;
            cout << i << '\n';
        }
    }
    cout << t << '\n';
}