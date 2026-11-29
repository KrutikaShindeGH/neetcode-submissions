class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list) # we store the count and list of anagrams 

        for s in strs:
            count = [0] * 26 # an array of 26 idex with 0 value 

            for c in s:
                count[ord(c) - ord('a')] += 1
            
            res[tuple(count)].append(s)

        return list(res.values())
        


        