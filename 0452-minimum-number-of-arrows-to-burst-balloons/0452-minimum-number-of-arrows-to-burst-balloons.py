class Solution(object):
    def findMinArrowShots(self, points):

        points.sort()

        res=[]
        for i in points:
            if not res or res[-1][1]<i[0]:
                res.append(i)
            else:
                res[-1][1]=min(res[-1][1],i[1])
        return len(res)
        