class NumArray:
    def __init__(self, nums):
        self.nums = nums
        self.prefix_sum = [0] * len(nums)
        self.prefix_sum[0] = nums[0]
        for i in range(1, len(nums)):
            self.prefix_sum[i] = self.prefix_sum[i-1] + nums[i]
        print(self.prefix_sum)

    def sum_range(self, left, right):
        print(f"prefix_sum[right]: {self.prefix_sum[right]}")
        print(f"prefix_sum[left]: {self.prefix_sum[left]}")
        print(f"nums[left]: {self.nums[left]}")
        print(self.nums[left])
        return self.prefix_sum[right] - self.prefix_sum[left] + self.nums[left]

nums = NumArray([1, 2, 3, 4, 5])
print(nums.sum_range(0, 2))
print(nums.sum_range(1, 3))
print(nums.sum_range(2, 4))