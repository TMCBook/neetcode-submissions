class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen = {}
        result = []
        for word in strs:
            x = []
            for letter in word:
                x.append(letter)
            x.sort()
            joined = "".join(x)
            if joined in seen:
                seen[joined].append(word)
            else:
                seen[joined] = [word]
        for x in seen.values():
            result.append(x)
        return result