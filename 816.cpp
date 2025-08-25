#include <pthread.h>

#include <algorithm>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <vector>

using namespace std;

struct PERNG {
    long long s0;
    PERNG() noexcept { this->s0 = 290797; }

    int get() noexcept {
        int a = this->s0;
        this->s0 = (this->s0 * this->s0) % 50515093;
        return a;
    }
};

struct Point {
    long double x, y;
    Point(long double x, long double y) noexcept {
        this->x = x;
        this->y = y;
    }
};

long double dist(const Point& a, const Point& b) {
    return hypot(a.x - b.x, a.y - b.y);
}

vector<Point> generate_points(int n) {
    PERNG perng = PERNG();
    vector<Point> points = {};
    for (int _ = 0; _ < n; _++) {
        long double x = (long double)(perng.get());
        long double y = (long double)(perng.get());
        points.push_back(Point(x, y));
    }
    return points;
}

long double strip_closest(vector<Point>& strip, long double d) {
    long double m = d;
    sort(strip.begin(), strip.end(),
         [](const Point& a, const Point& b) { return a.y < b.y; });
    for (int i = 0; i < strip.size(); i++) {
        for (int j = i + 1; j < strip.size(); j++) {
            if (strip[j].y - strip[i].y >= m) break;
            m = min(m, dist(strip[i], strip[j]));
        }
    }
    return m;
}

long double min_dist_util(vector<Point>& points, int left, int right) {
    if (right - left <= 2) {
        long double m = 1e9;
        for (int i = left; i < right; i++) {
            for (int j = i + 1; j < right; j++) {
                m = min(m, dist(points[i], points[j]));
            }
        }
        return m;
    }
    int mid = (left + right) / 2;
    long double mid_x = points[mid].x;

    long double dl = min_dist_util(points, left, mid);
    long double dr = min_dist_util(points, mid, right);

    long double d = min(dl, dr);

    vector<Point> strip = {};
    for (int i = left; i < right; i++) {
        if (fabs(points[i].x - mid_x) < d) {
            strip.push_back(points[i]);
        }
    }
    long double strip_dist = strip_closest(strip, d);
    return min(d, strip_dist);
}

long double min_dist(const vector<Point>& points) {
    vector<Point> sorted_points = points;
    sort(sorted_points.begin(), sorted_points.end(),
         [](const Point& a, const Point& b) { return a.x < b.x; });
    return min_dist_util(sorted_points, 0, sorted_points.size());
}

int main() {
    cout << fixed << setprecision(9) << min_dist(generate_points(14));
}