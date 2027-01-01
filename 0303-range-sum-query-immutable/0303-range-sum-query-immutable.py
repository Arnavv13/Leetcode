class NumArray:

    def __init__(self, nums):
        self.prefixSum = [0] * len(nums)

        self.prefixSum[0] = nums[0]

        for i in range(1, len(nums)):
            self.prefixSum[i] = self.prefixSum[i-1] + nums[i]

    def sumRange(self, left, right):

        if left == 0:
            return self.prefixSum[right]

        return self.prefixSum[right] - self.prefixSum[left-1]