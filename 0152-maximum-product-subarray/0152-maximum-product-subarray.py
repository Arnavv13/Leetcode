class Solution(object):
    def maxProduct(self, nums):
        currMax = nums[0]
        currMin = nums[0]
        maxProduct = nums[0]

        for i in range(1, len(nums)):
            if nums[i] < 0:
                currMax, currMin = currMin, currMax

            currMax = max(nums[i], currMax * nums[i])
            currMin = min(nums[i], currMin * nums[i])

            maxProduct = max(maxProduct, currMax)

        return maxProduct