class Solution {
public:
    bool hasDuplicate(vector<int>& nums) {
        unordered_map<int, int> count;
        for(int i : nums){
            if(count[i] == 0) count[i] = 1;
            else if(count[i] > 1) return true;
            count[i]++;
        }
        return false;
    }
};
