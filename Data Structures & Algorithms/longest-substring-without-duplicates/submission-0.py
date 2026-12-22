class Solution:
    def lengthOfLongestSubstring(self, s):
        char_map = {}  # Dictionary to store the last seen index of characters
        max_len = 0    # The maximum length of the substring
        start = 0      # The start pointer of the sliding window

        for end, char in enumerate(s):
            # If the character is already in the map and is within the current window
            if char in char_map and char_map[char] >= start:
                # Move the start pointer to the right of the last occurrence of the character
                start = char_map[char] + 1
            
            # Update the last seen index of the current character
            char_map[char] = end
            
            # Update the maximum length of the substring
            max_len = max(max_len, end - start + 1)

        return max_len
