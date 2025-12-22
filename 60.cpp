#include <cmath>
#include <iostream>
#include <string>
using namespace std;
using ll = long long;

inline ll concat(ll a, ll b) {
    string res = to_string(a) + to_string(b);
    return stol(res);
}

bool is_prime(ll n) {
    if (n <= 2) {
        return false;
    } else if (n == 2 || n == 3) {
        return true;
    } else {
        if (n % 2 == 0 || n % 3 == 0) {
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
}

int main() { const ll UPPER_LIMIT = }