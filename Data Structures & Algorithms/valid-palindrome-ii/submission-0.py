class Solution:
    def isPalindrome(self, s: str) -> bool:
        for i in range(len(s) // 2):
            if s[i] != s[len(s) - i - 1]:
                return False
        return True

    def validPalindrome(self, s: str) -> bool:
        s = "".join(filter(str.isalnum, s)).lower()

        for i in range(len(s) // 2):
            if s[i] != s[len(s) - i - 1]:
                
                # Remove left character
                left = s[i + 1 : len(s) - i]
                
                # Remove right character
                right = s[i : len(s) - i - 1]

                return self.isPalindrome(left) or self.isPalindrome(right)

        return True