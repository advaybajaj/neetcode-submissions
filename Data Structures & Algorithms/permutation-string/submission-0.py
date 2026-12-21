class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        use = dict()

        for c in s1:
            if c in use:
                use[c] += 1
            else:
                use[c] = 1

        l = 0

        for r in range(len(s2)):


            while l <= r and (s2[r] not in use or use[s2[r]] == 0):
                if s2[l] in use:
                    use[s2[l]] += 1
                l += 1
            
            if s2[r] in use:
                use[s2[r]] -= 1

            if r - l + 1 == len(s1): 
                return True

        return False