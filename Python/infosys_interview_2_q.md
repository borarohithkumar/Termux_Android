# Minimum Change at the Market

**Medium** · Infosys SP/DSE OA (Dec 2026)

You must buy one item at each of `n` market stalls in **any order**, where stall `i` charges `prices[i]`. You start with `c` reusable coins of denomination `1` and unlimited notes of denomination `5`.

At a stall with price `p` and remainder `r = p % 5`, you cover `5 * (p // 5)` with `5`-unit notes, and then handle `r` in one of two ways:

* **Pay exact:** If `r == 0`, pay `0` coins; otherwise spend `r` coins (requires at least `r` coins on hand). No change is returned.
* **Overpay** *(when `r > 0`)*: Pay one extra `5`-unit note instead of coins. The vendor immediately returns `5 - r` coins of denomination `1`, which can be reused at later stalls.

Return the **minimum total change** (in `1`-unit coins) returned across all `n` stalls.

---

**Example 1:**
> **Input:** `n = 5, c = 4, prices = [9,21,6,11,16]`  
> **Output:** `1`  
> **Explanation:** Visit in order `[21,6,11,16,9]`. Pay exact on `21, 6, 11, 16` (`coins: 4 -> 3 -> 2 -> 1 -> 0`), then overpay `9` (`r = 4`) with an extra `5`-unit note for `1` coin back (`coins = 1`). Total change = `1`.

**Example 2:**
> **Input:** `n = 3, c = 0, prices = [12,7,20]`  
> **Output:** `3`  
> **Explanation:** Visit in order `[20,12,7]`. Pay exact on `20` (`coins = 0`), overpay `12` (`r = 2`) for `3` coins back (`coins = 3`), then pay exact on `7` (`r = 2`, `coins = 1`). Total change = `3`.

**Example 3:**
> **Input:** `n = 6, c = 1, prices = [6,7,8,9,14,18]`  
> **Output:** `6`  
> **Explanation:** Visit in order `[8,6,7,9,14,18]`. Overpay `8` (`+2 -> 3`), pay `6` (`-1 -> 2`), pay `7` (`-2 -> 0`), overpay `9` (`+1 -> 1`), overpay `14` (`+1 -> 2`), and overpay `18` (`+2 -> 4`). Total change = `2 + 1 + 1 + 2 = 6`.

---

**Constraints:**
* `1 <= n <= 10^5`
* `prices.length == n`
* `0 <= c <= 10^9`
* `0 <= prices[i] <= 10^9`
