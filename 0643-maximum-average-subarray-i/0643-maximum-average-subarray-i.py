class Solution(object):
    def findMaxAverage(self, nums, k):
        low = 0
        high = 0
        sum = 0
        res = float('-inf')

        for high in range(len(nums)):
            sum += nums[high]

            if high - low + 1 == k:
                res = max(res, sum / float(k))
                sum -= nums[low]
                low += 1

        return res