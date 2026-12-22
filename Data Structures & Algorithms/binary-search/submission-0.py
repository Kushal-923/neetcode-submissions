class Solution:
    def binSearch(self, nums, left, right, target):
        middle= (left+right)//2
        if left<=right:
            if target==nums[middle]:
                return middle
            elif target>nums[middle]:
                left= middle+1
                return self.binSearch(nums, left, right, target)
            else:
                right= middle-1
                return self.binSearch(nums, left, right, target)
        else:
            return -1

    def search(self, nums: List[int], target: int) -> int:
        left= 0
        right= len(nums)-1
        return self.binSearch(nums, left, right, target)