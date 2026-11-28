class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        ind = 0
        l = 0
        r = len(intervals)-1
        while l <= r:
            mid = (l+r)//2
            if intervals[mid][0] > newInterval[0]:
                r = mid -1
                ind = l
            elif intervals[mid][0] < newInterval[0]:
                l = mid + 1
                ind = l
            else:
                ind = mid
                break
        intervals.insert(ind, newInterval)
        output = [intervals[0]]
        for start, end in intervals:
            lastEnd = output[-1][1]
            if start <= lastEnd:
                output[-1][1] = max(lastEnd, end)
            else:
                output.append([start, end])
        return output