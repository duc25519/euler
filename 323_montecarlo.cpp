#include <iomanip>
#include <random>
#include <iostream>
using namespace std;


const unsigned long PATTERN = (1l << 32) - 1;
random_device rng;

int simulate(){
    long x = 0;
    int t = 0;
    while (x != PATTERN){
        long a = rng() & PATTERN;
        x |= a;
        t += 1;
    }
    return t;
}

int main(){
    vector<int> results = {};
    for (int i = 0; i < 10000; i++){
        results.push_back(simulate());
    }
    double avg = 0;
    for (int i : results){
        avg += i;
    }
    cout << setprecision(10) << avg / (results.size());
}
