class Solution:
    def isPalindrome(self, s: str) -> bool:
        # Initialize an empty list to hold filtered characters
        filtered_chars = []
        
        # Iterate through each character in the string
        for x in s:
            # Check if the character is alphanumeric
            if x.isalnum():  # Use isalnum() to check for alphanumeric characters
                filtered_chars.append(x.lower())  # Convert to lowercase and append
        
        # Check if the filtered characters list is equal to its reverse
        return filtered_chars == filtered_chars[::-1]