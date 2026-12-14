class Solution {
public:
    int minOperations(vector<int>& nums, int x) {
        long long total = accumulate(nums.begin(),nums.end(),0);
        long long required = total - x;
        int max_len = -1;
        long long curr_sum=0;
        int start =0;
        for(int i=0;i<nums.size();i++){
            curr_sum += nums[i];
            while(start <=i && curr_sum>required){
                curr_sum -= nums[start];
                start++;
            }
            if(curr_sum == required){
                max_len = max(max_len,i-start+1);
            }
        }
        if(max_len == -1) return -1;
        return nums.size()-max_len;

        
    }
};