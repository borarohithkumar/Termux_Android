def solve(n, pairs):
    grps = {}
    total = 0
    for p in pairs:
        if p[0] not in grps:
            grps[p[0]] = set()
        grps[p[0]].add(p[1])
        total += p[1]
    n = len(grps)
    wts = list(grps.values())

    # VERSION 1: Top-Down DP (Memoized DFS)
    # Time: O(N * T) | Space: O(M * T) memo + O(M) recursion stack
    # Intuition: Group by family; skip family or pick 1 member for front, minimize |T - 2*front|

    # memo = {}
    # def dfs(i, front):
    #     if (i, front) in memo:
    #         return memo[(i, front)]
    #     if i == len(wts):
    #         return abs(total - 2 * front)
    #     best = dfs(i + 1, front)
    #     for w in wts[i]:
    #         best = min(best, dfs(i + 1, front + w))
    #     memo[(i, front)] = best
    #     return memo[(i, front)]
    # return dfs(0, 0)

    # VERSION 2: Bottom-Up DP (2D Tabulation)
    # Time: O(N * T) | Space: O(M * T) table (zero recursion)
    # Intuition: Seed base row with |T - 2*front|; fill bottom-to-top checking skip & 1-per-family

    # dp = [[float('inf')] * (total + 1) for _ in range(n + 1)]
    # for front in range(total + 1):
    #     dp[n][front] = abs(total - 2 * front)
    # for i in range(n - 1, -1, -1):
    #     for front in range(total, -1, -1):
    #         best = dp[i + 1][front]
    #         for w in wts[i]:
    #             if front + w <= total:
    #                 best = min(best, dp[i + 1][front + w])
    #         dp[i][front] = best
    # return dp[0][0]

    #VERSION 3: Optimal Space DP (Single 1D Array)
    # Time: O(N * T) | Space: O(T) (1 array of size total // 2 + 1)
    # Intuition: Sweep left-to-right up to half; score jumps past half directly via 2*(front + w) - total

    dp = [total - 2 * front for front in range(total // 2 + 1)]
    for i in range(n - 1, -1, -1):
        for front in range(total // 2 + 1):
            best = dp[front]
            for w in wts[i]:
                best = min(best, dp[front + w] if front + w <= total // 2 else 2 * (front + w) - total)
            dp[front] = best
    return dp[0]

# --- TEST CASES ---

# Test 1: Sample Case 1 (Front: [5] = 5, Back: [3, 3, 1] = 7 -> |5 - 7| = 2)
print("Test 1 | Output:", solve(4, [[1, 3], [1, 3], [2, 5], [2, 1]]), "| Expected: 2")
# Test 2: Minimum N = 1 (Front: 0 or 10, Back: 10 or 0)
print("Test 2 | Output:", solve(1, [[1, 10]]), "| Expected: 10")
# Test 3: All same family (at most ONE 4 can go to Front, rest go to Back -> |4 - 12| = 8)
print("Test 3 | Output:", solve(4, [[1, 4], [1, 4], [1, 4], [1, 4]]), "| Expected: 8")
# Test 4: Greedy trap (picking heaviest 12 from Fam 1 fails; picking 5 + 10 gives |15 - 15| = 0)
print("Test 4 | Output:", solve(4, [[1, 12], [1, 5], [1, 3], [2, 10]]), "| Expected: 0")
# Test 5: Must skip a family completely (Front: [100] = 100, Back: [10, 15] = 25 -> 75)
print("Test 5 | Output:", solve(3, [[1, 100], [2, 10], [2, 15]]), "| Expected: 75")
# Test 6: Best Front sum goes above total/2 (Front: [6] = 6, Back: [1, 1, 1, 1] = 4 -> 2)
print("Test 6 | Output:", solve(5, [[1, 1], [1, 1], [2, 6], [2, 1], [3, 1]]), "| Expected: 2")
# Test 7: Duplicate weights inside & across families (Front: 10 + 4 = 14, Back: 13 -> 1)
print("Test 7 | Output:", solve(6, [[1, 4], [1, 4], [2, 4], [2, 4], [3, 10], [4, 1]]), "| Expected: 1")
# Test 8: Large non-contiguous family IDs (Front: 7 + 5 = 12, Back: 13 -> 1)
print("Test 8 | Output:", solve(5, [[100, 7], [100, 2], [50, 8], [50, 3], [200, 5]]), "| Expected: 1")
