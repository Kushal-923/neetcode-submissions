class Solution:
    def binSearch(self, nums, left, right):
        middle= (left+right)//2
        if nums[left]<=nums[middle] and nums[middle]<=nums[right]:
            return nums[left]
        else:
            if left<=right:
                middle= (left+right)//2
                if nums[middle]<nums[middle-1] and nums[middle]<nums[middle+1]:
                    return nums[middle]
                elif nums[middle]>=nums[left] and nums[middle]>=nums[right]:
                    left= middle+1
                    return self.binSearch(nums, left, right)
                else:
                    right= middle-1
                    return self.binSearch(nums, left, right)
                
    def findMin(self, nums: List[int]) -> int:
        left=0
        right=len(nums)-1

        return self.binSearch(nums, left, right)