class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        def is_possible(speed):
            hr_taken = 0
            for i in range(len(piles)):
                hr_taken += math.ceil(piles[i]/speed)
            if hr_taken <= h:
                return True
            return False


        low = 1
        high = max(piles)
        ans = 0
        while(low<=high):
            mid = (high+low)//2
            if(is_possible(mid)):
                high = mid-1
                ans = mid
            else:
                low = mid+1
        return ans 
            
        