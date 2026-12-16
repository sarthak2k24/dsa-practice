from typing import List


def top_k_sort(nums: List[int], k: int) -> List[int]:
    # 1. count with a dict loop  2. sort by count  3. take k
    count = defaultdict(int)
    for n in nums:
        count[n] += 1

    ordered = sorted(count, key=lambda n: count[n], reverse=True)
    return ordered[:k]


def top_k_bucket(nums: List[int], k: int) -> List[int]:
    # 1. count  2. buckets[count] -> numbers  3. walk buckets from high to low
    count = defaultdict(int)
    for n in nums: 
        count[n] += 1

    buckets = [[] for _ in range(len(nums) + 1)]

    for n, c in count.items():
        buckets[c].append(n)
    
    res = []
    for i in range(len(buckets) - 1, 0 , -1):
        for n in buckets[i]:
            res.append(n)
            if len(res) == k:
                return res
    


        


if __name__ == "__main__":
    tests = [
        ([1, 1, 1, 2, 2, 3], 2, {1, 2}),
        ([1], 1, {1}),
        ([4, 4, 5], 1, {4}),
        ([5, 5, 6, 6, 6, 7, 7, 7, 7], 2, {7, 6}),
        ([-1, -1, 2, 2, 2, 3], 2, {2, -1}),
    ]
    for nums, k, expected in tests:
        assert set(top_k_sort(list(nums), k)) == expected, f"sort failed on {nums}, k={k}"
        assert set(top_k_bucket(list(nums), k)) == expected, f"bucket failed on {nums}, k={k}"
    print("All tests passed")