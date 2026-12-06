class Solution(object):
    def searchRange(self, nums, target):
        def search(first):
            l=0
            r=len(nums)-1

            res=-1

            while l<=r:
                mid=(l+r)//2

                if nums[mid]==target:
                    res=mid

                    if first:
                        r=mid-1
                    else:
                        l=mid+1
                elif nums[mid]<target:
                    l=mid+1

                else:
                    r=mid-1
                
            return res

        return [search(True),search(False)]

        