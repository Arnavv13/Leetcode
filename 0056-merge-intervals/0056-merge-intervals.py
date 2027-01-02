class Solution :
    def merge(self, intervals):
        intervals.sort()

        result = []

        for interval in intervals:

            if len(result) == 0:
                result.append(interval)

            else:
                first_end = result[len(result) - 1][1]
                second_start = interval[0]
                second_end = interval[1]

                if first_end >= second_start:
                    result[len(result) - 1][1] = max(first_end, second_end)

                else:
                    result.append(interval)

        return result