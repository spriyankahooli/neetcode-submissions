class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram = defaultdict(list)
        for word in strs:
            anagram[str(sorted(word))].append(word)
        return [ word for word in anagram.values()]