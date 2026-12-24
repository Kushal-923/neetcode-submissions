class Solution:
    def binSearch(self, matrix, middle, target, left, right):
        if left<=right:
            mid= (left+right)//2
            if target==matrix[middle][mid]:
                return True
            elif target>matrix[middle][mid]:
                left= mid+1
                return self.binSearch(matrix, middle, target, left, right)
            else:
                right= mid-1
                return self.binSearch(matrix, middle, target, left, right)
        else:
            return False

    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m= len(matrix)
        n= len(matrix[0])

        left=0
        right= m-1
        while left<=right:
            middle= (left+right)//2
            if target>=matrix[middle][0] and target<=matrix[middle][n-1]:
                l= 0
                r= n-1
                return self.binSearch(matrix, middle, target, l, r)
            elif target>matrix[middle][n-1]:
                left= middle+1
            else:
                right= middle-1
        return False
