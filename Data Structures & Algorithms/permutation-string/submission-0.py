from collections import Counter
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2): return False
        l = 0
        r = len(s1) - 1
        s1_map = Counter(s1)
        s2_map = Counter(s2[l:r + 1])

        while r < len(s2):
            if s1_map == s2_map: return True
            
            s2_map[s2[l]] -= 1
            
            r += 1
            l += 1
            
            if r >= len(s2): break
            if s2[r] in s2_map:
                s2_map[s2[r]] += 1
            else:
                s2_map[s2[r]] = 1

        return False