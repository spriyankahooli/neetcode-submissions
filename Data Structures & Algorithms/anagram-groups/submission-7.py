class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        map1 = defaultdict(list)
        for char in strs:
            map1[str(sorted(char))].append(char)
        return [word for word in map1.values()]