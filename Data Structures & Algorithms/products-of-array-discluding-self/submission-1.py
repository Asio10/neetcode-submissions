class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prod=1
        sol=[0]*len(nums)
        zero_cnt=0
        for i in nums:
            if i==0:
                zero_cnt+=1
                continue
            prod=prod*i
        if zero_cnt>1:
            return sol
        for i in range(len(nums)):
            if zero_cnt:
                sol[i]=0 if nums[i] else prod
            else:
                sol[i]=prod//nums[i]
        return sol