class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        if(n==0 or n==1):
            return nums
        if(n==2):
            return [nums[1],nums[0]]
        left = [0]*n
        right = [0]*n
        left_pro=1
        right_pro=1
        ans = [1]*n
        for i in range(n):
            ans[i] *= left_pro
            ans[n-i-1] *= right_pro
            left_pro *= nums[i]
            right_pro *= nums[n-i-1]
        
        return ans
            
    
        


        