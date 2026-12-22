class Solution {
public:
    bool isAnagram(string s, string t) {
        if(s.length() != t.length()) return false;
        unordered_map<char, int> s_frequency;
        unordered_map<char, int> t_frequency;
        for(int i = 0; i < s.length(); i++){
            s_frequency[s[i]]++;
            t_frequency[t[i]]++;
        }
        for(char c : s){
            if(s_frequency[c] != t_frequency[c]) return false;
        }
        return true;
    }
};
