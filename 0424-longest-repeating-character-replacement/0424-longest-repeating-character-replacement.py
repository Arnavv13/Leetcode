class Solution(object):
    def characterReplacement(self, s, k):
        high = 0
        low = 0
        f = [0] * 256
        res = 0

        for high in range(len(s)):
            f[ord(s[high])] += 1

            length = high - low + 1
            max_freq = max(f)
            diff = length - max_freq

            while diff > k:
                f[ord(s[low])] -= 1
                low += 1

                max_freq = max(f)
                length = high - low + 1
                diff = length - max_freq

            length = high - low + 1
            res = max(res, length)

        return res
        




        