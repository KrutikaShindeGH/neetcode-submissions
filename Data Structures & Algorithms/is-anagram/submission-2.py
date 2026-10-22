class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        has = {}
        if len(s) != len(t):
            return False
        for i in range(len(s)):
            has[s[i]] = has.get(s[i], 0) + 1
            has[t[i]] = has.get(t[i], 0) - 1
        
        return all(v == 0 for v in has.values())
        
