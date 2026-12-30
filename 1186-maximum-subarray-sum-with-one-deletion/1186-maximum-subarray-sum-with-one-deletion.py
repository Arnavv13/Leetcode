class Solution(object):
    def maximumSum(self, arr):
        currSum = arr[0]
        deleteSum = 0
        maxSum = arr[0]

        for i in range(1, len(arr)):
            deleteSum = max(currSum, deleteSum + arr[i])
            currSum = max(arr[i], currSum + arr[i])
            maxSum = max(maxSum, currSum, deleteSum)

        return maxSum
        