class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        dict = defaultdict(list)
        ans = []
        for str in strs:
            dict[tuple(sorted(str))].append(str)
        
        for val in dict.values():
            ans.append(val)

        return ans

        