class Solution(object):
    def longestOnes(self, nums, k):

        m=0

        l=0
        c=0
        for i in range(len(nums)):
            if nums[i]==0:
                c+=1
            while c>k:
                if nums[l]==0:
                    c-=1
                l+=1
            
            m=max(i-l+1,m)
        
        return m