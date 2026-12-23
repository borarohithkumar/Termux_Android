# Family Photo

**Medium** · Infosys SP/DSE OA (Dec 2026)

You are given `n` distinct photographs described by two integer arrays `widths` and `scores` of length `n`, where the `i`-th photograph has width `widths[i]` and popularity score `scores[i]`. You also have a frame of maximum width `w`.

Choose **exactly two different** photographs `i` and `j` (`i != j`) such that their combined width fits inside the frame:

`widths[i] + widths[j] <= w`

Return the **maximum possible combined score** `scores[i] + scores[j]`, or `-1` if no valid pair exists.

---

**Example 1:**
> **Input:** `n = 4, w = 10, widths = [4,6,3,8], scores = [5,8,9,10]`  
> **Output:** `17`  
> **Explanation:** Choosing photos `1` (`width = 6, score = 8`) and `2` (`width = 3, score = 9`) gives combined width `9 <= 10` and score `17`. Photo `3` (`score = 10`) cannot pair with any other photo within width `10`.

**Example 2:**
> **Input:** `n = 5, w = 10, widths = [1,4,5,6,9], scores = [100,2,3,50,1]`  
> **Output:** `150`  
> **Explanation:** Choosing photos `0` (`width = 1, score = 100`) and `3` (`width = 6, score = 50`) gives combined width `7 <= 10` and score `150`.

**Example 3:**
> **Input:** `n = 3, w = 10, widths = [4,7,8], scores = [100,50,40]`  
> **Output:** `-1`  
> **Explanation:** Every pair of distinct photos exceeds width `10`, and photo `0` cannot be paired with itself.

---

**Constraints:**
* `1 <= n <= 10^5`
* `widths.length == scores.length == n`
* `1 <= w <= 10^9`
* `1 <= widths[i] <= 10^9`
* `0 <= scores[i] <= 10^9`

---

**Follow-up:** How would you modify your solution if the pair must also satisfy strict inequality `widths[i] + widths[j] < w` and have distinct widths (`widths[i] != widths[j]`)?
