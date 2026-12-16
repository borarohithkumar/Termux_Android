class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False

class BannedWordsTrie:
    def __init__(self, banned_words: list[str]):
        self.root = TrieNode()
        for word in banned_words:
            self.insert(word.lower())

    def insert(self, word: str) -> None:
        dummy = self.root
        for ch in word:
            if ch not in dummy.children:
                dummy.children[ch] = TrieNode()
            dummy = dummy.children[ch]
        dummy.is_end = True

    def contains_banned_substring(self, password: str) -> bool:
        pw = password.lower()
        n = len(pw)
        for i in range(n):
            dummy = self.root
            for j in range(i, n):
                if pw[j] not in dummy.children:
                    break
                dummy = dummy.children[pw[j]]
                if dummy.is_end:
                    return True
        return False

def is_valid_password(password: str, trie: BannedWordsTrie) -> bool:
    if not (8 <= len(password) <= 32):
        return False

    specials = {'!', '@', '#', '$', '%', '^', '&', '*', '(', ')', '-', '+'}
    flags = [False] * 4

    for i, p in enumerate(password):
        if i > 1 and password[i].lower() == password[i - 1].lower() == password[i - 2].lower():
            return False
        if 'a' <= p <= 'z':
            flags[0] = True
        elif 'A' <= p <= 'Z':
            flags[1] = True
        elif '0' <= p <= '9':
            flags[2] = True
        elif p in specials:
            flags[3] = True
        else:
            return False

    if not all(flags):
        return False

    # Replace the old `for word in banned_words` loop with your Trie check:
    if trie.contains_banned_substring(password):
        return False

    return True


# --- 15 Test Cases ---
if __name__ == "__main__":
    banned_trie = BannedWordsTrie(["password", "admin", "qwerty", "welcome"])
    empty_trie = BannedWordsTrie([])

    test_cases = [
		# (password, banned_words, expected_output, descript      ion)
        ("StrongP@ss1", banned_trie, True, "1. Valid standard password"),
        ("Abc!1234", banned_trie, True, "2. Exact minimum length (8)"),
        ("A1!a" * 8, banned_trie, True, "3. Exact maximum length (32)"),
        ("Short1!", banned_trie, False, "4. Too short (7 chars)"),
        ("A1!a" * 8 + "x", banned_trie, False, "5. Too long (33 chars)"),
        ("", banned_trie, False, "6. Empty string"),
        ("alllower1!", banned_trie, False, "7. Missing uppercase"),
        ("ALLUPPER1!", banned_trie, False, "8. Missing lowercase"),
        ("NoDigitsHere!", banned_trie, False, "9. Missing digit"),
        ("NoSpecial123", banned_trie, False, "10. Missing special character"),
        ("Invalid_Char1!", banned_trie, False, "11. Unlisted special char ('_')"),
        ("Has Space1!", banned_trie, False, "12. Contains whitespace"),
        ("Tttriple1!", banned_trie, False, "13. 3 consecutive identical chars ('Ttt')"),
        ("MyPaSsWoRd1!", banned_trie, False, "14. Case-insensitive banned substring"),
        ("StrongP@ss1", empty_trie, True, "15. Empty banned words list"),
    ]

    passed = 0
    for pwd, trie_obj, expected, desc in test_cases:
        result = is_valid_password(pwd, trie_obj)
        status = "PASS" if result == expected else f"FAIL (got {result}, expected {expected})"
        if result == expected:
            passed += 1
        print(f"{desc:<42} -> {status}")

    print(f"\nScore: {passed}/{len(test_cases)} test cases passed!")
