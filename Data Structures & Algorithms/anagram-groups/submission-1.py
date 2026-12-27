class Solution:
    def groupAnagrams(self, strs):
        groups = {}
        for word in strs:
            count = [0] * 26
            for ch in word:
                count[ord(ch) - ord('a')] += 1
            key = tuple(count)
            if key not in groups:
                groups[key] = []
            groups[key].append(word)

        result = []
        for key in groups:
            result.append(groups[key])
        return result