class Solution(object):
    def maxVowels(self, s, k):
        low = 0
        res = 0
        count = 0

        for high in range(len(s)):
            if s[high] in "aeiou":
                count += 1

            if high - low + 1 == k:
                res = max(res, count)

                if s[low] in "aeiou":
                    count -= 1

                low += 1

        return res