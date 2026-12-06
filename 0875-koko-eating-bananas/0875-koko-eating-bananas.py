class Solution(object):
    def minEatingSpeed(self, piles, h):
        l=1
        r=max(piles)

        while l<=r:
            mid=(l+r)//2

            hrs=0
            for p in piles:
                hrs+=(p+mid-1)//mid
            
            if hrs<=h:
                r=mid-1
            else:
                l=mid+1
            
        return l