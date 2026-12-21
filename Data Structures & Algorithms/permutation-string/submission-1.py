class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        freq1 = {}
        freq2 = {}
        for i in range(26):
            freq1[i] = 0
            freq2[i] = 0
        for c in s1:
            freq1[ord(c)-97] +=1
        for c in s2[:len(s1)]:
            freq2[ord(c)-97] +=1
        for i in range(len(s2)-len(s1)+1):
            for j in range(26):
                if freq1[j] != freq2[j]:
                    break
                if j==25:
                    return True
            if i!=len(s2)-len(s1):
                freq2[ord(s2[i])-97]-=1
                freq2[ord(s2[i+len(s1)])-97]+=1
        return False
