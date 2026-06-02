class Solution:
    def findMin(self, nums: List[int]) -> int:
        l,r=0,len(nums)-1
        minimo=9999999
        while l<=r: 
            if nums[l]<nums[r]:
                minimo=min(minimo,nums[l])
                break
                 
            mid=(l+r)//2
            minimo=min(minimo,nums[mid])
            if nums[mid]>=nums[l]:
                l=mid+1
            else:
                r=mid-1
        return minimo
             
            

                