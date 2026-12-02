class Solution(object):
    def checkInclusion(self, s1, s2):

        t=list(s1)

        t.sort()

        for i in range(len(s2)-len(s1)+1):
            cur=s2[i:i+len(s1)]
            cur_l=list(cur)

            cur_l.sort()

            if cur_l==t:
                return True
            
        return False