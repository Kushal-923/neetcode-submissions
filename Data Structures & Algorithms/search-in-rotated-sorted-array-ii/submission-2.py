class Solution:
    def binSearch(self, nums, left, right, target):
        if left > right:
            return False

        mid = (left + right) // 2
        if nums[mid] == target:
            return True
        if nums[left] == nums[mid] == nums[right]:
            return self.binSearch(nums, left + 1, right - 1, target)
        if nums[left] <= nums[mid]:
            if nums[left] <= target < nums[mid]:
                return self.binSearch(nums, left, mid - 1, target)
            else:
                return self.binSearch(nums, mid + 1, right, target)
        else:
            if nums[mid] < target <= nums[right]:
                return self.binSearch(nums, mid + 1, right, target)
            else:
                return self.binSearch(nums, left, mid - 1, target)

    def search(self, nums: List[int], target: int) -> bool:
        return self.binSearch(nums, 0, len(nums) - 1, target)