class Solution(object):
    def eraseOverlapIntervals(self, intervals):

        intervals.sort()

        res=[]
        c=0

        for i in intervals:
            if not res or res[-1][1]<=i[0]:
                res.append(i)
            else:
                res[-1][1]=min(res[-1][1],i[1])
                c+=1
        return c
