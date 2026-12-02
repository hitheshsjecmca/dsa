
class Solution(object):
    def findAnagrams(self, s, p):

        if len(p)>len(s):
            return []

        w={}
        f={}

        for i in range(len(p)):
            f[p[i]]=f.get(p[i],0)+1
        
        res=[]
        left=0
        k=len(p)

        for i in range(len(s)):
            w[s[i]]=w.get(s[i],0)+1

            if i>=k:

                w[s[left]]-=1

                if w[s[left]]==0:
                    del w[s[left]]

                left+=1

            if w==f:
                res.append(i-k+1)

        return res
