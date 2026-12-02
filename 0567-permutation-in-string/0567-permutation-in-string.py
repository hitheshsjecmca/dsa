class Solution(object):
    def checkInclusion(self, s1, s2):
        if len(s1)>len(s2):
            return False

        w={}
        f={}

        for i in range(len(s1)):
            f[s1[i]]=f.get(s1[i],0)+1

        k=len(s1)
        l=0

        for i in range(len(s2)):
            w[s2[i]]=w.get(s2[i],0)+1

            if i>=k:
                w[s2[l]]-=1

                if w[s2[l]]==0:
                    del w[s2[l]]

                l+=1

            if w==f:
                return True
        return False