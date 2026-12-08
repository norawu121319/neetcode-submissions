class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:

        results = []

        for i in range(len(intervals)):
            if newInterval[0] > intervals[i][1]:
                results.append(intervals[i])
            elif newInterval[1] < intervals[i][0]:
                results.append(newInterval)
                return results + intervals[i:]

            else:
                newInterval = [min(intervals[i][0], newInterval[0]), max(intervals[i][1], newInterval[1])]

        results.append(newInterval)

        return results