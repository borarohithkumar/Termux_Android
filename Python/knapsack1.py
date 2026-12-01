# from functools import cache

def solve(n, wts, vals, cap):

    # VERSION 1: Top-Down DP (Memoized DFS)
    # Time: O(N * W) | Space: O(N * W) memo + O(N) recursion stack
    # Intuition: Explore skip vs. take tree; cache (i, cap) to skip duplicates

    # @cache
    # memo = {}
    # def dfs(i, cap):
    #     if (i, cap) in memo:
    #         return memo[(i, cap)]
    #     if i == n:
    #         return 0
    #     skip = dfs(i + 1, cap)
    #     take = 0
    #     if wts[i] <= cap:
    #         take = vals[i] + dfs(i + 1, cap - wts[i])
    #     memo[(i, cap)] = max(skip, take)
    #     return memo[(i, cap)]
    # return dfs(0, cap)

    # VERSION 2: Bottom-Up DP (2D Tabulation)
    # Time: O(N * W) | Space: O(N * W) table (0 recursion)
    # Intuition: Map DFS states onto a grid; fill bottom-to-top against arrows

    # dp = [[0] * (cap + 1) for _ in range(n + 1)]
    # for i in range(n - 1, -1, -1):
    #     for c in range(1, cap + 1):
    #         skip = dp[i + 1][c]
    #         take = 0
    #         if wts[i] <= c:           
    #             take = vals[i] + dp[i + 1][c - wts[i]]
    #         dp[i][c] = max(skip, take)
    # return dp[0][cap]

    # VERSION 3: Space-Optimized DP (2-Row Rolling Array)
    # Time: O(N * W) | Space: O(W) (2 arrays of size cap + 1)
    # Intuition: Keep only bottom row (dp) & current row (row); safe left-to-right

    # dp = [0] * (cap + 1)
    # for i in range(n - 1, -1, -1):
    #     row = dp[:]
    #     for c in range(wts[i], cap + 1):
    #         skip = dp[c]
    #         take = vals[i] + dp[c - wts[i]]
    #         row[c] = max(skip, take)
    #     dp = row
    # return dp[cap]    

    # VERSION 4: Optimal Space DP (Single 1D Array)
    # Time: O(N * W) | Space: O(W) (1 array of size cap + 1)
    # Intuition: Update in-place right-to-left so dp[c - wts[i]] stays untouched

    dp = [0] * (cap + 1)
    for i in range(n - 1, -1, -1):
        for c in range(cap, wts[i] - 1, -1):
            skip = dp[c]
            take = vals[i] + dp[c - wts[i]]
            dp[c] = max(skip, take)
    return dp[cap]    

items = 4
weights = [5, 2, 3, 4]
values  = [9, 2, 5, 7]
capacity = 7
print(solve(items, weights, values, capacity))
