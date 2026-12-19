class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        temp= 1
        for i in range(1, len(nums)):
            if nums[i]!=nums[i-1]:
                nums[temp]= nums[i]
                temp= temp+1
        del nums[temp:]
        return len(nums)