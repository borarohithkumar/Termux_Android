def solve(a: list[int], b: list[int], k: int) -> int:
    n = len(a) - 1
    k = min(k, n)

    # VERSION 1: Top-Down DP (Memoized DFS)
    # Time: O(N^2 * K) | Space: O(N * K) memo + O(min(N, K)) recursion stack
    # Intuition: Explore all forward jumps within k left; cache (i, jumps) to skip duplicates

    # memo = {}
    # def dfs(i, jumps):
    #     if (i, jumps) in memo:
    #         return memo[(i, jumps)]
    #     if i == n:
    #         return 0
    #     if jumps < 1:
    #         return float('inf')
    #     best = float('inf')
    #     for j in range(i + 1, n + 1):
    #         cost = (a[i] - a[j]) ** 2 + b[j]
    #         best = min(best, cost + dfs(j, jumps - 1))
    #     memo[(i, jumps)] = best
    #     return memo[(i, jumps)]
    # ans = dfs(0, k)
    # return 0 if ans == float('inf') else int(ans)

    # VERSION 2: Bottom-Up DP (2D Tabulation)
    # Time: O(N^2 * K) | Space: O(N * K) table (0 recursion)
    # Intuition: Map DFS states onto dp[i][j] grid; fill i backward so nxt > i is ready

    # dp = [[float('inf')] * (k + 1) for _ in range(n + 1)]
    # for j in range(k + 1):
    #     dp[n][j] = 0
    # for i in range(n - 1, -1, -1):
    #     for j in range(1, k + 1):
    #         best = float('inf')
    #         for nxt in range(i + 1, n + 1):
    #             cost = (a[i] - a[nxt]) ** 2 + b[nxt]
    #             best = min(best, cost + dp[nxt][j - 1])
    #         dp[i][j] = best
    # return 0 if dp[0][k] == float('inf') else int(dp[0][k])

    # VERSION 3: Transposed Bottom-Up DP (2D Jump-Layer Order)
    # Time: O(N^2 * K) | Space: O(N * K) table (0 recursion)
    # Intuition: Swap axes to dp[j][i] with j outer so each row only reads j - 1

    # dp = [[float('inf')] * (n + 1) for _ in range(k + 1)]
    # for j in range(k + 1):
    #     dp[j][n] = 0
    # for j in range(1, k + 1):
    #     for i in range(n - 1, -1, -1):
    #         best = float('inf')
    #         for nxt in range(i + 1, n + 1):
    #             cost = (a[i] - a[nxt]) ** 2 + b[nxt]
    #             best = min(best, cost + dp[j - 1][nxt])
    #         dp[j][i] = best
    # return 0 if dp[k][0] == float('inf') else int(dp[k][0])

    # VERSION 4: Space-Optimized DP (2-Row Rolling Array)
    # Time: O(N^2 * K) | Space: O(N) (2 arrays of size n + 1)
    # Intuition: Keep only prev jump row (dp) & current row (row); swap after each j

    # dp = [float('inf')] * (n + 1)
    # dp[n] = 0
    # row = dp[:]
    # for j in range(1, k + 1):
    #     for i in range(n - 1, -1, -1):
    #         best = float('inf')
    #         for nxt in range(i + 1, n + 1):
    #             cost = (a[i] - a[nxt]) ** 2 + b[nxt]
    #             best = min(best, cost + dp[nxt])
    #         row[i] = best
    #     dp, row = row, dp
    # return 0 if dp[0] == float('inf') else int(dp[0])

    # VERSION 5: Optimal Space DP (Single 1D Array)
    # Time: O(N^2 * K) | Space: O(N) (1 array of size n + 1)
    # Intuition: Iterate i left-to-right so dp[nxt] (nxt > i) still holds jump layer j - 1

    dp = [float('inf')] * (n + 1)
    dp[n] = 0
    for j in range(1, k + 1):
        for i in range(n):
            best = float('inf')
            for nxt in range(i + 1, n + 1):
                cost = (a[i] - a[nxt]) ** 2 + b[nxt]
                best = min(best, cost + dp[nxt])
            dp[i] = best
    return 0 if dp[0] == float('inf') else int(dp[0])

test_cases = [
    ([1, 2, 4, 7], [0, 1, 1, 0], 2, 19),
    ([0, 3, 5, 9, 10], [0, 5, 2, 1, 3], 3, 48),
    ([2, 5, 10], [100, 1, 5], 1, 69),
    ([4, 4, 4, 4], [0, 10, 10, 2], 3, 2),
    ([5], [10], 1, 0),
]

for idx, (a, b, k, expected) in enumerate(test_cases, 1):
    got = solve(a, b, k)
    assert got == expected, f"Test {idx} failed: expected {expected}, got {got}"
    print(f"Test {idx} passed -> {got}")
