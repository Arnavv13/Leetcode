class Solution(object):
    def insert(self, intervals, newInterval):
      
      

        result = []

        intervals.append(newInterval)
        intervals.sort()

        first = intervals[0]

        for i in range(1, len(intervals)):

            second = intervals[i]

            first_end = first[1]
            second_start = second[0]
            second_end = second[1]

            if first_end >= second_start:
                first[1] = max(first_end, second_end)

            else:
                result.append(first)
                first = second

        result.append(first)

        return result
     
        