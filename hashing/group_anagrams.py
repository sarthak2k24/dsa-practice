from collections import defaultdict
from typing import List


def group_anagrams(strs: List[str]) -> List[List[str]]:
    res = defaultdict(list)
    for s in strs: 
        count = [0] * 26
        for c in s: 
            count[ord(c) - ord('a')] += 1
        res[tuple(count)].append(s)
    return list(res.values())


if __name__ == "__main__":
    tests = [
        (["eat", "tea", "tan", "ate", "nat", "bat"], [["bat"], ["nat", "tan"], ["ate", "eat", "tea"]]),
        ([""], [[""]]),
        (["a"], [["a"]]),
        (["abc", "bca", "cab", "xyz", "zyx", "q"], [["abc", "bca", "cab"], ["xyz", "zyx"], ["q"]]),
        ([], []),
    ]
    normalize = lambda groups: sorted(sorted(g) for g in groups)
    for strs, expected in tests:
        assert normalize(group_anagrams(list(strs))) == normalize(expected), f"failed on {strs}"
    print("All tests passed")