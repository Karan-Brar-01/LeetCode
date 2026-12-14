class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if(len(s1) > len(s2)):
            return False
        freq1 = Counter(s1)
        substr = s2[:len(s1)]
        freq2 = Counter(substr)
        if(freq1 == freq2):
            return True
        for i in range(len(s1),len(s2)):
            freq2[s2[i]] += 1
            freq2[s2[i-len(s1)]] -= 1
            if(freq1 == freq2):
                return True
        return False 
