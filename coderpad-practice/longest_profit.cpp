// Longest run of increasing monthly profits.
//
// Given a vector of monthly net profits, return the length of the longest
// chronologically ordered sequence of months with increasing profit. The
// months need not be adjacent, so this is the longest strictly increasing
// subsequence.

#include <algorithm>
#include <iostream>
#include <vector>

using namespace std;

int longest_profit(vector<int> data)
{
    // tails[k] = smallest possible last value of an increasing sequence of
    // length k+1, which keeps tails sorted and allows a binary search
    vector<int> tails;
    for (int value : data) {
        // lower_bound keeps the sequence strictly increasing
        auto it = lower_bound(tails.begin(), tails.end(), value);
        if (it == tails.end()) {
            tails.push_back(value);
        } else {
            *it = value;
        }
    }
    return (int)tails.size();
}

// Reference implementation: the textbook O(n^2) DP.
static int brute(const vector<int> &v)
{
    int n = (int)v.size(), best = 0;
    vector<int> dp(n, 1);
    for (int i = 0; i < n; ++i) {
        for (int j = 0; j < i; ++j)
            if (v[j] < v[i]) dp[i] = max(dp[i], dp[j] + 1);
        best = max(best, dp[i]);
    }
    return best;
}

int main()
{
    struct { vector<int> data; int expected; } checks[] = {
        {{-1, 9, 0, 8, -5, 6, -24}, 3}, // the worked example
        {{1, -4, 5, -3}, 2},
        {{-3, -4, -5, -6}, 1},
        {{}, 0},
        {{5}, 1},
        {{2, 2, 2}, 1},                 // strictly increasing, so ties don't count
        {{1, 2, 3, 4, 5}, 5},
    };
    for (auto &c : checks) {
        int actual = longest_profit(c.data);
        if (actual != c.expected) {
            cerr << "expected " << c.expected << ", got " << actual << "\n";
            return 1;
        }
    }

    srand(1);
    for (int t = 0; t < 2000; ++t) {
        vector<int> v(rand() % 40);
        for (int &x : v) x = rand() % 20 - 10;
        if (longest_profit(v) != brute(v)) {
            cerr << "mismatch against brute force\n";
            return 1;
        }
    }
    cerr << "longest_profit: all checks passed\n";
}
