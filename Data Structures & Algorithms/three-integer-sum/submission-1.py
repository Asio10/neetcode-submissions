class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        sol=[]
        nums.sort()

        for index,val in enumerate(nums):
            if index >0 and nums[index-1]==val:
                continue
            l,r= index+1, len(nums)-1
            while l<r:
                threeSum=nums[l]+nums[r]+val
                if threeSum>0:
                    r=r-1
                elif threeSum<0:
                    l=l+1
                else:
                    
                    sol.append([val,nums[l],nums[r]])
                    l+=1
                    while nums[l]==nums[l-1] and l<r:
                        l+=1
        return sol