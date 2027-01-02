
class Solution(object):
    def intervalIntersection(self, firstList, secondList):

        result = []

        i = 0
        j = 0

        while i < len(firstList) and j < len(secondList):

            first_start = firstList[i][0]
            first_end = firstList[i][1]

            second_start = secondList[j][0]
            second_end = secondList[j][1]

            
            start = max(first_start, second_start)
            end = min(first_end, second_end)

            
            if start <= end:
                result.append([start, end])

            # Move the interval that ends first
            if first_end < second_end:
                i += 1
            else:
                j += 1

        return result
