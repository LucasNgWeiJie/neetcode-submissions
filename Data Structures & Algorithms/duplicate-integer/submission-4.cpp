class Solution {
public:
    bool hasDuplicate(vector<int>& nums) {
        unordered_map<int, int> frequency;
        for(int i : nums){
            if(frequency[i] >= 1) return true;
            frequency[i]++;
        }
        return false;
    }
};