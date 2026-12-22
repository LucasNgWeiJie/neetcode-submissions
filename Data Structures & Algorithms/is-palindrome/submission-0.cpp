class Solution {
public:
    bool isPalindrome(string s) {
        int left_ptr = 0;
        int right_ptr = s.length()-1;
        while(left_ptr < right_ptr){
            if(!isalnum(s[left_ptr])) {
                left_ptr++;
                continue;
            }
            if(!isalnum(s[right_ptr])) {
                right_ptr--;
                continue;
            }
            if(tolower(s[left_ptr]) != tolower(s[right_ptr])) return false;
            left_ptr++; right_ptr--;
        }

        return true;
    }
};
