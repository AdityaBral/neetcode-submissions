from collections import Counter

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False  # s1 can't be a permutation of a larger string

        s1_count = Counter(s1)  # Frequency dictionary of s1
        window_count = Counter(s2[:len(s1)])  # First window in s2

        if s1_count == window_count:  # First check
            return True

        # Slide the window across s2
        for i in range(len(s1), len(s2)):
            # Add new character to the window
            window_count[s2[i]] += 1  
            # Remove old character from the window
            window_count[s2[i - len(s1)]] -= 1  

            # Remove key from dictionary if its count becomes 0 (for clean comparison)
            if window_count[s2[i - len(s1)]] == 0:
                del window_count[s2[i - len(s1)]]

            # Compare updated window with s1_count
            if window_count == s1_count:
                return True

        return False
