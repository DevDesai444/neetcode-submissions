class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}  # sorted_word -> list of words
        for word in strs:
            key = ''.join(sorted(word))
            if key not in groups:
                groups[key] = [word]
            else:
                groups[key].append(word)

        result = []
        for key in groups:
            result.append(groups[key])
        return result