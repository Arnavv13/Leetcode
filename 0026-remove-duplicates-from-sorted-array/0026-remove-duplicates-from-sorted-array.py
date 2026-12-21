class Solution(object):
    def removeDuplicates(self, nums):
        res = 1
        i = 1

        while i < len(nums):
            if nums[i] == nums[i-1]:
                i += 1
                continue

            nums[res] = nums[i]
            res += 1
            i += 1

        return res