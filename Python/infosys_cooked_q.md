# Minimum Cost to Reach the End in K Jumps

**Hard** · Infosys Offline OA – SP (L3, 21 LPA) *(Nov 2026)*

You are given two integer arrays `a` and `b` of length `n` (1-indexed from `1` to `n`), where `a` is sorted in **non-decreasing** order, and an integer `k`.

Starting at index `1`, you must reach index `n` using **at most `k` forward jumps**. A jump from index `i` to index `j` (`i < j`) incurs a cost of:

`(a[i] - a[j])^2 + b[j]`

*(Note: You do **not** pay `b[1]` at the starting index.)*

Return the **minimum total cost** required to reach index `n`.

---

**Example 1:**
> **Input:** `a = [1,2,4,7], b = [0,1,1,0], k = 2`  
> **Output:** `19`  
> **Explanation:** Jump `1 -> 3 -> 4`. Cost = `((1 - 4)^2 + 1) + ((4 - 7)^2 + 0) = 10 + 9 = 19`, beating `1 -> 2 -> 4` (`2 + 25 = 27`) and direct `1 -> 4` (`36`).

**Example 2:**
> **Input:** `a = [0,3,5,9,10], b = [0,5,2,1,3], k = 3`  
> **Output:** `48`  
> **Explanation:** Jump `1 -> 3 -> 4 -> 5`. Cost = `((0 - 5)^2 + 2) + ((5 - 9)^2 + 1) + ((9 - 10)^2 + 3) = 27 + 17 + 4 = 48`.

**Example 3:**
> **Input:** `a = [2,5,10], b = [100,1,5], k = 1`  
> **Output:** `69`  
> **Explanation:** Only `1` jump is allowed, so you must jump directly `1 -> 3` for `(2 - 10)^2 + 5 = 69`.

---

**Constraints:**
* `1 <= n <= 10^5`
* `a.length == b.length == n`
* `a` is sorted in non-decreasing order
* `1 <= k <= 100`

---

**Note / Follow-up:** Standard DP solves this in `O(n^2 * k)` time, which times out at `n = 10^5`. Can you exploit the quadratic cost and sorted array `a` to optimize each jump layer to `O(n)` using the **Convex Hull Trick**?
