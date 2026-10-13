#include <algorithm>
#include <bit>
#include <format>
#include <iomanip>
#include <ios>
#include <iostream>
#include <iterator>
#include <random>
#include <set>
#include <vector>

using namespace std;

random_device rd;
mt19937 RNG(rd());

const long NUM_BIN = 1e5;
const long BIN_SIZE = 1e5;

struct Sampler {
    vector<int> balls = {};
    Sampler() {
        balls.clear();
        for (int i = 0; i < 7; i++) {
            for (int j = 0; j < 10; j++) {
                balls.push_back(i);
            }
        }
    };

    unsigned int get_sample() const {
        vector<int> res = {};
        set<int> s = {};

        unsigned int mask = 0;

        sample(this->balls.begin(), this->balls.end(), back_inserter(res), 20,
               RNG);
        for (int i : res) {
            mask |= (1 << i);
        }
        return popcount(mask);
    }
};

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr);

    cout << setprecision(20);

    long double t = 0;

    Sampler sampler = Sampler();

    for (int i = 1; i <= NUM_BIN; i++) {
        long double bin_sum = 0.0;
        for (int j = 0; j < BIN_SIZE; j++) {
            auto sample = sampler.get_sample();
            bin_sum += sample;
        }
        long double average = bin_sum / BIN_SIZE;
        cout << format("Bin #{}, Average: {}\n", i, average);
        t += average;
    }
    cout << format("Total: {}\n", t / NUM_BIN);
}