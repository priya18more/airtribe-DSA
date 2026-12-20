def contains_duplicate_2(nums, k):
    N = len(nums)
    num_map = {}

    for i in range(N):
        if nums[i] in num_map:
            if abs(i - num_map[nums[i]]) <= k:
                return True
        num_map[nums[i]] = i
    return False

print(contains_duplicate_2([1, 2, 3, 4, 5], 2))
print(contains_duplicate_2([1, 2, 3, 4, 5, 1], 2))
print(contains_duplicate_2([1, 2, 3, 4, 5, 1], 3))
print(contains_duplicate_2([1, 2, 3, 4, 5, 1], 4))
print(contains_duplicate_2([1, 2, 3, 4, 5, 1], 5))
print(contains_duplicate_2([1, 2, 3, 4, 5, 1], 6))
print(contains_duplicate_2([1, 2, 3, 4, 5, 1], 7))
print(contains_duplicate_2([1, 2, 3, 4, 5, 1], 8))