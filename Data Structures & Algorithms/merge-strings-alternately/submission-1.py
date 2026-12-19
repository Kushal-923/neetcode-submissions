class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        min_len= min(len(word1), len(word2))
        ans= ""

        for i in range(0, min_len):
            ans+= word1[i]
            ans+= word2[i]
            temp=i

        if len(word1)>len(word2):
            ans+= word1[temp+1:]
        elif len(word1)<len(word2):
            ans+= word2[temp+1:]
        else:
            return ans
        return ans