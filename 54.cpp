#include <ios>
#include <iostream>
#include <string>
#include <unordered_map>
#include <vector>
using namespace std;

unordered_map<char, int> _card_value() {
    // this is a function because I'm too lazy to write it proper
    unordered_map<char, int> u = {};
    for (int i = 2; i <= 9; i++) {
        u['0' + i] = i;
    }

    const string special = "TJQKA";
    for (int i = 0; i < special.length(); i++) {
        char v = special[i];
        u[v] = i + 10;
    }
    return u;
}

const unordered_map<char, int> CARD_VALUE = _card_value();

struct Card {
    char value, suit;
    Card(string s){
        this->value = 
    }
};


enum HAND_TYPE {
    HighCard,
    OnePair,
    TwoPairs,
    ThreeOfAKind,
    Straight,
    Flush,
    FullHouse,
    FourOfAKind,
    StraightFlush,
    RoyalFlush
};

bool _is_straight(const vector<int>& v) {
    for (int i = 0; i < v.size() - 1; i++) {
        if (v[i + 1] != v[i] + 1) {
            return false;
        }
    }
    return true;
}

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr);
}