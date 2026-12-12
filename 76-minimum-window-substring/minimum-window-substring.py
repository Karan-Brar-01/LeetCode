class Solution:
    def minWindow(self, s: str, t: str) -> str:
        freq = Counter(t)
        remaining = len(t)
        start = 0 
        best_st = 0
        min_len = float("inf")
        for end in range(len(s)):
            freq[s[end]] -= 1
            if(freq[s[end]] >= 0):
                remaining -= 1
            while remaining == 0:
                curr_len = end-start+1
                if curr_len < min_len:
                    min_len = curr_len
                    best_st = start
                freq[s[start]] += 1
                if(freq[s[start]] > 0):
                    remaining += 1
                start += 1
        if min_len == float("inf"):
            return ""
        return s[best_st : best_st + min_len]
            
                
        