class Solution:
    def binSearch(self, nums, left, right, target):
        middle= (left+right)//2
        if left<=right:
            if nums[middle]==target:
                return middle
            elif target>nums[middle]:
                left= middle+1
                return self.binSearch(nums, left, right, target)
            else:
                right= middle-1
                return self.binSearch(nums, left, right, target)
        else:
            return middle+1



    def searchInsert(self, nums: List[int], target: int) -> int:
        left= 0
        right= len(nums)-1
        return self.binSearch(nums, left, right, target)