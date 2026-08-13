#include <format>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>
using namespace std;

struct SudokuSolver {
    string dummy;
    int index;
    vector<vector<int>> v;
    int n;

    SudokuSolver(const int& n, ifstream& ifs) {
        this->n = n;
        this->v.clear();
        ifs >> dummy >> index;
        ifs.ignore(numeric_limits<streamsize>::max(), '\n');
        for (int i = 0; i < n * n; i++) {
            v.push_back({});
            string s = "";
            getline(ifs, s);
            for (char c : s) {
                v.back().push_back(c - '0');
            }
        }
    }

    bool can_place(int row, int col, int num) const {
        for (int x = 0; x < this->n * this->n; x++) {
            if (this->v[row][x] == num) return false;
            if (this->v[x][col] == num) return false;
            if (this->v[row - row % n + x / n][col - col % n + x % n] == num)
                return false;
        }
        return true;
    }

    bool solve() {  // To store the row index of the empty cell
        int row = -1;
        // To store the column index of the empty cell
        int col = -1;
        bool empty = false;
        for (int i = 0; i < this->n * this->n; i++) {
            for (int j = 0; j < this->n * this->n; j++) {
                if (this->v[i][j] == 0) {
                    row = i;
                    col = j;
                    empty = true;
                    break;
                }
            }
            if (empty) {
                break;
            }
        }
        if (not empty) {
            return true;
        }
        for (int num = 1; num <= this->n * this->n; num++) {
            if (this->can_place(row, col, num)) {
                this->v[row][col] = num;
                if (this->solve()) return true;
            }
            this->v[row][col] = 0;
        }
        return false;
    }
};

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr);
    long long t = 0;

    ifstream fi("./0096_sudoku.txt");
    while (true) {
        auto solver = SudokuSolver(3, fi);
        if (!fi) {
            break;
        }
        solver.solve();
        int corner =
            solver.v[0][0] * 100 + solver.v[0][1] * 10 + solver.v[0][2];
        cout << format("Grid #{}: {}\n", solver.index, corner);
        t += corner;
    }
    cout << format("Total: {}\n", t);
    fi.close();
}