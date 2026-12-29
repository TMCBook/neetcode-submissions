class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        a = []
        b = []
        for i in s:
            a.append(i)
        for i in t:
            b.append(i)
        a.sort()
        b.sort()
        if a == b:
            return True
        return False