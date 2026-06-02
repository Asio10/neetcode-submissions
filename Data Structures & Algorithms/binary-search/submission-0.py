class Solution:
    def search(self, nums: List[int], target: int) -> int:
        low=0
        sol=-1
        high=len(nums)-1
        while low<=high:
            mid=(low+high)//2
            if nums[mid]>target:
                high=mid-1
            if nums[mid]<target:
                low=mid+1
            if nums[mid]==target:
                sol=mid
                break
                
        return sol