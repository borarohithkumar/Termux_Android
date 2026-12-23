def solve(n, w, widths, scores):
    if n < 2:
        return -1
    max_score = float('-inf')
    photos = []
    for i in range(n):
        photos.append((widths[i], scores[i]))
    photos.sort(key=lambda x: x[0])
    prefix_max = [photos[0][1]] + [0] * (n - 1)
    for i in range(1, n):
        prefix_max[i] = max(prefix_max[i - 1], photos[i][1])
    for i in range(1, n):
        width, score = photos[i]
        remain = w - width
        l, r = 0, i - 1
        end_pt = -1
        while l <= r:
            m = (l + r) // 2
            # Standard: combined width <= w, duplicate widths allowed
            if photos[m][0] <= remain:
            # Strict variant: combined width < w AND distinct widths
            # if photos[m][0] < remain and photos[m][0] < width:
                end_pt = m
                l = m + 1
            else:
                r = m - 1
        if end_pt == -1:
            continue
        best_score = score + prefix_max[end_pt]
        max_score = max(max_score, best_score)
    return -1 if max_score == float('-inf') else max_score

# --- TEST CASES ---

# Test 1: Worked example ((width 6, score 8) + (width 3, score 9) = 17)
print("Test 1 | Output:", solve(4, 10, [4, 6, 3, 8], [5, 8, 9, 10]), "| Expected: 17")
# Test 2: Minimum N = 1 (no pairs possible)
print("Test 2 | Output:", solve(1, 100, [1], [50]), "| Expected: -1")
# Test 3: No valid pair + self-pair trap (cannot pair (4, 100) with itself for 200)
print("Test 3 | Output:", solve(3, 10, [4, 7, 8], [100, 50, 40]), "| Expected: -1")
# Test 4: Just over limit (5 + 5 = 10 > 9)
print("Test 4 | Output:", solve(3, 9, [5, 5, 6], [10, 20, 30]), "| Expected: -1")
# Test 5: Exact boundary hit (5 + 5 = 10 <= 10 -> 20 + 30 = 50)
print("Test 5 | Output:", solve(3, 10, [5, 5, 7], [20, 30, 50]), "| Expected: 50")
# Test 6: Prefix-max trap (for width 6, widest fitting is width 4 score 2, best is width 1 score 100)
print("Test 6 | Output:", solve(5, 10, [1, 4, 5, 6, 9], [100, 2, 3, 50, 1]), "| Expected: 150")
# Test 7: Unsorted input + duplicate widths (width 2 score 40 + width 4 score 30 = 70)
print("Test 7 | Output:", solve(5, 8, [4, 6, 4, 4, 2], [10, 5, 30, 20, 40]), "| Expected: 70")
# Test 8: Best pair has identical widths (4+4=8 -> 50+40=90; guards against self-pairing 50+50)
print("Test 8 | Output:", solve(4, 8, [4, 4, 4, 2], [50, 10, 40, 1]), "| Expected: 90")
# Test 9: Single photo at L/2 with highest score (guards bisect/pointer from picking index r itself)
print("Test 9 | Output:", solve(3, 10, [5, 2, 3], [100, 10, 20]), "| Expected: 120")
# Test 10: Zero scores (4 + 6 = 10 -> valid pair with score 0, NOT -1)
print("Test 10 | Output:", solve(3, 10, [4, 6, 8], [0, 0, 5]), "| Expected: 0")
# Test 11: Only narrowest pair fits; huge-score wide photos cannot pair
print("Test 11 | Output:", solve(5, 10, [1, 2, 10, 11, 12], [15, 25, 1000, 2000, 3000]), "| Expected: 40")
# Test 12: Unsorted with photo wider than L (8 + 7 = 15 -> 50 + 40 = 90)
print("Test 12 | Output:", solve(6, 15, [20, 7, 3, 12, 8, 5], [999, 40, 10, 60, 50, 30]), "| Expected: 90")
