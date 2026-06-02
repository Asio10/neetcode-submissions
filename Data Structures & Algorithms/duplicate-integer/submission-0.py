class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        
        mapa={}
        for i in nums:
            if i not in mapa:
                mapa[i]=1
            else:
                return True
            
        return False
