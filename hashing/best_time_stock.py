from typing import List


def max_profit(prices: List[int]) -> int:
    l = 0 
    best = 0 
    for r in range(1, len(prices)):
        if prices[r] < prices[l]: 
            l = r
        else:
            profit = prices[r] - prices[l]
            best = max(profit, best)
    return best
            

if __name__ == "__main__":
    tests = [
        ([7, 1, 5, 3, 6, 4], 5),
        ([7, 6, 4, 3, 1], 0),
        ([1, 2], 1),
        ([2, 4, 1], 2),
        ([3], 0),
        ([2, 1, 2, 1, 0, 1, 2], 2),
    ]
    for prices, expected in tests:
        assert max_profit(list(prices)) == expected, f"failed on {prices}"
    print("All tests passed")