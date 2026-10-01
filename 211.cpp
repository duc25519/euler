#include <cmath>
#include <cstdint>
#include <iostream>
#include <vector>
using u64 = uint64_t;
using namespace std;

const u64 N = 64000000;

u64 isqrt(u64 n) { return (u64)sqrtl(n); }

int main() {
    vector<u64> v(N);
    for (u64 i = 1; i < N; i++) {
        for (u64 j = i; j < N; j += i) {
            v[j] += i * i;
        }
    }
    u64 t = 0;
    for (int i = 0; i < N; i++){
        u64 a = isqrt(v[i]);
        if (a * a == v[i]){
            t += i;
        }
    }
    cout << t;
}