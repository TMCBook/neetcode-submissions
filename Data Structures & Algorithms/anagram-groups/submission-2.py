class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen = {}
        for word in strs:
            joined = "".join(sorted(word))
            if joined in seen:
                seen[joined].append(word)
            else:
                seen[joined] = [word]
        return list(seen.values())