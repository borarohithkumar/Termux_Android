# Minimum Change at the Market

You are visiting `n` market stalls in any order, where stall `i` sells an item priced at `prices[i]`, carrying `c` coins of denomination `1` and unlimited notes of denomination `5`.

At each stall, pay at least `prices[i]` using any combination of `5`-unit notes and `1`-unit coins. If you overpay a stall with an extra `5`-unit note instead of covering its remainder `r = prices[i] % 5` with coins, the vendor immediately returns `5 - r` reusable `1`-unit coins.

Return the **minimum total change** (in `1`-unit coins) returned across all stalls, or `0` if `c` already covers all remainders.

---

**Example 1:**
> **Input:** `n = 5, c = 4, prices = [9,21,6,11,16]`  
> **Output:** `1`  
> **Explanation:** Remainders `[4,1,1,1,1]` (`R = 8`), short `4` → `ceil(4/5) = 1` overpay; overpay `9` (`r = 4`) for `1` coin back (`5 >= 4` left).

**Example 2:**
> **Input:** `n = 3, c = 0, prices = [12,7,20]`  
> **Output:** `3`  
> **Explanation:** Remainders `[2,2,0]` (`R = 4`), short `4` → `1` overpay; overpay `r = 2` for `3` coins back, covering the other `r = 2`.

**Example 3:**
> **Input:** `n = 6, c = 1, prices = [6,7,8,9,14,18]`  
> **Output:** `6`  
> **Explanation:** Remainders `[1,2,3,4,4,3]` (`R = 17`), short `16` → `ceil(16/5) = 4` overpays; pick `4,4,3,3` → `1+1+2+2 = 6`.

---

**Constraints:**
* `1 <= n <= 10^5`
* `0 <= c <= 10^9`
* `0 <= prices[i] <= 10^9`