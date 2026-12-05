class Solution(object):
    def maxVowels(self, s, k):
        v='aeiou'
        m=0
        c=0
        for i in range(len(s)):
            if s[i] in v:
                c+=1
            
            if i>=k-1:
                m=max(c,m)


                if s[i-k+1] in v:
                    c-=1
            
        return m