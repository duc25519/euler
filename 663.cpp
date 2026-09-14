#include <algorithm>
#include <climits>
#include <iostream>
#include <unordered_map>
#include <vector>
using ll = long long;
using namespace std;

constexpr ll N = 10000003;

struct Node {
    ll sum, psum, ssum, msum;

    Node(ll sum = 0, ll psum = 0, ll ssum = 0, ll msum = 0) {
        this->sum = sum;
        this->psum = psum;
        this->ssum = ssum;
        this->msum = msum;
    }
};

vector<Node> tree(4 * N);

Node merge(Node left, Node right) {
    Node res;
    res.sum = left.sum + right.sum;
    res.psum = max(left.psum, left.sum + right.psum);
    res.ssum = max(right.ssum, right.sum + left.ssum);
    vector<ll> v = {res.psum, res.ssum, left.msum, right.msum,
                    left.ssum + right.psum};
    res.msum = *max_element(v.begin(), v.end());
    return res;
}

void build(vector<ll>& arr, int low, int high, int index) {
    if (low == high) {
        tree[index] = {arr[low], arr[low], arr[low], arr[low]};
        return;
    }
    int mid = (low + high) / 2;
    build(arr, low, mid, 2 * index + 1);
    build(arr, mid + 1, high, 2 * index + 2);
    tree[index] = merge(tree[2 * index + 1], tree[2 * index + 2]);
}

void updateUtil(int index, int low, int high, int idx, int value) {
    if (low == high) {
        tree[index] = {value, value, value, value};
        return;
    }
    int mid = (low + high) / 2;
    if (idx <= mid)
        updateUtil(2 * index + 1, low, mid, idx, value);
    else
        updateUtil(2 * index + 2, mid + 1, high, idx, value);
    tree[index] = merge(tree[2 * index + 1], tree[2 * index + 2]);
}

Node queryUtil(int index, int low, int high, int l, int r) {
    if (r < low || high < l) return {INT_MIN, INT_MIN, INT_MIN, INT_MIN};
    if (l <= low && high <= r) return tree[index];
    int mid = (low + high) / 2;
    if (l > mid) return queryUtil(2 * index + 2, mid + 1, high, l, r);
    if (r <= mid) return queryUtil(2 * index + 1, low, mid, l, r);
    Node left = queryUtil(2 * index + 1, low, mid, l, r);
    Node right = queryUtil(2 * index + 2, mid + 1, high, l, r);
    return merge(left, right);
}

unordered_map<ll, ll> T = {{0, 0}, {1, 0}, {2, 1}};
ll tri(ll n) {
    if (T.contains(n)) return T[n];
    ll a = tri(n - 1) % N, b = tri(n - 2) % N, c = tri(n - 3) % N;
    T[n - 1] = a;
    T[n - 2] = b;
    T[n - 3] = c;
    return T[n] = (a + b + c) % N;
}

int main() {
    vector<ll> A(N);
    for (int i = 1; i <= 10000000; i++) {
        ll z = tri(2 * i - 2) % N, p = tri(2 * i - 1) % N;
        A[z] += 2 * p - N + 1;
    }
    build(A, 0, A.size() - 1, 0);
    vector<ll> res = {};
    for (int i = 10000001; i <= 10200000; i++) {
        ll z = tri(2 * i - 2) % N, p = tri(2 * i - 1) % N;
        A[z] += 2 * p - N + 1;
        updateUtil(0, 0, N - 1, z, A[z]);
        res.push_back(queryUtil(0, 0, N - 1, 0, N - 1).msum);
    }
    ll t = 0;
    for (ll i : res){
        t += i;
    }
    cout << t;
}
