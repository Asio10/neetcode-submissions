class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        mapa={}
        sol=[]
        for i in range(len(nums)):
            if nums[i] not in mapa:
                
                mapa[target-nums[i]]=i
                print(nums[i]-target)
                print(mapa[target-nums[i]])
            else:
                print("ent")
                sol.append(mapa[nums[i]])
                sol.append(i)
        return sol
             