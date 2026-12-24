class Solution(object):
    def maximumProduct(self, nums):

        nums.sort()

        n = len(nums)

        a = nums[n-1]
        b = nums[n-2]
        c = nums[n-3]

        x = nums[0]
        y = nums[1]

        product1 = a * b * c
        product2 = x * y * a

        if(product1>product2):
            return product1
        else:
            return product2
       
        