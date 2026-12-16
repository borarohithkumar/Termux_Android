class Solution:
    def maxJourneySum(self, arr: list[int]) -> int:
        n = len(arr)
        dp = [float('-inf')] * 5
        dp[0] = arr[0]
        indice = [1, 3, 5]
        for i in range(1, n):
            best = float('-inf')
            for p in indice:
                if i - p < 0:
                    continue
                best = max(best, arr[i] + dp[(i - p) % 5])
            dp[i % 5] = best
        return int(dp[(n - 1) % 5])

sol = Solution()
tests = [
    ([-7], -7),
    ([4, -9], -5),
    ([10, 20, 30], 60),
    ([-2, -3, -8, -1, -4, -2], -4),
    ([3, -100, -100, -100, -100, 7], 10),
    ([1, -50, -50, 2, -50, -50, 3], 6),
    ([10, -2, -5, 8, -1, 4], 21),
]

for arr, expected in tests:
    result = sol.maxJourneySum(arr)
    status = "✅" if result == expected else f"❌ (got {result})"
    print(f"Input: {arr} -> Expected: {expected} | {status}")
