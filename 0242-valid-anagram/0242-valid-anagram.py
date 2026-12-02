class Solution(object):
    def isAnagram(self, s, t):
        if len(s)!=len(t):
            return False
        c={}

        for x in s:
            if x in c:
                c[x]+=1
            else:
                c[x]=1

        for x in t:
            if x in c:
                c[x]-=1
            else:
                c[x]=-1
        
        for x in c:
            if c[x]!=0:
                return False
        
        return True