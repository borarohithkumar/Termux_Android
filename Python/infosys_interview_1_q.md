# Group Canoe – Minimum Weight Difference

**Medium** · Infosys SP/DSE OA (Dec 2026)

You are given `n` people represented by a 2D array `pairs`, where `pairs[i] = [family_id, weight]` denotes the family ID and weight of the `i`-th person.

Every person must sit in either the **front** or the **back** of a canoe:

* **Front:** At most **one** person from each `family_id` may sit here (`0` or `1` per family).
* **Back:** Any number of people from any family may sit here.

Return the **minimum possible absolute difference** `|total_front_weight - total_back_weight|` over all valid seating arrangements.

---

**Example 1:**
> **Input:** `n = 4, pairs = [[1,3],[1,3],[2,5],[2,1]]`  
> **Output:** `2`  
> **Explanation:** Seat `[2,5]` in the front (`5`) and `[1,3], [1,3], [2,1]` in the back (`7`), giving `|5 - 7| = 2`. Family `1` cannot send both members to the front, nor can family `2`.

**Example 2:**
> **Input:** `n = 4, pairs = [[1,12],[1,5],[1,3],[2,10]]`  
> **Output:** `0`  
> **Explanation:** Seat `[1,5]` and `[2,10]` in the front (`15`) and `[1,12], [1,3]` in the back (`15`), giving `|15 - 15| = 0`. Picking the heaviest member (`12`) of family `1` would yield a worse difference.

**Example 3:**
> **Input:** `n = 3, pairs = [[1,100],[2,10],[2,15]]`  
> **Output:** `75`  
> **Explanation:** Seat `[1,100]` in the front (`100`) and skip family `2` entirely so both members sit in the back (`25`), giving `|100 - 25| = 75`.

---

**Constraints:**
* `1 <= n <= 200`
* `pairs.length == n`
* `1 <= family_id <= 200` *(IDs may be non-contiguous)*
* `1 <= weight <= 100`
