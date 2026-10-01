#include <bits/stdc++.h>
#include <cmath>
#include <ios>
using namespace std;

int number_of_square_laminae(int n){
    int z = sqrt(n);
    int t = 0;
    for (int i = 2; i <= z; i++){
        if (n % i == 0 && i * i != n){
            int d = i, v = n / i;
            if (d < v && (v + d) % 2 == 0 && (v - d) % 2 == 0){
                int a = (d + v) / 2;
                int b = a - d;
                if (a % 2 == b % 2){
                    t += 1;
                }
            }
        }
    }
    return t;
}

// algorithm: since N(n) count the number of i such that $1 <= i <= 10**6, f(i) = n$, we can combine labels
int main(){
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr);

    int t = 0;
    for (int i = 1; i <= (int)(1e6); i++){
        int z = number_of_square_laminae(i);
        if (1 <= z && z <= 10){
            t += 1;
        }
    }
    cout << t;
}
