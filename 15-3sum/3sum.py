class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        ans = []
        for i in range(len(nums)-1):
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            if nums[i] > 0:
                break
            start = i+1
            end = len(nums)-1
            while(start < end):
                if(nums[start]+nums[end] == -nums[i]):
                    ans.append([nums[i],nums[start],nums[end]])
                    end -= 1
                    start += 1
                    while(nums[end]==nums[end+1] and end>start):
                        end -= 1
                    while(nums[start]==nums[start-1] and start<end):
                        start += 1
                elif(nums[start]+nums[end] > -nums[i]):
                    end -= 1
                elif(nums[start]+nums[end] < -nums[i]):
                    start += 1
        return ans
                






        