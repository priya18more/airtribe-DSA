import math
def min_subarray_sum(nums, target):
    N = len(nums)
    window_sum = 0
    start = 0
    min_len = math.inf

    for end in range(N):
        window_sum += nums[end]
        while window_sum >= target:
            min_len = min(min_len, end-start+1)
            window_sum -= nums[start]
            start += 1
    return min_len if min_len != math.inf else 0

print(min_subarray_sum([1, 2, 3, 4, 5], 11))
print(min_subarray_sum([1, 1, 1, 1, 1], 15))
print(min_subarray_sum([1, -2, 3, -4, 5], 2))