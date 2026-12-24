
class Solution(object):
    def sortColors(self, nums):
        left = 0
        mid = 0
        right = len(nums) - 1

        while mid <= right:

            if nums[mid] == 0:
                temp = nums[left]
                nums[left] = nums[mid]
                nums[mid] = temp

                left += 1
                mid += 1

            elif nums[mid] == 1:
                mid += 1

            else:
                temp = nums[right]
                nums[right] = nums[mid]
                nums[mid] = temp

                right -= 1
