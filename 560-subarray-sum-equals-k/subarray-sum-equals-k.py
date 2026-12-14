class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        freq = defaultdict(int)
        curr_sum = 0 
        ans = 0 
        freq[0] = 1
        for i in range(len(nums)):
            curr_sum += nums[i]
            ans += freq[curr_sum - k]
            freq[curr_sum] += 1
        
        return ans
