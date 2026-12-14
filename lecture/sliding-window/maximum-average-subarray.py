import math
def maximum_average_subarray(nums, k):
    N = len(nums)
    window_sum = 0
    start = 0
    max_sum = -math.inf

    for end in range(N):
        window_sum += nums[end]
        if end-start+1 == k:
            max_sum = max(max_sum, window_sum)
            window_sum -= nums[start]
            start += 1
    return max_sum // k

print(maximum_average_subarray([1, 2, 3, 4, 5], 3))