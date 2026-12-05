class Solution(object):
    def minSubArrayLen(self, target, nums):

        w=0
        mn=float('inf')
        l=0

        for i in range(len(nums)):
            w+=nums[i]

            while w>=target:
                mn=min(i-l+1,mn)
                w-=nums[l]
                l+=1
            
        if mn==float('inf'):
            return 0

        return mn


                