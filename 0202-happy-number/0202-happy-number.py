class Solution(object):
    def isHappy(self, n):
        slow = n
        fast = n

        while True:
            slow = self.sumSquare(slow)
            fast = self.sumSquare(fast)
            fast = self.sumSquare(fast)

            if slow == fast:
                break

        return slow == 1

    def sumSquare(self, n):
        total = 0

        while n > 0:
            digit = n % 10
            total += digit * digit
            n //= 10

        return total