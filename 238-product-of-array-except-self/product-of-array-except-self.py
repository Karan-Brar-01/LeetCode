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
        for i in range(n):
            left_pro *= nums[i]
            right_pro *= nums[n-i-1]
            left[i] = left_pro
            right[n-i-1] = right_pro
        ans = [0]*n
        ans[0] = right[1]
        ans[n-1] = left[n-2]
        for i in range(1,n-1):
            ans[i] = left[i-1]*right[i+1]
        return ans


        