# Maximum Journey Sum

**Medium** · Google SWE Intern OA

You are given an integer array `arr` of size `n` (1-indexed from `1` to `n`) containing positive, zero, or negative integers.

Starting at index `1`, you must reach index `n`. From your current index `i`, you can jump forward by a step size of **`1`, `3`, or `5`** (to `i + 1`, `i + 3`, or `i + 5`, without exceeding `n`).

Return the **maximum possible sum** of values visited along a valid journey from index `1` to index `n` (inclusive of both endpoints).

---

**Example 1:**
> **Input:** `arr = [10,-2,-5,8,-1,4]`  
> **Output:** `21`  
> **Explanation:** Jump `1 -> 4 -> 5 -> 6` (step sizes `+3, +1, +1`), giving `10 + 8 + (-1) + 4 = 21`.

**Example 2:**
> **Input:** `arr = [-2,-3,-8,-1,-4,-2]`  
> **Output:** `-4`  
> **Explanation:** Jump directly `1 -> 6` (step size `+5`), giving `(-2) + (-2) = -4`.

**Example 3:**
> **Input:** `arr = [1,-50,-50,2,-50,-50,3]`  
> **Output:** `6`  
> **Explanation:** Jump `1 -> 4 -> 7` (step sizes `+3, +3`), giving `1 + 2 + 3 = 6`.

---

**Constraints:**
* `1 <= n <= 10^5`
* `arr.length == n`
* `-10^4 <= arr[i] <= 10^4`

---

**Follow-up:** Can you solve it in `O(n)` time and **`O(1)` extra space**?
