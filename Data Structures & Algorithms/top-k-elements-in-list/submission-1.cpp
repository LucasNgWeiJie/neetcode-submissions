class Solution {
public:
    static bool comparator(pair<int, int>&a, pair<int, int>& b){
        return a.second > b.second;
    }
    vector<int> topKFrequent(vector<int>& nums, int k) {
        unordered_map<int, int> num_count;
        for(int i : nums){
            num_count[i]++;
        }
        // vector of pairs to sort the map
        vector<pair<int, int>> sort_num;
        for(auto& it : num_count){
            sort_num.push_back(it);
        }
        vector<int> result;
        sort(sort_num.begin(), sort_num.end(), comparator);
        for(int j=0;j<k;j++){
            result.push_back(sort_num[j].first);
        }
        return result;
    }
};
