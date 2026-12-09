from collections import defaultdict
class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        s_maps=defaultdict(set)
        for X,Y in mappings:
            s_maps[X].add(Y)
        for i in range(len(s)-len(sub)+1):
            j=i
            while j-i<len(sub) and (s[j] == sub[j - i] or s[j] in s_maps[sub[j - i]]):
                j+=1
            if j-i==len(sub):
                return True
        return False
        