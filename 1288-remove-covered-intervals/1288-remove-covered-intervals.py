class Solution(object):
    def removeCoveredIntervals(self, intervals):

        intervals.sort(key=lambda x:(x[0],-x[1]))
        c=0
        end=-1

        for interval in intervals:
            if interval[1]>end:
                c+=1
                end=interval[1]

        return c        