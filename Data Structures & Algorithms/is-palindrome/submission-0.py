class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean_s = "".join(filter(str.isalnum, s)).lower()
        for i in range(0, (int)(len(clean_s)/2)):
            if clean_s[i]==clean_s[len(clean_s)-i-1]:
                continue
            else:
                return False
        return True
            