class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        low=0
        high=len(matrix)-1
        fila=0
        while low<=high:
            mid=(low+high)//2
            
            if matrix[mid][0]>target:
                high=mid-1 
            elif matrix[mid][-1]<target:
                low=mid+1
            else:
                break
        if not (low<=high):
            return False
                
        left,right=0,len(matrix[0])-1
        while left<=right:
            medio=(left+right)//2
            if matrix[mid][medio]==target:
                return True
            elif matrix[mid][medio]>target:
                right=medio-1
            else:
                left=medio+1
        return False

