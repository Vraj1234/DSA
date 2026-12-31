class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        mp = defaultdict(list)
        for s in strs:
            temp = [0]*26
            for ch in s:
                temp[ord(ch) - ord('a')]+=1
            mp[tuple(temp)].append(s)
        res= []
        for k, v in mp.items():
            res.append(v)
        return res

