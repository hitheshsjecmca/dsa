class Solution(object):
    def twoSum(self, nums, target):
        f={}

        for i,x in enumerate(nums):
            t=target-x

            if t in f:
                return [f[t],i]

            f[x]=i
        