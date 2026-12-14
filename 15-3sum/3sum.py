class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        n = len(nums)
        ans = []
        for i in range(0,n-1):
            if(i>0 and nums[i-1]==nums[i]):
                continue
            start = i+1
            end = n-1
            while(start < end):
                if(nums[start] + nums[end] > -nums[i]):
                    end -= 1
                elif(nums[start] + nums[end] < -nums[i]):
                    start += 1
                else:
                    ans.append([nums[i],nums[start],nums[end]])
                    end -= 1
                    while(end > 0 and nums[end] == nums[end+1]):
                        end-=1
                    start += 1
                    while(start < n and nums[start] == nums[start-1]):
                        start+=1
        return ans 


                

            
        