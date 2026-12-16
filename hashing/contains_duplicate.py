from typing import List


def contains_duplicate_sort(nums: List[int]) -> bool:
    nums.sort()
    for i in range(len(nums) - 1):
        if nums[i] == nums[i + 1]:
            return True
    return False
    


def contains_duplicate_set(nums: List[int]) -> bool:
    # go through once, remember what you've seen in a set
    seen = set()
    for n in nums: 
        if n in seen: 
            return True
        seen.add(n)
    return False


if __name__ == "__main__":
    tests = [
        ([1, 2, 3, 1], True),
        ([1, 2, 3, 4], False),
        ([1, 1, 1, 3, 3, 4, 3, 2, 4, 2], True),
        ([], False),
        ([7], False),
    ]
    for nums, expected in tests:
        assert contains_duplicate_sort(list(nums)) == expected, f"sort failed on {nums}"
        assert contains_duplicate_set(list(nums)) == expected, f"set failed on {nums}"
    print("All tests passed")