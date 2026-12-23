def solve(n, c, prices):
    left_overs = [0] * 5
    total_left = 0
    for i in prices:
        left_over = i % 5
        left_overs[left_over] += 1
        total_left += left_over
    if c >= total_left:
        return 0
    overpays = (total_left - c + 4) // 5
    min_change = 0
    for i in range(4, 0, -1):
        min_overpays = min(left_overs[i], overpays)
        min_change += (5 - i) * min_overpays
        overpays -= min_overpays
        if overpays == 0:
            break
    return min_change

# --- TEST CASES ---

# Test 1: Sample Case 1 (r=[4,1,1,1,1], R=8, shortage=4, k=1 -> overpay 4)
print("Test 1 | Output:", solve(5, 4, [9, 21, 6, 11, 16]), "| Expected: 1")
# Test 2: Sample Case 2 (r=[2,2,0], R=4, shortage=4, k=1 -> overpay 2)
print("Test 2 | Output:", solve(3, 0, [12, 7, 20]), "| Expected: 3")
# Test 3: Exact enough coins (r=[2,3,0], R=5 <= C=5 -> 0 change)
print("Test 3 | Output:", solve(3, 5, [12, 8, 10]), "| Expected: 0")
# Test 4: Plenty of coins (C=100 > R=12 -> guards against negative k)
print("Test 4 | Output:", solve(3, 100, [9, 14, 19]), "| Expected: 0")
# Test 5: All multiples of 5 with 0 coins (no coins needed)
print("Test 5 | Output:", solve(3, 0, [5, 10, 25]), "| Expected: 0")
# Test 6: Single stall, insufficient coins (14 % 5 = 4 > 1 -> change 1)
print("Test 6 | Output:", solve(1, 1, [14]), "| Expected: 1")
# Test 7: Exact multiple of 5 shortage (r=[4,3,2], R=9, shortage=5 -> k=1, NOT 2)
print("Test 7 | Output:", solve(3, 4, [14, 13, 12]), "| Expected: 1")
# Test 8: 1 coin past multiple of 5 shortage (r=[4,3,2], R=9, shortage=6 -> k=2: 4 & 3)
print("Test 8 | Output:", solve(3, 3, [14, 13, 12]), "| Expected: 3")
# Test 9: Chain reaction from 0 coins (r=[1,4,2,3], R=10, shortage=10 -> k=2: 4 & 3)
print("Test 9 | Output:", solve(4, 0, [11, 14, 12, 13]), "| Expected: 3")
# Test 10: k spans multiple remainder buckets (R=17, shortage=16, k=4: two 4s + two 3s)
print("Test 10 | Output:", solve(6, 1, [6, 7, 8, 9, 14, 18]), "| Expected: 6")
# Test 11: Only r=1 stalls (R=7, shortage=6, k=2 -> 2 * 4 = 8)
print("Test 11 | Output:", solve(7, 1, [1, 6, 11, 16, 21, 26, 31]), "| Expected: 8")
# Test 12: Large prices & n=12 (R=27, shortage=25, k=5: three 4s + two 3s -> 3 + 4 = 7)
print("Test 12 | Output:", solve(12, 2, [1000004, 1000003, 1000002, 1000001, 1000000, 500004, 500003, 500002, 500001, 500000, 999999, 999998]), "| Expected: 7")
