class Solution {
public:
    int maxSubArray(vector<int>& nums) {
        // return the subarray sum
        int max_sum = nums[0]; int pre_sum = nums[0];
        // is the previous sum higher than current
        for(int i=1;i<nums.size();i++){
            pre_sum = max(pre_sum + nums[i], nums[i]);
            max_sum = max(max_sum, pre_sum);
        }
        return max_sum;
    }
};
