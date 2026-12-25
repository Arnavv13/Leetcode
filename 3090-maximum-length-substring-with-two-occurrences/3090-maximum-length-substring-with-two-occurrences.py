class Solution(object):
    def maximumLengthSubstring(self, s):
        low = 0
        f = {}
        res = 0

        for high in range(len(s)):
            ch = s[high]
            f[ch] = f.get(ch, 0) + 1

            while f[ch] > 2:
                f[s[low]] -= 1
                low += 1

            res = max(res, high - low + 1)

        return res





        

      
        