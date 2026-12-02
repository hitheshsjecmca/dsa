class Solution(object):
    def checkInclusion(self, s1, s2):
        if len(s1) > len(s2):
            return False

        freq = {}
        win = {}

        for i in range(len(s1)):
            freq[s1[i]] = freq.get(s1[i], 0) + 1

        k = len(s1)
        left = 0

        for i in range(len(s2)):
            win[s2[i]] = win.get(s2[i], 0) + 1

            if i >= k:
                win[s2[left]] -= 1

                if win[s2[left]] == 0:
                    del win[s2[left]]

                left += 1

            if win == freq:
                return True

        return False