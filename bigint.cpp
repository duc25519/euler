#include <gmp.h>
#include <gmpxx.h>

#include <bitset>
#include <functional>
#include <iostream>
#include <istream>
#include <ostream>

struct BigInt {
    mpz_t value;

    BigInt(const long long& val = 0) {
        mpz_init(this->value);
        mpz_set_si(this->value, val);
    }

    BigInt(const mpz_t& val) {
        mpz_init(this->value);
        mpz_set(this->value, val);
    }

    BigInt(const BigInt& other) {
        mpz_init(this->value);
        mpz_set(this->value, other.value);
    }

    BigInt& operator=(const BigInt& other) {
        if (this != &other) {
            mpz_set(this->value, other.value);
        }
        return *this;
    }

    ~BigInt() { mpz_clear(this->value); }

    friend BigInt operator+(const BigInt& a, const BigInt& b);
    friend BigInt operator-(const BigInt& a, const BigInt& b);
    friend BigInt operator*(const BigInt& a, const BigInt& b);
    friend BigInt operator/(const BigInt& a, const BigInt& b);
    friend BigInt operator%(const BigInt& a, const BigInt& b);
    friend BigInt operator-(const BigInt& a);

    friend std::istream& operator>>(std::istream& is, BigInt& b) {
        is >> b.value;
        return is;
    }

    friend std::ostream& operator<<(std::ostream& os, BigInt& b) {
        os << b.value;
        return os;
    }
};

BigInt operator+(const BigInt& a, const BigInt& b) {
    mpz_t t;
    mpz_add(t, a.value, b.value);
    return BigInt(t);
}

BigInt operator-(const BigInt& a, const BigInt& b) {
    mpz_t t;
    mpz_sub(t, a.value, b.value);
    return BigInt(t);
}

BigInt operator*(const BigInt& a, const BigInt& b) {
    mpz_t t;
    mpz_mul(t, a.value, b.value);
    return BigInt(t);
}

BigInt operator/(const BigInt& a, const BigInt& b) {
    mpz_t t;
    mpz_div(t, a.value, b.value);
    return BigInt(t);
}

BigInt operator%(const BigInt& a, const BigInt& b) {
    mpz_t t;
    mpz_mod(t, a.value, b.value);
    return BigInt(t);
}

BigInt operator-(const BigInt& a) {
    mpz_t t;
    mpz_neg(t, a.value);
    return BigInt(t);
}

BigInt abs(const BigInt& a) {
    mpz_t t;
    mpz_abs(t, a.value);
    return BigInt(t);
}

int main() {
    BigInt a(3), b(3);
    std::cout << a + b;
}