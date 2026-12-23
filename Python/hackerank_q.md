# Password Validation

**Medium** · HackerRank SDE Intern AI Interview *(Enhanced Rule Set)*

Given a string `password` and a list of strings `banned_words`, return `true` if `password` satisfies **all** of the following security rules, or `false` otherwise:

1. **Length:** Between `8` and `32` characters inclusive (`8 <= password.length <= 32`).
2. **Allowed characters & character classes:** Contains **only** lowercase letters (`a-z`), uppercase letters (`A-Z`), digits (`0-9`), and the special characters `!@#$%^&*()-+` (no spaces or unlisted symbols such as `_`), with **at least one** character from each of the 4 classes.
3. **No triples:** Does not contain `3` or more consecutive identical characters, checked **case-insensitively** (e.g., `"Ttt"` is invalid).
4. **No banned substrings:** Does not contain any word from `banned_words` as a **case-insensitive** substring.

---

**Example 1:**
> **Input:** `password = "StrongP@ss1", banned_words = ["password","admin","qwerty","welcome"]`  
> **Output:** `true`  
> **Explanation:** Length is `11`, all 4 required classes are present using only allowed characters, no 3 consecutive identical letters exist, and no banned word appears as a substring.

**Example 2:**
> **Input:** `password = "MyPaSsWoRd1!", banned_words = ["password","admin","qwerty","welcome"]`  
> **Output:** `false`  
> **Explanation:** Contains `"password"` as a case-insensitive substring (`"PaSsWoRd"`).

**Example 3:**
> **Input:** `password = "Tttriple1!", banned_words = ["password","admin","qwerty","welcome"]`  
> **Output:** `false`  
> **Explanation:** Contains 3 consecutive identical characters case-insensitively (`"Ttt"`).

---

**Constraints:**
* `0 <= password.length <= 10^3`
* `0 <= banned_words.length <= 10^4`
* Each word in `banned_words` is non-empty and consists of ASCII characters.

---

**Original Interview Variant & Follow-ups:**  
In the original HackerRank screening prompt, you are given `passwords[]` and `common_words[]` and must classify each password as `"Weak"` if it has length `< 6`, contains any common word as a **case-sensitive** substring, or consists solely of digits, uppercase letters, or lowercase letters (else `"Strong"`).  
* How would a **Trie** or **Aho-Corasick** automaton speed up matching thousands of banned words?  
* How would you adapt this to process a **continuous stream** of passwords?
