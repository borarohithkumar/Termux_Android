def solve(n, wts, vals, cap):

    # VERSION 1: Top-Down DP (Memoized DFS)
    # Time: O(N * W) | Space: O(N * W) memo + O(N) recursion stack
    # Intuition: Stay at index i on take (dfs(i, rem - wts[i])) for unlimited copies

    # memo = {}
    # def dfs(i, rem):
    #     if (i, rem) in memo:
    #         return memo[(i, rem)]
    #     if i == n or rem == 0:
    #         return 0
    #     skip = dfs(i + 1, rem)
    #     take = 0
    #     if wts[i] <= rem:
    #         take = vals[i] + dfs(i, rem - wts[i])
    #     memo[(i, rem)] = max(skip, take)
    #     return memo[(i, rem)]
    # return dfs(0, cap)

    # VERSION 2: Bottom-Up DP (2D Tabulation)
    # Time: O(N * W) | Space: O(N * W) table (0 recursion)
    # Intuition: Read dp[i][rem - wts[i]] from current row left-to-right to reuse item i

    # dp = [[0] * (cap + 1) for _ in range(n + 1)]
    # for i in range(n - 1, -1, -1):
    #     for rem in range(1, cap + 1):
    #         skip = dp[i + 1][rem]
    #         take = 0
    #         if wts[i] <= rem:
    #             take = vals[i] + dp[i][rem - wts[i]]
    #         dp[i][rem] = max(skip, take)
    # return dp[0][cap]

    # VERSION 3: Optimal Space DP (Single 1D Array)
    # Time: O(N * W) | Space: O(W) (1 array of size cap + 1)
    # Intuition: Sweep left-to-right so dp[rem - wts[i]] already includes current item i

    dp = [0] * (cap + 1)
    for i in range(n - 1, -1, -1):
        for rem in range(wts[i], cap + 1):
            skip = dp[rem]
            take = vals[i] + dp[rem - wts[i]]
            dp[rem] = max(skip, take)
    return dp[cap]

items = 4
weights = [3, 4, 6, 9]
values  = [4, 6, 10, 20]
capacity = 8
print(solve(items, weights, values, capacity))
