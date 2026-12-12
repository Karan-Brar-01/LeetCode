class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        s = set(nums)
        ans = 0 
        for num in s:
            if(num-1 not in s):
                count = 0 
                x=num
                while(x in s):
                    count += 1
                    x += 1
                ans = max(ans,count)
        return ans

        