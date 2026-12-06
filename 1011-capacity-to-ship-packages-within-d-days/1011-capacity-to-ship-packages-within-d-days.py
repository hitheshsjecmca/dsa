class Solution(object):
    def shipWithinDays(self, weights, days):
        l=max(weights)
        r=sum(weights)

        while l<=r:
            mid=(l+r)//2

            d=1
            lo=0

            for w in weights:
                if lo+w>mid:
                    d+=1
                    lo=0
                lo+=w

            if d<=days:
                r=mid-1
            else:
                l=mid+1
        return l
        