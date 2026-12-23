class Solution {
public:
    int search(vector<int>& nums, int target) {
        int left_bound = 0; int right_bound = nums.size() - 1;
        while(left_bound <= right_bound){
            int ptr = left_bound + (right_bound - left_bound) / 2;
            if(nums[ptr] == target) return ptr;
            // target is right 
            if(nums[ptr] < target){
                // move bounds right
                left_bound = ptr + 1;
            }
            // target is left
            if(nums[ptr] > target){
                // move bounds left
                right_bound = ptr - 1;
            }
        }
        return -1;
    }
};
