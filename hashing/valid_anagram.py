from collections import Counter


def is_anagram_counter(s: str, t: str) -> bool:
    if len(s) != len(t):
        return False
    return Counter(s) == Counter(t)


def is_anagram_array(s: str, t: str) -> bool:
    # length check, then 26 slots: +1 for s, -1 for t, then check all zero
    if len(s) != len(t):
        return False
    
    count = [0] * 26
    for a, b in zip(s, t):
        count[ord(a) - ord('a')] += 1
        count[ord(b) - ord('a')] -= 1
    return all(c == 0 for c in count)


if __name__ == "__main__":
    tests = [
        ("anagram", "nagaram", True),
        ("rat", "car", False),
        ("a", "ab", False),
        ("", "", True),
        ("aacc", "ccac", False),
    ]
    for s, t, expected in tests:
        assert is_anagram_counter(s, t) == expected, f"counter failed on {s}, {t}"
        assert is_anagram_array(s, t) == expected, f"array failed on {s}, {t}"
    print("All tests passed")